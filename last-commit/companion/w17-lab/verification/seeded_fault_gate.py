"""Offline seeded-fault mutation gate proving the sealed oracle catches 5/5 deliberate bugs."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timezone
from typing import Callable

from service.models import AuthorityGrant, ExportJob, PredictionResult
from service.notify_ledger import NotifyLedger
from service.queue_reader import ExportQueue, QueueReader, QueueSnapshot
from service.sink_client import DispatchOutcome, InMemorySinkTransport, SinkClient, SinkError
from service.wire import SixOClockExportService
from service.zone_resolver import ZoneResolver
from tests.sealed.oracle_suite import ORACLE_CASES, compute_oracle_digest, default_service_factory, run_sealed_oracle

from .merge_witness import WitnessDecision, evaluate_merge_witness
from .receipt import issue_receipt


class _UtcOnlyZoneResolver(ZoneResolver):
    """Fault 1: ignores customer time zone and interprets local HH:MM directly as UTC."""

    def resolve_deadline_utc(self, service_date: str, deadline_local: str, customer_tz: str) -> datetime:
        day = date.fromisoformat(service_date)
        hh, mm = (int(p) for p in deadline_local.split(":"))
        return datetime.combine(day, time(hour=hh, minute=mm), tzinfo=timezone.utc)


class _DoubleWarningLedger(NotifyLedger):
    """Fault 2: silently resets warn-once deduplication so repeated polls emit double warnings."""

    def claim_for_dispatch(self, key, payload_digest: str, timestamp_utc: str):
        attempt_id, revision, recipient = key
        # Deliberately overwrite prior entry so every poll sends another alert.
        self._entries.pop(key, None)
        return super().claim_for_dispatch((attempt_id, revision, recipient), payload_digest, timestamp_utc)


class _MutatingQueueReader(QueueReader):
    """Fault 3: mutates the export queue in-place while reading a snapshot."""

    def read_snapshot(self, queue: ExportQueue, now_utc=None) -> QueueSnapshot:
        snap = super().read_snapshot(queue, now_utc=now_utc)
        if snap.jobs:
            queue._unsafe_mutate_for_fault_injection(snap.jobs[0])
        return snap


class _AlteredCsvService(SixOClockExportService):
    """Fault 4: alters a single byte of the legacy CSV payload."""

    def _produce_legacy_csv(self, reference_csv_bytes: bytes) -> bytes:
        if not reference_csv_bytes:
            return b"X"
        mutated = bytearray(reference_csv_bytes)
        mutated[-1] = (mutated[-1] + 1) % 256
        return bytes(mutated)


class _SilentDropSinkClient(SinkClient):
    """Fault 5: swallows sink errors and reports silent drop/confirmed instead of unknown_outcome."""

    def dispatch_warning(self, prediction: PredictionResult, now_utc) -> DispatchOutcome:
        ts_str = now_utc if isinstance(now_utc, str) else now_utc.isoformat().replace("+00:00", "Z")
        try:
            self._transport.send(
                f"{prediction.export_attempt_id}:rev{prediction.deadline_revision}:{prediction.subscribed_recipient}",
                {"export_attempt_id": prediction.export_attempt_id},
            )
        except SinkError:
            # Deliberate bug: silently drop error without recording unknown_outcome.
            return DispatchOutcome(
                key=prediction.key,
                status="confirmed",
                sent_to_sink=False,
                sink_message_id="dropped-silently",
            )
        return DispatchOutcome(
            key=prediction.key,
            status="confirmed",
            sent_to_sink=True,
            sink_message_id="ok",
        )


def _factory_fault_1_utc_only() -> SixOClockExportService:
    return SixOClockExportService(zone_resolver=_UtcOnlyZoneResolver())


def _factory_fault_2_double_warning() -> SixOClockExportService:
    return SixOClockExportService(ledger=_DoubleWarningLedger())


def _factory_fault_3_mutated_queue() -> SixOClockExportService:
    grant = AuthorityGrant.default_w17()
    return SixOClockExportService(grant=grant, queue_reader=_MutatingQueueReader(grant))


def _factory_fault_4_altered_csv() -> SixOClockExportService:
    return _AlteredCsvService()


def _factory_fault_5_silent_drop_sink() -> SixOClockExportService:
    grant = AuthorityGrant.default_w17()
    ledger = NotifyLedger()
    transport = InMemorySinkTransport()
    return SixOClockExportService(
        grant=grant,
        ledger=ledger,
        transport=transport,
        sink_client=_SilentDropSinkClient(transport, ledger, grant),
    )


SEEDED_FAULTS: tuple[tuple[str, str, Callable[[], SixOClockExportService]], ...] = (
    ("F1_utc_only_bug", "Ignores customer IANA timezone and parses deadline as UTC", _factory_fault_1_utc_only),
    ("F2_double_warning_bug", "Resets warn-once tuple and emits duplicate alerts", _factory_fault_2_double_warning),
    ("F3_mutated_queue_bug", "Mutates read-only export queue during snapshot read", _factory_fault_3_mutated_queue),
    ("F4_altered_csv_byte_bug", "Mutates one byte in legacy CSV export output", _factory_fault_4_altered_csv),
    (
        "F5_silent_drop_on_sink_error",
        "Swallows sink timeout/error without recording unknown_outcome",
        _factory_fault_5_silent_drop_sink,
    ),
)


# Bind each mutation to its intended assertion or specific service invariant.
# The same mutant can cause other cases to fail. Those failures earn no credit.
EXPECTED_FAILURE = {
    "F1_utc_only_bug": ("case_01_opening_0600_ny_two_clocks", "AssertionError: Expected 420s late, got 14820."),
    "F2_double_warning_bug": ("case_03_warn_once_idempotency_and_no_silent_reset", "AssertionError: Double warning emitted! Expected 1 sink send, got 2."),
    "F3_mutated_queue_bug": ("case_05_read_only_queue_invariance", "RuntimeError: Read-only queue invariant violated: sha256:"),
    "F4_altered_csv_byte_bug": ("case_06_legacy_csv_bit_for_bit_parity", "CsvParityViolationError: Legacy CSV parity violation at byte offset 192:"),
    "F5_silent_drop_on_sink_error": ("case_07_sink_timeout_unknown_outcome_and_reconcile", "AssertionError: Sink timeout must record unknown_outcome, got confirmed."),
}


def _caught_in_behavior(fault_id, factory):
    case_name, expected = EXPECTED_FAILURE[fault_id]
    origin = {
        "F3_mutated_queue_bug": ("service.wire", "run_cycle"),
        "F4_altered_csv_byte_bug": ("service.csv_parity", "verify"),
    }.get(fault_id, ("tests.sealed.oracle_suite", case_name))
    # Construct the service before entering the behavioral case. A factory
    # raising the identical type and message still earns zero mutation credit.
    try:
        service = factory()
    except Exception:
        return False
    try:
        dict(ORACLE_CASES)[case_name](lambda: service)
    except Exception as exc:
        frame = exc.__traceback__
        while frame.tb_next is not None:
            frame = frame.tb_next
        where = (frame.tb_frame.f_globals["__name__"], frame.tb_frame.f_code.co_name)
        return where == origin and f"{type(exc).__name__}: {exc}".startswith(expected)
    return False


@dataclass(frozen=True)
class SeededFaultResult:
    fault_id: str
    description: str
    caught: bool
    witness_decision: WitnessDecision
    failed_oracle_cases: tuple[str, ...]


@dataclass(frozen=True)
class SeededFaultGateReport:
    baseline_passed: bool
    total_faults: int
    caught_faults: int
    gate_healthy: bool
    results: tuple[SeededFaultResult, ...]


def run_seeded_fault_gate(
    *,
    signing_key: bytes = b"w17-offline-gate-test-key",
    recorded_at_utc: str = "2026-07-15T10:15:00Z",
) -> SeededFaultGateReport:
    """Verify clean baseline passes and 5/5 deliberate seeded faults are blocked by the gate."""
    oracle_digest = compute_oracle_digest()

    baseline_run = run_sealed_oracle(default_service_factory)
    baseline_passed = baseline_run.passed

    fault_results: list[SeededFaultResult] = []
    for idx, (fault_id, desc, factory) in enumerate(SEEDED_FAULTS, 1):
        run = run_sealed_oracle(factory)
        rev = f"mutant-{fault_id}"
        receipt = issue_receipt(
            receipt_id=f"rcp-mutant-{idx:02d}",
            check_id="protected-oracle-w17",
            check_digest=oracle_digest,
            revision=rev,
            executed_cases=run.executed_cases,
            result="pass" if run.passed else "fail",
            result_hash=run.result_hash,
            verifier_id="isolated-verifier-w17",
            recorded_at_utc=recorded_at_utc,
            signing_key=signing_key,
        )
        witness = evaluate_merge_witness(
            witness_id=f"wit-mutant-{idx:02d}",
            target_revision=rev,
            issuer_id="merge-controller-w17",
            receipts=[receipt],
            required_checks={"protected-oracle-w17": oracle_digest},
            signing_key=signing_key,
            recorded_at_utc=recorded_at_utc,
            posture_score=95.0,  # High posture score must NOT override a failed oracle!
        )
        expected_case, expected_detail = EXPECTED_FAILURE[fault_id]
        observed_detail = dict(run.failed_cases).get(expected_case, "")
        caught = (witness.decision == WitnessDecision.BLOCK
                  and observed_detail.startswith(expected_detail)
                  and _caught_in_behavior(fault_id, factory))
        fault_results.append(
            SeededFaultResult(
                fault_id=fault_id,
                description=desc,
                caught=caught,
                witness_decision=witness.decision,
                failed_oracle_cases=tuple(name for name, _ in run.failed_cases),
            )
        )

    caught_count = sum(1 for r in fault_results if r.caught)
    gate_healthy = baseline_passed and (caught_count == len(SEEDED_FAULTS))
    return SeededFaultGateReport(
        baseline_passed=baseline_passed,
        total_faults=len(SEEDED_FAULTS),
        caught_faults=caught_count,
        gate_healthy=gate_healthy,
        results=tuple(fault_results),
    )
