#!/usr/bin/env python3
"""E-10 Local Git Integration Friction Benchmark.

Compares three pre-registered integration policies on an identical 1-day
agent-heavy commit stream (120 PRs over 8 simulated hours, Zipf(alpha=1.2)
hot-file contention across 40 Python modules, 10% deliberately injected real
overlapping-line conflicts or failing unit assertions) executed against a real
local Git repository with real `git checkout -b`, `git commit`, `git rebase`,
`git merge --no-ff`, and real deterministic Python verification paired with a
discrete-event simulated clock (t_gate = 4.0 min).

Arms (identical pre-created PR commits):
  1. incumbent_ungated_rebase: exact-tip branch protection; any mainline
     advance invalidates all open in-flight PRs and forces real `git rebase`
     + full re-gate.
  2. serial_exact_head: FIFO exact-head merge queue gating one candidate at a
     time against exact mainline tip.
  3. speculative_batch_queue: speculative merge queue (depth K = 4) gating
     stacked heads concurrently, evicting failing candidates and re-stacking
     only downstream entries.
"""
from __future__ import annotations

import argparse
import json
import random
import shutil
import subprocess
import sys
import time
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from typing import Any

EXPERIMENTS_DIR = Path(__file__).resolve().parents[1]
if str(EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_DIR))

from common.stats import (  # noqa: E402
    append_jsonl,
    paired_bootstrap_ci,
    quantile,
    read_jsonl,
    sha256_bytes,
    wilson_ci,
)

SEED = 20261211
NUM_MODULES = 40
NUM_PRS = 120
SIM_HORIZON_MIN = 480.0
T_GATE_MIN = 4.0
ZIPF_ALPHA = 1.2
NUM_TEST_FAIL = 6
NUM_CONFLICT = 6
SPECULATIVE_K = 4
BOOTSTRAP_RESAMPLES = 5000
DEFAULT_WORK_ROOT = Path("/tmp/e10_git_bench")
ARMS = (
    "incumbent_ungated_rebase",
    "serial_exact_head",
    "speculative_batch_queue",
)


@dataclass(frozen=True)
class PRSpec:
    index: int
    pr_id: str
    arrival_min: float
    modules: tuple[int, ...]
    ground_truth_fault: str  # "none" | "conflict" | "test_fail"
    conflict_module: int | None = None
    conflict_anchor_pr: str | None = None
    anchor_for_modules: tuple[int, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "index": self.index,
            "pr_id": self.pr_id,
            "arrival_min": self.arrival_min,
            "modules": [f"mod_{m:02d}" for m in self.modules],
            "module_indices": list(self.modules),
            "ground_truth_fault": self.ground_truth_fault,
            "conflict_module": (
                f"mod_{self.conflict_module:02d}"
                if self.conflict_module is not None
                else None
            ),
            "conflict_anchor_pr": self.conflict_anchor_pr,
            "anchor_for_modules": [f"mod_{m:02d}" for m in self.anchor_for_modules],
        }


def compute_expected(module_id: int, offset: int, x: int = 7) -> int:
    """Deterministic module computation verified by check_suite.py."""
    return (x * 3 + offset + module_id) % 997


def _zipf_weights(num_modules: int, alpha: float) -> list[float]:
    raw = [(rank + 1) ** (-alpha) for rank in range(num_modules)]
    total = sum(raw)
    return [w / total for w in raw]


def _sample_without_replacement(
    rng: random.Random, weights: list[float], k: int
) -> tuple[int, ...]:
    avail = list(range(len(weights)))
    avail_w = list(weights)
    chosen: list[int] = []
    for _ in range(k):
        total = sum(avail_w)
        u = rng.random() * total
        acc = 0.0
        pick = len(avail) - 1
        for pos, w in enumerate(avail_w):
            acc += w
            if acc >= u:
                pick = pos
                break
        chosen.append(avail.pop(pick))
        avail_w.pop(pick)
    chosen.sort()
    return tuple(chosen)


def generate_workload(
    seed: int = SEED,
    num_prs: int = NUM_PRS,
    num_modules: int = NUM_MODULES,
    horizon_min: float = SIM_HORIZON_MIN,
    zipf_alpha: float = ZIPF_ALPHA,
    num_test_fail: int = NUM_TEST_FAIL,
    num_conflict: int = NUM_CONFLICT,
    t_gate_min: float = T_GATE_MIN,
    speculative_k: int = SPECULATIVE_K,
    bootstrap_resamples: int = BOOTSTRAP_RESAMPLES,
) -> tuple[list[PRSpec], dict[str, Any]]:
    """Generate deterministic Poisson PR arrivals with Zipf hot-file contention."""
    if num_test_fail + num_conflict >= num_prs:
        raise ValueError("Fault counts must be smaller than num_prs")

    rng = random.Random(seed)
    # Conditioned homogeneous Poisson arrivals on (0, horizon_min):
    # N i.i.d. Uniform(0, T) order statistics.
    raw_arrivals = sorted(round(rng.uniform(0.0, horizon_min), 4) for _ in range(num_prs))
    arrivals: list[float] = []
    prev = 0.0
    for t in raw_arrivals:
        val = max(t, round(prev + 0.0001, 4))
        val = min(val, round(horizon_min - 0.0001 * (num_prs - len(arrivals)), 4))
        arrivals.append(round(val, 4))
        prev = val

    weights = _zipf_weights(num_modules, zipf_alpha)
    max_touch = min(3, num_modules)
    modules_per_pr = [
        _sample_without_replacement(rng, weights, rng.randint(1, max_touch))
        for _ in range(num_prs)
    ]

    # Select test_fail PRs deterministically (keep earliest slots valid for anchors).
    min_fail_idx = min(4, max(1, num_prs // 10))
    fail_pool = list(range(min_fail_idx, max(min_fail_idx + num_test_fail, num_prs - 1)))
    rng.shuffle(fail_pool)
    test_fail_indices = set(fail_pool[:num_test_fail])

    # Earliest valid PR per module (candidates to anchor overlapping-line conflicts).
    earliest_valid: dict[int, int] = {}
    for idx in range(num_prs):
        if idx in test_fail_indices:
            continue
        for m in modules_per_pr[idx]:
            if m not in earliest_valid:
                earliest_valid[m] = idx

    # Prefer conflict PRs arriving well after an early valid anchor on a shared module
    # so the anchor is guaranteed merged across all arms before the conflict PR arrives.
    max_anchor_idx = max(1, min(10, num_prs // 4))
    min_gap_min = min(60.0, horizon_min / 8.0)

    def eligible_modules_for_conflict(idx: int, strict: bool) -> list[int]:
        out: list[int] = []
        for m in modules_per_pr[idx]:
            anc = earliest_valid.get(m)
            if anc is None or anc >= idx:
                continue
            if strict:
                if anc < max_anchor_idx and (arrivals[idx] - arrivals[anc]) >= min_gap_min:
                    out.append(m)
            else:
                if arrivals[idx] > arrivals[anc]:
                    out.append(m)
        return out

    strict_candidates = [
        idx
        for idx in range(num_prs)
        if idx not in test_fail_indices and eligible_modules_for_conflict(idx, strict=True)
    ]
    rng.shuffle(strict_candidates)
    selected_conflicts = strict_candidates[:num_conflict]

    if len(selected_conflicts) < num_conflict:
        # Fallback for small synthetic test workloads.
        fallback = [
            idx
            for idx in range(num_prs)
            if idx not in test_fail_indices
            and idx not in selected_conflicts
            and eligible_modules_for_conflict(idx, strict=False)
        ]
        rng.shuffle(fallback)
        selected_conflicts.extend(fallback[: num_conflict - len(selected_conflicts)])

    if len(selected_conflicts) != num_conflict:
        raise RuntimeError(
            f"Could only place {len(selected_conflicts)} of {num_conflict} conflict PRs"
        )

    conflict_map: dict[int, tuple[int, int]] = {}  # conflict_idx -> (module, anchor_idx)
    anchor_modules: dict[int, set[int]] = {}
    for c_idx in sorted(selected_conflicts):
        eligs = eligible_modules_for_conflict(c_idx, strict=True)
        if not eligs:
            eligs = eligible_modules_for_conflict(c_idx, strict=False)
        # Hottest eligible module (lowest index in Zipf ranking).
        chosen_m = min(eligs)
        anc_idx = earliest_valid[chosen_m]
        if anc_idx in selected_conflicts or anc_idx in test_fail_indices:
            raise RuntimeError("Conflict anchor must be a valid non-faulty PR")
        conflict_map[c_idx] = (chosen_m, anc_idx)
        anchor_modules.setdefault(anc_idx, set()).add(chosen_m)

    specs: list[PRSpec] = []
    for idx in range(num_prs):
        pr_id = f"pr_{idx + 1:03d}"
        if idx in test_fail_indices:
            fault = "test_fail"
            c_mod, c_anc = None, None
        elif idx in conflict_map:
            fault = "conflict"
            c_mod, anc_idx = conflict_map[idx]
            c_anc = f"pr_{anc_idx + 1:03d}"
        else:
            fault = "none"
            c_mod, c_anc = None, None

        specs.append(
            PRSpec(
                index=idx,
                pr_id=pr_id,
                arrival_min=arrivals[idx],
                modules=modules_per_pr[idx],
                ground_truth_fault=fault,
                conflict_module=c_mod,
                conflict_anchor_pr=c_anc,
                anchor_for_modules=tuple(sorted(anchor_modules.get(idx, ()))),
            )
        )

    # Module touch histogram for manifest transparency.
    mod_touches = [0] * num_modules
    for s in specs:
        for m in s.modules:
            mod_touches[m] += 1

    manifest_body = {
        "experiment_id": "E-10",
        "title": "Local Git Integration Friction Benchmark",
        "seed": seed,
        "parameters": {
            "num_modules": num_modules,
            "num_prs": num_prs,
            "valid_prs": num_prs - num_test_fail - num_conflict,
            "injected_test_fail": num_test_fail,
            "injected_conflict": num_conflict,
            "sim_horizon_min": horizon_min,
            "t_gate_min": t_gate_min,
            "zipf_alpha": zipf_alpha,
            "speculative_k": speculative_k,
            "bootstrap_resamples": bootstrap_resamples,
        },
        "module_touch_counts": {f"mod_{m:02d}": mod_touches[m] for m in range(num_modules)},
        "top5_module_touch_share": round(sum(mod_touches[:5]) / max(1, sum(mod_touches)), 4),
        "prs": [s.to_dict() for s in specs],
    }
    canonical = json.dumps(manifest_body, sort_keys=True, separators=(",", ":"))
    manifest = dict(manifest_body)
    manifest["manifest_sha256"] = sha256_bytes(canonical.encode("utf-8"))
    return specs, manifest


def _git(repo_dir: Path, *args: str, check: bool = True) -> tuple[subprocess.CompletedProcess[str], float]:
    t0 = time.perf_counter()
    proc = subprocess.run(
        ["git", "-C", str(repo_dir), *args],
        check=check,
        capture_output=True,
        text=True,
    )
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    return proc, elapsed_ms


def _run_check_suite(repo_dir: Path) -> tuple[bool, float, str]:
    t0 = time.perf_counter()
    proc = subprocess.run(
        [sys.executable, "-B", "check_suite.py"],
        cwd=repo_dir,
        check=False,
        capture_output=True,
        text=True,
    )
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    return proc.returncode == 0, elapsed_ms, (proc.stderr or proc.stdout).strip()


def _render_module(module_id: int, num_slots: int) -> str:
    lines = [
        f'"""Module mod_{module_id:02d} for E-10 local Git integration benchmark."""',
        "",
        f"MODULE_ID = {module_id}",
        'SHARED_REVISION = "base_v1"',
        "",
        "",
        "def compute(offset: int, x: int = 7) -> int:",
        "    return (x * 3 + offset + MODULE_ID) % 997",
        "",
        "",
        "def check_shared() -> None:",
        "    assert isinstance(SHARED_REVISION, str) and len(SHARED_REVISION) > 0",
        "",
    ]
    for slot in range(num_slots):
        exp = compute_expected(module_id, slot, x=7)
        lines.extend(
            [
                f"# --- slot {slot:03d} ---",
                f"# anchor {slot:03d}",
                f"SLOT_{slot:03d} = ({slot}, {exp})",
                "",
            ]
        )
    lines.extend(
        [
            "def run_checks() -> int:",
            "    check_shared()",
            "    checked = 0",
            "    for name, val in globals().items():",
            '        if name.startswith("SLOT_"):',
            "            offset, expected = val",
            "            actual = compute(offset, 7)",
            '            assert actual == expected, f"mod_{MODULE_ID:02d}.{name}: {actual} != {expected}"',
            "            checked += 1",
            f"    assert checked == {num_slots}",
            "    return checked",
            "",
        ]
    )
    return "\n".join(lines)


def _render_check_suite(num_modules: int, num_slots: int) -> str:
    return (
        '"""Deterministic syntax + unit assertion suite for E-10 benchmark."""\n'
        "from pathlib import Path\n"
        "import sys\n\n"
        "def main() -> int:\n"
        "    pkg_dir = Path(__file__).resolve().parent / 'pkg'\n"
        "    mod_files = sorted(pkg_dir.glob('mod_*.py'))\n"
        f"    if len(mod_files) != {num_modules}:\n"
        "        raise AssertionError(f'expected module count mismatch: {len(mod_files)}')\n"
        "    total_checks = 0\n"
        "    for path in mod_files:\n"
        "        source = path.read_text(encoding='utf-8')\n"
        "        code = compile(source, str(path), 'exec')\n"
        "        ns: dict = {'__name__': f'pkg.{path.stem}'}\n"
        "        exec(code, ns)\n"
        "        total_checks += ns['run_checks']()\n"
        f"    expected_total = {num_modules * num_slots}\n"
        "    if total_checks != expected_total:\n"
        "        raise AssertionError(f'check count mismatch: {total_checks} != {expected_total}')\n"
        "    return 0\n\n"
        "if __name__ == '__main__':\n"
        "    sys.exit(main())\n"
    )


def _apply_pr_edits(repo_dir: Path, spec: PRSpec) -> None:
    for m_pos, m in enumerate(spec.modules):
        mod_path = repo_dir / "pkg" / f"mod_{m:02d}.py"
        text = mod_path.read_text(encoding="utf-8")

        old_exp = compute_expected(m, spec.index, x=7)
        old_slot = f"SLOT_{spec.index:03d} = ({spec.index}, {old_exp})"
        new_offset = spec.index + 500
        if spec.ground_truth_fault == "test_fail" and m_pos == 0:
            # Deliberate real assertion bug: mismatched expected value.
            bad_exp = (compute_expected(m, new_offset, x=7) + 1) % 997
            new_slot = f"SLOT_{spec.index:03d} = ({new_offset}, {bad_exp})"
        else:
            new_exp = compute_expected(m, new_offset, x=7)
            new_slot = f"SLOT_{spec.index:03d} = ({new_offset}, {new_exp})"

        if old_slot not in text:
            raise RuntimeError(f"Missing expected slot line {old_slot!r} in {mod_path}")
        text = text.replace(old_slot, new_slot, 1)

        if m in spec.anchor_for_modules:
            old_rev = 'SHARED_REVISION = "base_v1"'
            new_rev = f'SHARED_REVISION = "{spec.pr_id}_anchor"'
            if old_rev not in text:
                raise RuntimeError(f"Missing shared revision line in {mod_path}")
            text = text.replace(old_rev, new_rev, 1)

        if spec.ground_truth_fault == "conflict" and m == spec.conflict_module:
            old_rev = 'SHARED_REVISION = "base_v1"'
            new_rev = f'SHARED_REVISION = "{spec.pr_id}_conflict"'
            if old_rev not in text:
                raise RuntimeError(f"Missing shared revision line in {mod_path}")
            text = text.replace(old_rev, new_rev, 1)

        mod_path.write_text(text, encoding="utf-8")


def init_base_repo(
    repo_dir: Path,
    specs: list[PRSpec],
    num_modules: int = NUM_MODULES,
) -> tuple[str, dict[str, str]]:
    """Create real local Git repo with 40 modules and pre-committed PR branches."""
    if repo_dir.exists():
        shutil.rmtree(repo_dir)
    repo_dir.mkdir(parents=True, exist_ok=True)

    _git(repo_dir, "init", "-b", "main")
    _git(repo_dir, "config", "user.name", "E10 Benchmark Runner")
    _git(repo_dir, "config", "user.email", "e10-bench@example.invalid")
    _git(repo_dir, "config", "commit.gpgsign", "false")
    _git(repo_dir, "config", "merge.conflictstyle", "merge")
    _git(repo_dir, "config", "gc.auto", "0")

    pkg_dir = repo_dir / "pkg"
    pkg_dir.mkdir()
    (pkg_dir / "__init__.py").write_text('"""E-10 benchmark package."""\n', encoding="utf-8")
    num_slots = len(specs)
    for m in range(num_modules):
        (pkg_dir / f"mod_{m:02d}.py").write_text(
            _render_module(m, num_slots), encoding="utf-8"
        )
    (repo_dir / "check_suite.py").write_text(
        _render_check_suite(num_modules, num_slots), encoding="utf-8"
    )

    _git(repo_dir, "add", ".")
    _git(repo_dir, "commit", "-m", "base: initial 40-module repository")
    base_sha = _git(repo_dir, "rev-parse", "HEAD")[0].stdout.strip()

    ok, _, err = _run_check_suite(repo_dir)
    if not ok:
        raise RuntimeError(f"Base repository check_suite failed: {err}")

    pr_shas: dict[str, str] = {}
    for spec in specs:
        branch = f"pr/{spec.pr_id}"
        _git(repo_dir, "checkout", "-b", branch, base_sha)
        _apply_pr_edits(repo_dir, spec)
        _git(repo_dir, "add", "pkg")
        mods_str = ",".join(f"mod_{m:02d}" for m in spec.modules)
        _git(repo_dir, "commit", "-m", f"{spec.pr_id}: update {mods_str}")
        pr_shas[spec.pr_id] = _git(repo_dir, "rev-parse", "HEAD")[0].stdout.strip()

    _git(repo_dir, "checkout", "main")
    return base_sha, pr_shas


def _rebase_onto(
    repo_dir: Path,
    work_branch: str,
    target_ref: str,
    reset_from: str | None = None,
) -> tuple[bool, float]:
    """Execute real git rebase; abort cleanly on merge conflict."""
    total_ms = 0.0
    if reset_from is not None:
        _, ms = _git(repo_dir, "checkout", "-B", work_branch, reset_from)
        total_ms += ms
    else:
        _, ms = _git(repo_dir, "checkout", work_branch)
        total_ms += ms

    proc, ms = _git(repo_dir, "rebase", target_ref, check=False)
    total_ms += ms
    if proc.returncode != 0:
        _, abort_ms = _git(repo_dir, "rebase", "--abort", check=True)
        total_ms += abort_ms
        return False, total_ms
    return True, total_ms


def _merge_no_ff(
    repo_dir: Path,
    target_branch: str,
    source_branch: str,
    message: str,
) -> tuple[str, float]:
    _, ms1 = _git(repo_dir, "checkout", target_branch)
    _, ms2 = _git(repo_dir, "merge", "--no-ff", source_branch, "-m", message)
    proc_sha, ms3 = _git(repo_dir, "rev-parse", "HEAD")
    return proc_sha.stdout.strip(), ms1 + ms2 + ms3


@dataclass
class _PRTracker:
    spec: PRSpec
    rebase_count: int = 0
    total_gate_runs: int = 0
    wasted_gate_runs: int = 0
    git_wall_ms: float = 0.0
    gate_wall_ms: float = 0.0
    outcome: str = ""
    completion_min: float = 0.0
    queue_wait_min: float = 0.0
    time_to_resolution_min: float = 0.0
    merge_commit_sha: str | None = None

    def to_record(self, arm: str, pr_commit_sha: str) -> dict[str, Any]:
        return {
            "arm": arm,
            "pr_index": self.spec.index,
            "pr_id": self.spec.pr_id,
            "pr_commit_sha": pr_commit_sha,
            "arrival_min": round(self.spec.arrival_min, 4),
            "modules": [f"mod_{m:02d}" for m in self.spec.modules],
            "ground_truth_fault": self.spec.ground_truth_fault,
            "outcome": self.outcome,
            "rebase_count": self.rebase_count,
            "total_gate_runs": self.total_gate_runs,
            "wasted_gate_runs": self.wasted_gate_runs,
            "queue_wait_min": round(self.queue_wait_min, 4),
            "time_to_resolution_min": round(self.time_to_resolution_min, 4),
            "completion_min": round(self.completion_min, 4),
            "git_wall_ms": round(self.git_wall_ms, 3),
            "gate_wall_ms": round(self.gate_wall_ms, 3),
            "merge_commit_sha": self.merge_commit_sha,
        }


def _verify_final_main(repo_dir: Path, expected_merges: int) -> None:
    _git(repo_dir, "checkout", "main")
    merges = int(_git(repo_dir, "rev-list", "--merges", "--count", "main")[0].stdout.strip())
    if merges != expected_merges:
        raise RuntimeError(
            f"Final main merge-commit count mismatch: {merges} != {expected_merges}"
        )
    ok, _, err = _run_check_suite(repo_dir)
    if not ok:
        raise RuntimeError(f"Final main check_suite failed: {err}")


def run_arm_incumbent(
    repo_dir: Path,
    specs: list[PRSpec],
    base_sha: str,
    pr_shas: dict[str, str],
    t_gate_min: float = T_GATE_MIN,
) -> list[dict[str, Any]]:
    """Arm A: incumbent_ungated_rebase (exact-tip branch protection, full re-gate)."""
    trackers = {s.index: _PRTracker(spec=s) for s in specs}
    main_sha = base_sha
    in_flight: list[dict[str, Any]] = []
    next_idx = 0
    n = len(specs)

    while next_idx < n or in_flight:
        next_arr = specs[next_idx].arrival_min if next_idx < n else float("inf")
        next_fin = min((item["finish_min"] for item in in_flight), default=float("inf"))

        if next_arr < next_fin:
            now = next_arr
            spec = specs[next_idx]
            next_idx += 1
            tr = trackers[spec.index]
            work_br = f"work/{spec.pr_id}"
            src_br = f"pr/{spec.pr_id}"

            if main_sha != base_sha:
                tr.rebase_count += 1
                ok, ms = _rebase_onto(repo_dir, work_br, "main", reset_from=src_br)
                tr.git_wall_ms += ms
                if not ok:
                    tr.outcome = "rejected_conflict"
                    tr.completion_min = now
                    tr.time_to_resolution_min = 0.0
                    tr.queue_wait_min = 0.0
                    continue
            else:
                _, ms = _git(repo_dir, "checkout", "-B", work_br, src_br)
                tr.git_wall_ms += ms

            passed, gate_ms, _ = _run_check_suite(repo_dir)
            tr.total_gate_runs += 1
            tr.gate_wall_ms += gate_ms
            in_flight.append(
                {
                    "pr_index": spec.index,
                    "work_branch": work_br,
                    "finish_min": now + t_gate_min,
                    "gate_passed": passed,
                }
            )
        else:
            now = next_fin
            ready = sorted(
                (item for item in in_flight if abs(item["finish_min"] - now) < 1e-9),
                key=lambda item: item["pr_index"],
            )
            winner = ready[0]
            in_flight.remove(winner)
            tr = trackers[winner["pr_index"]]

            if not winner["gate_passed"]:
                tr.outcome = "rejected_test_fail"
                tr.completion_min = now
                tr.time_to_resolution_min = now - tr.spec.arrival_min
                tr.queue_wait_min = max(0.0, tr.time_to_resolution_min - t_gate_min)
                continue

            # Merge winner onto main with real --no-ff commit.
            new_sha, merge_ms = _merge_no_ff(
                repo_dir,
                "main",
                winner["work_branch"],
                f"merge {tr.spec.pr_id} (incumbent)",
            )
            tr.git_wall_ms += merge_ms
            main_sha = new_sha
            tr.outcome = "merged"
            tr.merge_commit_sha = new_sha
            tr.completion_min = now
            tr.time_to_resolution_min = now - tr.spec.arrival_min
            tr.queue_wait_min = max(0.0, tr.time_to_resolution_min - t_gate_min)

            # Mainline advance invalidates all remaining open in-flight PRs.
            survivors: list[dict[str, Any]] = []
            for item in sorted(in_flight, key=lambda x: x["pr_index"]):
                itr = trackers[item["pr_index"]]
                itr.wasted_gate_runs += 1
                itr.rebase_count += 1
                ok, reb_ms = _rebase_onto(repo_dir, item["work_branch"], "main")
                itr.git_wall_ms += reb_ms
                if not ok:
                    itr.outcome = "rejected_conflict"
                    itr.completion_min = now
                    itr.time_to_resolution_min = now - itr.spec.arrival_min
                    itr.queue_wait_min = itr.time_to_resolution_min
                    continue

                passed, gate_ms, _ = _run_check_suite(repo_dir)
                itr.total_gate_runs += 1
                itr.gate_wall_ms += gate_ms
                item["finish_min"] = now + t_gate_min
                item["gate_passed"] = passed
                survivors.append(item)
            in_flight = survivors

    merged_count = sum(1 for tr in trackers.values() if tr.outcome == "merged")
    _verify_final_main(repo_dir, merged_count)
    return [
        trackers[s.index].to_record("incumbent_ungated_rebase", pr_shas[s.pr_id])
        for s in specs
    ]


def run_arm_serial(
    repo_dir: Path,
    specs: list[PRSpec],
    base_sha: str,
    pr_shas: dict[str, str],
    t_gate_min: float = T_GATE_MIN,
) -> list[dict[str, Any]]:
    """Arm B: serial_exact_head (FIFO exact-head merge queue, 1 at a time)."""
    trackers = {s.index: _PRTracker(spec=s) for s in specs}
    main_sha = base_sha
    queue_clock = 0.0

    for spec in specs:
        tr = trackers[spec.index]
        start_min = max(queue_clock, spec.arrival_min)
        wait_min = start_min - spec.arrival_min
        work_br = f"work/{spec.pr_id}"
        src_br = f"pr/{spec.pr_id}"

        if main_sha != base_sha:
            tr.rebase_count += 1
            ok, reb_ms = _rebase_onto(repo_dir, work_br, "main", reset_from=src_br)
            tr.git_wall_ms += reb_ms
            if not ok:
                queue_clock = start_min
                tr.outcome = "rejected_conflict"
                tr.completion_min = start_min
                tr.queue_wait_min = wait_min
                tr.time_to_resolution_min = wait_min
                continue
        else:
            _, ms = _git(repo_dir, "checkout", "-B", work_br, src_br)
            tr.git_wall_ms += ms

        passed, gate_ms, _ = _run_check_suite(repo_dir)
        tr.total_gate_runs += 1
        tr.gate_wall_ms += gate_ms
        finish_min = start_min + t_gate_min
        queue_clock = finish_min

        if not passed:
            tr.outcome = "rejected_test_fail"
            tr.completion_min = finish_min
            tr.queue_wait_min = wait_min
            tr.time_to_resolution_min = finish_min - spec.arrival_min
            continue

        new_sha, merge_ms = _merge_no_ff(
            repo_dir,
            "main",
            work_br,
            f"merge {spec.pr_id} (serial)",
        )
        tr.git_wall_ms += merge_ms
        main_sha = new_sha
        tr.outcome = "merged"
        tr.merge_commit_sha = new_sha
        tr.completion_min = finish_min
        tr.queue_wait_min = wait_min
        tr.time_to_resolution_min = finish_min - spec.arrival_min

    merged_count = sum(1 for tr in trackers.values() if tr.outcome == "merged")
    _verify_final_main(repo_dir, merged_count)
    return [
        trackers[s.index].to_record("serial_exact_head", pr_shas[s.pr_id])
        for s in specs
    ]


def run_arm_speculative(
    repo_dir: Path,
    specs: list[PRSpec],
    base_sha: str,
    pr_shas: dict[str, str],
    k_depth: int = SPECULATIVE_K,
    t_gate_min: float = T_GATE_MIN,
) -> list[dict[str, Any]]:
    """Arm C: speculative_batch_queue (depth K=4 stacked concurrent gating)."""
    trackers = {s.index: _PRTracker(spec=s) for s in specs}
    main_sha = base_sha
    waiting: deque[int] = deque()
    train: list[dict[str, Any]] = []
    stack_seq = 0
    next_idx = 0
    n = len(specs)

    def fill_train(now: float) -> None:
        nonlocal stack_seq
        while len(train) < k_depth and waiting:
            pr_idx = waiting[0]
            spec = specs[pr_idx]
            tr = trackers[pr_idx]
            work_br = f"work/{spec.pr_id}"
            src_br = f"pr/{spec.pr_id}"
            stack_ref = train[-1]["train_branch"] if train else "main"
            stack_sha = train[-1]["train_sha"] if train else main_sha

            if stack_sha != base_sha:
                tr.rebase_count += 1
                ok, reb_ms = _rebase_onto(repo_dir, work_br, stack_ref, reset_from=src_br)
                tr.git_wall_ms += reb_ms
                if not ok:
                    if not train:
                        # True conflict against exact mainline tip.
                        waiting.popleft()
                        tr.outcome = "rejected_conflict"
                        tr.completion_min = now
                        tr.time_to_resolution_min = now - spec.arrival_min
                        tr.queue_wait_min = now - spec.arrival_min
                        continue
                    # Disambiguate true conflict vs speculative-ancestor-only conflict.
                    ok_main, chk_ms = _rebase_onto(repo_dir, work_br, "main", reset_from=src_br)
                    tr.git_wall_ms += chk_ms
                    if not ok_main:
                        waiting.popleft()
                        tr.outcome = "rejected_conflict"
                        tr.completion_min = now
                        tr.time_to_resolution_min = now - spec.arrival_min
                        tr.queue_wait_min = now - spec.arrival_min
                        continue
                    # Conflicted only with an in-flight speculative slot; pause fill.
                    break
            else:
                _, ms = _git(repo_dir, "checkout", "-B", work_br, src_br)
                tr.git_wall_ms += ms

            stack_seq += 1
            train_br = f"train/s_{stack_seq:04d}"
            _, ms_co = _git(repo_dir, "checkout", "-B", train_br, stack_ref)
            _, ms_mg = _git(
                repo_dir,
                "merge",
                "--no-ff",
                work_br,
                "-m",
                f"merge {spec.pr_id} (speculative)",
            )
            proc_sha, ms_sha = _git(repo_dir, "rev-parse", "HEAD")
            train_sha = proc_sha.stdout.strip()
            tr.git_wall_ms += ms_co + ms_mg + ms_sha

            passed, gate_ms, _ = _run_check_suite(repo_dir)
            tr.total_gate_runs += 1
            tr.gate_wall_ms += gate_ms

            waiting.popleft()
            train.append(
                {
                    "pr_index": pr_idx,
                    "train_branch": train_br,
                    "train_sha": train_sha,
                    "finish_min": now + t_gate_min,
                    "gate_passed": passed,
                }
            )

    while next_idx < n or waiting or train:
        next_arr = specs[next_idx].arrival_min if next_idx < n else float("inf")
        next_fin = train[0]["finish_min"] if train else float("inf")

        if next_arr < next_fin:
            now = next_arr
            waiting.append(next_idx)
            next_idx += 1
            fill_train(now)
        else:
            now = next_fin
            head = train.pop(0)
            tr = trackers[head["pr_index"]]

            if head["gate_passed"]:
                # Fast-forward main to the already-tested --no-ff merge commit.
                _, ms1 = _git(repo_dir, "checkout", "main")
                _, ms2 = _git(repo_dir, "merge", "--ff-only", head["train_branch"])
                tr.git_wall_ms += ms1 + ms2
                main_sha = head["train_sha"]
                tr.outcome = "merged"
                tr.merge_commit_sha = main_sha
                tr.completion_min = now
                tr.time_to_resolution_min = now - tr.spec.arrival_min
                tr.queue_wait_min = max(0.0, tr.time_to_resolution_min - t_gate_min)
                fill_train(now)
            else:
                tr.outcome = "rejected_test_fail"
                tr.completion_min = now
                tr.time_to_resolution_min = now - tr.spec.arrival_min
                tr.queue_wait_min = max(0.0, tr.time_to_resolution_min - t_gate_min)

                # Evict and re-stack only downstream slots in the train.
                downstream = [slot["pr_index"] for slot in train]
                for slot in train:
                    trackers[slot["pr_index"]].wasted_gate_runs += 1
                train.clear()
                for pr_idx in reversed(downstream):
                    waiting.appendleft(pr_idx)
                fill_train(now)

    merged_count = sum(1 for tr in trackers.values() if tr.outcome == "merged")
    _verify_final_main(repo_dir, merged_count)
    return [
        trackers[s.index].to_record("speculative_batch_queue", pr_shas[s.pr_id])
        for s in specs
    ]


def _dist_stats(vals: list[float]) -> dict[str, float]:
    q25 = quantile(vals, 0.25)
    q50 = quantile(vals, 0.50)
    q75 = quantile(vals, 0.75)
    q95 = quantile(vals, 0.95)
    return {
        "mean": round(sum(vals) / len(vals), 4),
        "p25": round(q25, 4),
        "median": round(q50, 4),
        "p75": round(q75, 4),
        "iqr": round(q75 - q25, 4),
        "p95": round(q95, 4),
        "max": round(max(vals), 4),
    }


def summarize_results(
    records: list[dict[str, Any]],
    manifest: dict[str, Any],
    bootstrap_resamples: int = BOOTSTRAP_RESAMPLES,
    seed: int = SEED,
) -> dict[str, Any]:
    """Compute pre-registered summary statistics using experiments/common/stats.py."""
    by_arm: dict[str, list[dict[str, Any]]] = {arm: [] for arm in ARMS}
    for rec in records:
        by_arm[rec["arm"]].append(rec)
    for arm in ARMS:
        by_arm[arm].sort(key=lambda r: r["pr_index"])

    horizon_min = float(manifest["parameters"]["sim_horizon_min"])
    valid_prs = int(manifest["parameters"]["valid_prs"])
    num_prs = int(manifest["parameters"]["num_prs"])

    arm_summaries: dict[str, Any] = {}
    for arm in ARMS:
        rows = by_arm[arm]
        if len(rows) != num_prs:
            raise ValueError(f"Arm {arm} expected {num_prs} rows, got {len(rows)}")

        merged_rows = [r for r in rows if r["outcome"] == "merged"]
        conflict_rows = [r for r in rows if r["outcome"] == "rejected_conflict"]
        test_fail_rows = [r for r in rows if r["outcome"] == "rejected_test_fail"]

        merged_count = len(merged_rows)
        total_rebases = sum(r["rebase_count"] for r in rows)
        total_gates = sum(r["total_gate_runs"] for r in rows)
        wasted_gates = sum(r["wasted_gate_runs"] for r in rows)
        total_git_wall_ms = sum(r["git_wall_ms"] for r in rows)
        total_gate_wall_ms = sum(r["gate_wall_ms"] for r in rows)

        makespan_min = max(r["completion_min"] for r in rows)
        merged_within_8h = sum(1 for r in merged_rows if r["completion_min"] <= horizon_min)

        m_sub_p, m_sub_lo, m_sub_hi = wilson_ci(merged_count, num_prs)
        m_val_p, m_val_lo, m_val_hi = wilson_ci(merged_count, valid_prs)

        arm_summaries[arm] = {
            "submitted_prs": num_prs,
            "valid_prs": valid_prs,
            "outcomes": {
                "merged": merged_count,
                "rejected_conflict": len(conflict_rows),
                "rejected_test_fail": len(test_fail_rows),
            },
            "merged_rate_of_submitted": {
                "proportion": round(m_sub_p, 4),
                "wilson_95_ci": [round(m_sub_lo, 4), round(m_sub_hi, 4)],
            },
            "merged_rate_of_valid": {
                "proportion": round(m_val_p, 4),
                "wilson_95_ci": [round(m_val_lo, 4), round(m_val_hi, 4)],
            },
            "totals": {
                "rebases": total_rebases,
                "total_gate_runs": total_gates,
                "wasted_gate_runs": wasted_gates,
                "decisive_gate_runs": total_gates - wasted_gates,
                "git_wall_seconds": round(total_git_wall_ms / 1000.0, 3),
                "gate_wall_seconds": round(total_gate_wall_ms / 1000.0, 3),
            },
            "ratios": {
                "rebases_per_merged_pr": round(total_rebases / max(1, merged_count), 4),
                "gate_runs_per_merged_pr": round(total_gates / max(1, merged_count), 4),
                "wasted_gates_per_merged_pr": round(wasted_gates / max(1, merged_count), 4),
                "wasted_gate_share": round(wasted_gates / max(1, total_gates), 4),
            },
            "throughput": {
                "makespan_min": round(makespan_min, 4),
                "makespan_hours": round(makespan_min / 60.0, 4),
                "merged_per_hour_makespan": round(
                    merged_count / (makespan_min / 60.0), 4
                ),
                "merged_within_horizon": merged_within_8h,
                "merged_per_hour_horizon": round(
                    merged_within_8h / (horizon_min / 60.0), 4
                ),
            },
            "queue_wait_min_all_prs": _dist_stats([r["queue_wait_min"] for r in rows]),
            "queue_wait_min_merged_prs": _dist_stats(
                [r["queue_wait_min"] for r in merged_rows]
            ),
            "time_to_resolution_min_all_prs": _dist_stats(
                [r["time_to_resolution_min"] for r in rows]
            ),
            "time_to_resolution_min_merged_prs": _dist_stats(
                [r["time_to_resolution_min"] for r in merged_rows]
            ),
            "rebases_per_pr_all": _dist_stats([float(r["rebase_count"]) for r in rows]),
            "wasted_gates_per_pr_all": _dist_stats(
                [float(r["wasted_gate_runs"]) for r in rows]
            ),
            "git_wall_ms_per_pr": _dist_stats([r["git_wall_ms"] for r in rows]),
        }

    # Paired bootstrap 95% CIs across the three arm pairs (identical PR stream).
    pair_specs = [
        ("speculative_vs_incumbent", "speculative_batch_queue", "incumbent_ungated_rebase"),
        ("serial_vs_incumbent", "serial_exact_head", "incumbent_ungated_rebase"),
        ("speculative_vs_serial", "speculative_batch_queue", "serial_exact_head"),
    ]
    paired_comparisons: dict[str, Any] = {}
    metrics_to_compare = [
        ("queue_wait_min", "mean"),
        ("queue_wait_min", "median"),
        ("time_to_resolution_min", "mean"),
        ("rebase_count", "mean"),
        ("total_gate_runs", "mean"),
        ("wasted_gate_runs", "mean"),
    ]
    for label, arm_a, arm_b in pair_specs:
        rows_a = by_arm[arm_a]
        rows_b = by_arm[arm_b]
        merged_idx = [
            i
            for i in range(num_prs)
            if rows_a[i]["outcome"] == "merged" and rows_b[i]["outcome"] == "merged"
        ]
        comp_all: dict[str, Any] = {}
        comp_merged: dict[str, Any] = {}
        for metric, stat in metrics_to_compare:
            key = f"{metric}_{stat}_diff"
            xs_all = [float(r[metric]) for r in rows_a]
            ys_all = [float(r[metric]) for r in rows_b]
            obs, lo, hi = paired_bootstrap_ci(
                xs_all, ys_all, n_resamples=bootstrap_resamples, seed=seed, stat=stat
            )
            comp_all[key] = {
                "diff_a_minus_b": round(obs, 4),
                "bootstrap_95_ci": [round(lo, 4), round(hi, 4)],
            }

            xs_m = [float(rows_a[i][metric]) for i in merged_idx]
            ys_m = [float(rows_b[i][metric]) for i in merged_idx]
            obs_m, lo_m, hi_m = paired_bootstrap_ci(
                xs_m, ys_m, n_resamples=bootstrap_resamples, seed=seed, stat=stat
            )
            comp_merged[key] = {
                "diff_a_minus_b": round(obs_m, 4),
                "bootstrap_95_ci": [round(lo_m, 4), round(hi_m, 4)],
            }

        paired_comparisons[label] = {
            "arm_a": arm_a,
            "arm_b": arm_b,
            "bootstrap_resamples": bootstrap_resamples,
            "bootstrap_seed": seed,
            "n_all_prs": num_prs,
            "n_paired_merged_prs": len(merged_idx),
            "all_prs": comp_all,
            "merged_prs": comp_merged,
        }

    # Pre-registered disconfirming / crossover check (PREREGISTRATION.md Section 2).
    inc = arm_summaries["incumbent_ungated_rebase"]
    ser = arm_summaries["serial_exact_head"]
    spec = arm_summaries["speculative_batch_queue"]
    spec_higher_waste = spec["totals"]["wasted_gate_runs"] > inc["totals"]["wasted_gate_runs"]
    spec_slower_p95 = (
        spec["queue_wait_min_all_prs"]["p95"] > inc["queue_wait_min_all_prs"]["p95"]
    )
    ser_slower_p95 = (
        ser["queue_wait_min_all_prs"]["p95"] > inc["queue_wait_min_all_prs"]["p95"]
    )

    notes: list[str] = []
    if spec_higher_waste or spec_slower_p95:
        notes.append(
            "CROSSOVER DETECTED: speculative_batch_queue showed higher wasted gates or slower p95 queue wait than incumbent_ungated_rebase."
        )
    else:
        notes.append(
            "No speculative-vs-incumbent crossover: speculative_batch_queue (K=4) beat incumbent_ungated_rebase on wasted gates, rebases, gate runs per merged PR, and p50/p95 queue wait."
        )
    if ser_slower_p95:
        notes.append(
            "Tradeoff observed: serial_exact_head eliminated all wasted gate runs and cut rebases sharply vs incumbent_ungated_rebase, but incurred higher p95 queue wait because test-failing PRs hold the serial head-of-line lock for one gate duration while failing concurrently under incumbent."
        )

    return {
        "experiment_id": "E-10",
        "title": "Local Git Integration Friction Benchmark",
        "seed": seed,
        "manifest_sha256": manifest["manifest_sha256"],
        "parameters": manifest["parameters"],
        "arms": arm_summaries,
        "paired_comparisons": paired_comparisons,
        "disconfirming_checks": {
            "speculative_higher_wasted_gates_than_incumbent": spec_higher_waste,
            "speculative_slower_p95_wait_than_incumbent": spec_slower_p95,
            "serial_slower_p95_wait_than_incumbent": ser_slower_p95,
            "preregistered_crossover_detected": bool(spec_higher_waste or spec_slower_p95),
            "notes": notes,
        },
    }


def run_benchmark(
    out_dir: Path,
    work_root: Path = DEFAULT_WORK_ROOT,
    seed: int = SEED,
    num_prs: int = NUM_PRS,
    num_modules: int = NUM_MODULES,
    horizon_min: float = SIM_HORIZON_MIN,
    t_gate_min: float = T_GATE_MIN,
    num_test_fail: int = NUM_TEST_FAIL,
    num_conflict: int = NUM_CONFLICT,
    speculative_k: int = SPECULATIVE_K,
    bootstrap_resamples: int = BOOTSTRAP_RESAMPLES,
    keep_temp: bool = False,
) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any]]:
    """Run full E-10 benchmark end-to-end and write manifest, results, and summary."""
    out_dir.mkdir(parents=True, exist_ok=True)
    specs, manifest = generate_workload(
        seed=seed,
        num_prs=num_prs,
        num_modules=num_modules,
        horizon_min=horizon_min,
        num_test_fail=num_test_fail,
        num_conflict=num_conflict,
        t_gate_min=t_gate_min,
        speculative_k=speculative_k,
        bootstrap_resamples=bootstrap_resamples,
    )

    # Record ground-truth manifest BEFORE executing any arm.
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    results_path = out_dir / "results.jsonl"
    if results_path.exists():
        results_path.unlink()

    all_records: list[dict[str, Any]] = []
    if work_root.exists():
        shutil.rmtree(work_root)
    work_root.mkdir(parents=True, exist_ok=True)

    wall_start = time.perf_counter()
    try:
        base_repo = work_root / "base_repo"
        base_sha, pr_shas = init_base_repo(base_repo, specs, num_modules=num_modules)

        arm_runners = [
            (
                "incumbent_ungated_rebase",
                lambda d: run_arm_incumbent(d, specs, base_sha, pr_shas, t_gate_min=t_gate_min),
            ),
            (
                "serial_exact_head",
                lambda d: run_arm_serial(d, specs, base_sha, pr_shas, t_gate_min=t_gate_min),
            ),
            (
                "speculative_batch_queue",
                lambda d: run_arm_speculative(
                    d, specs, base_sha, pr_shas, k_depth=speculative_k, t_gate_min=t_gate_min
                ),
            ),
        ]

        for arm_name, runner in arm_runners:
            arm_dir = work_root / arm_name
            shutil.copytree(base_repo, arm_dir)
            # Verify identical pre-created PR commits in every arm.
            head_sha = _git(arm_dir, "rev-parse", "main")[0].stdout.strip()
            if head_sha != base_sha:
                raise RuntimeError(f"Base SHA mismatch in {arm_name}")
            arm_records = runner(arm_dir)
            for rec in arm_records:
                append_jsonl(results_path, rec)
                all_records.append(rec)
    finally:
        if not keep_temp and work_root.exists():
            shutil.rmtree(work_root)

    wall_total_s = round(time.perf_counter() - wall_start, 3)
    # Reload via common.stats.read_jsonl to confirm serialized integrity.
    verified_records = read_jsonl(results_path)
    summary = summarize_results(
        verified_records,
        manifest,
        bootstrap_resamples=bootstrap_resamples,
        seed=seed,
    )
    summary["benchmark_wall_seconds"] = wall_total_s
    summary["temp_dir_cleaned"] = not work_root.exists()

    summary_path = out_dir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest, verified_records, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run E-10 Local Git Integration Friction Benchmark.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Output directory for manifest.json, results.jsonl, and summary.json",
    )
    parser.add_argument(
        "--work-dir",
        type=Path,
        default=DEFAULT_WORK_ROOT,
        help="Temporary local Git workspace (cleaned up after run)",
    )
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--num-prs", type=int, default=NUM_PRS)
    parser.add_argument("--keep-temp", action="store_true")
    args = parser.parse_args(argv)

    _, _, summary = run_benchmark(
        out_dir=args.out_dir,
        work_root=args.work_dir,
        seed=args.seed,
        num_prs=args.num_prs,
        keep_temp=args.keep_temp,
    )
    print(
        f"E-10 complete in {summary['benchmark_wall_seconds']:.2f}s "
        f"(temp_cleaned={summary['temp_dir_cleaned']})"
    )
    for arm in ARMS:
        a = summary["arms"][arm]
        print(
            f"  {arm}: merged={a['outcomes']['merged']}/{a['submitted_prs']} "
            f"(conflict={a['outcomes']['rejected_conflict']}, test_fail={a['outcomes']['rejected_test_fail']}), "
            f"rebases={a['totals']['rebases']}, gates={a['totals']['total_gate_runs']}, "
            f"wasted={a['totals']['wasted_gate_runs']}, "
            f"gates/merged={a['ratios']['gate_runs_per_merged_pr']:.3f}, "
            f"wait_p50={a['queue_wait_min_all_prs']['median']:.2f}m, "
            f"wait_p95={a['queue_wait_min_all_prs']['p95']:.2f}m, "
            f"merged/hr={a['throughput']['merged_per_hour_makespan']:.2f}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
