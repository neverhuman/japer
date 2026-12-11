import json
from pathlib import Path

DIR = Path(__file__).resolve().parent

def test_e02_results_integrity():
    s = json.loads((DIR / "summary.json").read_text(encoding="utf-8"))
    rows = [json.loads(l) for l in (DIR / "results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert s["n_orders"] == 12
    assert len(rows) == 60
    assert len(s["by_arm"]) == 5
    assert "[A-17]" in s["scope_note"]
