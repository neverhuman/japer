"""Verification tests for pre-registered E-7v2 unconfounded matched-tier results."""
from __future__ import annotations

import json
from pathlib import Path

from .barrier import verify_ledger

HERE = Path(__file__).resolve().parent


def test_e07_v2_ledger_and_summary_integrity() -> None:
    ledger = verify_ledger(HERE / "commit_ledger_v2.jsonl")
    assert ledger["ok"] is True
    assert ledger["pre_commits"] == 48
    assert ledger["post_results"] == 48
    assert ledger["errors"] == []

    rows = [json.loads(line) for line in (HERE / "results_v2.jsonl").read_text().splitlines() if line.strip()]
    assert len(rows) == 48
    summary = json.loads((HERE / "summary_v2.json").read_text())
    assert summary["experiment"] == "E-7v2"
    assert summary["preregistration_commit"] == "bff3fc4"
    assert summary["total_committed_evaluations"] == 48
    # Unconfounded: all three generative arms ran on identical tier
    gen_tiers = {summary["by_arm"][a]["tier"] for a in ("first_artifact_commit", "best_of_4", "iterative_loop_4")}
    assert len(gen_tiers) == 1
    assert summary["by_arm"]["catalog_retrieval"]["joint_pass"] == 0
    assert summary["by_arm"]["first_artifact_commit"]["joint_pass"] == 11
    assert summary["by_arm"]["best_of_4"]["joint_pass"] == 12
    assert summary["by_arm"]["iterative_loop_4"]["joint_pass"] == 12
