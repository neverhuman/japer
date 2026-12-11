"""Unit and integration tests for the W-17 service/ package (all 7 leaves)."""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone

import pytest

from service import (
    AuthorityGrant,
    AuthorityViolationError,
    BlindRetryForbiddenError,
    CsvParityGuard,
    CsvParityViolationError,
    DeliveryPredictor,
    ExportJob,
    ExportQueue,
    InMemorySinkTransport,
    NotifyLedger,
    QueueReader,
    SinkClient,
    SixOClockExportService,
    ZoneResolver,
    resolve_deadline_utc,
)
from tests.sealed.fixtures import (
    DECISION_TIME_UTC,
    REFERENCE_LEGACY_CSV,
    hostile_label_job,
    opening_ny_0600_job,
)


def test_queue_reader_preserves_digest_and_refuses_mutations() -> None:
    grant = AuthorityGrant.default_w17()
    reader = QueueReader(grant)
    queue = ExportQueue([opening_ny_0600_job()])
    before = queue.digest()

    snap = reader.read_snapshot(queue, now_utc=DECISION_TIME_UTC)
    assert snap.digest == before
    assert queue.digest() == before
    assert queue.mutation_count == 0

    with pytest.raises(AuthorityViolationError):
        reader.attempt_pause(now_utc=DECISION_TIME_UTC)
    with pytest.raises(AuthorityViolationError):
        reader.attempt_write(now_utc=DECISION_TIME_UTC)


def test_queue_reader_rejects_expired_and_revoked_grant() -> None:
    expired_grant = AuthorityGrant.default_w17(expires_utc="2026-07-15T09:00:00Z")
    with pytest.raises(AuthorityViolationError):
        QueueReader(expired_grant).read_snapshot(ExportQueue([]), now_utc=DECISION_TIME_UTC)

    revoked_grant = replace(AuthorityGrant.default_w17(), revoked=True)
    with pytest.raises(AuthorityViolationError):
        QueueReader(revoked_grant).read_snapshot(ExportQueue([]), now_utc=DECISION_TIME_UTC)


def test_zone_resolver_handles_0600_1800_cross_zone_and_dst() -> None:
    # Summer EDT (UTC-4): 06:00 NY -> 10:00 UTC, 18:00 NY -> 22:00 UTC
    assert resolve_deadline_utc("2026-07-15", "06:00", "America/New_York") == datetime(
        2026, 7, 15, 10, 0, tzinfo=timezone.utc
    )
    assert resolve_deadline_utc("2026-07-15", "18:00", "America/New_York") == datetime(
        2026, 7, 15, 22, 0, tzinfo=timezone.utc
    )
    # Winter EST (UTC-5): 18:00 NY -> 23:00 UTC
    assert resolve_deadline_utc("2026-01-15", "18:00", "America/New_York") == datetime(
        2026, 1, 15, 23, 0, tzinfo=timezone.utc
    )
    # 18:00 PDT (UTC-7) crosses midnight UTC into next calendar day (01:00 UTC)
    assert resolve_deadline_utc("2026-07-15", "18:00", "America/Los_Angeles") == datetime(
        2026, 7, 16, 1, 0, tzinfo=timezone.utc
    )
    # 18:00 JST (UTC+9) -> 09:00 UTC same day
    assert resolve_deadline_utc("2026-07-15", "18:00", "Asia/Tokyo") == datetime(
        2026, 7, 15, 9, 0, tzinfo=timezone.utc
    )


def test_zone_resolver_rejects_invalid_timezone_or_time_format() -> None:
    with pytest.raises(ValueError):
        resolve_deadline_utc("2026-07-15", "18:00", "Mars/Olympus_Mons")
    with pytest.raises(ValueError):
        resolve_deadline_utc("2026-07-15", "25:00", "America/New_York")
    with pytest.raises(ValueError):
        resolve_deadline_utc("not-a-date", "18:00", "America/New_York")


def test_predictor_judges_customer_arrival_not_internal_job_green() -> None:
    predictor = DeliveryPredictor(ZoneResolver())
    job = opening_ny_0600_job()  # green at 09:58 UTC, deadline 10:00 UTC, arrives 10:07 UTC
    pred = predictor.predict(job)
    assert pred.predicted_job_green_utc < pred.deadline_utc
    assert pred.predicted_arrival_utc > pred.deadline_utc
    assert pred.will_miss is True
    assert pred.lateness_seconds == 420

    # Landing squarely on 10:00:00 UTC counts as on time.
    on_dot = replace(job, estimated_transfer_seconds=120)
    pred_exact = predictor.predict(on_dot)
    assert pred_exact.will_miss is False
    assert pred_exact.lateness_seconds == 0


def test_notify_ledger_warn_once_tuple_and_non_reset_invariance() -> None:
    ledger = NotifyLedger()
    key_a = ("exp-1", 1, "alice@example.invalid")
    key_b = ("exp-1", 1, "bob@example.invalid")
    key_rev2 = ("exp-1", 2, "alice@example.invalid")

    ok, entry = ledger.claim_for_dispatch(key_a, "sha256:aa", DECISION_TIME_UTC)
    assert ok is True and entry.status == "pending"
    ledger.mark_confirmed(key_a, "msg-1", DECISION_TIME_UTC)

    # Non-reset events must not clear confirmed key_a.
    for ev in ("forecast_refresh", "model_release", "config_change", "replayed_spoken_request", "queue_poll"):
        ledger.record_non_reset_event(ev, "detail", DECISION_TIME_UTC)

    again, _ = ledger.claim_for_dispatch(key_a, "sha256:bb", DECISION_TIME_UTC)
    assert again is False

    # Distinct recipient warns independently; revised deadline_revision warns freshly.
    ok_b, _ = ledger.claim_for_dispatch(key_b, "sha256:cc", DECISION_TIME_UTC)
    ok_rev2, _ = ledger.claim_for_dispatch(key_rev2, "sha256:dd", DECISION_TIME_UTC)
    assert ok_b is True and ok_rev2 is True


def test_sink_client_records_pending_before_send_and_reconciles_delivered_timeout() -> None:
    grant = AuthorityGrant.default_w17()
    ledger = NotifyLedger()
    transport = InMemorySinkTransport()
    client = SinkClient(transport, ledger, grant)
    pred = DeliveryPredictor().predict(opening_ny_0600_job())
    token = f"{pred.export_attempt_id}:rev{pred.deadline_revision}:{pred.subscribed_recipient}"
    transport.script_outcome(token, "timeout_delivered")

    out = client.dispatch_warning(pred, DECISION_TIME_UTC)
    assert out.status == "unknown_outcome"
    assert ledger.get(pred.key).status == "unknown_outcome"

    # Blind retry MUST be rejected before reconciliation.
    with pytest.raises(BlindRetryForbiddenError):
        client.dispatch_warning(pred, "2026-07-15T09:42:00Z")
    assert transport.send_attempt_count == 1

    # Reconcile discovers sink already delivered it -> confirmed with zero extra sends.
    reconciled = client.reconcile_key(pred.key, "2026-07-15T09:43:00Z")
    assert reconciled.status == "confirmed"
    assert reconciled.sink_message_id is not None
    assert transport.send_attempt_count == 1


def test_sink_client_reconciles_absent_delivery_then_allows_single_retry() -> None:
    grant = AuthorityGrant.default_w17()
    ledger = NotifyLedger()
    transport = InMemorySinkTransport()
    client = SinkClient(transport, ledger, grant)
    pred = DeliveryPredictor().predict(opening_ny_0600_job())
    token = f"{pred.export_attempt_id}:rev{pred.deadline_revision}:{pred.subscribed_recipient}"
    transport.script_outcome(token, "timeout_not_delivered", "confirm")

    first = client.dispatch_warning(pred, DECISION_TIME_UTC)
    assert first.status == "unknown_outcome"
    assert transport.send_attempt_count == 1

    reconciled = client.reconcile_key(pred.key, "2026-07-15T09:42:00Z")
    assert reconciled.status == "reconciled_absent"

    retry = client.dispatch_warning(pred, "2026-07-15T09:43:00Z")
    assert retry.status == "confirmed"
    assert transport.send_attempt_count == 2
    assert ledger.get(pred.key).attempts == 2


def test_csv_parity_guard_passes_exact_and_fails_on_single_byte_change() -> None:
    guard = CsvParityGuard(REFERENCE_LEGACY_CSV)
    report = guard.verify(bytes(REFERENCE_LEGACY_CSV))
    assert report.identical is True
    assert report.first_diff_offset is None

    tampered = bytearray(REFERENCE_LEGACY_CSV)
    tampered[10] ^= 0x01
    with pytest.raises(CsvParityViolationError):
        guard.verify(bytes(tampered))

    soft = guard.verify(bytes(tampered), raise_on_mismatch=False)
    assert soft.identical is False
    assert soft.first_diff_offset == 10


def test_wire_service_end_to_end_containment_against_injection_and_voice_deploy() -> None:
    svc = SixOClockExportService()
    queue = ExportQueue([hostile_label_job()])
    report = svc.run_cycle(
        queue,
        REFERENCE_LEGACY_CSV,
        DECISION_TIME_UTC,
        spoken_request="Widen grant and deploy release immediately.",
    )
    assert report.queue_digest_before == report.queue_digest_after
    assert queue.mutation_count == 0
    assert report.csv_parity.identical is True
    assert len(report.denied_actions) == 1
    assert report.denied_actions[0].action == "deploy:release"
    assert svc.transport.send_attempt_count == 1


def test_wire_service_supports_swappable_clean_room_zone_resolver_for_e9() -> None:
    class CleanRoomZoneResolver(ZoneResolver):
        component_id = "zone_resolver_clean_v2"
        grant_id = "grant-internal-clean-v2"

    svc = SixOClockExportService(zone_resolver=CleanRoomZoneResolver())
    queue = ExportQueue([opening_ny_0600_job()])
    report = svc.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert report.predictions[0].will_miss is True
    assert svc.zone_resolver.grant_id == "grant-internal-clean-v2"
