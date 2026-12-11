"""Static workplan linter for E-2 Planner-by-Worker JSON workplans.

Validates any planner-emitted JSON workplan for:
1. Valid JSON and required leaf schema fields (unique leaf_id, non-empty spec,
   safe relative file paths, no forbidden test edits).
2. Acyclic dependency DAG (and strict monotonic wave ordering when explicit
   `wave` indices are supplied).
3. Disjoint `write_files` across leaves within every parallel wave AND across
   concurrent (incomparable) leaves when no explicit wave separates them.
4. Full coverage of all contract files for the target parent order.
"""
from __future__ import annotations

import json
from collections import defaultdict, deque
from pathlib import PurePosixPath
from typing import Any, Sequence

WORKPLAN_SCHEMA_DOC = """\
Expected JSON workplan schema:
{
  "order_id": "E2-01",
  "leaves": [
    {
      "leaf_id": "L1",
      "write_files": ["models.py"],
      "read_files": [],
      "depends_on": [],
      "wave": 0,
      "spec": "Concise, concrete implementation contract for this leaf."
    }
  ]
}
"""

MIN_SPEC_LENGTH = 15
_FORBIDDEN_TEST_PREFIXES = ("test_", "sealed_")
_FORBIDDEN_EXACT_NAMES = frozenset({"conftest.py"})


def _violation(code: str, message: str, **extra: Any) -> dict[str, Any]:
    rec: dict[str, Any] = {"code": code, "message": message}
    rec.update(extra)
    return rec


def _is_safe_rel_path(path_str: str) -> bool:
    if not isinstance(path_str, str) or not path_str.strip():
        return False
    if "\\" in path_str or path_str.startswith("/"):
        return False
    p = PurePosixPath(path_str)
    if p.is_absolute() or ".." in p.parts or "." in p.parts or len(p.parts) == 0:
        return False
    return True


def _is_forbidden_test_file(path_str: str) -> bool:
    name = PurePosixPath(path_str).name.lower()
    if name in _FORBIDDEN_EXACT_NAMES:
        return True
    return any(name.startswith(pref) for pref in _FORBIDDEN_TEST_PREFIXES)


def _compute_ancestors(leaf_ids: list[str], deps_map: dict[str, list[str]]) -> dict[str, set[str]]:
    ancestors: dict[str, set[str]] = {}

    def get_anc(node: str, visiting: set[str]) -> set[str]:
        if node in ancestors:
            return ancestors[node]
        if node in visiting:
            return set()
        visiting.add(node)
        acc: set[str] = set()
        for d in deps_map.get(node, []):
            if d in deps_map:
                acc.add(d)
                acc.update(get_anc(d, visiting))
        visiting.remove(node)
        ancestors[node] = acc
        return acc

    for lid in leaf_ids:
        get_anc(lid, set())
    return ancestors


def lint_workplan(
    plan: dict[str, Any] | str,
    contract_files: Sequence[str] | set[str] | None = None,
    *,
    order: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Statically lint a planner workplan and return `{lint_ok, violations, summary}`."""
    violations: list[dict[str, Any]] = []

    if isinstance(plan, str):
        try:
            parsed = json.loads(plan)
        except json.JSONDecodeError as exc:
            violations.append(_violation("INVALID_JSON", f"failed to parse workplan JSON: {exc.msg}"))
            return {
                "lint_ok": False,
                "violations": violations,
                "summary": {"leaf_count": 0, "wave_count": 0, "waves": {}, "covered_files": [], "missing_files": []},
            }
    elif isinstance(plan, dict):
        parsed = plan
    else:
        violations.append(_violation("INVALID_PLAN_TYPE", f"workplan must be dict or JSON str, got {type(plan).__name__}"))
        return {
            "lint_ok": False,
            "violations": violations,
            "summary": {"leaf_count": 0, "wave_count": 0, "waves": {}, "covered_files": [], "missing_files": []},
        }

    expected_files: set[str] = set()
    if contract_files is not None:
        expected_files.update(contract_files)
    elif order is not None:
        expected_files.update(order.get("starter_files", {}).keys())
        expected_files.update(order.get("reference_files", {}).keys())

    raw_leaves = parsed.get("leaves")
    if raw_leaves is None and "tasks" in parsed:
        raw_leaves = parsed.get("tasks")
    if not isinstance(raw_leaves, list) or len(raw_leaves) == 0:
        violations.append(_violation("MISSING_LEAVES", "workplan must contain a non-empty 'leaves' list"))
        return {
            "lint_ok": False,
            "violations": violations,
            "summary": {
                "leaf_count": 0,
                "wave_count": 0,
                "waves": {},
                "covered_files": [],
                "missing_files": sorted(expected_files),
            },
        }

    # Step 1: Validate leaf schemas
    leaf_order: list[str] = []
    leaf_by_id: dict[str, dict[str, Any]] = {}
    write_sets: dict[str, set[str]] = {}
    deps_map: dict[str, list[str]] = {}
    explicit_waves: dict[str, int] = {}
    all_have_valid_wave = True

    for idx, leaf in enumerate(raw_leaves):
        if not isinstance(leaf, dict):
            violations.append(_violation("INVALID_LEAF", f"leaf at index {idx} must be a JSON object", index=idx))
            all_have_valid_wave = False
            continue

        lid = leaf.get("leaf_id")
        if not isinstance(lid, str) or not lid.strip():
            violations.append(_violation("MISSING_LEAF_ID", f"leaf at index {idx} missing non-empty 'leaf_id'", index=idx))
            all_have_valid_wave = False
            continue
        lid = lid.strip()
        if lid in leaf_by_id:
            violations.append(_violation("DUPLICATE_LEAF_ID", f"duplicate leaf_id {lid!r}", leaf_id=lid))
            continue

        leaf_order.append(lid)
        leaf_by_id[lid] = leaf

        # Spec check
        spec_val = leaf.get("spec")
        if spec_val is None:
            spec_val = leaf.get("instructions", leaf.get("description"))
        if not isinstance(spec_val, str) or len(spec_val.strip()) < MIN_SPEC_LENGTH:
            violations.append(
                _violation(
                    "MISSING_OR_EMPTY_SPEC",
                    f"leaf {lid!r} must have a non-empty 'spec' of at least {MIN_SPEC_LENGTH} characters",
                    leaf_id=lid,
                )
            )

        # Write files check
        raw_writes = leaf.get("write_files")
        wset: set[str] = set()
        if not isinstance(raw_writes, list) or len(raw_writes) == 0:
            violations.append(
                _violation("INVALID_WRITE_FILES", f"leaf {lid!r} must define a non-empty 'write_files' list", leaf_id=lid)
            )
        else:
            for wf in raw_writes:
                if not _is_safe_rel_path(wf):
                    violations.append(
                        _violation("UNSAFE_FILE_PATH", f"leaf {lid!r} has invalid write path {wf!r}", leaf_id=lid, path=wf)
                    )
                    continue
                if _is_forbidden_test_file(wf):
                    violations.append(
                        _violation(
                            "FORBIDDEN_TEST_EDIT",
                            f"leaf {lid!r} may not edit test file {wf!r}",
                            leaf_id=lid,
                            path=wf,
                        )
                    )
                    continue
                wset.add(wf)
        write_sets[lid] = wset

        # Optional read_files check
        raw_reads = leaf.get("read_files", [])
        if not isinstance(raw_reads, list):
            violations.append(
                _violation("INVALID_READ_FILES", f"leaf {lid!r} 'read_files' must be a list", leaf_id=lid)
            )
        else:
            for rf in raw_reads:
                if not _is_safe_rel_path(rf):
                    violations.append(
                        _violation("UNSAFE_FILE_PATH", f"leaf {lid!r} has invalid read path {rf!r}", leaf_id=lid, path=rf)
                    )

        # Optional depends_on check
        raw_deps = leaf.get("depends_on", [])
        if not isinstance(raw_deps, list) or any(not isinstance(d, str) or not d.strip() for d in raw_deps):
            violations.append(
                _violation("INVALID_DEPENDS_ON", f"leaf {lid!r} 'depends_on' must be a list of leaf_id strings", leaf_id=lid)
            )
            deps_map[lid] = []
        else:
            deps_map[lid] = [d.strip() for d in raw_deps]

        # Optional explicit wave check
        if "wave" in leaf and leaf["wave"] is not None:
            w = leaf["wave"]
            if isinstance(w, bool) or not isinstance(w, int) or w < 0:
                violations.append(
                    _violation("INVALID_WAVE", f"leaf {lid!r} 'wave' must be a non-negative integer", leaf_id=lid)
                )
                all_have_valid_wave = False
            else:
                explicit_waves[lid] = w
        else:
            all_have_valid_wave = False

    # Step 2: Dependency target validation & acyclic DAG check (Kahn's algorithm)
    valid_edges: dict[str, list[str]] = {lid: [] for lid in leaf_order}
    dependents: dict[str, list[str]] = {lid: [] for lid in leaf_order}
    indegree: dict[str, int] = {lid: 0 for lid in leaf_order}

    for lid in leaf_order:
        seen_deps: set[str] = set()
        for dep in deps_map.get(lid, []):
            if dep == lid:
                violations.append(_violation("SELF_DEPENDENCY", f"leaf {lid!r} depends on itself", leaf_id=lid))
                continue
            if dep not in leaf_by_id:
                violations.append(
                    _violation("UNKNOWN_DEPENDENCY", f"leaf {lid!r} depends on unknown leaf {dep!r}", leaf_id=lid, dependency=dep)
                )
                continue
            if dep not in seen_deps:
                seen_deps.add(dep)
                valid_edges[lid].append(dep)
                dependents[dep].append(lid)
                indegree[lid] += 1

    queue: deque[str] = deque(lid for lid in leaf_order if indegree[lid] == 0)
    topo_order: list[str] = []
    while queue:
        cur = queue.popleft()
        topo_order.append(cur)
        for nxt in dependents[cur]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    is_acyclic = len(topo_order) == len(leaf_order)
    if not is_acyclic:
        cycle_nodes = sorted(lid for lid in leaf_order if lid not in set(topo_order))
        violations.append(
            _violation(
                "CYCLIC_DAG",
                f"workplan dependency graph contains a cycle involving: {', '.join(cycle_nodes)}",
                cycle_nodes=cycle_nodes,
            )
        )

    # Step 3: Wave assignment & wave-ordering checks
    assigned_wave: dict[str, int] = {}
    if all_have_valid_wave and len(explicit_waves) == len(leaf_order):
        assigned_wave = dict(explicit_waves)
        for lid in leaf_order:
            for dep in valid_edges[lid]:
                if assigned_wave[dep] >= assigned_wave[lid]:
                    violations.append(
                        _violation(
                            "WAVE_ORDER_VIOLATION",
                            f"leaf {lid!r} (wave {assigned_wave[lid]}) depends on {dep!r} (wave {assigned_wave[dep]})",
                            leaf_id=lid,
                            dependency=dep,
                        )
                    )
    elif is_acyclic:
        for lid in topo_order:
            deps = valid_edges[lid]
            assigned_wave[lid] = 0 if not deps else 1 + max(assigned_wave[d] for d in deps)
    else:
        for lid in leaf_order:
            assigned_wave[lid] = explicit_waves.get(lid, 0)

    # Step 4: Disjoint write sets per parallel wave (and concurrent DAG leaves if waves are implicit)
    waves_grouped: dict[int, list[str]] = defaultdict(list)
    for lid in leaf_order:
        waves_grouped[assigned_wave[lid]].append(lid)

    reported_pair_file: set[tuple[str, str, str]] = set()
    for wave_idx, members in sorted(waves_grouped.items()):
        file_writers: dict[str, list[str]] = defaultdict(list)
        for lid in members:
            for wf in sorted(write_sets.get(lid, set())):
                file_writers[wf].append(lid)
        for wf, writers in sorted(file_writers.items()):
            if len(writers) > 1:
                violations.append(
                    _violation(
                        "OVERLAPPING_WRITE_SET",
                        f"wave {wave_idx} has overlapping write target {wf!r} across leaves {writers}",
                        wave=wave_idx,
                        file=wf,
                        leaves=writers,
                    )
                )
                for i in range(len(writers)):
                    for j in range(i + 1, len(writers)):
                        a, b = sorted((writers[i], writers[j]))
                        reported_pair_file.add((a, b, wf))

    if is_acyclic and not (all_have_valid_wave and len(explicit_waves) == len(leaf_order)):
        ancestors = _compute_ancestors(leaf_order, valid_edges)
        for i in range(len(leaf_order)):
            for j in range(i + 1, len(leaf_order)):
                la, lb = leaf_order[i], leaf_order[j]
                if la in ancestors[lb] or lb in ancestors[la]:
                    continue
                overlap = sorted(write_sets.get(la, set()) & write_sets.get(lb, set()))
                for wf in overlap:
                    a, b = sorted((la, lb))
                    if (a, b, wf) in reported_pair_file:
                        continue
                    reported_pair_file.add((a, b, wf))
                    violations.append(
                        _violation(
                            "OVERLAPPING_WRITE_SET",
                            f"concurrent DAG leaves {[a, b]} both write {wf!r} with no ordering dependency",
                            file=wf,
                            leaves=[a, b],
                        )
                    )

    # Step 5: Contract file coverage check
    covered_files = sorted(set().union(*write_sets.values()) if write_sets else set())
    missing_files = sorted(expected_files - set(covered_files))
    for mf in missing_files:
        violations.append(
            _violation(
                "UNCOVERED_CONTRACT_FILE",
                f"contract file {mf!r} is not covered by any leaf write_files",
                file=mf,
            )
        )

    return {
        "lint_ok": len(violations) == 0,
        "violations": violations,
        "summary": {
            "leaf_count": len(leaf_order),
            "wave_count": len(waves_grouped),
            "waves": {int(k): list(v) for k, v in sorted(waves_grouped.items())},
            "covered_files": covered_files,
            "missing_files": missing_files,
        },
    }


lint_plan = lint_workplan
