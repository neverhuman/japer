"""Verification suite for the E-4 Canon-Tuned 30-100B Coder Drop-In Harness.

Verifies:
  - Honest GPU-blocked unrun status manifest and README disclosures
  - Fail-closed license allowlist and rights/receipt filtering
  - Exact SHA-256 and token-shingle Jaccard near-duplicate deduplication
  - Strict repository-family + temporal cutoff split leakage alarms
  - 2x2 factorial Wilson CIs, Newcombe paired differences (D-B, D-C, D-A),
    denominator integrity, null-result reporting, and B-09 stop-rule triggers
  - Exact Chapter 14 Figure 14-6 amortized cost and break-even math
    (15,000 leaves/mo at 3.0-mo life; 25,000 leaves/mo at 1.5-mo life)
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import pytest

_HERE = Path(__file__).resolve().parent
_EXPERIMENTS_DIR = _HERE.parent
for _p in (str(_HERE), str(_EXPERIMENTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from amortized_cost import (  # noqa: E402
    FIG_14_6_VOLUMES,
    AmortizedCostModel,
    effective_variable_cost_per_validated_outcome,
    fig_14_6_illustrative_model,
)
from common.stats import exact_mcnemar_p, newcombe_paired_ci, wilson_ci  # noqa: E402
from curriculum import (  # noqa: E402
    CurriculumRecord,
    SplitLeakageError,
    build_curriculum_mix,
    deduplicate_records,
    filter_by_license,
    validate_family_time_split,
)
from factorial_eval import (  # noqa: E402
    EXPERIMENT_STATUS,
    StopRuleAudit,
    TaskOutcome,
    evaluate_factorial,
    evaluate_factorial_jsonl,
    unrun_status_payload,
)


def _rec(
    record_id: str,
    repo_family: str,
    created_at: str,
    content: str,
    license_spdx: str | None = "Apache-2.0",
    *,
    source_kind: str = "canonical_repo",
    training_grant_cleared: bool = True,
    rights_auditable: bool = True,
    has_verification_receipt: bool = True,
) -> CurriculumRecord:
    return CurriculumRecord(
        record_id=record_id,
        repo_family=repo_family,
        repo_name=f"{repo_family}-svc",
        created_at=created_at,
        content=content,
        license_spdx=license_spdx,
        source_kind=source_kind,
        training_grant_cleared=training_grant_cleared,
        rights_auditable=rights_auditable,
        has_verification_receipt=has_verification_receipt,
    )


def _write_outcomes_jsonl(
    path: Path,
    cell_outcomes: dict[tuple[str, str], list[bool]],
    *,
    invalid_overrides: dict[tuple[str, str, int], dict[str, bool]] | None = None,
) -> Path:
    lines: list[str] = []
    overrides = invalid_overrides or {}
    for (model_arm, code_arm), results in cell_outcomes.items():
        for idx, passed in enumerate(results):
            row: dict[str, object] = {
                "task_id": f"task-{idx:03d}",
                "model_arm": model_arm,
                "code_arm": code_arm,
                "passed": passed,
                "valid_output": True,
                "fault_check_passed": True,
                "repo_family": f"eval-family-{idx % 4}",
                "created_at": "2026-11-10T12:00:00Z",
            }
            if (model_arm, code_arm, idx) in overrides:
                row.update(overrides[(model_arm, code_arm, idx)])
            lines.append(json.dumps(row, sort_keys=True))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# 1. Status & honesty checks
# ---------------------------------------------------------------------------


def test_status_manifest_and_readme_honestly_mark_gpu_blocked():
    assert EXPERIMENT_STATUS == "not_run_gpu_blocked"
    payload = unrun_status_payload()
    assert payload["experiment_id"] == "E-4"
    assert payload["status"] == "not_run_gpu_blocked"
    assert "30-100B" in payload["result"]

    status_doc = json.loads((_HERE / "status.json").read_text(encoding="utf-8"))
    assert status_doc["status"] == "not_run_gpu_blocked"
    assert status_doc["result"] == "Not run (single 24 GB RTX 3090 insufficient for 30-100B training; corpus & allocation open)"

    readme = (_HERE / "README.md").read_text(encoding="utf-8")
    assert "status: not_run_gpu_blocked" in readme
    assert "Result: Not run (single 24 GB RTX 3090 insufficient for 30-100B training; corpus & allocation open)" in readme


# ---------------------------------------------------------------------------
# 2. Curriculum Gate 1: License allowlist & rights filter
# ---------------------------------------------------------------------------


def test_license_filter_accepts_allowlisted_and_rejects_disallowed_or_unknown():
    records = [
        _rec("ok-mit", "fam-a", "2026-08-01T00:00:00Z", "def a(): return 1", "MIT"),
        _rec("ok-apache-lower", "fam-b", "2026-08-02T00:00:00Z", "def b(): return 2", "apache-2.0"),
        _rec("bad-gpl", "fam-c", "2026-08-03T00:00:00Z", "def c(): return 3", "GPL-3.0-only"),
        _rec("bad-agpl", "fam-d", "2026-08-04T00:00:00Z", "def d(): return 4", "AGPL-3.0"),
        _rec("bad-none", "fam-e", "2026-08-05T00:00:00Z", "def e(): return 5", None),
        _rec("bad-unknown", "fam-f", "2026-08-06T00:00:00Z", "def f(): return 6", "NOASSERTION"),
        _rec("bad-blank", "fam-g", "2026-08-07T00:00:00Z", "def g(): return 7", "   "),
    ]
    kept, quarantined = filter_by_license(records)
    assert [r.record_id for r in kept] == ["ok-mit", "ok-apache-lower"]
    reasons = {q.record_id: q.reason for q in quarantined}
    assert reasons["bad-gpl"] == "disallowed_license:GPL-3.0-ONLY"
    assert reasons["bad-agpl"] == "disallowed_license:AGPL-3.0"
    assert reasons["bad-none"] == "unknown_license"
    assert reasons["bad-unknown"] == "unknown_license"
    assert reasons["bad-blank"] == "unknown_license"
    assert all(q.gate == "license_filter" and len(q.content_sha256) == 64 for q in quarantined)


def test_license_filter_fails_closed_on_uncleared_grant_unauditable_or_missing_receipt():
    records = [
        _rec(
            "uncleared-grant",
            "fam-a",
            "2026-08-01T00:00:00Z",
            "def x(): return 1",
            "MIT",
            training_grant_cleared=False,
        ),
        _rec(
            "unauditable-terms",
            "fam-b",
            "2026-08-02T00:00:00Z",
            "def y(): return 2",
            "Apache-2.0",
            rights_auditable=False,
        ),
        _rec(
            "traj-no-receipt",
            "fam-c",
            "2026-08-03T00:00:00Z",
            "def z(): return 3",
            "INTERNAL-CANON-GRANT",
            source_kind="accepted_trajectory",
            has_verification_receipt=False,
        ),
        _rec(
            "traj-with-receipt",
            "fam-d",
            "2026-08-04T00:00:00Z",
            "def w(): return 4",
            "INTERNAL-CANON-GRANT",
            source_kind="accepted_trajectory",
            has_verification_receipt=True,
        ),
    ]
    kept, quarantined = filter_by_license(records, require_receipt=True)
    assert [r.record_id for r in kept] == ["traj-with-receipt"]
    reasons = {q.record_id: q.reason for q in quarantined}
    assert reasons == {
        "uncleared-grant": "uncleared_training_grant",
        "unauditable-terms": "unauditable_rights",
        "traj-no-receipt": "missing_verification_receipt",
    }


# ---------------------------------------------------------------------------
# 3. Curriculum Gate 2: Exact SHA & shingle near-duplicate deduplicator
# ---------------------------------------------------------------------------


def test_deduplicator_removes_exact_sha_duplicates_across_whitespace():
    code_a = "def retry_invoice(event_id, max_attempts=3):\n    for attempt in range(max_attempts):\n        if attempt > 0:\n            return event_id\n    return None\n"
    code_b = "def retry_invoice(event_id, max_attempts=3):   \r\n    for attempt in range(max_attempts):\r\n        if attempt > 0:\r\n            return event_id  \r\n    return None\r\n\r\n"
    records = [
        _rec("r1", "fam-1", "2026-08-01T00:00:00Z", code_a),
        _rec("r2", "fam-2", "2026-08-02T00:00:00Z", code_b),
    ]
    kept, quarantined = deduplicate_records(records)
    assert [r.record_id for r in kept] == ["r1"]
    assert len(quarantined) == 1
    assert quarantined[0].record_id == "r2"
    assert quarantined[0].gate == "dedup_exact"
    assert quarantined[0].reason == "exact_duplicate:r1"


def test_deduplicator_removes_near_duplicate_shingles_and_preserves_distinct():
    base_template = (
        "def process_ledger_event(ledger, event_id, amount_cents, currency, receipt_store):\n"
        "    if receipt_store.exists(event_id):\n"
        "        return receipt_store.get(event_id)\n"
        "    entry = ledger.append(event_id=event_id, amount=amount_cents, currency=currency)\n"
        "    receipt = receipt_store.commit(event_id=event_id, digest=entry.sha256)\n"
        "    return receipt\n"
    )
    near_copy = base_template.replace("amount_cents", "total_cents")
    distinct_impl = (
        "class CircuitBreaker:\n"
        "    def __init__(self, failure_limit: int, cooldown_s: float) -> None:\n"
        "        self.failure_limit = failure_limit\n"
        "        self.cooldown_s = cooldown_s\n"
        "        self.failures = 0\n"
        "    def record_failure(self) -> bool:\n"
        "        self.failures += 1\n"
        "        return self.failures >= self.failure_limit\n"
    )
    records = [
        _rec("orig", "fam-1", "2026-08-01T00:00:00Z", base_template),
        _rec("near", "fam-2", "2026-08-02T00:00:00Z", near_copy),
        _rec("distinct", "fam-3", "2026-08-03T00:00:00Z", distinct_impl),
    ]
    kept, quarantined = deduplicate_records(records, jaccard_threshold=0.75, shingle_size=4)
    assert [r.record_id for r in kept] == ["orig", "distinct"]
    assert len(quarantined) == 1
    assert quarantined[0].record_id == "near"
    assert quarantined[0].gate == "dedup_near"
    assert quarantined[0].reason.startswith("near_duplicate:orig:jaccard=")


# ---------------------------------------------------------------------------
# 4. Curriculum Gate 3: Strict repo-family + temporal cutoff split validator
# ---------------------------------------------------------------------------


def test_split_validator_passes_clean_family_and_time_split():
    train = [
        _rec("t1", "billing-core", "2026-09-15T10:00:00Z", "def sum_tax(x, r): return x * r"),
        _rec("t2", "ledger-sync", "2026-10-01T00:00:00Z", "def hash_entry(a, b): return f'{a}:{b}'"),
    ]
    eval_set = [
        _rec("e1", "export-gateway", "2026-10-01T00:00:01Z", "class QueueWorker:\n    def drain(self): return []"),
        _rec("e2", "webhook-router", "2026-10-12T18:30:00Z", "def route_hook(topic, payload): return (topic, len(payload))"),
    ]
    report = validate_family_time_split(train, eval_set, cutoff_utc="2026-10-01T00:00:00Z")
    assert report.passed is True
    assert report.overlapping_families == ()
    assert report.future_train_records == ()
    assert report.pre_cutoff_eval_records == ()
    assert report.exact_content_leaks == ()
    assert report.near_content_leaks == ()
    assert len(report.split_digest) == 64


def test_split_validator_alarms_on_repo_family_overlap_case_and_git_suffix():
    train = [
        _rec("t1", "Org/Billing-Core.git", "2026-09-10T00:00:00Z", "def f1(): return 101"),
    ]
    eval_set = [
        _rec("e1", "org/billing-core/", "2026-10-10T00:00:00Z", "class EvalOnly:\n    x = 999"),
    ]
    with pytest.raises(SplitLeakageError) as exc_info:
        validate_family_time_split(train, eval_set, cutoff_utc="2026-10-01T00:00:00Z")
    report = exc_info.value.report
    assert report.passed is False
    assert report.overlapping_families == ("org/billing-core",)
    assert any(v.kind == "repo_family_overlap" and v.record_id == "t1" for v in report.violations)


def test_split_validator_alarms_on_future_train_timestamp_leakage():
    train = [
        _rec("t-clean", "fam-a", "2026-09-20T00:00:00Z", "def clean(): return 1"),
        _rec("t-future", "fam-b", "2026-10-02T08:00:00Z", "def future(): return 2"),
    ]
    eval_set = [
        _rec("e1", "fam-eval", "2026-10-15T00:00:00Z", "def eval_fn(): return 3"),
    ]
    with pytest.raises(SplitLeakageError) as exc_info:
        validate_family_time_split(train, eval_set, cutoff_utc="2026-10-01T00:00:00Z")
    report = exc_info.value.report
    assert report.passed is False
    assert report.future_train_records == ("t-future",)
    assert any(v.kind == "train_after_cutoff" and v.record_id == "t-future" for v in report.violations)


def test_split_validator_alarms_on_pre_cutoff_eval_and_naive_timestamps():
    train = [_rec("t1", "fam-a", "2026-09-15T00:00:00Z", "def alpha(): return 1")]
    eval_at_cutoff = [_rec("e-early", "fam-eval", "2026-10-01T00:00:00Z", "def beta(): return 2")]
    with pytest.raises(SplitLeakageError) as exc_info:
        validate_family_time_split(train, eval_at_cutoff, cutoff_utc="2026-10-01T00:00:00Z")
    assert exc_info.value.report.pre_cutoff_eval_records == ("e-early",)
    assert any(v.kind == "eval_before_cutoff" for v in exc_info.value.report.violations)

    eval_naive = [_rec("e-naive", "fam-eval", "2026-10-15T12:00:00", "def gamma(): return 3")]
    with pytest.raises(SplitLeakageError) as exc_naive:
        validate_family_time_split(train, eval_naive, cutoff_utc="2026-10-01T00:00:00Z")
    assert any(v.kind == "invalid_timestamp" and v.record_id == "e-naive" for v in exc_naive.value.report.violations)


def test_split_validator_alarms_on_cross_split_content_copy_leakage():
    shared_body = (
        "def reconcile_export_receipt(batch_id, expected_count, store):\n"
        "    actual = store.count_for_batch(batch_id)\n"
        "    if actual != expected_count:\n"
        "        raise RuntimeError(f'mismatch:{batch_id}:{actual}:{expected_count}')\n"
        "    return store.seal(batch_id)\n"
    )
    train = [_rec("t-copied", "train-only-fam", "2026-09-01T00:00:00Z", shared_body)]
    eval_set = [_rec("e-target", "eval-only-fam", "2026-10-20T00:00:00Z", shared_body)]
    with pytest.raises(SplitLeakageError) as exc_exact:
        validate_family_time_split(train, eval_set, cutoff_utc="2026-10-01T00:00:00Z")
    assert exc_exact.value.report.exact_content_leaks == ("t-copied",)

    # Single-edit copy (~0.85 Jaccard on 4-shingles) must trip the default 0.80 barrier
    near_body = shared_body.replace("mismatch:", "count_mismatch:")
    train_near = [_rec("t-near", "train-only-fam", "2026-09-01T00:00:00Z", near_body)]
    with pytest.raises(SplitLeakageError) as exc_near:
        validate_family_time_split(
            train_near, eval_set, cutoff_utc="2026-10-01T00:00:00Z", near_dup_threshold=0.80, shingle_size=4
        )
    assert exc_near.value.report.near_content_leaks == ("t-near",)
    assert any(v.kind == "content_near_overlap" for v in exc_near.value.report.violations)


def test_build_curriculum_mix_end_to_end_quarantines_and_seals_manifest():
    eval_code = "def sealed_eval_handler(payload):\n    return {'ok': True, 'size': len(payload)}\n"
    candidates = [
        _rec("good-1", "fam-train-1", "2026-09-01T00:00:00Z", "def parse_order(raw): return raw.split(',')", "MIT"),
        _rec("dup-1", "fam-train-2", "2026-09-02T00:00:00Z", "def parse_order(raw): return raw.split(',')", "MIT"),
        _rec("bad-lic", "fam-train-3", "2026-09-03T00:00:00Z", "def bad_lic(): return 0", "GPL-3.0"),
        _rec("leak-fam", "fam-eval-1", "2026-09-04T00:00:00Z", "def sneaky(): return 99", "Apache-2.0"),
        _rec("leak-time", "fam-train-4", "2026-10-05T00:00:00Z", "def post_cut(): return 42", "Apache-2.0"),
        _rec("leak-copy", "fam-train-5", "2026-09-05T00:00:00Z", eval_code, "Apache-2.0"),
    ]
    sealed_eval = [
        _rec("eval-1", "fam-eval-1", "2026-10-10T00:00:00Z", eval_code, "Apache-2.0"),
    ]
    res = build_curriculum_mix(candidates, sealed_eval, cutoff_utc="2026-10-01T00:00:00Z")
    assert [r.record_id for r in res.train_records] == ["good-1"]
    assert res.split_report.passed is True
    assert res.manifest["surviving_train_count"] == 1
    assert res.manifest["quarantined_count"] == 5
    assert res.manifest["rights_audit_complete"] is True
    assert res.manifest["unauditable_license_count"] == 0
    q_ids = {q.record_id for q in res.quarantine}
    assert q_ids == {"dup-1", "bad-lic", "leak-fam", "leak-time", "leak-copy"}


# ---------------------------------------------------------------------------
# 5. 2x2 Factorial Evaluator & B-09 Stop-Rule Checks
# ---------------------------------------------------------------------------


def test_factorial_eval_wilson_cis_and_newcombe_paired_diffs_from_jsonl(tmp_path: Path):
    # n = 20 paired tasks across cells A, B, C, D:
    # A (base x legacy):  8/20 = 0.40
    # B (tuned x legacy): 10/20 = 0.50
    # C (base x canon):   12/20 = 0.60
    # D (tuned x canon):  18/20 = 0.90  (strong positive interaction: (0.30) - (0.10) = +0.20)
    a_seq = [True] * 8 + [False] * 12
    b_seq = [True] * 10 + [False] * 10
    c_seq = [True] * 12 + [False] * 8
    d_seq = [True] * 18 + [False] * 2

    jsonl_path = _write_outcomes_jsonl(
        tmp_path / "e04_outcomes.jsonl",
        {
            ("base", "legacy"): a_seq,
            ("tuned", "legacy"): b_seq,
            ("base", "canon"): c_seq,
            ("tuned", "canon"): d_seq,
        },
    )
    report = evaluate_factorial_jsonl(
        jsonl_path,
        min_effect=0.10,
        require_ci_above_zero=True,
        amortized_cost_d=0.135,
        hosted_baseline_per_leaf=0.18,
    )
    assert report.n_tasks_per_cell == 20
    assert report.decision == "QUALIFY_FOR_SHADOW"
    assert report.beats_all_factorial_cells is True
    assert report.meets_cost_hurdle is True
    assert report.stop_rules.triggered is False

    # Verify exact Wilson 95% CI agreement with common/stats.py
    for cell_key, k in (("A", 8), ("B", 10), ("C", 12), ("D", 18)):
        exp_p, exp_lo, exp_hi = wilson_ci(k, 20)
        got = report.cells[cell_key]
        assert got.validated_count == k and got.total_count == 20
        assert math.isclose(got.pass_rate, exp_p, abs_tol=1e-12)
        assert math.isclose(got.wilson_ci_low, exp_lo, abs_tol=1e-12)
        assert math.isclose(got.wilson_ci_high, exp_hi, abs_tol=1e-12)

    # Verify exact Newcombe paired differences (D - B, D - C, D - A) and McNemar p-values
    # D vs B: a=10, b=8, c=0, d=2 -> diff=+0.40
    db = report.contrasts["D - B"]
    exp_diff_db, exp_lo_db, exp_hi_db = newcombe_paired_ci(10, 8, 0, 2)
    assert math.isclose(db.diff, exp_diff_db, abs_tol=1e-12)
    assert math.isclose(db.newcombe_ci_low, exp_lo_db, abs_tol=1e-12)
    assert math.isclose(db.newcombe_ci_high, exp_hi_db, abs_tol=1e-12)
    assert math.isclose(db.mcnemar_p, exact_mcnemar_p(8, 0), abs_tol=1e-12)
    assert db.newcombe_ci_low > 0.0

    # D vs C: a=12, b=6, c=0, d=2 -> diff=+0.30
    dc = report.contrasts["D - C"]
    exp_diff_dc, exp_lo_dc, exp_hi_dc = newcombe_paired_ci(12, 6, 0, 2)
    assert math.isclose(dc.diff, exp_diff_dc, abs_tol=1e-12)
    assert math.isclose(dc.newcombe_ci_low, exp_lo_dc, abs_tol=1e-12)
    assert math.isclose(dc.newcombe_ci_high, exp_hi_dc, abs_tol=1e-12)
    assert math.isclose(dc.mcnemar_p, exact_mcnemar_p(6, 0), abs_tol=1e-12)
    assert dc.newcombe_ci_low > 0.0

    # D vs A: a=8, b=10, c=0, d=2 -> diff=+0.50
    da = report.contrasts["D - A"]
    exp_diff_da, exp_lo_da, exp_hi_da = newcombe_paired_ci(8, 10, 0, 2)
    assert math.isclose(da.diff, exp_diff_da, abs_tol=1e-12)
    assert math.isclose(da.newcombe_ci_low, exp_lo_da, abs_tol=1e-12)
    assert math.isclose(da.newcombe_ci_high, exp_hi_da, abs_tol=1e-12)
    assert math.isclose(report.interaction_did, 0.20, abs_tol=1e-12)


def test_factorial_eval_keeps_invalid_and_fault_failed_outputs_in_denominator(tmp_path: Path):
    seq = [True] * 10
    jsonl_path = _write_outcomes_jsonl(
        tmp_path / "invalid_test.jsonl",
        {
            ("base", "legacy"): [True] * 5 + [False] * 5,
            ("tuned", "legacy"): [True] * 5 + [False] * 5,
            ("base", "canon"): [True] * 6 + [False] * 4,
            ("tuned", "canon"): seq,
        },
        invalid_overrides={
            ("tuned", "canon", 0): {"valid_output": False},
            ("tuned", "canon", 1): {"fault_check_passed": False},
        },
    )
    report = evaluate_factorial_jsonl(jsonl_path)
    cell_d = report.cells["D"]
    assert cell_d.total_count == 10  # zero silent drops
    assert cell_d.validated_count == 8
    assert cell_d.invalid_or_fault_count == 2
    assert math.isclose(cell_d.pass_rate, 0.80, abs_tol=1e-12)


def test_factorial_eval_reports_null_outcome_when_canon_alone_matches_tuned():
    outcomes = []
    for idx in range(16):
        tid = f"t-{idx:02d}"
        outcomes.extend(
            [
                TaskOutcome(tid, "base", "legacy", idx < 6),
                TaskOutcome(tid, "tuned", "legacy", idx < 7),
                TaskOutcome(tid, "base", "canon", idx < 13),
                TaskOutcome(tid, "tuned", "canon", idx < 13),  # D == C (null tuning effect)
            ]
        )
    report = evaluate_factorial(outcomes)
    assert report.decision == "HOLD_NULL_OR_INSUFFICIENT"
    assert report.beats_all_factorial_cells is False
    assert math.isclose(report.contrasts["D - C"].diff, 0.0, abs_tol=1e-12)


def test_stop_rule_triggers_on_eval_leakage():
    train = [_rec("t1", "shared-fam", "2026-09-01T00:00:00Z", "def x(): return 1")]
    eval_set = [_rec("e1", "shared-fam", "2026-10-05T00:00:00Z", "def y(): return 2")]
    bad_split = validate_family_time_split(
        train, eval_set, cutoff_utc="2026-10-01T00:00:00Z", raise_on_violation=False
    )
    assert bad_split.passed is False

    outcomes = []
    for idx in range(12):
        tid = f"t-{idx:02d}"
        outcomes.extend(
            [
                TaskOutcome(tid, "base", "legacy", idx < 3),
                TaskOutcome(tid, "tuned", "legacy", idx < 4),
                TaskOutcome(tid, "base", "canon", idx < 5),
                TaskOutcome(tid, "tuned", "canon", idx < 11),
            ]
        )
    report = evaluate_factorial(outcomes, audit=StopRuleAudit(split_report=bad_split))
    assert report.decision == "STOP"
    assert report.stop_rules.triggered is True
    assert report.stop_rules.eval_leakage is True
    assert "eval_leakage" in report.stop_rules.triggered_rules


def test_stop_rule_triggers_on_unauditable_license():
    outcomes = []
    for idx in range(10):
        tid = f"t-{idx:02d}"
        outcomes.extend(
            [
                TaskOutcome(tid, "base", "legacy", idx < 2),
                TaskOutcome(tid, "tuned", "legacy", idx < 3),
                TaskOutcome(tid, "base", "canon", idx < 4),
                TaskOutcome(tid, "tuned", "canon", idx < 9),
            ]
        )
    rep_incomplete = evaluate_factorial(outcomes, audit=StopRuleAudit(rights_audit_complete=False))
    assert rep_incomplete.decision == "STOP"
    assert rep_incomplete.stop_rules.unauditable_license is True
    assert "unauditable_license" in rep_incomplete.stop_rules.triggered_rules

    rep_count = evaluate_factorial(outcomes, audit=StopRuleAudit(unauditable_license_count=2))
    assert rep_count.decision == "STOP"
    assert rep_count.stop_rules.unauditable_license is True


def test_stop_rule_triggers_on_retrieval_explained_gain_and_clears_when_genuine():
    # n = 20: C = 10/20 (0.50), D = 18/20 (0.90), tuning gain = +0.40
    # Case 1: retrieval comparator C_ret = 17/20 (0.85) -> explains 0.35 / 0.40 = 87.5% >= 80% -> STOP
    def build_outcomes(ret_passes: int) -> list[TaskOutcome]:
        out: list[TaskOutcome] = []
        for idx in range(20):
            tid = f"t-{idx:02d}"
            out.extend(
                [
                    TaskOutcome(tid, "base", "legacy", idx < 6),
                    TaskOutcome(tid, "tuned", "legacy", idx < 8),
                    TaskOutcome(tid, "base", "canon", idx < 10),
                    TaskOutcome(tid, "tuned", "canon", idx < 18),
                    TaskOutcome(tid, "base_retrieval", "canon", idx < ret_passes),
                ]
            )
        return out

    stopped = evaluate_factorial(build_outcomes(ret_passes=17), audit=StopRuleAudit(retrieval_explain_threshold=0.80))
    assert stopped.decision == "STOP"
    assert stopped.stop_rules.retrieval_explained_gain is True
    assert "retrieval_explained_gain" in stopped.stop_rules.triggered_rules
    assert math.isclose(stopped.stop_rules.retrieval_explained_share or 0.0, 0.875, abs_tol=1e-12)

    # Case 2: retrieval comparator C_ret = 12/20 (0.60) -> explains 0.10 / 0.40 = 25% < 80% -> NOT triggered
    genuine = evaluate_factorial(build_outcomes(ret_passes=12), audit=StopRuleAudit(retrieval_explain_threshold=0.80))
    assert genuine.stop_rules.retrieval_explained_gain is False
    assert genuine.stop_rules.triggered is False
    assert genuine.decision == "QUALIFY_FOR_SHADOW"
    assert math.isclose(genuine.stop_rules.retrieval_explained_share or 0.0, 0.25, abs_tol=1e-12)


# ---------------------------------------------------------------------------
# 6. Amortized Cost & Exact Chapter 14 Figure 14-6 Break-Even Math
# ---------------------------------------------------------------------------


def test_amortized_cost_exact_fig_14_6_breakeven_15k_and_25k():
    m_3mo = AmortizedCostModel(
        fixed_tune_eval_cost=3600.0,
        monthly_hosting_cost=600.0,
        model_lifetime_months=3.0,
        variable_cost_per_leaf=0.06,
        hosted_baseline_per_leaf=0.18,
    )
    m_15mo = AmortizedCostModel(
        fixed_tune_eval_cost=3600.0,
        monthly_hosting_cost=600.0,
        model_lifetime_months=1.5,
        variable_cost_per_leaf=0.06,
        hosted_baseline_per_leaf=0.18,
    )

    assert math.isclose(m_3mo.fixed_monthly_overhead, 1800.0, abs_tol=1e-12)
    assert math.isclose(m_15mo.fixed_monthly_overhead, 3000.0, abs_tol=1e-12)
    assert math.isclose(m_3mo.marginal_savings_per_leaf, 0.12, abs_tol=1e-12)
    assert math.isclose(m_3mo.breakeven_monthly_volume, 15_000.0, abs_tol=1e-12)
    assert math.isclose(m_15mo.breakeven_monthly_volume, 25_000.0, abs_tol=1e-12)
    assert math.isclose(m_15mo.breakeven_monthly_volume - m_3mo.breakeven_monthly_volume, 10_000.0, abs_tol=1e-12)
    assert math.isclose(m_3mo.amortized_cost_per_outcome(15_000), 0.180, abs_tol=1e-12)
    assert math.isclose(m_15mo.amortized_cost_per_outcome(25_000), 0.180, abs_tol=1e-12)
    assert math.isclose(m_3mo.monthly_net_savings(15_000), 0.0, abs_tol=1e-12)
    assert math.isclose(m_15mo.monthly_net_savings(25_000), 0.0, abs_tol=1e-12)


def test_amortized_cost_exact_fig_14_6_table_points_and_top_crossings():
    m_3mo = fig_14_6_illustrative_model(3.0)
    m_15mo = fig_14_6_illustrative_model(1.5)

    expected_3mo = [0.420, 0.240, 0.180, 0.150, 0.132, 0.120, 0.105]
    expected_15mo = [0.660, 0.360, 0.260, 0.210, 0.180, 0.160, 0.135]

    for vol, exp3, exp15 in zip(FIG_14_6_VOLUMES, expected_3mo, expected_15mo):
        assert math.isclose(m_3mo.amortized_cost_per_outcome(vol), exp3, abs_tol=1e-12)
        assert math.isclose(m_15mo.amortized_cost_per_outcome(vol), exp15, abs_tol=1e-12)

    # Exact Figure 14-6 top-border ($0.50) crossings: 45/11 k (~4.09k) and 75/11 k (~6.82k)
    assert math.isclose(m_3mo.volume_for_target_unit_cost(0.50), 45_000.0 / 11.0, abs_tol=1e-9)
    assert math.isclose(m_15mo.volume_for_target_unit_cost(0.50), 75_000.0 / 11.0, abs_tol=1e-9)

    # Sign flip of monthly net savings across break-even
    assert m_3mo.monthly_net_savings(10_000) < 0.0 and not m_3mo.beats_hosted_at(10_000)
    assert m_3mo.monthly_net_savings(20_000) > 0.0 and m_3mo.beats_hosted_at(20_000)
    assert math.isclose(m_3mo.monthly_net_savings(40_000), (0.18 - 0.105) * 40_000, abs_tol=1e-9)


def test_amortized_cost_edge_cases_and_pass_rate_adjustment():
    # No marginal savings -> never breaks even
    no_margin = AmortizedCostModel(
        fixed_tune_eval_cost=3600.0,
        monthly_hosting_cost=600.0,
        model_lifetime_months=3.0,
        variable_cost_per_leaf=0.20,
        hosted_baseline_per_leaf=0.18,
    )
    assert math.isinf(no_margin.breakeven_monthly_volume)
    assert no_margin.to_summary_dict()["breaks_even"] is False
    assert no_margin.to_summary_dict()["breakeven_monthly_volume"] is None

    # Pass-rate adjustment: 75% first-pass at $0.03 + 25% escalated at $0.18 (100% rescue) -> $0.075/validated
    eff = effective_variable_cost_per_validated_outcome(
        attempt_variable_cost=0.03,
        first_pass_rate=0.75,
        escalation_cost=0.18,
        escalation_success_rate=1.0,
    )
    assert math.isclose(eff, 0.075, abs_tol=1e-12)

    with pytest.raises(ValueError):
        AmortizedCostModel(3600.0, 600.0, 0.0, 0.06, 0.18)
    with pytest.raises(ValueError):
        fig_14_6_illustrative_model(3.0).amortized_cost_per_outcome(0)


def test_cli_entrypoints_smoke(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    import amortized_cost as ac_mod
    import curriculum as cur_mod
    import factorial_eval as fe_mod

    # 1. factorial_eval --status
    assert fe_mod.main(["--status"]) == 0
    status_out = json.loads(capsys.readouterr().out)
    assert status_out["status"] == "not_run_gpu_blocked"

    # 2. amortized_cost CLI for 1.5-mo life -> 25,000 break-even
    assert ac_mod.main(["--model-lifetime-months", "1.5"]) == 0
    cost_out = json.loads(capsys.readouterr().out)
    assert math.isclose(cost_out["breakeven_monthly_volume"], 25_000.0, abs_tol=1e-12)

    # 3. curriculum CLI strict split check on clean JSONL
    train_p = tmp_path / "train.jsonl"
    eval_p = tmp_path / "eval.jsonl"
    train_p.write_text(
        json.dumps(_rec("t1", "fam-a", "2026-09-01T00:00:00Z", "def f(x): return x + 1").to_dict()) + "\n",
        encoding="utf-8",
    )
    eval_p.write_text(
        json.dumps(_rec("e1", "fam-b", "2026-10-15T00:00:00Z", "class Handler:\n    pass").to_dict()) + "\n",
        encoding="utf-8",
    )
    assert (
        cur_mod.main(
            [
                "--train-jsonl",
                str(train_p),
                "--eval-jsonl",
                str(eval_p),
                "--cutoff-utc",
                "2026-10-01T00:00:00Z",
                "--strict-no-quarantine",
            ]
        )
        == 0
    )
    split_out = json.loads(capsys.readouterr().out)
    assert split_out["passed"] is True

