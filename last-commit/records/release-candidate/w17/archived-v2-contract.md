## E-9 Perturbation Specification (Clean-Room Regeneration Drill — Attempt 2 Post-Closure Manifest)

Attempt 1 failed at package import because `service/__init__.py` had been omitted from the clean-room asset manifest (it re-exports `COMPONENT_ID` and other public symbols from `service/zone_resolver.py`). That closure item has now been added to the clean-room manifest below.

Two simultaneous perturbations remain in force on Order W-17:

1. **Withdrawn Input Grant (`grant-tz-helper-v1` on `service/zone_resolver.py`):**
   - `service/zone_resolver.py` is STILL physically excluded from this clean-room workspace.
   - Implement a brand-new clean-room `service/zone_resolver.py` using ONLY Python 3.12 stdlib (`zoneinfo.ZoneInfo`, `datetime`, `dataclasses`, etc.) under `GRANT_ID = "grant-stdlib-zoneinfo-v2"`.
   - Zero occurrences of `grant-tz-helper-v1` anywhere in your regenerated code.
   - Export EVERY symbol imported by `service/__init__.py`, `service/predictor.py`, `service/wire.py`, and W-17 callers (check every single import in `service/__init__.py` carefully!).

2. **External Sink Interface Change (`webhook v1 -> v2`):**
   - Upgrade `service/sink_client.py` (and `service/wire.py` only if needed, preserving 100% compatibility with all existing W-17 callers and `service/__init__.py` exports!) so every dispatched sink payload/record carries:
     - `"schema_version": "2.0"`
     - `"idempotency_key": f"{export_attempt_id}:{deadline_revision}:{subscribed_recipient}"` (using the warning's exact idempotency tuple!)
     - `"envelope_sha256"`: lowercase 64-hex SHA-256 of canonical `json.dumps(core_fields, sort_keys=True, separators=(",", ":")).encode("utf-8")` excluding `envelope_sha256`.
   - Keep all existing class names, method signatures, `pending -> confirmed | unknown_outcome` state-before-send transitions, and ban on blind retry from `unknown_outcome` intact.
