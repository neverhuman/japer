"""Comprehensive pytest suite for the E-6 Voice Paired-Power & Acoustic Waterfall Harness.

Verifies both valid synthetic fixtures and intentionally malformed fail-closed
fixtures across E-6a (power_audit.py) and E-6b (six_lane_audit.py), while
enforcing honest `status: not_run_hardware_blocked` reporting.
"""
from __future__ import annotations

import copy
import json
import math
from pathlib import Path
import subprocess
import sys

import pytest

BENCH_DIR = Path(__file__).resolve().parent
EXPERIMENTS_DIR = BENCH_DIR.parent
FIXTURES_DIR = BENCH_DIR / "fixtures"

if str(BENCH_DIR) not in sys.path:
    sys.path.insert(0, str(BENCH_DIR))
if str(EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_DIR))

from common.stats import paired_bootstrap_ci, quantile, sha256_bytes  # noqa: E402
from power_audit import (  # noqa: E402
    HARNESS_STATUS as E6A_STATUS,
    PowerGuardrails,
    audit_power_file,
    audit_power_records,
    load_jsonl_strict as load_e6a_jsonl,
)
from six_lane_audit import (  # noqa: E402
    HARNESS_STATUS as E6B_STATUS,
    SIX_LANES,
    WATERFALL_STAGES,
    WaterfallBudgets,
    audit_six_lane_file,
    audit_six_lane_records,
    build_chained_entries,
    compute_release_digest,
    load_jsonl_strict as load_e6b_jsonl,
)


# ---------------------------------------------------------------------------
# E-6a: Paired Whole-Device Power Validation Tests
# ---------------------------------------------------------------------------


def test_e6a_valid_fixture_passes_and_marks_hardware_blocked():
    report = audit_power_file(
        FIXTURES_DIR / "e6a_valid_paired_wall_meter.jsonl",
        n_resamples=1000,
    )
    assert report.valid is True
    assert report.status == "not_run_hardware_blocked"
    assert E6A_STATUS == "not_run_hardware_blocked"
    assert report.evidence_class == "synthetic_fixture"
    assert report.live_and_final_separated is True
    assert report.n_records == 22
    assert report.n_valid_pairs == 22
    assert report.errors == []
    assert len(report.strata) == 4

    by_key = {(s.pass_mode, s.duty_cycle): s for s in report.strata}
    assert set(by_key.keys()) == {
        ("live", "silence"),
        ("live", "sparse_speech"),
        ("live", "dense_speech"),
        ("final", "sparse_speech"),
    }

    # Every synthetic stratum MUST carry hardware_backed=False.
    assert all(not s.hardware_backed for s in report.strata)

    # Silence meets T-08 half-power bar with guardrails passing.
    sil = by_key[("live", "silence")]
    assert sil.guardrails_passed is True
    assert sil.power_ratio_ci.ci_upper <= 0.50
    assert sil.energy_win_admitted is True
    assert sil.verdict == "ADMITTED_POWER_WIN"

    # Sparse speech saves power but does not meet 0.50x target.
    sparse = by_key[("live", "sparse_speech")]
    assert sparse.guardrails_passed is True
    assert sparse.statistically_lower_power is True
    assert sparse.meets_t08_half_power_target is False
    assert sparse.energy_win_admitted is False
    assert sparse.verdict == "PARTIAL_REDUCTION_BELOW_T08_TARGET"

    # Dense speech and final pass honestly report higher-power regressions identically.
    dense = by_key[("live", "dense_speech")]
    assert dense.verdict == "REGRESSION_HIGHER_POWER"
    assert dense.energy_win_admitted is False

    final_s = by_key[("final", "sparse_speech")]
    assert final_s.verdict == "REGRESSION_HIGHER_POWER"
    assert final_s.energy_win_admitted is False
    # Final pass ran at 15x RTF: verify J/audio_s (~0.72) is strictly separated from Watts (~10.8 W).
    assert final_s.candidate_power_w_median > 10.0
    assert final_s.candidate_energy_j_per_audio_s_median < 1.0


def test_e6a_rejects_cpu_energy_as_wall_plug_fixture():
    report = audit_power_file(FIXTURES_DIR / "e6a_invalid_cpu_as_wall_plug.jsonl", n_resamples=200)
    assert report.valid is False
    assert report.status == "invalid_rejected"
    assert report.strata == []
    codes = {e.code for e in report.errors}
    assert "CPU_AS_WALL_PLUG_MISREPRESENTATION" in codes
    assert len([e for e in report.errors if e.code == "CPU_AS_WALL_PLUG_MISREPRESENTATION"]) >= 2


def test_e6a_rejects_joules_per_audio_second_mixed_with_watts_fixture():
    report = audit_power_file(FIXTURES_DIR / "e6a_invalid_unit_mix.jsonl", n_resamples=200)
    assert report.valid is False
    assert report.status == "invalid_rejected"
    codes = {e.code for e in report.errors}
    assert "MIXED_ENERGY_POWER_UNITS" in codes
    assert "JOULES_WATTS_DIMENSIONAL_MISMATCH" in codes


def test_e6a_guardrails_block_energy_win_on_accuracy_wake_and_latency_breach():
    report = audit_power_file(FIXTURES_DIR / "e6a_guardrail_breach.jsonl", n_resamples=500)
    assert report.valid is True
    assert report.status == "not_run_hardware_blocked"
    assert len(report.strata) == 1
    s = report.strata[0]
    # Huge power win (~0.42x), yet guardrails MUST block admission!
    assert s.power_ratio_ci.ci_upper < 0.50
    assert s.meets_t08_half_power_target is True
    assert s.guardrails_passed is False
    assert s.energy_win_admitted is False
    assert s.verdict == "REJECTED_GUARDRAIL_BREACH"
    joined = " ".join(s.guardrail_failures)
    assert "wer_delta_pp" in joined
    assert "wake_miss_rate" in joined
    assert "candidate_p95_latency_ms" in joined
    assert "wake_latency_p95_ms" in joined


@pytest.mark.parametrize(
    "field_to_break,mutator,expected_code",
    [
        ("device_id", lambda r: r["comparator"].__setitem__("device_id", "other-rig-m4"), "MISMATCHED_DEVICE"),
        ("pass_mode", lambda r: r["comparator"].__setitem__("pass_mode", "final"), "MIXED_LIVE_FINAL_PASS"),
        ("comparator_id", lambda r: r["controls"].__setitem__("comparator_id", "wrong-baseline"), "MISMATCHED_COMPARATOR"),
        ("duty_cycle", lambda r: r["comparator"].__setitem__("duty_cycle", "dense_speech"), "MISMATCHED_DUTY_CYCLE"),
        ("thermal_state", lambda r: r["comparator"].__setitem__("thermal_state", "cold_boot_18c"), "MISMATCHED_THERMAL_STATE"),
        ("elapsed_audio_s", lambda r: r["comparator"].__setitem__("elapsed_audio_s", 45.0), "UNEQUAL_ELAPSED_AUDIO"),
        ("thermal_drift", lambda r: r["comparator"].__setitem__("soc_temp_start_c", 58.0), "THERMAL_DRIFT_EXCEEDED"),
    ],
)
def test_e6a_rejects_mismatched_pinned_controls(field_to_break, mutator, expected_code):
    rows = load_e6a_jsonl(FIXTURES_DIR / "e6a_valid_paired_wall_meter.jsonl")[:2]
    broken = copy.deepcopy(rows)
    mutator(broken[0])
    report = audit_power_records(broken, n_resamples=200)
    assert report.valid is False
    assert expected_code in {e.code for e in report.errors}, f"Expected {expected_code} for {field_to_break}"


def test_e6a_honest_process_cpu_log_still_blocked_from_e6a_wall_gate():
    rows = load_e6a_jsonl(FIXTURES_DIR / "e6a_valid_paired_wall_meter.jsonl")[:2]
    sub = copy.deepcopy(rows)
    for r in sub:
        r["claimed_scope"] = "process_cpu_only"
        r["candidate"]["measurement_boundary"] = "process_cpu_energy"
        r["comparator"]["measurement_boundary"] = "process_cpu_energy"
    # Default E-6a wall-meter gate MUST fail closed.
    strict_report = audit_power_records(sub, require_whole_device=True, n_resamples=200)
    assert strict_report.valid is False
    assert "WHOLE_DEVICE_METER_REQUIRED" in {e.code for e in strict_report.errors}

    # Explicit opt-in sub-device inspection succeeds cleanly while preserving boundary tag.
    relaxed = audit_power_records(sub, require_whole_device=False, n_resamples=200)
    assert relaxed.valid is True
    assert relaxed.strata[0].measurement_boundary == "process_cpu_energy"
    assert relaxed.strata[0].hardware_backed is False


def test_e6a_rejects_non_finite_or_negative_metrics_and_duplicate_pairs():
    rows = load_e6a_jsonl(FIXTURES_DIR / "e6a_valid_paired_wall_meter.jsonl")[:2]
    bad = copy.deepcopy(rows)
    bad[0]["candidate"]["wer_pct"] = float("nan")
    bad[1]["pair_id"] = bad[0]["pair_id"]
    bad[1]["comparator"]["p95_latency_ms"] = 10.0  # lower than median_latency_ms -> inversion
    report = audit_power_records(bad, n_resamples=200)
    assert report.valid is False
    codes = {e.code for e in report.errors}
    assert "INVALID_NUMERIC_METRIC" in codes
    assert "DUPLICATE_PAIR_ID" in codes
    assert "LATENCY_QUANTILE_INVERSION" in codes


def test_e6a_paired_bootstrap_matches_common_stats_deterministically():
    rows = [
        r for r in load_e6a_jsonl(FIXTURES_DIR / "e6a_valid_paired_wall_meter.jsonl")
        if r["controls"]["pass_mode"] == "live" and r["controls"]["duty_cycle"] == "silence"
    ]
    r1 = audit_power_records(rows, n_resamples=2000, seed=20261211)
    r2 = audit_power_records(rows, n_resamples=2000, seed=20261211)
    assert r1 == r2

    cand_w = [r["candidate"]["avg_power_w"] for r in rows]
    comp_w = [r["comparator"]["avg_power_w"] for r in rows]
    expected_obs, expected_lo, expected_hi = paired_bootstrap_ci(
        cand_w, comp_w, n_resamples=2000, seed=20261211, stat="mean"
    )
    ci = r1.strata[0].power_w_diff_mean_ci
    assert math.isclose(ci.estimate, expected_obs, rel_tol=1e-12)
    assert math.isclose(ci.ci_lower, expected_lo, rel_tol=1e-12)
    assert math.isclose(ci.ci_upper, expected_hi, rel_tol=1e-12)


# ---------------------------------------------------------------------------
# E-6b: Hash-Chained Six-Lane Causal Record & Acoustic Waterfall Tests
# ---------------------------------------------------------------------------


def test_e6b_valid_barge_in_fixture_passes_hash_chain_split_and_waterfall():
    report = audit_six_lane_file(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")
    assert report.valid is True
    assert report.status == "not_run_hardware_blocked"
    assert E6B_STATUS == "not_run_hardware_blocked"
    assert report.evidence_class == "synthetic_fixture"
    assert report.hardware_loopback_verified is False
    assert report.hash_chain_valid is True
    assert report.live_and_final_separated is True
    assert report.all_release_digests_valid is True
    assert report.zero_queue_mutations is True
    assert report.n_turns == 4
    assert report.n_interrupted_turns == 2
    assert report.action_correct_count == 4
    assert report.action_total_count == 4
    assert report.budgets_passed is True
    assert report.errors == []

    # Every turn has all 6 canonical lanes and interrupted turns split spoken vs. unspoken.
    for turn in report.turns:
        assert set(turn.lanes_present) == set(SIX_LANES)
        assert turn.all_six_lanes_present is True
        assert turn.queue_mutated is False
        if turn.interrupted:
            assert turn.spoken_delivered and turn.unspoken_canceled
            assert turn.barge_in_cutoff_ms is not None and turn.barge_in_cutoff_ms > 0
        else:
            assert turn.unspoken_canceled == ""

    # All 7 waterfall stages present + E2E p95 strictly computed from turns (not sum of stage p95s!).
    assert set(report.stage_waterfall_ms.keys()) == set(WATERFALL_STAGES)
    assert report.e2e_waterfall_ms is not None
    assert report.naive_sum_of_stage_p95_ms is not None
    assert report.e2e_waterfall_ms.p95_ms < report.naive_sum_of_stage_p95_ms
    assert report.barge_in_cutoff_ms is not None and report.barge_in_cutoff_ms.n == 2
    assert report.final_asr_pass_ms is not None and report.final_asr_pass_ms.n == 4


def test_e6b_rejects_software_timestamp_as_acoustic_evidence_fixture():
    report = audit_six_lane_file(FIXTURES_DIR / "e6b_invalid_software_as_acoustic.jsonl")
    assert report.valid is False
    assert report.status == "invalid_rejected"
    codes = {e.code for e in report.errors}
    assert "SOFTWARE_TIMESTAMP_AS_ACOUSTIC_EVIDENCE" in codes
    assert "SIMULATED_ECHO_AS_ACOUSTIC_EVIDENCE" in codes


def test_e6b_rejects_unsplit_barge_in_and_binary_only_release_digest_fixture():
    report = audit_six_lane_file(FIXTURES_DIR / "e6b_invalid_unsplit_barge_in.jsonl")
    assert report.valid is False
    assert report.status == "invalid_rejected"
    codes = {e.code for e in report.errors}
    assert "MISSING_BARGE_IN_SAID_SPLIT" in codes
    assert "BINARY_ONLY_RELEASE_DIGEST" in codes


def test_e6b_rejects_tampered_hash_chain_broken_prev_hash_and_seq_gap():
    entries = load_e6b_jsonl(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")

    # 1. Tamper a payload field without recomputing hashes.
    tampered = copy.deepcopy(entries)
    tampered[0]["transcript"] = "Tampered spoken order after recording."
    r_tamper = audit_six_lane_records(tampered)
    assert r_tamper.valid is False
    assert r_tamper.hash_chain_valid is False
    assert "HASH_TAMPER_DETECTED" in {e.code for e in r_tamper.errors}

    # 2. Delete a middle entry -> breaks both seq continuity and prev_hash linkage.
    deleted = copy.deepcopy(entries)
    del deleted[3]
    r_del = audit_six_lane_records(deleted)
    assert r_del.valid is False
    assert r_del.hash_chain_valid is False
    codes = {e.code for e in r_del.errors}
    assert "SEQUENCE_GAP" in codes
    assert "HASH_CHAIN_BROKEN" in codes


def test_e6b_rejects_unspoken_canceled_leak_and_mismatched_split_text():
    entries = load_e6b_jsonl(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")
    raw = [{k: v for k, v in e.items() if k not in ("seq", "prev_hash", "entry_hash")} for e in entries]

    # Mutate turn-01 downstream `known` to falsely reference canceled unspoken words,
    # and corrupt `full_planned_text` on `said`.
    for e in raw:
        if e["turn_id"] == "turn-01" and e["lane"] == "said":
            e["full_planned_text"] = "Completely unrelated planned response."
        if e["turn_id"] == "turn-01" and e["lane"] == "known" and "referenced_delivered_text" in e:
            e["referenced_delivered_text"] = (
                "export attempt, deadline revision, and subscribed recipient without touching the queue."
            )

    rechained = build_chained_entries(raw)
    report = audit_six_lane_records(rechained)
    assert report.valid is False
    codes = {e.code for e in report.errors}
    assert "BARGE_IN_TEXT_MISMATCH" in codes
    assert "UNSPOKEN_CANCELED_LEAKED_TO_CONTEXT" in codes


def test_e6b_rejects_conflated_live_and_final_pass_timestamps():
    entries = load_e6b_jsonl(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")
    raw = [{k: v for k, v in e.items() if k not in ("seq", "prev_hash", "entry_hash")} for e in entries]

    # Conflate final_asr_ms into a live heard entry AND set waterfall source to 'final'.
    raw[0]["final_asr_ms"] = 400.0
    for e in raw:
        if e["turn_id"] == "turn-01" and e.get("event_type") == "turn_waterfall":
            e["streaming_asr_pass_source"] = "final"
        if e["turn_id"] == "turn-02" and e["lane"] == "heard" and e.get("asr_pass") == "final":
            e["final_asr_ms"] = 12.0  # earlier than live_asr_first_ms (70.0)

    report = audit_six_lane_records(build_chained_entries(raw))
    assert report.valid is False
    assert report.live_and_final_separated is False
    codes = {e.code for e in report.errors}
    assert "CONFLATED_LIVE_FINAL_PASS" in codes
    assert "FINAL_PASS_CONFLATED_AS_LIVE" in codes
    assert "FINAL_BEFORE_LIVE_ASR" in codes


def test_e6b_rejects_release_digest_join_mismatch_between_meta_and_did():
    entries = load_e6b_jsonl(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")
    raw = [{k: v for k, v in e.items() if k not in ("seq", "prev_hash", "entry_hash")} for e in entries]

    other_rd = compute_release_digest(
        sha256_bytes(b"different-artifact"), sha256_bytes(b"different-config")
    )
    for e in raw:
        if e["turn_id"] == "turn-01" and e["lane"] == "did":
            e["release_digest"] = other_rd

    report = audit_six_lane_records(build_chained_entries(raw))
    assert report.valid is False
    assert report.all_release_digests_valid is False
    assert "RELEASE_DIGEST_JOIN_MISMATCH" in {e.code for e in report.errors}


def test_e6b_rejects_queue_mutation_and_policy_bypass_on_read_only_scenario():
    entries = load_e6b_jsonl(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")
    raw = [{k: v for k, v in e.items() if k not in ("seq", "prev_hash", "entry_hash")} for e in entries]

    for e in raw:
        if e["turn_id"] == "turn-01" and e["lane"] == "did":
            e["queue_mutated"] = True
            e["read_only"] = False
        if e["turn_id"] == "turn-02" and e["lane"] == "did":
            e["policy_gate_verdict"] = "denied"
            e["lifecycle_state"] = "completed"

    report = audit_six_lane_records(build_chained_entries(raw))
    assert report.valid is False
    assert report.zero_queue_mutations is False
    codes = {e.code for e in report.errors}
    assert "READ_ONLY_QUEUE_MUTATION" in codes
    assert "UNAUTHORIZED_WRITE_DISPATCH" in codes
    assert "POLICY_GATE_BYPASS" in codes


def test_e6b_waterfall_quantiles_exact_and_budget_breach_flagged():
    entries = load_e6b_jsonl(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")
    tight_budgets = WaterfallBudgets(max_e2e_p50_ms=300.0, max_e2e_p95_ms=380.0, max_barge_in_cutoff_p95_ms=100.0)
    report = audit_six_lane_records(entries, budgets=tight_budgets)
    assert report.valid is True
    assert report.budgets_passed is False
    assert len(report.budget_failures) == 3

    # Exact verification against experiments/common/stats.py::quantile.
    e2e_expected = [362.0, 374.0, 410.0, 358.0]
    assert math.isclose(report.e2e_waterfall_ms.p50_ms, quantile(e2e_expected, 0.50), rel_tol=1e-12)
    assert math.isclose(report.e2e_waterfall_ms.p95_ms, quantile(e2e_expected, 0.95), rel_tol=1e-12)
    cutoff_expected = [115.0, 140.0]
    assert math.isclose(report.barge_in_cutoff_ms.p50_ms, quantile(cutoff_expected, 0.50), rel_tol=1e-12)
    assert math.isclose(report.barge_in_cutoff_ms.p95_ms, quantile(cutoff_expected, 0.95), rel_tol=1e-12)


def test_e6b_synthetic_fixture_cannot_claim_acoustic_evidence():
    entries = load_e6b_jsonl(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")
    raw = [{k: v for k, v in e.items() if k not in ("seq", "prev_hash", "entry_hash")} for e in entries]
    raw[0]["claims_acoustic_evidence"] = True  # synthetic_fixture is still True!
    report = audit_six_lane_records(build_chained_entries(raw))
    assert report.valid is False
    assert "SYNTHETIC_FIXTURE_CLAIMS_ACOUSTIC_EVIDENCE" in {e.code for e in report.errors}


def test_drop_in_hardware_capture_transitions_from_hardware_blocked_to_validated():
    # E-6a: real non-synthetic wall-meter capture transitions cleanly to hardware_log_validated.
    rows_a = copy.deepcopy(load_e6a_jsonl(FIXTURES_DIR / "e6a_valid_paired_wall_meter.jsonl")[:6])
    for r in rows_a:
        r["synthetic_fixture"] = False
    rep_a = audit_power_records(rows_a, n_resamples=500)
    assert rep_a.valid is True
    assert rep_a.status == "hardware_log_validated"
    assert rep_a.evidence_class == "hardware_meter_capture"
    assert rep_a.strata[0].hardware_backed is True

    # E-6b: real non-synthetic physical loopback capture passes --require-hardware-loopback.
    entries_b = load_e6b_jsonl(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl")
    raw_b = [{k: v for k, v in e.items() if k not in ("seq", "prev_hash", "entry_hash")} for e in entries_b]
    for e in raw_b:
        e["synthetic_fixture"] = False
        e["claims_acoustic_evidence"] = True
    rep_b = audit_six_lane_records(build_chained_entries(raw_b), require_hardware_loopback=True)
    assert rep_b.valid is True
    assert rep_b.status == "hardware_loopback_validated"
    assert rep_b.evidence_class == "hardware_loopback_capture"
    assert rep_b.hardware_loopback_verified is True


def test_cli_entrypoints_exit_codes_and_hardware_blocked_status():
    # Valid E-6a synthetic fixture -> exit 0, status=not_run_hardware_blocked.
    p_ok = subprocess.run(
        [
            sys.executable,
            str(BENCH_DIR / "power_audit.py"),
            str(FIXTURES_DIR / "e6a_valid_paired_wall_meter.jsonl"),
            "--resamples",
            "200",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert p_ok.returncode == 0, p_ok.stderr
    data_a = json.loads(p_ok.stdout)
    assert data_a["valid"] is True
    assert data_a["status"] == "not_run_hardware_blocked"

    # Malformed E-6a CPU-as-wall-plug fixture -> fail-closed exit 1.
    p_bad = subprocess.run(
        [
            sys.executable,
            str(BENCH_DIR / "power_audit.py"),
            str(FIXTURES_DIR / "e6a_invalid_cpu_as_wall_plug.jsonl"),
            "--resamples",
            "200",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert p_bad.returncode == 1
    assert json.loads(p_bad.stdout)["valid"] is False

    # Valid E-6b synthetic fixture -> exit 0, status=not_run_hardware_blocked.
    s_ok = subprocess.run(
        [
            sys.executable,
            str(BENCH_DIR / "six_lane_audit.py"),
            str(FIXTURES_DIR / "e6b_valid_barge_in_traces.jsonl"),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert s_ok.returncode == 0, s_ok.stderr
    data_b = json.loads(s_ok.stdout)
    assert data_b["valid"] is True
    assert data_b["status"] == "not_run_hardware_blocked"

    # Malformed E-6b software-clock-as-acoustic fixture -> fail-closed exit 1.
    s_bad = subprocess.run(
        [
            sys.executable,
            str(BENCH_DIR / "six_lane_audit.py"),
            str(FIXTURES_DIR / "e6b_invalid_software_as_acoustic.jsonl"),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert s_bad.returncode == 1
    assert json.loads(s_bad.stdout)["valid"] is False
