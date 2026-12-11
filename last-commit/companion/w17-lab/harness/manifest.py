"""Pinned context manifest pinning and hashing every input a worker sees (Ch 9 B.4)."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping, Sequence


def _sha256_bytes(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def _canonical_digest(payload: dict) -> str:
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return _sha256_bytes(raw)


def _norm_rel(path: str) -> str:
    cleaned = path.strip().replace("\\", "/")
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    return cleaned


def _path_is_withheld(loaded_path: str, withheld_patterns: Sequence[str]) -> str | None:
    lp = _norm_rel(loaded_path).rstrip("/")
    for pattern in withheld_patterns:
        wp = _norm_rel(pattern).rstrip("/")
        if not wp:
            continue
        if lp == wp or lp.startswith(wp + "/"):
            return pattern
    return None


@dataclass(frozen=True)
class ContextManifest:
    session_id: str
    leaf_id: str
    repository_revision: str
    files_loaded: dict[str, str]
    files_withheld: tuple[str, ...]
    policy_version: str
    tool_grants: tuple[str, ...]
    grant_id: str
    token_budget_cap: int
    manifest_digest: str

    def body_dict(self) -> dict:
        return {
            "session_id": self.session_id,
            "leaf_id": self.leaf_id,
            "repository_revision": self.repository_revision,
            "files_loaded": dict(sorted(self.files_loaded.items())),
            "files_withheld": list(self.files_withheld),
            "policy_version": self.policy_version,
            "tool_grants": list(self.tool_grants),
            "grant_id": self.grant_id,
            "token_budget_cap": self.token_budget_cap,
        }

    def to_dict(self) -> dict:
        out = self.body_dict()
        out["manifest_digest"] = self.manifest_digest
        return out


@dataclass(frozen=True)
class ManifestVerificationResult:
    valid: bool
    reasons: tuple[str, ...]


def build_manifest(
    *,
    session_id: str,
    leaf_id: str,
    repository_revision: str,
    file_contents: Mapping[str, bytes],
    files_withheld: Sequence[str],
    policy_version: str,
    tool_grants: Sequence[str],
    grant_id: str,
    token_budget_cap: int,
) -> ContextManifest:
    """Build a pinned context manifest with deterministic SHA-256 hashes."""
    if token_budget_cap <= 0:
        raise ValueError("token_budget_cap must be a positive integer.")
    if not repository_revision or not repository_revision.strip():
        raise ValueError("repository_revision must be non-empty (no unborn HEAD).")

    withheld = tuple(_norm_rel(p) for p in files_withheld)
    hashed_files: dict[str, str] = {}
    for rel_path in sorted(file_contents):
        norm = _norm_rel(rel_path)
        hit = _path_is_withheld(norm, withheld)
        if hit is not None:
            raise PermissionError(
                f"Withheld path '{norm}' (matched '{hit}') cannot be loaded into worker context."
            )
        hashed_files[norm] = _sha256_bytes(file_contents[rel_path])

    body = {
        "session_id": session_id,
        "leaf_id": leaf_id,
        "repository_revision": repository_revision.strip(),
        "files_loaded": hashed_files,
        "files_withheld": list(withheld),
        "policy_version": policy_version,
        "tool_grants": list(tool_grants),
        "grant_id": grant_id,
        "token_budget_cap": token_budget_cap,
    }
    digest = _canonical_digest(body)
    return ContextManifest(
        session_id=session_id,
        leaf_id=leaf_id,
        repository_revision=repository_revision.strip(),
        files_loaded=hashed_files,
        files_withheld=withheld,
        policy_version=policy_version,
        tool_grants=tuple(tool_grants),
        grant_id=grant_id,
        token_budget_cap=token_budget_cap,
        manifest_digest=digest,
    )


def build_manifest_from_paths(
    *,
    root_dir: Path,
    session_id: str,
    leaf_id: str,
    repository_revision: str,
    loaded_paths: Sequence[str],
    files_withheld: Sequence[str],
    policy_version: str,
    tool_grants: Sequence[str],
    grant_id: str,
    token_budget_cap: int,
) -> ContextManifest:
    file_contents: dict[str, bytes] = {}
    for rel in loaded_paths:
        full = root_dir / rel
        if not full.is_file():
            raise FileNotFoundError(f"Context input not found: {rel}")
        file_contents[rel] = full.read_bytes()
    return build_manifest(
        session_id=session_id,
        leaf_id=leaf_id,
        repository_revision=repository_revision,
        file_contents=file_contents,
        files_withheld=files_withheld,
        policy_version=policy_version,
        tool_grants=tool_grants,
        grant_id=grant_id,
        token_budget_cap=token_budget_cap,
    )


def verify_manifest(
    manifest: ContextManifest,
    current_files: Mapping[str, bytes] | None = None,
) -> ManifestVerificationResult:
    """Fail-closed verification of manifest digest, withheld paths, and file drift."""
    reasons: list[str] = []

    expected_digest = _canonical_digest(manifest.body_dict())
    if manifest.manifest_digest != expected_digest:
        reasons.append(
            f"manifest_digest mismatch: expected {expected_digest}, found {manifest.manifest_digest}."
        )

    for loaded_path in sorted(manifest.files_loaded):
        hit = _path_is_withheld(loaded_path, manifest.files_withheld)
        if hit is not None:
            reasons.append(f"withheld path '{loaded_path}' leaked into files_loaded (matched '{hit}').")

    if current_files is not None:
        normalized_current = {_norm_rel(k): v for k, v in current_files.items()}
        for loaded_path, expected_hash in sorted(manifest.files_loaded.items()):
            if loaded_path not in normalized_current:
                reasons.append(f"pinned context file missing: '{loaded_path}'.")
                continue
            actual_hash = _sha256_bytes(normalized_current[loaded_path])
            if actual_hash != expected_hash:
                reasons.append(
                    f"context drift detected on '{loaded_path}': expected {expected_hash}, got {actual_hash}."
                )

    return ManifestVerificationResult(valid=(len(reasons) == 0), reasons=tuple(reasons))
