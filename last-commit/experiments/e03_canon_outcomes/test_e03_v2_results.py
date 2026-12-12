"""Verification tests for pre-registered E-3v2 (36 tasks x 3 arms = 108 runs)."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def test_e03_v2_results_and_summary_integrity() -> None:
    rows = [json.loads(line) for line in (HERE / "results_v2.jsonl").read_text().splitlines() if line.strip()]
    assert len(rows) == 108
    summary = json.loads((HERE / "summary_v2.json").read_text())
    assert summary["experiment"] == "E-3v2"
    assert summary["preregistration_commit"] == "bff3fc4"
    assert summary["suite_commit"] == "36e1d2a"
    assert summary["n_tasks"] == 36
    assert summary["total_runs"] == 108
    assert summary["by_arm"]["canon_typed_mapped"]["passed"] == 34
    assert summary["by_arm"]["typed_unmapped"]["passed"] == 33
    assert summary["by_arm"]["untyped_monolith"]["passed"] == 29
    assert summary["by_arm"]["canon_typed_mapped"]["baseline_intact"] == 36
    assert summary["by_arm"]["typed_unmapped"]["baseline_intact"] == 36
    assert summary["by_arm"]["untyped_monolith"]["baseline_intact"] == 36
    assert summary["map_upkeep_footprint"]["total"]["files"] == 9
    assert summary["map_upkeep_footprint"]["total"]["lines"] == 430
    assert summary["map_upkeep_footprint"]["total"]["bytes"] == 19800
