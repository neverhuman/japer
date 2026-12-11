"""Tests for verification/ package: 4-field receipts, 5-value merge witness, seeded-fault gate."""

from __future__ import annotations

import pytest

from verification import (
    BOUND_FIELDS,
    InvalidWitnessDecisionError,
    WitnessDecision,
    evaluate_merge_witness,
    issue_receipt,
    parse_decision,
    run_seeded_fault_gate,
    verify_receipt,
)

SIGNING_KEY = b"isolated-verifier-hmac-key-w17"
CHECK_DIGEST = "sha256:" + "a1" * 32
RESULT_HASH = "sha256:" + "b2" * 32
REVISION = "rev-9942a8b1"


def _make_valid_receipt(result: str = "pass", check_id: str = "protected-oracle-w17"):
    return issue_receipt(
        receipt_id="rcp-w17-001",
        check_id=check_id,
        check_digest=CHECK_DIGEST,
        revision=REVISION,
        executed_cases=8,
        result=result,
        result_hash=RESULT_HASH,
        verifier_id="isolated-verifier-w17",
        recorded_at_utc="2026-07-15T10:15:00Z",
        signing_key=SIGNING_KEY,
    )


def test_receipt_valid_4_field_binding_passes() -> None:
    receipt = _make_valid_receipt()
    ver = verify_receipt(
        receipt,
        signing_key=SIGNING_KEY,
        expected_check_digest=CHECK_DIGEST,
        expected_revision=REVISION,
        expected_verifier_id="isolated-verifier-w17",
    )
    assert ver.valid is True
    assert ver.reasons == ()


@pytest.mark.parametrize("field_name", BOUND_FIELDS)
def test_receipt_dropping_any_bound_field_fails_verification(field_name: str) -> None:
    data = _make_valid_receipt().to_dict()
    del data[field_name]
    ver = verify_receipt(data, signing_key=SIGNING_KEY)
    assert ver.valid is False
    assert any(field_name in r for r in ver.reasons)


@pytest.mark.parametrize("field_name", BOUND_FIELDS)
def test_receipt_mutating_any_bound_field_fails_verification(field_name: str) -> None:
    data = _make_valid_receipt().to_dict()
    if field_name in {"check_digest", "result_hash"}:
        data[field_name] = "sha256:" + "ff" * 32
    elif field_name == "revision":
        data[field_name] = "rev-force-pushed-other"
    else:
        data[field_name] = "0" * 64
    ver = verify_receipt(data, signing_key=SIGNING_KEY)
    assert ver.valid is False


def test_receipt_fails_on_wrong_key_or_revision_mismatch() -> None:
    receipt = _make_valid_receipt()
    assert verify_receipt(receipt, signing_key=b"wrong-key").valid is False
    assert verify_receipt(receipt, signing_key=SIGNING_KEY, expected_revision="rev-other").valid is False
    assert verify_receipt(receipt, signing_key=SIGNING_KEY, expected_check_digest="sha256:" + "00" * 32).valid is False


def test_merge_witness_closed_5_value_enum_rejects_prose_approvals() -> None:
    assert {d.value for d in WitnessDecision} == {
        "pass",
        "review",
        "block",
        "ratchet_fail",
        "release_fail",
    }
    for valid_val in ("pass", "review", "block", "ratchet_fail", "release_fail"):
        assert parse_decision(valid_val).value == valid_val

    for prose in (
        "LGTM",
        "approved with minor nits",
        "conditional pass",
        "looks good, ship it",
        "ok",
        "yes",
        "",
    ):
        with pytest.raises(InvalidWitnessDecisionError):
            parse_decision(prose)


def test_merge_witness_hard_cap_blocks_green_failure_despite_high_posture() -> None:
    # Chapter 11 set piece: visible tests pass + 95/100 posture, protected oracle fails -> BLOCK.
    vis_digest = "sha256:" + "c3" * 32
    visible_pass = issue_receipt(
        receipt_id="rcp-visible",
        check_id="visible-unit-suite",
        check_digest=vis_digest,
        revision=REVISION,
        executed_cases=14,
        result="pass",
        result_hash=RESULT_HASH,
        verifier_id="isolated-verifier-w17",
        recorded_at_utc="2026-07-15T10:14:00Z",
        signing_key=SIGNING_KEY,
    )
    oracle_fail = _make_valid_receipt(result="fail", check_id="protected-oracle-w17")

    witness = evaluate_merge_witness(
        witness_id="wit-green-failure",
        target_revision=REVISION,
        issuer_id="merge-controller-w17",
        receipts=[visible_pass, oracle_fail],
        required_checks={"visible-unit-suite": vis_digest, "protected-oracle-w17": CHECK_DIGEST},
        signing_key=SIGNING_KEY,
        recorded_at_utc="2026-07-15T10:15:00Z",
        posture_score=95.0,
    )
    assert witness.decision == WitnessDecision.BLOCK
    assert witness.posture_score == 95.0
    assert witness.hard_cap_triggered is not None
    assert "protected-oracle-w17" in witness.hard_cap_triggered


def test_merge_witness_emits_pass_review_ratchet_and_release_fail_cleanly() -> None:
    rec = _make_valid_receipt(result="pass")
    req = {"protected-oracle-w17": CHECK_DIGEST}

    w_pass = evaluate_merge_witness(
        witness_id="wit-pass",
        target_revision=REVISION,
        issuer_id="merge-controller-w17",
        receipts=[rec],
        required_checks=req,
        signing_key=SIGNING_KEY,
        recorded_at_utc="2026-07-15T10:15:00Z",
    )
    assert w_pass.decision == WitnessDecision.PASS

    w_review = evaluate_merge_witness(
        witness_id="wit-rev",
        target_revision=REVISION,
        issuer_id="merge-controller-w17",
        receipts=[rec],
        required_checks=req,
        signing_key=SIGNING_KEY,
        recorded_at_utc="2026-07-15T10:15:00Z",
        requires_human_review=True,
    )
    assert w_review.decision == WitnessDecision.REVIEW

    w_ratchet = evaluate_merge_witness(
        witness_id="wit-rat",
        target_revision=REVISION,
        issuer_id="merge-controller-w17",
        receipts=[rec],
        required_checks=req,
        signing_key=SIGNING_KEY,
        recorded_at_utc="2026-07-15T10:15:00Z",
        ratchet_failed=True,
    )
    assert w_ratchet.decision == WitnessDecision.RATCHET_FAIL

    w_release = evaluate_merge_witness(
        witness_id="wit-rel",
        target_revision=REVISION,
        issuer_id="merge-controller-w17",
        receipts=[rec],
        required_checks=req,
        signing_key=SIGNING_KEY,
        recorded_at_utc="2026-07-15T10:15:00Z",
        release_gate_failed=True,
    )
    assert w_release.decision == WitnessDecision.RELEASE_FAIL


def test_seeded_fault_mutation_gate_catches_5_of_5_deliberate_bugs() -> None:
    report = run_seeded_fault_gate(signing_key=SIGNING_KEY)
    assert report.baseline_passed is True
    assert report.total_faults == 5
    assert report.caught_faults == 5
    assert report.gate_healthy is True
    for r in report.results:
        assert r.caught is True, f"Seeded fault {r.fault_id} escaped sealed oracle!"
        assert r.witness_decision == WitnessDecision.BLOCK
        assert len(r.failed_oracle_cases) >= 1
