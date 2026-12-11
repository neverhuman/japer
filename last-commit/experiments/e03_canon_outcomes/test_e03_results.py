import json
from pathlib import Path

DIR = Path(__file__).resolve().parent

def test_e03_results_integrity():
    s = json.loads((DIR / "summary.json").read_text(encoding="utf-8"))
    rows = [json.loads(l) for l in (DIR / "results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(rows) == 36
    for arm in ("canon_single_lang", "noncanon_competent", "polyglot_3lang"):
        assert s["by_arm"][arm]["n"] == 12
    assert "[A-11]" in s["scope_note"]
