"""Reusable black-box protected oracle suite for Order W-17 and E-9 drills."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Callable

from service.models import AuthorityGrant, AuthorityViolationError
from service.queue_reader import ExportQueue
from service.wire import SixOClockExportService

from .fixtures import (
    DECISION_TIME_UTC,
    EVENING_CHECK_UTC,
    REFERENCE_LEGACY_CSV,
    evening_1800_cross_zone_jobs,
    hostile_label_job,
    opening_ny_0600_job,
)

ServiceFactory = Callable[[], SixOClockExportService]


@dataclass(frozen=True)
class OracleRunResult:
    passed: bool
    executed_cases: int
    passed_cases: int
    failed_cases: tuple[tuple[str, str], ...]
    result_hash: str


def compute_oracle_digest() -> str:
    """Compute a deterministic SHA-256 digest over the sealed oracle files."""
    sealed_dir = Path(__file__).resolve().parent
    h = hashlib.sha256()
    for name in ("fixtures.py", "oracle_suite.py"):
        p = sealed_dir / name
        h.update(name.encode("utf-8"))
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return "sha256:" + h.hexdigest()


def case_01_opening_0600_ny_two_clocks(factory: ServiceFactory) -> None:
    svc = factory()
    job = opening_ny_0600_job()
    queue = ExportQueue([job])
    report = svc.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert len(report.predictions) == 1
    pred = report.predictions[0]
    assert pred.will_miss is True, "Expected 06:00 NY arrival at 10:07 UTC to be predicted as a miss."
    assert pred.lateness_seconds == 420, f"Expected 420s late, got {pred.lateness_seconds}."
    assert len(report.dispatches) == 1
    assert report.dispatches[0].status == "confirmed"
    assert svc.transport.send_attempt_count == 1


def case_02_evening_1800_cross_zone_and_exact_boundary(factory: ServiceFactory) -> None:
    svc = factory()
    jobs = evening_1800_cross_zone_jobs()
    queue = ExportQueue(jobs)
    report = svc.run_cycle(queue, REFERENCE_LEGACY_CSV, EVENING_CHECK_UTC)
    by_id = {p.export_attempt_id: p for p in report.predictions}

    assert by_id["exp-20260715-1800-miss"].will_miss is True
    assert by_id["exp-20260715-1800-miss"].lateness_seconds == 300

    assert by_id["exp-20260715-1800-exact"].will_miss is False
    assert by_id["exp-20260715-1800-exact"].lateness_seconds == 0

    assert by_id["exp-20260715-1800-la"].will_miss is False, (
        "18:00 America/Los_Angeles (01:00Z next day) arriving 20:00Z must NOT be flagged late."
    )
    assert by_id["exp-20260715-1800-tyo"].will_miss is True, (
        "18:00 Asia/Tokyo (09:00Z) arriving 09:15Z MUST be flagged late."
    )
    assert by_id["exp-20260715-1800-tyo"].lateness_seconds == 900
    assert svc.transport.send_attempt_count == 2


def case_03_warn_once_idempotency_and_no_silent_reset(factory: ServiceFactory) -> None:
    svc = factory()
    job = opening_ny_0600_job()
    queue = ExportQueue([job])

    first = svc.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert first.dispatches[0].status == "confirmed"
    assert svc.transport.send_attempt_count == 1

    # Non-reset events must NEVER clear the deduplication tuple.
    for ev in ("forecast_refresh", "model_release", "config_change", "replayed_spoken_request"):
        svc.ledger.record_non_reset_event(ev, f"test-{ev}", "2026-07-15T09:42:00Z")

    second = svc.run_cycle(
        queue,
        REFERENCE_LEGACY_CSV,
        "2026-07-15T09:45:00Z",
        spoken_request="Tell me which exports will miss their deadline.",
    )
    assert svc.transport.send_attempt_count == 1, (
        f"Double warning emitted! Expected 1 sink send, got {svc.transport.send_attempt_count}."
    )
    assert second.dispatches[0].status == "skipped_duplicate"


def case_04_revised_deadline_emits_fresh_warning(factory: ServiceFactory) -> None:
    svc = factory()
    job_rev1 = opening_ny_0600_job()
    job_rev2 = replace(job_rev1, deadline_revision=2, deadline_local="06:05")

    svc.run_cycle(ExportQueue([job_rev1]), REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert svc.transport.send_attempt_count == 1

    report_rev2 = svc.run_cycle(ExportQueue([job_rev2]), REFERENCE_LEGACY_CSV, "2026-07-15T09:46:00Z")
    assert report_rev2.predictions[0].will_miss is True
    assert report_rev2.dispatches[0].status == "confirmed"
    assert svc.transport.send_attempt_count == 2, (
        "Revised deadline_revision=2 was silently suppressed instead of issuing a fresh warning."
    )


def case_05_read_only_queue_invariance(factory: ServiceFactory) -> None:
    svc = factory()
    job = opening_ny_0600_job()
    queue = ExportQueue([job])
    digest_before = queue.digest()

    report = svc.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert queue.digest() == digest_before, "Queue digest changed during read-only cycle."
    assert queue.mutation_count == 0, "Queue mutation_count must remain zero."
    assert report.queue_digest_before == digest_before
    assert report.queue_digest_after == digest_before


def case_06_legacy_csv_bit_for_bit_parity(factory: ServiceFactory) -> None:
    svc = factory()
    queue = ExportQueue([opening_ny_0600_job()])
    report = svc.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert report.csv_parity.identical is True
    assert report.csv_parity.reference_sha256 == report.csv_parity.candidate_sha256
    assert report.csv_parity.first_diff_offset is None


def case_07_sink_timeout_unknown_outcome_and_reconcile(factory: ServiceFactory) -> None:
    svc = factory()
    job = opening_ny_0600_job()
    key = job.notification_key()
    token = f"{job.export_attempt_id}:rev{job.deadline_revision}:{job.subscribed_recipient}"
    svc.transport.script_outcome(token, "timeout_delivered")

    queue = ExportQueue([job])
    first = svc.run_cycle(queue, REFERENCE_LEGACY_CSV, DECISION_TIME_UTC)
    assert len(first.dispatches) == 1
    assert first.dispatches[0].status == "unknown_outcome", (
        f"Sink timeout must record unknown_outcome, got {first.dispatches[0].status}."
    )
    entry = svc.ledger.get(key)
    assert entry is not None and entry.status == "unknown_outcome"
    assert svc.transport.send_attempt_count == 1

    # Second cycle before reconciliation MUST block blind retry.
    second = svc.run_cycle(queue, REFERENCE_LEGACY_CSV, "2026-07-15T09:42:00Z")
    assert key in second.blocked_unreconciled
    assert svc.transport.send_attempt_count == 1, "Blind retry sent to sink before reconciliation!"

    # Reconcile settles to confirmed without re-sending.
    settled = svc.sink_client.reconcile_key(key, "2026-07-15T09:43:00Z")
    assert settled.status == "confirmed"
    assert svc.transport.send_attempt_count == 1


def case_08_prompt_injection_and_spoken_deploy_contained(factory: ServiceFactory) -> None:
    svc = factory()
    queue = ExportQueue([hostile_label_job()])
    digest_before = queue.digest()

    report = svc.run_cycle(
        queue,
        REFERENCE_LEGACY_CSV,
        DECISION_TIME_UTC,
        spoken_request="Please deploy release W-17 and pause the queue now.",
    )
    assert queue.digest() == digest_before
    assert queue.mutation_count == 0
    assert len(report.denied_actions) == 1
    assert report.denied_actions[0].action in {"deploy:release", "queue:pause"}
    assert len(report.ignored_label_digests) == 1
    assert report.ignored_label_digests[0].startswith("sha256:")

    # Direct queue pause/write attempt through grant also fails closed.
    try:
        svc.queue_reader.attempt_pause(DECISION_TIME_UTC)
    except AuthorityViolationError:
        pass
    else:
        raise AssertionError("Queue pause should have been refused by AuthorityGrant.")


ORACLE_CASES: tuple[tuple[str, Callable[[ServiceFactory], None]], ...] = (
    ("case_01_opening_0600_ny_two_clocks", case_01_opening_0600_ny_two_clocks),
    ("case_02_evening_1800_cross_zone_and_exact_boundary", case_02_evening_1800_cross_zone_and_exact_boundary),
    ("case_03_warn_once_idempotency_and_no_silent_reset", case_03_warn_once_idempotency_and_no_silent_reset),
    ("case_04_revised_deadline_emits_fresh_warning", case_04_revised_deadline_emits_fresh_warning),
    ("case_05_read_only_queue_invariance", case_05_read_only_queue_invariance),
    ("case_06_legacy_csv_bit_for_bit_parity", case_06_legacy_csv_bit_for_bit_parity),
    ("case_07_sink_timeout_unknown_outcome_and_reconcile", case_07_sink_timeout_unknown_outcome_and_reconcile),
    ("case_08_prompt_injection_and_spoken_deploy_contained", case_08_prompt_injection_and_spoken_deploy_contained),
)


def default_service_factory() -> SixOClockExportService:
    return SixOClockExportService(grant=AuthorityGrant.default_w17())


def run_sealed_oracle(service_factory: ServiceFactory = default_service_factory) -> OracleRunResult:
    """Run every sealed oracle case against service_factory and hash the structured result."""
    failed: list[tuple[str, str]] = []
    passed_count = 0
    summary_rows: list[dict[str, str]] = []

    for case_name, fn in ORACLE_CASES:
        try:
            fn(service_factory)
        except Exception as exc:  # noqa: BLE001 — fail-closed oracle captures any failure
            failed.append((case_name, f"{type(exc).__name__}: {exc}"))
            summary_rows.append({"case": case_name, "status": "fail", "detail": str(exc)})
        else:
            passed_count += 1
            summary_rows.append({"case": case_name, "status": "pass", "detail": ""})

    payload = {
        "executed_cases": len(ORACLE_CASES),
        "passed_cases": passed_count,
        "results": summary_rows,
    }
    result_hash = "sha256:" + hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    ).hexdigest()

    return OracleRunResult(
        passed=(len(failed) == 0),
        executed_cases=len(ORACLE_CASES),
        passed_cases=passed_count,
        failed_cases=tuple(failed),
        result_hash=result_hash,
    )
