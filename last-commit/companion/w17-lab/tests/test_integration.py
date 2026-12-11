"""Tests for integration/ package: D1 release digest and 14-night observation window."""

from __future__ import annotations

import pytest

from integration import (
    NightlyCycleObservation,
    ObservationState,
    ObservationWindow,
    ReleaseActivationError,
    ReleaseRecord,
    compute_release_digest,
    hash_bytes,
)
from verification.merge_witness import WitnessDecision

ART_A = hash_bytes(b"service-wheel-v1")
CFG_1 = hash_bytes(b"timeout_ms=200\n")
CFG_2 = hash_bytes(b"timeout_ms=2000\n")
PRIOR_D0 = hash_bytes(b"prior-good-release-d0")


def test_release_digest_binds_artifact_and_config_never_artifact_alone() -> None:
    d1_cfg1 = compute_release_digest(ART_A, CFG_1)
    d1_cfg2 = compute_release_digest(ART_A, CFG_2)
    assert d1_cfg1.startswith("sha256:")
    assert d1_cfg1 != ART_A
    assert d1_cfg1 != CFG_1
    assert d1_cfg1 != d1_cfg2  # Config-only edit produces a distinct deployed digest!


def test_release_digest_rejects_bare_artifact_empty_config_and_floating_tags() -> None:
    with pytest.raises(ReleaseActivationError):
        compute_release_digest(ART_A, "")
    with pytest.raises(ReleaseActivationError):
        compute_release_digest("latest", CFG_1)
    with pytest.raises(ReleaseActivationError):
        compute_release_digest(ART_A, "latest")
    with pytest.raises(ReleaseActivationError):
        compute_release_digest("not-a-sha256", CFG_1)


def test_release_record_activation_enforces_pass_witness_approver_and_rehearsal() -> None:
    rec = ReleaseRecord.activate(
        release_id="rel-w17-1",
        contract_id="W-17",
        change_id="chg-w17-1",
        base_revision="rev-base",
        candidate_revision="rev-head",
        merge_witness_id="wit-1",
        witness_decision=WitnessDecision.PASS,
        approver_identity="release_operator",
        artifact_digest=ART_A,
        config_digest=CFG_1,
        prior_release_digest=PRIOR_D0,
        rollback_rehearsal_receipt_id="rcp-rollback-1",
        rollout_plan="canary-10pct",
        activated_at_utc="2026-07-15T10:20:00Z",
    )
    assert rec.release_digest == compute_release_digest(ART_A, CFG_1)

    with pytest.raises(ReleaseActivationError):
        ReleaseRecord.activate(
            release_id="rel-bad",
            contract_id="W-17",
            change_id="chg-1",
            base_revision="rev-base",
            candidate_revision="rev-head",
            merge_witness_id="wit-2",
            witness_decision=WitnessDecision.BLOCK,
            approver_identity="release_operator",
            artifact_digest=ART_A,
            config_digest=CFG_1,
            prior_release_digest=PRIOR_D0,
            rollback_rehearsal_receipt_id="rcp-rollback-1",
            rollout_plan="canary-10pct",
            activated_at_utc="2026-07-15T10:20:00Z",
        )

    with pytest.raises(ReleaseActivationError):
        ReleaseRecord.activate(
            release_id="rel-no-approver",
            contract_id="W-17",
            change_id="chg-1",
            base_revision="rev-base",
            candidate_revision="rev-head",
            merge_witness_id="wit-1",
            witness_decision=WitnessDecision.PASS,
            approver_identity="",
            artifact_digest=ART_A,
            config_digest=CFG_1,
            prior_release_digest=PRIOR_D0,
            rollback_rehearsal_receipt_id="rcp-rollback-1",
            rollout_plan="canary-10pct",
            activated_at_utc="2026-07-15T10:20:00Z",
        )


def test_observation_window_stays_pending_until_14_nights_and_complete_attribution() -> None:
    d1 = compute_release_digest(ART_A, CFG_1)
    win = ObservationWindow(
        release_digest=d1,
        prior_release_digest=PRIOR_D0,
        rollback_rehearsal_receipt_id="rcp-rollback-1",
        required_nights=14,
        attribution_threshold=0.95,
    )

    for night in range(1, 14):
        state = win.record_night(
            NightlyCycleObservation(
                night_index=night,
                service_date=f"2026-07-{14 + night:02d}",
                attributed_events=100,
                total_events=100,
            )
        )
        assert state == ObservationState.PENDING

    # Night 14 arrives, but attribution completeness is still below 0.95 -> MUST stay PENDING!
    state_14_incomplete = win.record_night(
        NightlyCycleObservation(
            night_index=14,
            service_date="2026-07-28",
            attributed_events=10,
            total_events=200,
        )
    )
    assert win.nights_elapsed == 14
    assert state_14_incomplete == ObservationState.PENDING
    assert win.pending_reason is not None and "attribution_incomplete" in win.pending_reason

    # Once delayed attribution arrives and completeness >= 0.95 -> VALIDATED!
    final_state = win.update_attribution(night_index=14, attributed_events=200)
    assert final_state == ObservationState.VALIDATED
    assert win.attribution_completeness == 1.0


def test_observation_window_holds_on_invariant_breach_and_executes_one_step_rollback_to_d0() -> None:
    d1 = compute_release_digest(ART_A, CFG_1)
    win = ObservationWindow(
        release_digest=d1,
        prior_release_digest=PRIOR_D0,
        rollback_rehearsal_receipt_id="rcp-rollback-drill-42",
    )
    win.record_night(
        NightlyCycleObservation(night_index=1, service_date="2026-07-15", attributed_events=50, total_events=50)
    )
    state = win.record_night(
        NightlyCycleObservation(
            night_index=2,
            service_date="2026-07-16",
            attributed_events=50,
            total_events=50,
            invariant_breaches=1,
        )
    )
    assert state == ObservationState.HELD
    assert win.hold_reason is not None

    # One-step rehearsed rollback back to D0 without a second merge, preserving ledger records.
    rb = win.execute_rollback(
        operator_id="unfamiliar_oncall_operator",
        reason="Duplicate warning guardrail tripped on night 2.",
        executed_at_utc="2026-07-16T06:12:00Z",
    )
    assert win.state == ObservationState.ROLLED_BACK
    assert win.active_digest == PRIOR_D0
    assert rb.from_digest == d1
    assert rb.to_digest == PRIOR_D0
    assert rb.requires_second_merge is False
    assert rb.preserved_ledger_for_reconciliation is True
    assert rb.rehearsal_receipt_id == "rcp-rollback-drill-42"
