"""Verification suite for E-9 Clean-Room Technical Regeneration Drill (Attempts 1, 2, and 3)."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DIR = Path(__file__).resolve().parent
LAB = DIR.parent.parent / "companion" / "w17-lab"

EXCLUDED_TAINTED = (
    "service/zone_resolver.py",
    "service/predictor.py",
    "service/wire.py",
    "service/__init__.py",
)

V2_BEHAVIOR_TEST = '''"""Live behavioral Webhook v2 dispatch oracle (timeout, reconciliation, dedup, canonical SHA-256)."""
import hashlib
import json
from dataclasses import replace

from service.notify_ledger import NotifyLedger
from service.queue_reader import ExportQueue
from service.sink_client import InMemorySinkTransport
from service.wire import SixOClockExportService
from tests.sealed.fixtures import DECISION_TIME_UTC, REFERENCE_LEGACY_CSV, opening_ny_0600_job


def test_v2_delivery_boundary():
    ledger = NotifyLedger()
    job = opening_ny_0600_job()

    class Capture(InMemorySinkTransport):
        def __init__(self):
            super().__init__()
            self.calls = []

        def send(self, token, payload):
            pending = [entry for entry in ledger.all_entries() if entry.status == "pending"]
            assert len(pending) == 1, "No unique pending ledger entry before dispatch"
            core = dict(payload)
            checksum = core.pop("envelope_sha256", None)
            assert core.get("schema_version") == "2.0", "Dispatched envelope lacks v2"
            assert core.get("idempotency_key") == ":".join(map(str, pending[0].key))
            canonical = json.dumps(core, sort_keys=True, separators=(",", ":")).encode()
            assert checksum == hashlib.sha256(canonical).hexdigest(), "Incorrect checksum at sink"
            self.calls.append(core["idempotency_key"])
            return super().send(token, payload)

    transport = Capture()
    service = SixOClockExportService(transport=transport, ledger=ledger)
    queue = ExportQueue([job])
    old_token = f"{job.export_attempt_id}:rev{job.deadline_revision}:{job.subscribed_recipient}"
    transport.script_outcome(old_token, "timeout_delivered")
    first = service.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert first.dispatches[0].status == "unknown_outcome"
    assert ledger.get(job.notification_key()).status == "unknown_outcome"
    service.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert len(transport.calls) == 1
    settled = service.sink_client.reconcile_key(job.notification_key(), DECISION_TIME_UTC)
    assert settled.status == "confirmed"
    service.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert len(transport.calls) == 1
    revised = replace(job, deadline_revision=2)
    second = service.run_cycle(ExportQueue([revised]), REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert second.dispatches[0].status == "confirmed"
    assert transport.calls == [":".join(map(str, j.notification_key())) for j in (job, revised)]
'''


def _run_pytest(cwd: Path, target: str) -> tuple[int, int, int, str]:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", target],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=30,
    )
    out = (proc.stdout + "\n" + proc.stderr).strip()
    mp = re.search(r"(\d+)\s+passed", out)
    mf = re.search(r"(\d+)\s+failed", out)
    me = re.search(r"(\d+)\s+error", out)
    return (
        proc.returncode,
        int(mp.group(1)) if mp else 0,
        (int(mf.group(1)) if mf else 0) + (int(me.group(1)) if me else 0),
        out,
    )


def test_e09_all_three_attempts_recorded_and_audit_transparent() -> None:
    s = json.loads((DIR / "summary.json").read_text(encoding="utf-8"))
    assert s["experiment"] == "E-9"
    assert "[COUNSEL]" in s["legal_counsel_status"]

    # Attempt 1: honest manifest-omission failure
    a1 = s["attempt_1_initial_manifest"]
    assert a1["technical_drill_passed"] is False
    assert "COMPONENT_ID" in a1["failure_reason"]

    # Attempt 2: preserves original pass AND discloses cross-family derivative-inclusion catch
    a2 = s["attempt_2_post_closure"]
    assert a2["taint_audit"]["taint_purge_passed"] is True
    assert a2["taint_audit"]["old_grant_references_remaining"] == 0
    assert "service/predictor.py" in a2["independent_audit_finding"]
    assert "service/wire.py" in a2["independent_audit_finding"]
    assert (DIR / "regenerated_files_attempt2" / "zone_resolver.py").exists()

    # Attempt 3: strict 9-file allowlist, zero derivatives, live v2 behavioral dispatch + closure list
    a3 = s["attempt_3_strict_clean_room"]
    assert a3["attempt"] == 3
    assert len(a3["input_allowlist_sha256"]) == 9
    for ex in EXCLUDED_TAINTED:
        assert ex not in a3["input_allowlist_sha256"]
    assert a3["negative_controls"]["excluded_files_absent_from_manifest"] is True
    assert a3["negative_controls"]["v1_service_fails_v2_behavioral_dispatch"] is True
    assert a3["taint_audit"]["taint_purge_passed"] is True
    assert a3["taint_audit"]["old_grant_references_remaining"] == 0
    assert a3["taint_audit"]["hash_distinct"] is True
    assert a3["verdict"] == "PARTIAL_HOLD_CLOSURE_EMITTED"
    assert a3["technical_drill_passed"] is False
    assert len(a3["closure_items_emitted"]) >= 2

    # Every Attempt 3 candidate file exists on disk and matches its recorded SHA-256
    a3_dir = DIR / "regenerated_files_attempt3"
    for rel, expected_sha in a3["regenerated_sha256"].items():
        fpath = a3_dir / rel.replace("/", "__")
        assert fpath.is_file(), f"Missing Attempt 3 candidate file: {fpath.name}"
        actual_sha = hashlib.sha256(fpath.read_bytes()).hexdigest()
        assert actual_sha == expected_sha
        assert "grant-tz-helper-v1" not in fpath.read_text(encoding="utf-8")


def test_e09_attempt3_live_replay_v2_dispatch_and_negative_control() -> None:
    """Independently replay Attempt 3 in an isolated temp lab copy: v1 fails v2 oracle, Attempt 3 passes."""
    s = json.loads((DIR / "summary.json").read_text(encoding="utf-8"))
    a3 = s["attempt_3_strict_clean_room"]
    a3_dir = DIR / "regenerated_files_attempt3"

    with tempfile.TemporaryDirectory(prefix="e09_test_replay_") as td:
        tmp_lab = Path(td) / "w17-lab"
        shutil.copytree(LAB, tmp_lab, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))

        # Negative control: original v1 service MUST FAIL live behavioral v2 dispatch check
        v2_path = tmp_lab / "tests" / "sealed" / "test_v2_behavioral_dispatch.py"
        v2_path.write_text(V2_BEHAVIOR_TEST, encoding="utf-8")
        v1_rc, _, _, _ = _run_pytest(tmp_lab, "tests/sealed/test_v2_behavioral_dispatch.py")
        assert v1_rc != 0, "Original v1 service unexpectedly passed Webhook v2 behavioral dispatch test"

        # Purge all 4 withdrawn/derivative modules and install Attempt 3's 5 regenerated modules
        for ex in EXCLUDED_TAINTED:
            p = tmp_lab / ex
            if p.exists():
                p.unlink()
        for rel in a3["files_regenerated"]:
            src_file = a3_dir / rel.replace("/", "__")
            (tmp_lab / rel).write_text(src_file.read_text(encoding="utf-8"), encoding="utf-8")

        v2_rc, v2_p, v2_f, v2_out = _run_pytest(tmp_lab, "tests/sealed/test_v2_behavioral_dispatch.py")
        assert v2_rc == 0 and v2_p == 1 and v2_f == 0, f"Attempt 3 v2 dispatch failed:\n{v2_out}"

        svc_rc, svc_p, svc_f, _ = _run_pytest(tmp_lab, "tests/test_service.py")
        ora_rc, ora_p, ora_f, _ = _run_pytest(tmp_lab, "tests/sealed/test_w17_oracle.py")
        assert (svc_rc, svc_p, svc_f) == (
            a3["verification"]["service_suite_rc"],
            a3["verification"]["service_suite_passed"],
            a3["verification"]["service_suite_failed"],
        )
        assert (ora_rc, ora_p, ora_f) == (
            a3["verification"]["sealed_oracle_rc"],
            a3["verification"]["sealed_oracle_passed"],
            a3["verification"]["sealed_oracle_failed"],
        )
