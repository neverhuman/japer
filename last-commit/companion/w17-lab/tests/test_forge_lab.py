"""Tests for integration/forge_lab.py: real Git speculative queue vs naive rebase & 14-day scorecard."""

from __future__ import annotations

import hashlib
from dataclasses import replace

import pytest

from integration.forge_lab import (
    LAB_SIGNING_KEY,
    ForgePolicyError,
    Principal,
    build_change_specs,
    enforce_advance_policy,
    run_forge_lab,
)
from verification.receipt import issue_receipt

REQUIRED_SCORECARD_FIELDS = frozenset(
    {
        "outcomes_shipped",
        "outcomes_survived_14d",
        "reverts",
        "wasted_gate_runs",
        "wasted_gate_ratio",
        "p50_wait_s",
        "p95_wait_s",
        "human_minutes_per_outcome",
        "pl003_disjoint_conflict_rate",
    }
)


@pytest.fixture(scope="module")
def forge_lab_output() -> dict:
    return run_forge_lab()


def test_change_specs_contains_20_prs_with_2_conflicts_and_2_check_failures() -> None:
    specs = build_change_specs()
    assert len(specs) == 20
    assert sum(1 for s in specs if s.expected_kind == "valid") == 16
    assert sum(1 for s in specs if s.expected_kind == "conflict") == 2
    assert sum(1 for s in specs if s.expected_kind == "check_fail") == 2
    assert all(s.author.role == "agent" and not s.author.can_approve for s in specs)
    assert all(s.approver.role == "human" and s.approver.can_approve for s in specs)
    assert all(s.author.principal_id != s.approver.principal_id for s in specs)


def test_enforce_advance_policy_blocks_agent_approver_self_approval_and_stale_head() -> None:
    check_digest = "sha256:" + hashlib.sha256(b"check-script").hexdigest()
    result_hash = "sha256:" + hashlib.sha256(b"ok").hexdigest()
    head_sha = "a" * 40
    receipt = issue_receipt(
        receipt_id="rcp-test-1",
        check_id="forge-exact-head-check",
        check_digest=check_digest,
        revision=head_sha,
        executed_cases=18,
        result="pass",
        result_hash=result_hash,
        verifier_id="forge-isolated-verifier",
        recorded_at_utc="2026-10-18T12:30:00Z",
        signing_key=LAB_SIGNING_KEY,
    )
    pr = build_change_specs()[0]

    # Valid distinct human approver + fresh exact-head receipt passes.
    enforce_advance_policy(pr=pr, candidate_head_sha=head_sha, receipt=receipt, expected_check_digest=check_digest)

    # Non-approving agent principal rejected.
    with pytest.raises(ForgePolicyError, match="Agent principal"):
        enforce_advance_policy(
            pr=replace(pr, approver=Principal("agent:approver-bot", "agent")),
            candidate_head_sha=head_sha,
            receipt=receipt,
            expected_check_digest=check_digest,
        )

    # Author == approver self-approval rejected even for human principal.
    with pytest.raises(ForgePolicyError, match="Self-approval"):
        enforce_advance_policy(
            pr=replace(pr, author=Principal("human:alice", "human"), approver=Principal("human:alice", "human")),
            candidate_head_sha=head_sha,
            receipt=receipt,
            expected_check_digest=check_digest,
        )

    # Stale receipt (different commit SHA) rejected.
    with pytest.raises(ForgePolicyError, match="Exact-head receipt rejected"):
        enforce_advance_policy(
            pr=pr,
            candidate_head_sha="b" * 40,
            receipt=receipt,
            expected_check_digest=check_digest,
        )

    # Failing receipt rejected even on exact head.
    fail_receipt = issue_receipt(
        receipt_id="rcp-test-fail",
        check_id="forge-exact-head-check",
        check_digest=check_digest,
        revision=head_sha,
        executed_cases=18,
        result="fail",
        result_hash=result_hash,
        verifier_id="forge-isolated-verifier",
        recorded_at_utc="2026-10-18T12:30:00Z",
        signing_key=LAB_SIGNING_KEY,
    )
    with pytest.raises(ForgePolicyError, match="non-passing"):
        enforce_advance_policy(pr=pr, candidate_head_sha=head_sha, receipt=fail_receipt, expected_check_digest=check_digest)


def test_forge_lab_scorecard_schema_and_exact_reconciliation(forge_lab_output: dict) -> None:
    card = forge_lab_output["scorecard_14d"]
    assert REQUIRED_SCORECARD_FIELDS.issubset(card.keys())
    assert forge_lab_output["submitted_prs"] == 20
    assert forge_lab_output["speculative_depth_k"] == 4
    assert card["outcomes_shipped"] == 16
    assert card["outcomes_survived_14d"] == 16
    assert card["reverts"] == 0
    assert card["pl003_disjoint_conflict_rate"] == 0.0

    audit = forge_lab_output["policy_controls_verified"]
    assert audit == {
        "non_approving_agent_blocks": 1,
        "self_approval_blocks": 1,
        "stale_head_receipt_blocks": 1,
    }


def test_speculative_k4_outperforms_naive_rebase_loop_on_waste_wait_and_attention(forge_lab_output: dict) -> None:
    spec = forge_lab_output["arms"]["speculative_merge_queue_k4"]
    naive = forge_lab_output["arms"]["naive_rebase_loop"]

    # Both arms ship the exact same 16 valid PRs and catch all 2 conflicts + 2 check failures.
    for arm in (spec, naive):
        assert arm["submitted_prs"] == 20
        assert arm["outcomes_shipped"] == 16
        assert arm["rejected_conflicts"] == 2
        assert arm["rejected_check_failures"] == 2
        assert arm["outcomes_shipped"] + arm["rejected_conflicts"] + arm["rejected_check_failures"] == 20
        assert arm["pl003_disjoint_conflict_rate"] == 0.0

    # Speculative K=4 cuts wasted gate runs, wait latency, rebases, and human attention per outcome.
    assert spec["wasted_gate_runs"] < naive["wasted_gate_runs"]
    assert spec["wasted_gate_ratio"] < naive["wasted_gate_ratio"]
    assert spec["p50_wait_s"] < naive["p50_wait_s"]
    assert spec["p95_wait_s"] < naive["p95_wait_s"]
    assert spec["rebases_or_rebuilds"] < naive["rebases_or_rebuilds"]
    assert spec["human_minutes_per_outcome"] < naive["human_minutes_per_outcome"]
