"""CLI entrypoints for `make witness` and `make drill` in the W-17 Reference Lab."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from governance.accountability_ledger import AccountabilityLedger
from governance.lineage_taint import build_w17_lineage_graph
from governance.rights_ledger import build_w17_rights_ledger
from integration.observation_window import NightlyCycleObservation, ObservationWindow
from integration.release_digest import ReleaseRecord, hash_bytes
from service.zone_resolver import GRANT_ID as ZONE_RESOLVER_GRANT_ID
from tests.sealed.oracle_suite import compute_oracle_digest, default_service_factory, run_sealed_oracle
from verification.merge_witness import WitnessDecision, evaluate_merge_witness
from verification.receipt import issue_receipt
from verification.seeded_fault_gate import run_seeded_fault_gate

DEMO_VERIFIER_KEY = b"w17-reference-lab-verifier-key"
DEMO_LEDGER_KEY = b"w17-reference-lab-controller-key"


def _compute_service_artifact_digest() -> str:
    root = Path(__file__).resolve().parent.parent / "service"
    chunks: list[bytes] = []
    for py_file in sorted(root.glob("*.py")):
        chunks.append(py_file.name.encode("utf-8") + b"\0" + py_file.read_bytes())
    return hash_bytes(b"\n".join(chunks))


def cmd_witness() -> int:
    oracle_digest = compute_oracle_digest()
    oracle_run = run_sealed_oracle(default_service_factory)
    gate_report = run_seeded_fault_gate(signing_key=DEMO_VERIFIER_KEY)

    revision = "rev-w17-reference-head"
    receipt = issue_receipt(
        receipt_id="rcp-w17-oracle-001",
        check_id="protected-oracle-w17",
        check_digest=oracle_digest,
        revision=revision,
        executed_cases=oracle_run.executed_cases,
        result="pass" if oracle_run.passed else "fail",
        result_hash=oracle_run.result_hash,
        verifier_id="isolated-verifier-w17",
        recorded_at_utc="2026-07-15T10:15:00Z",
        signing_key=DEMO_VERIFIER_KEY,
    )
    witness = evaluate_merge_witness(
        witness_id="wit-w17-001",
        target_revision=revision,
        issuer_id="merge-controller-w17",
        receipts=[receipt],
        required_checks={"protected-oracle-w17": oracle_digest},
        signing_key=DEMO_VERIFIER_KEY,
        recorded_at_utc="2026-07-15T10:16:00Z",
        posture_score=92.0,
    )

    artifact_digest = _compute_service_artifact_digest()
    config_digest = hash_bytes((Path(__file__).resolve().parent.parent / "contracts/contract-w17.yaml").read_bytes())
    prior_d0 = hash_bytes(b"w17-prior-release-d0")
    release = ReleaseRecord.activate(
        release_id="rel-w17-001",
        contract_id="W-17",
        change_id="chg-w17-001",
        base_revision="rev-w17-base",
        candidate_revision=revision,
        merge_witness_id=witness.witness_id,
        witness_decision=witness.decision,
        approver_identity="release_operator",
        artifact_digest=artifact_digest,
        config_digest=config_digest,
        prior_release_digest=prior_d0,
        rollback_rehearsal_receipt_id="rcp-rollback-drill-001",
        rollout_plan="canary-10pct-auto-hold",
        activated_at_utc="2026-07-15T10:20:00Z",
    )

    obs = ObservationWindow(
        release_digest=release.release_digest,
        prior_release_digest=release.prior_release_digest,
        rollback_rehearsal_receipt_id=release.rollback_rehearsal_receipt_id,
    )
    obs.record_night(
        NightlyCycleObservation(
            night_index=1,
            service_date="2026-07-15",
            attributed_events=100,
            total_events=100,
        )
    )

    ledger = AccountabilityLedger(signing_key=DEMO_LEDGER_KEY)
    ledger.append(
        entry_id="evt-w17-001",
        timestamp_utc="2026-07-15T10:20:05Z",
        change_digest=release.release_digest,
        revision=revision,
        actor_id="svc-w17-notifier-ro",
        session_id="ses-w17-witness",
        requested_model="tier-small-ref",
        served_model=None,
        grant_id="grt-w17-001",
        grant_scope=("queue:snapshot", "ledger:notifications", "sink:notify_once"),
        grant_expires_utc="2026-07-16T00:00:00Z",
        accountable_owner="product_owner",
        witness_verdict=witness.decision,
        receipt_ref=receipt.receipt_id,
        raw_input_text="Order W-17 witness evaluation",
    )
    chain_check = ledger.verify_chain()

    summary = {
        "oracle_passed": oracle_run.passed,
        "oracle_cases": f"{oracle_run.passed_cases}/{oracle_run.executed_cases}",
        "seeded_fault_gate": f"{gate_report.caught_faults}/{gate_report.total_faults} caught",
        "gate_healthy": gate_report.gate_healthy,
        "witness_decision": witness.decision.value,
        "release_digest_D1": release.release_digest,
        "observation_state_night_1": obs.state.value,
        "accountability_chain_valid": chain_check.valid,
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    ok = oracle_run.passed and gate_report.gate_healthy and witness.decision == WitnessDecision.PASS and chain_check.valid
    return 0 if ok else 1


def cmd_drill() -> int:
    """Run the Chapter 20 / E-9 Dynamic IP grant-withdrawal & clean-room regeneration drill."""
    rights = build_w17_rights_ledger()
    withdrawn_assets = rights.withdraw_grant(
        ZONE_RESOLVER_GRANT_ID,
        reason="Third-party time-zone helper grant withdrawn for regeneration drill.",
    )
    graph = build_w17_lineage_graph()
    taint = graph.propagate_grant_withdrawal(
        ZONE_RESOLVER_GRANT_ID,
        reason="Third-party time-zone helper grant withdrawn for regeneration drill.",
        timestamp_utc="2026-07-20T00:00:00Z",
    )

    output = {
        "all_5_rights_layers_covered": rights.all_layers_covered(),
        "withdrawn_grant_id": ZONE_RESOLVER_GRANT_ID,
        "rights_ledger_held_assets": list(withdrawn_assets),
        "zone_resolver_serve_permitted_after_withdrawal": rights.is_action_permitted("zone_resolver", "serve"),
        "taint_report": {
            "revoked_nodes": list(taint.revoked_nodes),
            "stop_use_nodes": list(taint.stop_use_nodes),
            "invalidated_receipts": list(taint.invalidated_receipts),
            "unaffected_nodes": list(taint.unaffected_nodes),
        },
        "clean_room_regeneration_manifest": taint.regeneration_manifest.to_dict(),
    }
    print(json.dumps(output, indent=2, sort_keys=True))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="W-17 Reference Lab witness and drill CLI")
    parser.add_argument("command", choices=("witness", "drill"))
    args = parser.parse_args(argv)
    if args.command == "witness":
        return cmd_witness()
    return cmd_drill()


if __name__ == "__main__":
    sys.exit(main())
