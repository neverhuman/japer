"""Verification tests for E-2v2 deterministic harness seam and pre-registered rerun."""
from __future__ import annotations

import json
from pathlib import Path

from .harness_seam_v2 import normalize_output_keys

HERE = Path(__file__).resolve().parent


def test_harness_seam_normalizes_declared_stems_and_rejects_out_of_scope() -> None:
    norm, rep = normalize_output_keys(
        {"models": "x=1", "pkg.util": "y=2", "evil.py": "z=3"},
        ["models.py", "pkg/util.py"],
    )
    assert norm == {"models.py": "x=1", "pkg/util.py": "y=2"}
    assert rep["seam_applied"] is True
    assert rep["normalized_count"] == 2
    assert rep["rejected_keys"] == ["evil.py"]


def test_e02_v2_results_and_summary_integrity() -> None:
    rows = [json.loads(line) for line in (HERE / "results_v2.jsonl").read_text().splitlines() if line.strip()]
    assert len(rows) == 24
    summary = json.loads((HERE / "summary_v2.json").read_text())
    assert summary["experiment"] == "E-2v2"
    assert summary["preregistration_commit"] == "bff3fc4"
    assert summary["total_runs"] == 24
    f_arm = summary["by_arm"]["frontier_plan__small_work_fixed_seam"]
    s_arm = summary["by_arm"]["small_plan__small_work_fixed_seam"]
    assert f_arm["n"] == 12 and s_arm["n"] == 12
    assert f_arm["passed"] == 5
    assert s_arm["passed"] == 6
    assert f_arm["runs_using_seam"] == 11
    assert s_arm["runs_using_seam"] == 9
    assert f_arm["total_keys_normalized"] + s_arm["total_keys_normalized"] == 48
