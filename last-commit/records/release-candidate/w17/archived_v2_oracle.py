import hashlib, json, inspect
from pathlib import Path
from service import zone_resolver, sink_client

def test_cleanroom_grant_replaced():
    src = Path(inspect.getfile(zone_resolver)).read_text(encoding="utf-8")
    assert "grant-tz-helper-v1" not in src
    assert getattr(zone_resolver, "GRANT_ID", "") == "grant-stdlib-zoneinfo-v2"

def test_sink_v2_envelope_fields_present():
    src = Path(inspect.getfile(sink_client)).read_text(encoding="utf-8")
    assert "2.0" in src
    assert "schema_version" in src
    assert "idempotency_key" in src
    assert "envelope_sha256" in src
