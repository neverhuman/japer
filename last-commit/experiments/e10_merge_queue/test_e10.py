"""Unit and accounting-invariant tests for E-10 Local Git Integration Benchmark."""
from __future__ import annotations

import json
import math
import shutil
import sys
from pathlib import Path

import pytest

E10_DIR = Path(__file__).resolve().parent
EXPERIMENTS_DIR = E10_DIR.parent
for _p in (str(E10_DIR), str(EXPERIMENTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from common.stats import paired_bootstrap_ci, quantile, read_jsonl, sha256_bytes  # noqa: E402
import run_e10  # noqa: E402


def test_workload_determinism_and_shape() -> None:
    specs1, man1 = run_e10.generate_workload(seed=run_e10.SEED)
    specs2, man2 = run_e10.generate_workload(seed=run_e10.SEED)

    assert specs1 == specs2
    assert man1 == man2
    assert len(specs1) == 120

    # Arrivals strictly increasing within (0, 480).
    arrivals = [s.arrival_min for s in specs1]
    assert all(0.0 < a < 480.0 for a in arrivals)
    assert all(arrivals[i] < arrivals[i + 1] for i in range(len(arrivals) - 1))

    # Exact pre-registered fault counts (10% faulty = 6 conflict + 6 test_fail).
    faults = [s.ground_truth_fault for s in specs1]
    assert faults.count("none") == 108
    assert faults.count("conflict") == 6
    assert faults.count("test_fail") == 6

    # Each PR touches 1-3 distinct modules in [0, 39], Zipf(1.2) skew present.
    for s in specs1:
        assert 1 <= len(s.modules) <= 3
        assert len(set(s.modules)) == len(s.modules)
        assert all(0 <= m < 40 for m in s.modules)

    touches = [man1["module_touch_counts"][f"mod_{m:02d}"] for m in range(40)]
    assert touches[0] > quantile([float(x) for x in touches], 0.5) * 3
    assert man1["top5_module_touch_share"] > 0.45

    # Anchor integrity: at most one valid anchor per module, arriving earlier than conflict PR.
    by_id = {s.pr_id: s for s in specs1}
    anchored_mods: list[int] = []
    for s in specs1:
        if s.anchor_for_modules:
            assert s.ground_truth_fault == "none"
            anchored_mods.extend(s.anchor_for_modules)
    assert len(anchored_mods) == len(set(anchored_mods))

    for s in specs1:
        if s.ground_truth_fault == "conflict":
            assert s.conflict_module is not None
            assert s.conflict_anchor_pr is not None
            anc = by_id[s.conflict_anchor_pr]
            assert anc.ground_truth_fault == "none"
            assert s.conflict_module in anc.anchor_for_modules
            assert anc.arrival_min < s.arrival_min


def test_real_git_conflict_and_test_fail_detection(tmp_path: Path) -> None:
    specs = [
        run_e10.PRSpec(
            index=0,
            pr_id="pr_001",
            arrival_min=1.0,
            modules=(0, 1),
            ground_truth_fault="none",
            anchor_for_modules=(0,),
        ),
        run_e10.PRSpec(
            index=1,
            pr_id="pr_002",
            arrival_min=10.0,
            modules=(0, 2),
            ground_truth_fault="none",
        ),
        run_e10.PRSpec(
            index=2,
            pr_id="pr_003",
            arrival_min=20.0,
            modules=(0,),
            ground_truth_fault="test_fail",
        ),
        run_e10.PRSpec(
            index=3,
            pr_id="pr_004",
            arrival_min=30.0,
            modules=(0,),
            ground_truth_fault="conflict",
            conflict_module=0,
            conflict_anchor_pr="pr_001",
        ),
    ]
    base_repo = tmp_path / "base"
    base_sha, pr_shas = run_e10.init_base_repo(base_repo, specs, num_modules=6)

    for arm_name, fn in [
        ("incumbent_ungated_rebase", run_e10.run_arm_incumbent),
        ("serial_exact_head", run_e10.run_arm_serial),
        ("speculative_batch_queue", run_e10.run_arm_speculative),
    ]:
        arm_dir = tmp_path / arm_name
        shutil.copytree(base_repo, arm_dir)
        recs = fn(arm_dir, specs, base_sha, pr_shas)
        by_id = {r["pr_id"]: r for r in recs}

        assert by_id["pr_001"]["outcome"] == "merged"
        assert by_id["pr_002"]["outcome"] == "merged"
        assert by_id["pr_003"]["outcome"] == "rejected_test_fail"
        assert by_id["pr_004"]["outcome"] == "rejected_conflict"

        assert by_id["pr_001"]["merge_commit_sha"] is not None
        assert by_id["pr_002"]["merge_commit_sha"] is not None
        assert by_id["pr_003"]["merge_commit_sha"] is None
        assert by_id["pr_004"]["merge_commit_sha"] is None

        # Conflict PR fails during real git rebase before running any test gate.
        assert by_id["pr_004"]["rebase_count"] == 1
        assert by_id["pr_004"]["total_gate_runs"] == 0
        assert by_id["pr_004"]["wasted_gate_runs"] == 0


def test_speculative_downstream_eviction_real_git(tmp_path: Path) -> None:
    """When head of speculative train fails tests, downstream slots are evicted and re-stacked."""
    specs = [
        run_e10.PRSpec(
            index=0,
            pr_id="pr_001",
            arrival_min=1.0,
            modules=(0,),
            ground_truth_fault="test_fail",
        ),
        run_e10.PRSpec(
            index=1,
            pr_id="pr_002",
            arrival_min=1.5,
            modules=(0, 1),
            ground_truth_fault="none",
        ),
        run_e10.PRSpec(
            index=2,
            pr_id="pr_003",
            arrival_min=2.0,
            modules=(0, 2),
            ground_truth_fault="none",
        ),
    ]
    base_repo = tmp_path / "base"
    base_sha, pr_shas = run_e10.init_base_repo(base_repo, specs, num_modules=4)
    recs = run_e10.run_arm_speculative(
        base_repo, specs, base_sha, pr_shas, k_depth=4, t_gate_min=4.0
    )
    by_id = {r["pr_id"]: r for r in recs}

    assert by_id["pr_001"]["outcome"] == "rejected_test_fail"
    assert by_id["pr_001"]["completion_min"] == 5.0
    assert by_id["pr_001"]["total_gate_runs"] == 1
    assert by_id["pr_001"]["wasted_gate_runs"] == 0

    # Both pr_002 and pr_003 were stacked behind pr_001, wasted 1 gate, re-stacked at t=5.0, merged at t=9.0.
    for pid, arr in [("pr_002", 1.5), ("pr_003", 2.0)]:
        r = by_id[pid]
        assert r["outcome"] == "merged"
        assert r["wasted_gate_runs"] == 1
        assert r["total_gate_runs"] == 2
        assert math.isclose(r["completion_min"], 9.0, abs_tol=1e-4)
        assert math.isclose(r["queue_wait_min"], 5.0 - arr, abs_tol=1e-4)


def test_miniature_end_to_end_teardown_and_mechanics(tmp_path: Path) -> None:
    out_dir = tmp_path / "out"
    work_dir = tmp_path / "work"
    manifest, records, summary = run_e10.run_benchmark(
        out_dir=out_dir,
        work_root=work_dir,
        seed=20261211,
        num_prs=10,
        num_modules=8,
        horizon_min=20.0,
        t_gate_min=4.0,
        num_test_fail=2,
        num_conflict=1,
        speculative_k=4,
        bootstrap_resamples=200,
    )
    assert not work_dir.exists()
    assert summary["temp_dir_cleaned"] is True
    assert len(records) == 30
    assert manifest["parameters"]["valid_prs"] == 7

    # Under 10 PRs in 20 min with t_gate=4.0, incumbent must invalidate in-flight PRs while serial wastes 0.
    assert summary["arms"]["serial_exact_head"]["totals"]["wasted_gate_runs"] == 0
    assert summary["arms"]["incumbent_ungated_rebase"]["totals"]["wasted_gate_runs"] > 0
    for arm in run_e10.ARMS:
        assert summary["arms"][arm]["outcomes"] == {
            "merged": 7,
            "rejected_conflict": 1,
            "rejected_test_fail": 2,
        }


def test_produced_artifacts_and_summary_accounting_invariants() -> None:
    manifest_path = E10_DIR / "manifest.json"
    results_path = E10_DIR / "results.jsonl"
    summary_path = E10_DIR / "summary.json"

    assert manifest_path.is_file(), "manifest.json missing"
    assert results_path.is_file(), "results.jsonl missing"
    assert summary_path.is_file(), "summary.json missing"
    assert not run_e10.DEFAULT_WORK_ROOT.exists(), "/tmp/e10_git_bench was not cleaned up"

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    records = read_jsonl(results_path)

    # Manifest SHA-256 integrity.
    body = {k: v for k, v in manifest.items() if k != "manifest_sha256"}
    canonical = json.dumps(body, sort_keys=True, separators=(",", ":"))
    assert manifest["manifest_sha256"] == sha256_bytes(canonical.encode("utf-8"))
    assert summary["manifest_sha256"] == manifest["manifest_sha256"]
    assert summary["temp_dir_cleaned"] is True

    assert len(records) == 360
    by_arm = {arm: [r for r in records if r["arm"] == arm] for arm in run_e10.ARMS}
    for arm, rows in by_arm.items():
        assert len(rows) == 120

    # Identical pre-created PR commit SHAs across all three arms.
    ref_shas = {r["pr_id"]: r["pr_commit_sha"] for r in by_arm["incumbent_ungated_rebase"]}
    assert len(ref_shas) == 120
    for arm in run_e10.ARMS:
        arm_shas = {r["pr_id"]: r["pr_commit_sha"] for r in by_arm[arm]}
        assert arm_shas == ref_shas

    # Record-level accounting invariants across all 360 PR-arm rows.
    for r in records:
        fault = r["ground_truth_fault"]
        outcome = r["outcome"]
        if fault == "none":
            assert outcome == "merged"
            assert isinstance(r["merge_commit_sha"], str) and len(r["merge_commit_sha"]) == 40
        elif fault == "conflict":
            assert outcome == "rejected_conflict"
            assert r["merge_commit_sha"] is None
        elif fault == "test_fail":
            assert outcome == "rejected_test_fail"
            assert r["merge_commit_sha"] is None
        else:
            pytest.fail(f"Unexpected fault label: {fault}")

        decisive = 1 if outcome in ("merged", "rejected_test_fail") else 0
        assert r["total_gate_runs"] == r["wasted_gate_runs"] + decisive
        assert r["wasted_gate_runs"] >= 0
        assert r["rebase_count"] >= 0
        assert r["git_wall_ms"] > 0.0
        if r["total_gate_runs"] > 0:
            assert r["gate_wall_ms"] > 0.0
        else:
            assert r["gate_wall_ms"] == 0.0

        assert r["queue_wait_min"] >= 0.0
        assert math.isclose(
            r["time_to_resolution_min"],
            r["completion_min"] - r["arrival_min"],
            abs_tol=1e-3,
        )
        if decisive == 1:
            assert r["time_to_resolution_min"] >= 4.0 - 1e-6
            assert math.isclose(
                r["time_to_resolution_min"] - r["queue_wait_min"], 4.0, abs_tol=1e-3
            )

    # Summary-level accounting invariants verified directly against results.jsonl.
    for arm in run_e10.ARMS:
        rows = sorted(by_arm[arm], key=lambda x: x["pr_index"])
        a = summary["arms"][arm]
        assert a["outcomes"] == {
            "merged": 108,
            "rejected_conflict": 6,
            "rejected_test_fail": 6,
        }
        assert a["totals"]["rebases"] == sum(r["rebase_count"] for r in rows)
        assert a["totals"]["total_gate_runs"] == sum(r["total_gate_runs"] for r in rows)
        assert a["totals"]["wasted_gate_runs"] == sum(r["wasted_gate_runs"] for r in rows)
        assert (
            a["totals"]["decisive_gate_runs"]
            == a["totals"]["total_gate_runs"] - a["totals"]["wasted_gate_runs"]
            == 114
        )
        assert math.isclose(
            a["ratios"]["gate_runs_per_merged_pr"],
            a["totals"]["total_gate_runs"] / 108.0,
            abs_tol=1e-4,
        )
        waits = [r["queue_wait_min"] for r in rows]
        assert math.isclose(a["queue_wait_min_all_prs"]["median"], quantile(waits, 0.50), abs_tol=1e-4)
        assert math.isclose(
            a["queue_wait_min_all_prs"]["iqr"],
            quantile(waits, 0.75) - quantile(waits, 0.25),
            abs_tol=1e-4,
        )
        assert math.isclose(a["queue_wait_min_all_prs"]["p95"], quantile(waits, 0.95), abs_tol=1e-4)
        makespan = max(r["completion_min"] for r in rows)
        assert math.isclose(
            a["throughput"]["merged_per_hour_makespan"],
            108.0 / (makespan / 60.0),
            abs_tol=1e-4,
        )

    assert summary["arms"]["serial_exact_head"]["totals"]["wasted_gate_runs"] == 0

    # Paired bootstrap CI sanity + reproducibility check against common.stats.
    for label, comp in summary["paired_comparisons"].items():
        rows_a = sorted(by_arm[comp["arm_a"]], key=lambda x: x["pr_index"])
        rows_b = sorted(by_arm[comp["arm_b"]], key=lambda x: x["pr_index"])
        assert comp["n_all_prs"] == 120
        assert comp["n_paired_merged_prs"] == 108
        for metric_key, stats_obj in comp["all_prs"].items():
            lo, hi = stats_obj["bootstrap_95_ci"]
            obs = stats_obj["diff_a_minus_b"]
            assert lo <= obs + 1e-4 and obs <= hi + 1e-4, f"{label}.{metric_key}: {lo} <= {obs} <= {hi}"

        # Exact reproducibility check on mean queue_wait_min diff.
        obs_r, lo_r, hi_r = paired_bootstrap_ci(
            [r["queue_wait_min"] for r in rows_a],
            [r["queue_wait_min"] for r in rows_b],
            n_resamples=5000,
            seed=run_e10.SEED,
            stat="mean",
        )
        got = comp["all_prs"]["queue_wait_min_mean_diff"]
        assert math.isclose(got["diff_a_minus_b"], obs_r, abs_tol=1e-4)
        assert math.isclose(got["bootstrap_95_ci"][0], lo_r, abs_tol=1e-4)
        assert math.isclose(got["bootstrap_95_ci"][1], hi_r, abs_tol=1e-4)
