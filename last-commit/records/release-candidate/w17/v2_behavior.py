"""Check the actual v2 sink boundary, including ambiguous delivery and retries."""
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
