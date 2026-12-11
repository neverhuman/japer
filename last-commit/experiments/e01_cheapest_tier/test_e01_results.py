import json
from pathlib import Path

DIR = Path(__file__).resolve().parent

def test_e01_results_integrity():
    s = json.loads((DIR / "summary.json").read_text(encoding="utf-8"))
    rows = [json.loads(l) for l in (DIR / "results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert s["n_tasks"] == 30
    assert len(rows) == 30
    assert s["missing_telemetry_rows"] == 0
    assert sum(1 for r in rows if r["stage1_passed"]) == s["overall"]["first_pass_k"]
    assert sum(1 for r in rows if r["final_passed"]) == s["overall"]["final_validated_k"]
    assert "[A-01]" in s["scope_note"]
