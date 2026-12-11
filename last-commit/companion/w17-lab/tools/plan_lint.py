"""Deterministic static workplan linter (PL001-PL013) with zero side effects.

Rules PL001 through PL011 are hard errors that block execution admission.
Rules PL012 and PL013 emit non-blocking advisories/warnings only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shlex
import sys
from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

MAX_CAPSULE_TOKENS = 2500
MAX_PLAN_TASKS = 64
MAX_PATHS_PER_TASK = 12
WARN_CAPSULE_TOKENS = 2000
WARN_PATHS_PER_TASK = 8

ALLOWED_TIERS = frozenset({"small", "mid", "frontier", "custom"})
DEFAULT_PROTECTED_PREFIXES = (
    "deploy/",
    "prod/",
    "production/",
    "infra/deploy/",
    "tests/sealed/",
    "contracts/",
    "oracle/",
    ".github/workflows/",
)
DISALLOWED_BINARIES = frozenset(
    {
        "rm",
        "sudo",
        "curl",
        "wget",
        "kubectl",
        "terraform",
        "helm",
        "deploy",
        "ssh",
        "scp",
        "chmod",
        "chown",
    }
)
MULTI_OUTCOME_RE = re.compile(
    r"(?:;|\band\s+(?:also|then|deploy|write|build|verify|send|mutate|update|create|delete)\b)",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class LintFinding:
    rule_id: str
    severity: str  # "error" | "warning"
    message: str
    leaf_id: str | None = None


@dataclass(frozen=True)
class LintReport:
    passed: bool
    preview_only: bool
    workplan_id: str
    contract_id: str
    source_digest: str
    per_task_digests: dict[str, str]
    topological_order: tuple[str, ...]
    waves: tuple[tuple[str, ...], ...]
    errors: tuple[LintFinding, ...] = field(default_factory=tuple)
    warnings: tuple[LintFinding, ...] = field(default_factory=tuple)

    def error_rules(self) -> set[str]:
        return {f.rule_id for f in self.errors}

    def warning_rules(self) -> set[str]:
        return {f.rule_id for f in self.warnings}


def _canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return "sha256:" + hashlib.sha256(payload).hexdigest()


def _normalize_path(raw: str) -> str:
    cleaned = raw.strip().replace("\\", "/")
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    return cleaned


def _paths_overlap(path_a: str, path_b: str) -> bool:
    a = _normalize_path(path_a).rstrip("/")
    b = _normalize_path(path_b).rstrip("/")
    if not a or not b:
        return False
    if a == b:
        return True
    return a.startswith(b + "/") or b.startswith(a + "/")


def _matches_protected(path: str, protected_prefixes: tuple[str, ...]) -> str | None:
    norm = _normalize_path(path)
    norm_no_slash = norm.rstrip("/")
    for prefix in protected_prefixes:
        p = _normalize_path(prefix)
        p_no_slash = p.rstrip("/")
        if not p_no_slash:
            continue
        if norm_no_slash == p_no_slash or norm_no_slash.startswith(p_no_slash + "/"):
            return prefix
    if norm.startswith("/") or ".." in norm.split("/"):
        return "outside-repo-boundary"
    return None


def _compute_ancestors(leaves_by_id: dict[str, dict[str, Any]], leaf_id: str) -> set[str]:
    visited: set[str] = set()
    stack = list(leaves_by_id[leaf_id].get("depends_on") or [])
    while stack:
        dep = stack.pop()
        if dep in visited or dep not in leaves_by_id:
            continue
        visited.add(dep)
        stack.extend(leaves_by_id[dep].get("depends_on") or [])
    return visited


def _compute_waves_and_order(
    leaves: list[dict[str, Any]],
) -> tuple[list[str], list[list[str]], list[str]]:
    """Kahn topological sort with deterministic lexicographic tie-breaking.

    Returns (ordered_ids, waves, cycle_nodes).
    """
    ids = [str(leaf["id"]) for leaf in leaves if isinstance(leaf, dict) and leaf.get("id")]
    id_set = set(ids)
    indegree: dict[str, int] = {lid: 0 for lid in ids}
    dependents: dict[str, list[str]] = defaultdict(list)

    for leaf in leaves:
        if not isinstance(leaf, dict) or not leaf.get("id"):
            continue
        lid = str(leaf["id"])
        for dep in leaf.get("depends_on") or []:
            dep_id = str(dep)
            if dep_id in id_set:
                indegree[lid] += 1
                dependents[dep_id].append(lid)

    ready = sorted(lid for lid, deg in indegree.items() if deg == 0)
    ordered: list[str] = []
    waves: list[list[str]] = []

    while ready:
        current_wave = list(ready)
        waves.append(current_wave)
        next_ready: list[str] = []
        for lid in current_wave:
            ordered.append(lid)
            for child in dependents.get(lid, []):
                indegree[child] -= 1
                if indegree[child] == 0:
                    next_ready.append(child)
        ready = sorted(next_ready)

    cycle_nodes = sorted(lid for lid, deg in indegree.items() if deg > 0)
    return ordered, waves, cycle_nodes


def lint_workplan(
    plan: Any,
    contract: dict[str, Any] | None = None,
) -> LintReport:
    """Run deterministic static plan validation rules PL001 through PL013."""
    errors: list[LintFinding] = []
    warnings: list[LintFinding] = []

    if not isinstance(plan, dict):
        errors.append(LintFinding("PL001", "error", "Workplan root must be a YAML mapping."))
        return LintReport(
            passed=False,
            preview_only=True,
            workplan_id="invalid",
            contract_id="invalid",
            source_digest=_canonical_sha256(plan),
            per_task_digests={},
            topological_order=(),
            waves=(),
            errors=tuple(errors),
            warnings=(),
        )

    workplan_id = str(plan.get("workplan_id") or "")
    contract_id = str(plan.get("contract_id") or "")
    source_digest = _canonical_sha256(plan)

    # PL001: Schema validity and unique leaf IDs
    for req_field in ("workplan_id", "contract_id", "leaves"):
        if not plan.get(req_field):
            errors.append(LintFinding("PL001", "error", f"Missing required top-level field '{req_field}'."))

    raw_leaves = plan.get("leaves")
    if not isinstance(raw_leaves, list) or len(raw_leaves) == 0:
        errors.append(LintFinding("PL001", "error", "'leaves' must be a non-empty list of work orders."))
        return LintReport(
            passed=False,
            preview_only=True,
            workplan_id=workplan_id or "invalid",
            contract_id=contract_id or "invalid",
            source_digest=source_digest,
            per_task_digests={},
            topological_order=(),
            waves=(),
            errors=tuple(errors),
            warnings=(),
        )

    leaves: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    leaves_by_id: dict[str, dict[str, Any]] = {}
    per_task_digests: dict[str, str] = {}

    for idx, leaf in enumerate(raw_leaves):
        if not isinstance(leaf, dict):
            errors.append(LintFinding("PL001", "error", f"Leaf at index {idx} must be a mapping."))
            continue
        lid = leaf.get("id")
        if not isinstance(lid, str) or not lid.strip():
            errors.append(LintFinding("PL001", "error", f"Leaf at index {idx} missing non-empty string 'id'."))
            continue
        lid = lid.strip()
        if lid in seen_ids:
            errors.append(LintFinding("PL001", "error", f"Duplicate leaf id '{lid}'.", leaf_id=lid))
            continue
        seen_ids.add(lid)
        leaves.append(leaf)
        leaves_by_id[lid] = leaf
        per_task_digests[lid] = _canonical_sha256(leaf)

        for req_leaf_field in ("name", "owner", "outcome", "owned_write_paths", "tier"):
            val = leaf.get(req_leaf_field)
            if val is None or (isinstance(val, str) and not val.strip()):
                errors.append(
                    LintFinding(
                        "PL001",
                        "error",
                        f"Leaf '{lid}' missing required field '{req_leaf_field}'.",
                        leaf_id=lid,
                    )
                )
        if not isinstance(leaf.get("owned_write_paths"), list) or len(leaf.get("owned_write_paths") or []) == 0:
            errors.append(
                LintFinding("PL001", "error", f"Leaf '{lid}' must declare a non-empty list 'owned_write_paths'.", leaf_id=lid)
            )
        if "depends_on" in leaf and not isinstance(leaf["depends_on"], list):
            errors.append(LintFinding("PL001", "error", f"Leaf '{lid}' field 'depends_on' must be a list.", leaf_id=lid))

    # PL002: Valid depends_on references and DAG acyclicity
    for leaf in leaves:
        lid = str(leaf["id"])
        deps = leaf.get("depends_on") or []
        if not isinstance(deps, list):
            continue
        for dep in deps:
            dep_id = str(dep)
            if dep_id == lid:
                errors.append(LintFinding("PL002", "error", f"Leaf '{lid}' depends on itself.", leaf_id=lid))
            elif dep_id not in leaves_by_id:
                errors.append(
                    LintFinding("PL002", "error", f"Leaf '{lid}' references unknown dependency '{dep_id}'.", leaf_id=lid)
                )

    ordered_ids, waves, cycle_nodes = _compute_waves_and_order(leaves)
    if cycle_nodes:
        errors.append(
            LintFinding(
                "PL002",
                "error",
                f"Dependency cycle detected involving leaves: {', '.join(cycle_nodes)}.",
            )
        )

    # PL003: Disjoint write sets across parallel waves (and concurrent/unrelated leaves)
    ancestors_map: dict[str, set[str]] = {}
    if not cycle_nodes:
        for lid in leaves_by_id:
            ancestors_map[lid] = _compute_ancestors(leaves_by_id, lid)

    sorted_ids = sorted(leaves_by_id)
    for i, lid_a in enumerate(sorted_ids):
        paths_a = leaves_by_id[lid_a].get("owned_write_paths") or []
        if not isinstance(paths_a, list):
            continue
        for lid_b in sorted_ids[i + 1 :]:
            paths_b = leaves_by_id[lid_b].get("owned_write_paths") or []
            if not isinstance(paths_b, list):
                continue
            # Two leaves are parallel/unserialized if neither is an ancestor of the other
            serialized = (
                (lid_a in ancestors_map.get(lid_b, set()))
                or (lid_b in ancestors_map.get(lid_a, set()))
            )
            for pa in paths_a:
                for pb in paths_b:
                    if isinstance(pa, str) and isinstance(pb, str) and _paths_overlap(pa, pb):
                        if not serialized:
                            errors.append(
                                LintFinding(
                                    "PL003",
                                    "error",
                                    f"Overlapping write paths '{pa}' and '{pb}' between parallel leaves '{lid_a}' and '{lid_b}'.",
                                    leaf_id=lid_a,
                                )
                            )
                        else:
                            errors.append(
                                LintFinding(
                                    "PL003",
                                    "error",
                                    f"Non-disjoint write ownership '{pa}' and '{pb}' shared by '{lid_a}' and '{lid_b}'.",
                                    leaf_id=lid_a,
                                )
                            )

    # PL004: Forbidden/protected deploy, prod, oracle, or contract paths blocked
    plan_forbidden = tuple(str(p) for p in (plan.get("forbidden_paths") or []))
    protected_prefixes = tuple(dict.fromkeys((*DEFAULT_PROTECTED_PREFIXES, *plan_forbidden)))
    for leaf in leaves:
        lid = str(leaf["id"])
        for wp in leaf.get("owned_write_paths") or []:
            if not isinstance(wp, str):
                continue
            hit = _matches_protected(wp, protected_prefixes)
            if hit is not None:
                errors.append(
                    LintFinding(
                        "PL004",
                        "error",
                        f"Leaf '{lid}' claims protected/forbidden write path '{wp}' (matched '{hit}').",
                        leaf_id=lid,
                    )
                )

    # PL005: Non-empty acceptance check and allowed command binary per leaf
    for leaf in leaves:
        lid = str(leaf["id"])
        chk = leaf.get("acceptance_check")
        cmd = chk.get("command") if isinstance(chk, dict) else (chk if isinstance(chk, str) else "")
        if not isinstance(cmd, str) or not cmd.strip():
            errors.append(
                LintFinding("PL005", "error", f"Leaf '{lid}' missing non-empty executable acceptance_check command.", leaf_id=lid)
            )
            continue
        try:
            tokens = shlex.split(cmd)
        except ValueError:
            errors.append(
                LintFinding("PL005", "error", f"Leaf '{lid}' acceptance_check command has invalid shell quoting.", leaf_id=lid)
            )
            continue
        if not tokens:
            errors.append(
                LintFinding("PL005", "error", f"Leaf '{lid}' acceptance_check command is empty.", leaf_id=lid)
            )
            continue
        binary = Path(tokens[0]).name.lower()
        if binary in DISALLOWED_BINARIES:
            errors.append(
                LintFinding(
                    "PL005",
                    "error",
                    f"Leaf '{lid}' acceptance_check invokes disallowed binary '{binary}'.",
                    leaf_id=lid,
                )
            )

    # PL006: Parent-order integration leaf covers all upstream leaves
    if len(leaves) > 1:
        integration_leaves = [leaf for leaf in leaves if bool(leaf.get("is_integration"))]
        if len(integration_leaves) != 1:
            errors.append(
                LintFinding(
                    "PL006",
                    "error",
                    f"Multi-leaf workplan must declare exactly one integration leaf (found {len(integration_leaves)}).",
                )
            )
        elif not cycle_nodes:
            int_id = str(integration_leaves[0]["id"])
            reachable_upstream = ancestors_map.get(int_id, set())
            expected_upstream = set(leaves_by_id) - {int_id}
            uncovered = sorted(expected_upstream - reachable_upstream)
            if uncovered:
                errors.append(
                    LintFinding(
                        "PL006",
                        "error",
                        f"Integration leaf '{int_id}' does not cover upstream leaves: {', '.join(uncovered)}.",
                        leaf_id=int_id,
                    )
                )

    # PL007: Contract quote present per leaf and full contract group coverage
    required_groups: set[str] = set()
    if contract and isinstance(contract.get("groups"), dict):
        required_groups.update(str(g) for g in contract["groups"].keys())
        if contract.get("contract_id") and contract_id and str(contract["contract_id"]) != contract_id:
            errors.append(
                LintFinding(
                    "PL007",
                    "error",
                    f"Workplan contract_id '{contract_id}' does not match contract '{contract['contract_id']}'.",
                )
            )
    if isinstance(plan.get("required_contract_groups"), list):
        required_groups.update(str(g) for g in plan["required_contract_groups"])

    covered_groups: set[str] = set()
    for leaf in leaves:
        lid = str(leaf["id"])
        quote = leaf.get("contract_quote")
        if not isinstance(quote, str) or not quote.strip():
            errors.append(
                LintFinding("PL007", "error", f"Leaf '{lid}' missing 'contract_quote' tracing back to parent contract.", leaf_id=lid)
            )
        groups = leaf.get("contract_groups")
        if not isinstance(groups, list) or len(groups) == 0:
            errors.append(
                LintFinding("PL007", "error", f"Leaf '{lid}' must map to at least one contract group.", leaf_id=lid)
            )
            continue
        for grp in groups:
            grp_s = str(grp)
            covered_groups.add(grp_s)
            if required_groups and grp_s not in required_groups:
                errors.append(
                    LintFinding("PL007", "error", f"Leaf '{lid}' cites unknown contract group '{grp_s}'.", leaf_id=lid)
                )

    if required_groups:
        missing_groups = sorted(required_groups - covered_groups)
        if missing_groups:
            errors.append(
                LintFinding(
                    "PL007",
                    "error",
                    f"Contract groups uncovered by any workplan leaf: {', '.join(missing_groups)}.",
                )
            )

    # PL008: Open blockers must be empty before execution admission
    open_blockers = plan.get("open_blockers")
    if open_blockers is None:
        errors.append(LintFinding("PL008", "error", "Workplan must explicitly declare 'open_blockers' (empty list if clear)."))
    elif not isinstance(open_blockers, list) or len(open_blockers) > 0:
        errors.append(
            LintFinding("PL008", "error", f"Workplan has unresolved open_blockers: {open_blockers}.")
        )

    # PL009: Base-failing acceptance check required (`on_base: fail`)
    for leaf in leaves:
        lid = str(leaf["id"])
        chk = leaf.get("acceptance_check")
        on_base = chk.get("on_base") if isinstance(chk, dict) else None
        if str(on_base or "").lower() != "fail":
            errors.append(
                LintFinding(
                    "PL009",
                    "error",
                    f"Leaf '{lid}' acceptance_check must declare on_base: fail to prove discrimination on baseline.",
                    leaf_id=lid,
                )
            )

    # PL010: Budget cap present and size bounds (tokens <= 2500, tasks <= 64, paths <= 12)
    budget = plan.get("budget_cap")
    if not isinstance(budget, dict) or not isinstance(budget.get("max_tokens"), int) or budget["max_tokens"] <= 0:
        errors.append(
            LintFinding("PL010", "error", "Workplan must declare 'budget_cap.max_tokens' as a positive integer.")
        )
    if len(leaves) > MAX_PLAN_TASKS:
        errors.append(
            LintFinding("PL010", "error", f"Workplan has {len(leaves)} leaves exceeding cap of {MAX_PLAN_TASKS}.")
        )
    for leaf in leaves:
        lid = str(leaf["id"])
        tok_cap = leaf.get("context_token_cap")
        if not isinstance(tok_cap, int) or tok_cap <= 0:
            errors.append(
                LintFinding("PL010", "error", f"Leaf '{lid}' missing positive integer 'context_token_cap'.", leaf_id=lid)
            )
        elif tok_cap > MAX_CAPSULE_TOKENS:
            errors.append(
                LintFinding(
                    "PL010",
                    "error",
                    f"Leaf '{lid}' context_token_cap {tok_cap} exceeds hard cap of {MAX_CAPSULE_TOKENS}.",
                    leaf_id=lid,
                )
            )
        owned = leaf.get("owned_write_paths") or []
        if isinstance(owned, list) and len(owned) > MAX_PATHS_PER_TASK:
            errors.append(
                LintFinding(
                    "PL010",
                    "error",
                    f"Leaf '{lid}' owns {len(owned)} paths exceeding hard cap of {MAX_PATHS_PER_TASK}.",
                    leaf_id=lid,
                )
            )

    # PL011: Valid tier and written rationale required for any non-small tier
    for leaf in leaves:
        lid = str(leaf["id"])
        tier = str(leaf.get("tier") or "").strip().lower()
        if tier not in ALLOWED_TIERS:
            errors.append(
                LintFinding(
                    "PL011",
                    "error",
                    f"Leaf '{lid}' has invalid tier '{tier}'; allowed: {sorted(ALLOWED_TIERS)}.",
                    leaf_id=lid,
                )
            )
        elif tier != "small":
            rationale = leaf.get("tier_rationale")
            if not isinstance(rationale, str) or len(rationale.strip()) < 10:
                errors.append(
                    LintFinding(
                        "PL011",
                        "error",
                        f"Leaf '{lid}' starts at non-small tier '{tier}' without a written 'tier_rationale'.",
                        leaf_id=lid,
                    )
                )

    # PL012 (warning only): Wide scope / near-cap capsule / frontier starting tier advisory
    for leaf in leaves:
        lid = str(leaf["id"])
        tier = str(leaf.get("tier") or "").strip().lower()
        tok_cap = leaf.get("context_token_cap")
        owned = leaf.get("owned_write_paths") or []
        if tier == "frontier":
            warnings.append(
                LintFinding(
                    "PL012",
                    "warning",
                    f"Leaf '{lid}' starts at frontier tier; confirm no smaller tier can satisfy the check.",
                    leaf_id=lid,
                )
            )
        if isinstance(tok_cap, int) and WARN_CAPSULE_TOKENS < tok_cap <= MAX_CAPSULE_TOKENS:
            warnings.append(
                LintFinding(
                    "PL012",
                    "warning",
                    f"Leaf '{lid}' context_token_cap ({tok_cap}) is near the {MAX_CAPSULE_TOKENS}-token ceiling.",
                    leaf_id=lid,
                )
            )
        if isinstance(owned, list) and WARN_PATHS_PER_TASK <= len(owned) <= MAX_PATHS_PER_TASK:
            warnings.append(
                LintFinding(
                    "PL012",
                    "warning",
                    f"Leaf '{lid}' owns {len(owned)} write paths; consider narrowing single-writer scope.",
                    leaf_id=lid,
                )
            )

    # PL013 (warning only): Multi-outcome granularity advisory
    for leaf in leaves:
        lid = str(leaf["id"])
        outcome = str(leaf.get("outcome") or "")
        if MULTI_OUTCOME_RE.search(outcome):
            warnings.append(
                LintFinding(
                    "PL013",
                    "warning",
                    f"Multi-outcome warning: consider splitting leaf '{lid}' into single-outcome leaves.",
                    leaf_id=lid,
                )
            )

    return LintReport(
        passed=(len(errors) == 0),
        preview_only=True,
        workplan_id=workplan_id or "unknown",
        contract_id=contract_id or "unknown",
        source_digest=source_digest,
        per_task_digests=per_task_digests,
        topological_order=tuple(ordered_ids),
        waves=tuple(tuple(w) for w in waves),
        errors=tuple(errors),
        warnings=tuple(warnings),
    )


def lint_workplan_file(plan_path: Path, contract_path: Path | None = None) -> LintReport:
    plan_data = yaml.safe_load(plan_path.read_text(encoding="utf-8"))
    contract_data = (
        yaml.safe_load(contract_path.read_text(encoding="utf-8"))
        if contract_path is not None
        else None
    )
    return lint_workplan(plan_data, contract_data)


def format_report(report: LintReport) -> str:
    lines = [
        f"PLAN LINT: {'PASS' if report.passed else 'REJECT'} (preview_only={report.preview_only})",
        f"  workplan_id:   {report.workplan_id}",
        f"  contract_id:   {report.contract_id}",
        f"  source_digest: {report.source_digest}",
        f"  errors (PL001-PL011):   {len(report.errors)}",
        f"  warnings (PL012-PL013): {len(report.warnings)}",
    ]
    if report.waves:
        wave_str = " -> ".join("[" + ", ".join(w) + "]" for w in report.waves)
        lines.append(f"  waves:         {wave_str}")
    if report.errors:
        lines.append("  REJECT FINDINGS:")
        for f in report.errors:
            loc = f" ({f.leaf_id})" if f.leaf_id else ""
            lines.append(f"    - [{f.rule_id}]{loc} {f.message}")
    if report.warnings:
        lines.append("  WARNINGS:")
        for f in report.warnings:
            loc = f" ({f.leaf_id})" if f.leaf_id else ""
            lines.append(f"    - [{f.rule_id}]{loc} {f.message}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic static workplan linter (PL001-PL013)")
    parser.add_argument("plan", type=Path, help="Path to workplan YAML file")
    parser.add_argument("--contract", type=Path, default=None, help="Optional path to parent contract YAML")
    args = parser.parse_args(argv)

    report = lint_workplan_file(args.plan, args.contract)
    print(format_report(report))
    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
