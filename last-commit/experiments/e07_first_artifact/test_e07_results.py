import json
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR.parent))
from e07_first_artifact import barrier

def test_e07_results_and_cryptographic_ledger():
    s = json.loads((DIR / "summary.json").read_text(encoding="utf-8"))
    rows = [json.loads(l) for l in (DIR / "results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert s["n_families"] == 12
    assert len(rows) == 48
    chk = barrier.verify_ledger(DIR / "commit_ledger.jsonl")
    assert chk["ok"] is True
    assert chk["pre_commits"] == 48
    assert chk["post_results"] == 48
    assert "[A-07]" in s["scope_note"]
