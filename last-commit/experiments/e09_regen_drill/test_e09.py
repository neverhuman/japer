import json
from pathlib import Path

DIR = Path(__file__).resolve().parent

def test_e09_both_attempts_recorded():
    s = json.loads((DIR / "summary.json").read_text(encoding="utf-8"))
    assert s["experiment"] == "E-9"
    assert s["attempt_1_initial_manifest"]["technical_drill_passed"] is False
    assert "COMPONENT_ID" in s["attempt_1_initial_manifest"]["failure_reason"]
    a2 = s["attempt_2_post_closure"]
    assert a2["taint_audit"]["taint_purge_passed"] is True
    assert a2["taint_audit"]["old_grant_references_remaining"] == 0
    assert "[COUNSEL]" in s["legal_counsel_status"]
    assert (DIR / "regenerated_files_attempt2" / "zone_resolver.py").exists()
