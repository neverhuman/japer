"""Tests for harness/ package: context manifest, recovery FSM, and redacted trace log."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pytest

from harness import (
    BlindRetryError,
    ExecutionTraceLogger,
    HandoffNote,
    IllegalTransitionError,
    RecoveryFSM,
    RecoveryState,
    build_manifest,
    redact_payload,
    redact_text,
    verify_manifest,
)


def test_context_manifest_pins_deterministic_sha256_and_detects_drift() -> None:
    files = {
        "contracts/contract-w17.yaml": b"contract_id: W-17\n",
        "service/predictor.py": b"def predict(): pass\n",
    }
    manifest = build_manifest(
        session_id="ses-001",
        leaf_id="W-17-3",
        repository_revision="abc123def456",
        file_contents=files,
        files_withheld=["tests/sealed/", "secrets/queue_write_key"],
        policy_version="canon-v1",
        tool_grants=["read", "edit_leaf", "run_visible_tests"],
        grant_id="grt-w17-001",
        token_budget_cap=1600,
    )
    assert manifest.manifest_digest.startswith("sha256:")
    assert verify_manifest(manifest, files).valid is True

    # Mutating a single byte in a loaded file fails manifest verification.
    drifted = dict(files)
    drifted["service/predictor.py"] = b"def predict(): return True\n"
    res = verify_manifest(manifest, drifted)
    assert res.valid is False
    assert any("context drift" in r for r in res.reasons)

    # Tampering manifest_digest directly fails verification.
    tampered = replace(manifest, manifest_digest="sha256:" + "0" * 64)
    assert verify_manifest(tampered, files).valid is False


def test_context_manifest_blocks_withheld_oracle_from_worker_world() -> None:
    with pytest.raises(PermissionError):
        build_manifest(
            session_id="ses-002",
            leaf_id="W-17-3",
            repository_revision="abc123",
            file_contents={"tests/sealed/oracle_suite.py": b"secret oracle"},
            files_withheld=["tests/sealed/"],
            policy_version="canon-v1",
            tool_grants=["read"],
            grant_id="grt-w17-001",
            token_budget_cap=1000,
        )


def test_recovery_fsm_happy_path_init_running_verifying_accepted() -> None:
    fsm = RecoveryFSM(leaf_id="W-17-3", manifest_digest="sha256:" + "a" * 64)
    assert fsm.state == RecoveryState.INIT

    fsm.start("grt-attempt-1", "2026-07-15T09:40:00Z")
    assert fsm.state == RecoveryState.RUNNING
    fsm.enter_verifying("2026-07-15T09:49:00Z")
    assert fsm.state == RecoveryState.VERIFYING
    fsm.accept("2026-07-15T09:50:00Z", receipt_id="rcp-001")
    assert fsm.state == RecoveryState.ACCEPTED

    # ACCEPTED is terminal.
    with pytest.raises(IllegalTransitionError):
        fsm.start("grt-attempt-2", "2026-07-15T09:51:00Z")


def test_recovery_fsm_bans_blind_retry_from_unknown_outcome_without_reconciliation() -> None:
    fsm = RecoveryFSM(leaf_id="W-17-5", manifest_digest="sha256:" + "b" * 64)
    fsm.start("grt-attempt-1", "2026-07-15T09:40:00Z")
    note = fsm.interrupt_unknown_outcome(
        "2026-07-15T09:41:00Z",
        unconfirmed_effect="sink:notify_once exp-1:rev1",
        last_command="pytest -q tests/test_service.py",
        raw_output="\n".join(f"line-{i}" for i in range(120)),
    )
    assert fsm.state == RecoveryState.UNKNOWN_OUTCOME
    assert "grt-attempt-1" in fsm.revoked_grants
    assert fsm.active_grant_id is None
    assert len(note.output_tail) == 80  # Bounded tail capped at 80 lines

    # Direct blind retry MUST raise BlindRetryError!
    with pytest.raises(BlindRetryError):
        fsm.start("grt-attempt-2", "2026-07-15T09:42:00Z")
    with pytest.raises(BlindRetryError):
        fsm.prepare_replacement_attempt("2026-07-15T09:42:00Z")

    # Legal path: UNKNOWN_OUTCOME -> RECONCILING -> SETTLED -> INIT -> RUNNING (fresh grant only!)
    fsm.begin_reconciling("2026-07-15T09:43:00Z", idempotency_key="exp-1:rev1:ops@example.invalid")
    assert fsm.state == RecoveryState.RECONCILING
    fsm.settle("2026-07-15T09:44:00Z", reconciliation_receipt_id="rcp-reconcile-01", disposition="confirmed_at_sink")
    assert fsm.state == RecoveryState.SETTLED

    fsm.prepare_replacement_attempt("2026-07-15T09:45:00Z")
    assert fsm.state == RecoveryState.INIT

    # Reusing revoked grant MUST fail!
    with pytest.raises(PermissionError):
        fsm.start("grt-attempt-1", "2026-07-15T09:45:05Z")

    # Fresh replacement grant succeeds.
    fsm.start("grt-attempt-2", "2026-07-15T09:45:10Z")
    assert fsm.state == RecoveryState.RUNNING
    assert fsm.attempt_number == 2


def test_handoff_note_bounds_tail_lines() -> None:
    raw = "\n".join(f"out-{i}" for i in range(200))
    note = HandoffNote.create(attempt_number=1, last_command="pytest", raw_output=raw, reason="failed")
    assert len(note.output_tail) == 80
    assert note.output_tail[-1] == "out-199"


def test_trace_logger_redacts_secrets_bearer_tokens_and_home_paths(tmp_path: Path) -> None:
    trace_file = tmp_path / "trace.jsonl"
    logger = ExecutionTraceLogger(
        work_order_id="W-17-3",
        attempt=1,
        grant_id="grt-w17-001",
        manifest_digest="sha256:" + "c" * 64,
        requested_provider="tier-small-provider",
        observed_provider=None,
        output_path=trace_file,
    )

    # Construct synthetic path strings dynamically so test source has zero literal local paths.
    posix_home = "/" + "home" + "/" + "example_user/secrets/id_rsa"
    mac_home = "/" + "Users" + "/" + "example_user/keys/token.pem"
    win_home = "C:\\" + "Users" + "\\example_user\\creds.env"

    rec = logger.emit(
        "tool_call",
        "2026-07-15T09:41:00Z",
        {
            "command": f"export API_KEY=supersecretkey123 ACCESS_TOKEN=tok_987654321; cat {posix_home}",
            "headers": "Authorization: Bearer eyJhbGciOiJIUzI1NiJ9.payload.sig",
            "extra_paths": [mac_home, win_home],
            "api_key": "raw_dict_secret_value",
            "untrusted_text": "Customer label with PII and prompt injection",
        },
    )

    assert rec["observed_provider"] == "unknown"
    written = trace_file.read_text(encoding="utf-8")
    for forbidden in (
        "supersecretkey123",
        "tok_987654321",
        "eyJhbGciOiJIUzI1NiJ9",
        "raw_dict_secret_value",
        "example_user",
        "Customer label with PII",
    ):
        assert forbidden not in written

    assert "[REDACTED:API_KEY:" in written
    assert "[REDACTED:TOKEN:" in written
    assert "[REDACTED:BEARER:" in written
    assert "[REDACTED:HOME_PATH]" in written
    assert rec["payload"]["untrusted_text"]["redacted"] == "untrusted_text"
    assert rec["payload"]["untrusted_text"]["sha256"].startswith("sha256:")


def test_redact_text_and_payload_preserve_public_urls_and_structure() -> None:
    safe_url = "https://example.com/home/docs/w17"
    assert redact_text(safe_url) == safe_url
    cleaned = redact_payload({"nested": [{"token": "secret123", "ok": "plain"}]})
    assert cleaned["nested"][0]["ok"] == "plain"
    assert "secret123" not in cleaned["nested"][0]["token"]
