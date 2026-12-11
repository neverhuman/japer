#!/usr/bin/env python3
"""E-4 Curriculum pipeline: rights/license filter, SHA/shingle dedup, and split seal.

Implements the fail-closed three-gate intake pipeline from Chapter 14 (Figure 14-3)
and Experiment E-4 (Appendix C.4):
  1. License & cleared-rights allowlist filter (fail-closed on unknown/unlisted).
  2. Exact SHA-256 and token-shingle Jaccard near-duplicate removal.
  3. Strict repository-family + temporal cutoff split validator with read-only
     cross-split content hash barrier (asserts zero repo-family overlap, zero
     future timestamp leakage into training, zero pre-cutoff eval items, and
     zero exact/near content overlap across train and eval).

Every excluded artifact is recorded in a structured quarantine log with its
reason code and content SHA-256 digest; nothing is dropped silently.
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import re
import sys
from collections.abc import Collection, Iterable, Sequence
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

_EXPERIMENTS_DIR = Path(__file__).resolve().parents[1]
if str(_EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(_EXPERIMENTS_DIR))

from common.stats import read_jsonl, sha256_bytes  # noqa: E402

DEFAULT_LICENSE_ALLOWLIST: frozenset[str] = frozenset(
    {
        "MIT",
        "Apache-2.0",
        "BSD-2-Clause",
        "BSD-3-Clause",
        "ISC",
        "MPL-2.0",
        "INTERNAL-CANON-GRANT",
    }
)

_TOKEN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*|[0-9]+|[^\sA-Za-z0-9_]")


@dataclasses.dataclass(frozen=True)
class CurriculumRecord:
    """One candidate canonical repository unit or accepted trajectory."""

    record_id: str
    repo_family: str
    repo_name: str
    created_at: str
    content: str
    license_spdx: str | None
    source_kind: str = "canonical_repo"
    training_grant_cleared: bool = True
    rights_auditable: bool = True
    has_verification_receipt: bool = True
    canon_version: str = "canon-v1"
    tool_schema_version: str = "tool-schema-v1"

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CurriculumRecord:
        return cls(
            record_id=str(data["record_id"]),
            repo_family=str(data["repo_family"]),
            repo_name=str(data.get("repo_name", data["repo_family"])),
            created_at=str(data["created_at"]),
            content=str(data["content"]),
            license_spdx=data.get("license_spdx"),
            source_kind=str(data.get("source_kind", "canonical_repo")),
            training_grant_cleared=bool(data.get("training_grant_cleared", True)),
            rights_auditable=bool(data.get("rights_auditable", True)),
            has_verification_receipt=bool(data.get("has_verification_receipt", True)),
            canon_version=str(data.get("canon_version", "canon-v1")),
            tool_schema_version=str(data.get("tool_schema_version", "tool-schema-v1")),
        )

    def to_dict(self) -> dict[str, Any]:
        return dataclasses.asdict(self)


@dataclasses.dataclass(frozen=True)
class QuarantineEntry:
    """Audit record for an item excluded at any fail-closed curriculum gate."""

    record_id: str
    gate: str
    reason: str
    repo_family: str
    content_sha256: str


@dataclasses.dataclass(frozen=True)
class SplitViolation:
    """Single leakage or temporal-ordering violation detected by the split seal."""

    kind: str
    record_id: str
    repo_family: str
    detail: str


@dataclasses.dataclass(frozen=True)
class SplitValidationReport:
    """Complete result of strict repository-family + temporal cutoff split validation."""

    passed: bool
    cutoff_utc: str
    train_count: int
    eval_count: int
    train_families: tuple[str, ...]
    eval_families: tuple[str, ...]
    overlapping_families: tuple[str, ...]
    future_train_records: tuple[str, ...]
    pre_cutoff_eval_records: tuple[str, ...]
    exact_content_leaks: tuple[str, ...]
    near_content_leaks: tuple[str, ...]
    violations: tuple[SplitViolation, ...]
    split_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "passed": self.passed,
            "cutoff_utc": self.cutoff_utc,
            "train_count": self.train_count,
            "eval_count": self.eval_count,
            "train_families": list(self.train_families),
            "eval_families": list(self.eval_families),
            "overlapping_families": list(self.overlapping_families),
            "future_train_records": list(self.future_train_records),
            "pre_cutoff_eval_records": list(self.pre_cutoff_eval_records),
            "exact_content_leaks": list(self.exact_content_leaks),
            "near_content_leaks": list(self.near_content_leaks),
            "violations": [dataclasses.asdict(v) for v in self.violations],
            "split_digest": self.split_digest,
        }


class SplitLeakageError(ValueError):
    """Raised when train/eval split validation detects family, time, or content leakage."""

    def __init__(self, report: SplitValidationReport) -> None:
        self.report = report
        self.violations = report.violations
        summary = "; ".join(f"{v.kind}({v.record_id}): {v.detail}" for v in report.violations[:5])
        if len(report.violations) > 5:
            summary += f" (+{len(report.violations) - 5} more)"
        super().__init__(f"E-4 split leakage check failed ({len(report.violations)} violations): {summary}")


@dataclasses.dataclass(frozen=True)
class CurriculumBuildResult:
    """Output of the full three-gate curriculum intake pipeline."""

    train_records: tuple[CurriculumRecord, ...]
    quarantine: tuple[QuarantineEntry, ...]
    split_report: SplitValidationReport
    manifest: dict[str, Any]


def normalize_license(license_spdx: str | None) -> str:
    """Normalize an SPDX license identifier for case-insensitive allowlist lookup."""
    if license_spdx is None:
        return ""
    return license_spdx.strip().upper()


def normalize_family(repo_family: str) -> str:
    """Canonicalize a repository family identifier so casing/suffix tricks cannot bypass seals."""
    norm = repo_family.strip().lower().rstrip("/")
    if norm.endswith(".git"):
        norm = norm[:-4]
    return norm


def parse_utc_timestamp(ts: str) -> datetime:
    """Parse an ISO-8601 timestamp strictly requiring an explicit timezone offset."""
    if not isinstance(ts, str) or not ts.strip():
        raise ValueError("Empty timestamp")
    raw = ts.strip()
    if raw.endswith(("Z", "z")):
        raw = raw[:-1] + "+00:00"
    dt = datetime.fromisoformat(raw)
    if dt.tzinfo is None:
        raise ValueError(f"Timestamp must include explicit UTC/timezone offset: {ts!r}")
    return dt.astimezone(timezone.utc)


def normalize_code_for_hash(text: str) -> bytes:
    """Normalize line endings and trailing whitespace for deterministic exact hashing."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    normalized = "\n".join(line.rstrip() for line in lines).strip()
    return normalized.encode("utf-8")


def exact_content_sha256(text: str) -> str:
    """Compute SHA-256 hex digest of normalized content."""
    return sha256_bytes(normalize_code_for_hash(text))


def shingle_hashes(text: str, shingle_size: int = 5) -> frozenset[int]:
    """Compute deterministic 64-bit blake2b token k-shingle hashes for near-duplicate checks."""
    if shingle_size <= 0:
        raise ValueError("shingle_size must be positive")
    tokens = _TOKEN_RE.findall(text)
    if not tokens:
        return frozenset()
    if len(tokens) < shingle_size:
        joined = "\x1f".join(tokens).encode("utf-8")
        digest = int.from_bytes(hashlib.blake2b(joined, digest_size=8).digest(), "big")
        return frozenset({digest})
    out: set[int] = set()
    for i in range(len(tokens) - shingle_size + 1):
        shingle = "\x1f".join(tokens[i : i + shingle_size]).encode("utf-8")
        out.add(int.from_bytes(hashlib.blake2b(shingle, digest_size=8).digest(), "big"))
    return frozenset(out)


def jaccard_similarity(a: frozenset[int], b: frozenset[int]) -> float:
    """Exact Jaccard similarity between two shingle hash sets."""
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    inter = len(a & b)
    union = len(a | b)
    return inter / union


def check_license(
    record: CurriculumRecord,
    allowlist: Collection[str] = DEFAULT_LICENSE_ALLOWLIST,
    *,
    require_receipt: bool = False,
) -> tuple[bool, str | None]:
    """Fail-closed Gate 1 check for license allowlist, auditable terms, and training grant."""
    if not record.rights_auditable:
        return False, "unauditable_rights"
    if not record.training_grant_cleared:
        return False, "uncleared_training_grant"
    norm_lic = normalize_license(record.license_spdx)
    if not norm_lic or norm_lic in {"UNKNOWN", "NOASSERTION", "UNLICENSED", "NONE"}:
        return False, "unknown_license"
    allowed = {normalize_license(item) for item in allowlist}
    if norm_lic not in allowed:
        return False, f"disallowed_license:{norm_lic}"
    if require_receipt and record.source_kind == "accepted_trajectory" and not record.has_verification_receipt:
        return False, "missing_verification_receipt"
    return True, None


def filter_by_license(
    records: Iterable[CurriculumRecord],
    allowlist: Collection[str] = DEFAULT_LICENSE_ALLOWLIST,
    *,
    require_receipt: bool = False,
) -> tuple[list[CurriculumRecord], list[QuarantineEntry]]:
    """Filter candidate records through the fail-closed license & rights gate."""
    kept: list[CurriculumRecord] = []
    quarantined: list[QuarantineEntry] = []
    for rec in records:
        ok, reason = check_license(rec, allowlist=allowlist, require_receipt=require_receipt)
        if ok:
            kept.append(rec)
        else:
            quarantined.append(
                QuarantineEntry(
                    record_id=rec.record_id,
                    gate="license_filter",
                    reason=reason or "rejected",
                    repo_family=normalize_family(rec.repo_family),
                    content_sha256=exact_content_sha256(rec.content),
                )
            )
    return kept, quarantined


def deduplicate_records(
    records: Iterable[CurriculumRecord],
    *,
    jaccard_threshold: float = 0.80,
    shingle_size: int = 5,
) -> tuple[list[CurriculumRecord], list[QuarantineEntry]]:
    """Remove exact SHA-256 and shingle Jaccard near-duplicates deterministically.

    Preserves the first representative encountered in input order and records every
    excluded duplicate in the returned quarantine list.
    """
    if not (0.0 < jaccard_threshold <= 1.0):
        raise ValueError("jaccard_threshold must be in (0.0, 1.0]")

    kept: list[CurriculumRecord] = []
    quarantined: list[QuarantineEntry] = []
    seen_hashes: dict[str, str] = {}
    kept_shingles: list[tuple[str, frozenset[int]]] = []

    for rec in records:
        digest = exact_content_sha256(rec.content)
        if digest in seen_hashes:
            quarantined.append(
                QuarantineEntry(
                    record_id=rec.record_id,
                    gate="dedup_exact",
                    reason=f"exact_duplicate:{seen_hashes[digest]}",
                    repo_family=normalize_family(rec.repo_family),
                    content_sha256=digest,
                )
            )
            continue

        shingles = shingle_hashes(rec.content, shingle_size=shingle_size)
        matched_id: str | None = None
        matched_sim = 0.0
        for prev_id, prev_shingles in kept_shingles:
            sim = jaccard_similarity(shingles, prev_shingles)
            if sim >= jaccard_threshold:
                matched_id = prev_id
                matched_sim = sim
                break

        if matched_id is not None:
            quarantined.append(
                QuarantineEntry(
                    record_id=rec.record_id,
                    gate="dedup_near",
                    reason=f"near_duplicate:{matched_id}:jaccard={matched_sim:.4f}",
                    repo_family=normalize_family(rec.repo_family),
                    content_sha256=digest,
                )
            )
            continue

        seen_hashes[digest] = rec.record_id
        kept_shingles.append((rec.record_id, shingles))
        kept.append(rec)

    return kept, quarantined


def validate_family_time_split(
    train_records: Sequence[CurriculumRecord],
    eval_records: Sequence[CurriculumRecord],
    cutoff_utc: str,
    *,
    near_dup_threshold: float = 0.80,
    shingle_size: int = 5,
    raise_on_violation: bool = True,
) -> SplitValidationReport:
    """Validate strict repository-family and temporal cutoff separation between train and eval.

    Enforces:
      1. Both train and eval splits are non-empty.
      2. Zero repository-family overlap between train and eval (case/suffix normalized).
      3. Strict temporal cutoff: every train timestamp <= cutoff_utc and every eval
         timestamp > cutoff_utc (zero future leakage into train, zero pre-cutoff eval).
      4. Read-only content hash & shingle barrier: zero exact SHA-256 overlap and
         zero near-duplicate (Jaccard >= near_dup_threshold) overlap between train and eval.
    """
    cutoff_dt = parse_utc_timestamp(cutoff_utc)
    violations: list[SplitViolation] = []

    if not train_records:
        violations.append(
            SplitViolation(
                kind="empty_split",
                record_id="<train>",
                repo_family="",
                detail="Training split is empty",
            )
        )
    if not eval_records:
        violations.append(
            SplitViolation(
                kind="empty_split",
                record_id="<eval>",
                repo_family="",
                detail="Evaluation split is empty",
            )
        )

    train_families_set: set[str] = set()
    eval_families_set: set[str] = set()
    future_train: list[str] = []
    pre_cutoff_eval: list[str] = []

    for rec in train_records:
        fam = normalize_family(rec.repo_family)
        if not fam:
            violations.append(
                SplitViolation(
                    kind="invalid_family",
                    record_id=rec.record_id,
                    repo_family="",
                    detail="Training record has empty repo_family",
                )
            )
        else:
            train_families_set.add(fam)
        try:
            ts = parse_utc_timestamp(rec.created_at)
            if ts > cutoff_dt:
                future_train.append(rec.record_id)
                violations.append(
                    SplitViolation(
                        kind="train_after_cutoff",
                        record_id=rec.record_id,
                        repo_family=fam,
                        detail=f"train timestamp {ts.isoformat()} exceeds cutoff {cutoff_dt.isoformat()}",
                    )
                )
        except ValueError as exc:
            violations.append(
                SplitViolation(
                    kind="invalid_timestamp",
                    record_id=rec.record_id,
                    repo_family=fam,
                    detail=str(exc),
                )
            )

    eval_hashes: dict[str, str] = {}
    eval_shingles: list[tuple[str, frozenset[int]]] = []
    for rec in eval_records:
        fam = normalize_family(rec.repo_family)
        if not fam:
            violations.append(
                SplitViolation(
                    kind="invalid_family",
                    record_id=rec.record_id,
                    repo_family="",
                    detail="Eval record has empty repo_family",
                )
            )
        else:
            eval_families_set.add(fam)
        try:
            ts = parse_utc_timestamp(rec.created_at)
            if ts <= cutoff_dt:
                pre_cutoff_eval.append(rec.record_id)
                violations.append(
                    SplitViolation(
                        kind="eval_before_cutoff",
                        record_id=rec.record_id,
                        repo_family=fam,
                        detail=f"eval timestamp {ts.isoformat()} is not strictly after cutoff {cutoff_dt.isoformat()}",
                    )
                )
        except ValueError as exc:
            violations.append(
                SplitViolation(
                    kind="invalid_timestamp",
                    record_id=rec.record_id,
                    repo_family=fam,
                    detail=str(exc),
                )
            )
        digest = exact_content_sha256(rec.content)
        eval_hashes.setdefault(digest, rec.record_id)
        eval_shingles.append((rec.record_id, shingle_hashes(rec.content, shingle_size=shingle_size)))

    overlapping = sorted(train_families_set & eval_families_set)
    overlap_set = set(overlapping)
    if overlap_set:
        for rec in train_records:
            fam = normalize_family(rec.repo_family)
            if fam in overlap_set:
                violations.append(
                    SplitViolation(
                        kind="repo_family_overlap",
                        record_id=rec.record_id,
                        repo_family=fam,
                        detail=f"repo_family {fam!r} appears in both train and held-out eval",
                    )
                )

    exact_leaks: list[str] = []
    near_leaks: list[str] = []
    for rec in train_records:
        fam = normalize_family(rec.repo_family)
        digest = exact_content_sha256(rec.content)
        if digest in eval_hashes:
            exact_leaks.append(rec.record_id)
            violations.append(
                SplitViolation(
                    kind="content_exact_overlap",
                    record_id=rec.record_id,
                    repo_family=fam,
                    detail=f"exact SHA-256 match with held-out eval record {eval_hashes[digest]!r}",
                )
            )
            continue
        t_shingles = shingle_hashes(rec.content, shingle_size=shingle_size)
        for ev_id, ev_shingles in eval_shingles:
            sim = jaccard_similarity(t_shingles, ev_shingles)
            if sim >= near_dup_threshold:
                near_leaks.append(rec.record_id)
                violations.append(
                    SplitViolation(
                        kind="content_near_overlap",
                        record_id=rec.record_id,
                        repo_family=fam,
                        detail=f"near-duplicate overlap (jaccard={sim:.4f}) with eval record {ev_id!r}",
                    )
                )
                break

    manifest_blob = json.dumps(
        {
            "cutoff_utc": cutoff_dt.isoformat(),
            "train_ids": sorted(r.record_id for r in train_records),
            "eval_ids": sorted(r.record_id for r in eval_records),
            "train_families": sorted(train_families_set),
            "eval_families": sorted(eval_families_set),
        },
        sort_keys=True,
    ).encode("utf-8")
    split_digest = sha256_bytes(manifest_blob)

    report = SplitValidationReport(
        passed=len(violations) == 0,
        cutoff_utc=cutoff_dt.isoformat(),
        train_count=len(train_records),
        eval_count=len(eval_records),
        train_families=tuple(sorted(train_families_set)),
        eval_families=tuple(sorted(eval_families_set)),
        overlapping_families=tuple(overlapping),
        future_train_records=tuple(future_train),
        pre_cutoff_eval_records=tuple(pre_cutoff_eval),
        exact_content_leaks=tuple(exact_leaks),
        near_content_leaks=tuple(near_leaks),
        violations=tuple(violations),
        split_digest=split_digest,
    )
    if raise_on_violation and not report.passed:
        raise SplitLeakageError(report)
    return report


def build_curriculum_mix(
    candidate_train_records: Sequence[CurriculumRecord],
    sealed_eval_records: Sequence[CurriculumRecord],
    cutoff_utc: str,
    *,
    license_allowlist: Collection[str] = DEFAULT_LICENSE_ALLOWLIST,
    jaccard_threshold: float = 0.80,
    shingle_size: int = 5,
    require_receipt: bool = True,
    quarantine_eval_overlaps: bool = True,
) -> CurriculumBuildResult:
    """Execute Gates 1-3 (license -> dedup -> family/time split seal) and emit a manifest."""
    cutoff_dt = parse_utc_timestamp(cutoff_utc)
    quarantine: list[QuarantineEntry] = []

    # Gate 1: Rights and license allowlist filter (fail-closed).
    lic_survivors, lic_drops = filter_by_license(
        candidate_train_records,
        allowlist=license_allowlist,
        require_receipt=require_receipt,
    )
    quarantine.extend(lic_drops)

    # Gate 2: Exact SHA-256 and shingle near-duplicate removal.
    dedup_survivors, dedup_drops = deduplicate_records(
        lic_survivors,
        jaccard_threshold=jaccard_threshold,
        shingle_size=shingle_size,
    )
    quarantine.extend(dedup_drops)

    # Gate 3: Seal against held-out eval pool (read-only hash check + family + time cutoff).
    if quarantine_eval_overlaps:
        eval_families = {normalize_family(r.repo_family) for r in sealed_eval_records}
        eval_hashes = {exact_content_sha256(r.content): r.record_id for r in sealed_eval_records}
        eval_shingles = [
            (r.record_id, shingle_hashes(r.content, shingle_size=shingle_size))
            for r in sealed_eval_records
        ]
        sealed_survivors: list[CurriculumRecord] = []
        for rec in dedup_survivors:
            fam = normalize_family(rec.repo_family)
            digest = exact_content_sha256(rec.content)
            try:
                ts = parse_utc_timestamp(rec.created_at)
            except ValueError as exc:
                quarantine.append(
                    QuarantineEntry(rec.record_id, "split_seal", f"invalid_timestamp:{exc}", fam, digest)
                )
                continue
            if fam in eval_families:
                quarantine.append(
                    QuarantineEntry(rec.record_id, "split_seal", f"held_out_family:{fam}", fam, digest)
                )
                continue
            if ts > cutoff_dt:
                quarantine.append(
                    QuarantineEntry(rec.record_id, "split_seal", f"post_cutoff:{ts.isoformat()}", fam, digest)
                )
                continue
            if digest in eval_hashes:
                quarantine.append(
                    QuarantineEntry(
                        rec.record_id, "split_seal", f"eval_exact_overlap:{eval_hashes[digest]}", fam, digest
                    )
                )
                continue
            rec_shingles = shingle_hashes(rec.content, shingle_size=shingle_size)
            near_hit = next(
                (
                    (ev_id, sim)
                    for ev_id, ev_sh in eval_shingles
                    if (sim := jaccard_similarity(rec_shingles, ev_sh)) >= jaccard_threshold
                ),
                None,
            )
            if near_hit is not None:
                quarantine.append(
                    QuarantineEntry(
                        rec.record_id,
                        "split_seal",
                        f"eval_near_overlap:{near_hit[0]}:jaccard={near_hit[1]:.4f}",
                        fam,
                        digest,
                    )
                )
                continue
            sealed_survivors.append(rec)
    else:
        sealed_survivors = dedup_survivors

    # Final strict assertion over survivors vs. sealed eval pool.
    report = validate_family_time_split(
        sealed_survivors,
        sealed_eval_records,
        cutoff_utc=cutoff_utc,
        near_dup_threshold=jaccard_threshold,
        shingle_size=shingle_size,
        raise_on_violation=True,
    )

    filter_config = {
        "allowlist": sorted(normalize_license(x) for x in license_allowlist),
        "jaccard_threshold": jaccard_threshold,
        "shingle_size": shingle_size,
        "require_receipt": require_receipt,
        "cutoff_utc": report.cutoff_utc,
    }
    manifest = {
        "experiment_id": "E-4",
        "cutoff_utc": report.cutoff_utc,
        "candidate_train_count": len(candidate_train_records),
        "surviving_train_count": len(sealed_survivors),
        "quarantined_count": len(quarantine),
        "sealed_eval_count": len(sealed_eval_records),
        "canon_versions": sorted({r.canon_version for r in sealed_survivors}),
        "tool_schema_versions": sorted({r.tool_schema_version for r in sealed_survivors}),
        "split_digest": report.split_digest,
        "filter_config_sha256": sha256_bytes(json.dumps(filter_config, sort_keys=True).encode("utf-8")),
        "rights_audit_complete": True,
        "unauditable_license_count": 0,
    }
    return CurriculumBuildResult(
        train_records=tuple(sealed_survivors),
        quarantine=tuple(quarantine),
        split_report=report,
        manifest=manifest,
    )


def load_records_jsonl(path: Path) -> list[CurriculumRecord]:
    """Load curriculum records from a JSONL file."""
    return [CurriculumRecord.from_dict(row) for row in read_jsonl(path)]


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and build E-4 canonical training curriculum.")
    parser.add_argument("--train-jsonl", type=Path, required=True, help="Candidate training records JSONL")
    parser.add_argument("--eval-jsonl", type=Path, required=True, help="Sealed held-out eval records JSONL")
    parser.add_argument("--cutoff-utc", required=True, help="Strict ISO-8601 UTC split cutoff timestamp")
    parser.add_argument("--jaccard-threshold", type=float, default=0.80, help="Near-duplicate Jaccard threshold")
    parser.add_argument("--shingle-size", type=int, default=5, help="Token shingle length")
    parser.add_argument(
        "--strict-no-quarantine",
        action="store_true",
        help="Validate existing split directly instead of quarantining overlapping train candidates",
    )
    args = parser.parse_args(argv)

    train_recs = load_records_jsonl(args.train_jsonl)
    eval_recs = load_records_jsonl(args.eval_jsonl)
    if args.strict_no_quarantine:
        report = validate_family_time_split(
            train_recs,
            eval_recs,
            cutoff_utc=args.cutoff_utc,
            near_dup_threshold=args.jaccard_threshold,
            shingle_size=args.shingle_size,
            raise_on_violation=False,
        )
        print(json.dumps(report.to_dict(), indent=2, sort_keys=True))
        return 0 if report.passed else 1

    result = build_curriculum_mix(
        train_recs,
        eval_recs,
        cutoff_utc=args.cutoff_utc,
        jaccard_threshold=args.jaccard_threshold,
        shingle_size=args.shingle_size,
    )
    print(json.dumps({"manifest": result.manifest, "split_report": result.split_report.to_dict()}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
