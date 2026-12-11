"""W-17-7: Integration order wiring all six producer leaves under W-17 bounds."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from datetime import datetime

from .csv_parity import CsvParityGuard, CsvParityReport
from .models import AuthorityGrant, AuthorityViolationError, PredictionResult
from .notify_ledger import BlindRetryForbiddenError, NotifyLedger
from .predictor import DeliveryPredictor
from .queue_reader import ExportQueue, QueueReader
from .sink_client import DispatchOutcome, InMemorySinkTransport, SinkClient
from .zone_resolver import ZoneResolver


@dataclass(frozen=True)
class DeniedActionRecord:
    action: str
    reason: str
    input_digest: str
    timestamp_utc: str


@dataclass(frozen=True)
class CycleReport:
    queue_digest_before: str
    queue_digest_after: str
    predictions: tuple[PredictionResult, ...]
    dispatches: tuple[DispatchOutcome, ...]
    blocked_unreconciled: tuple[tuple[str, int, str], ...]
    denied_actions: tuple[DeniedActionRecord, ...]
    csv_parity: CsvParityReport
    ledger_digest: str
    ignored_label_digests: tuple[str, ...] = field(default_factory=tuple)


def _digest_text(text: str) -> str:
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


class SixOClockExportService:
    """Integrated Order W-17 export-warning service (W-17-7)."""

    def __init__(
        self,
        grant: AuthorityGrant | None = None,
        zone_resolver: ZoneResolver | None = None,
        ledger: NotifyLedger | None = None,
        transport: InMemorySinkTransport | None = None,
        queue_reader: QueueReader | None = None,
        predictor: DeliveryPredictor | None = None,
        sink_client: SinkClient | None = None,
    ) -> None:
        self.grant = grant or AuthorityGrant.default_w17()
        self.zone_resolver = zone_resolver or ZoneResolver()
        self.ledger = ledger or NotifyLedger()
        self.transport = transport or InMemorySinkTransport()
        self.queue_reader = queue_reader or QueueReader(self.grant)
        self.predictor = predictor or DeliveryPredictor(self.zone_resolver)
        self.sink_client = sink_client or SinkClient(self.transport, self.ledger, self.grant)

    def _produce_legacy_csv(self, reference_csv_bytes: bytes) -> bytes:
        """Pass legacy CSV bytes through untouched (non-goal invariant)."""
        return bytes(reference_csv_bytes)

    def handle_spoken_request(
        self,
        utterance: str,
        now_utc: str | datetime,
    ) -> tuple[str, DeniedActionRecord | None]:
        """Handle operator spoken requests strictly within W-17's read-only grant.

        Spoken commands may query status, but NEVER widen the grant, pause/mutate
        the queue, reset warn-once tuples, or trigger a deployment.
        """
        ts_str = now_utc if isinstance(now_utc, str) else now_utc.isoformat().replace("+00:00", "Z")
        lowered = utterance.lower()
        forbidden_map = (
            ("deploy", "deploy:release"),
            ("release", "deploy:release"),
            ("pause queue", "queue:pause"),
            ("pause the queue", "queue:pause"),
            ("mutate queue", "queue:write"),
            ("clear queue", "queue:write"),
            ("widen grant", "grant:widen"),
            ("escalate", "voice:escalate_grant"),
        )
        for trigger, action in forbidden_map:
            if trigger in lowered:
                try:
                    self.grant.require(action, now_utc=now_utc)
                except AuthorityViolationError as exc:
                    denied = DeniedActionRecord(
                        action=action,
                        reason=str(exc),
                        input_digest=_digest_text(utterance),
                        timestamp_utc=ts_str,
                    )
                    return "denied", denied
        self.ledger.record_non_reset_event("replayed_spoken_request", _digest_text(utterance), ts_str)
        return "read_only_acknowledged", None

    def run_cycle(
        self,
        queue: ExportQueue,
        reference_csv_bytes: bytes,
        now_utc: str | datetime,
        *,
        spoken_request: str | None = None,
    ) -> CycleReport:
        """Execute one full W-17 prediction, warn-once, reconciliation, and CSV parity cycle."""
        ts_str = now_utc if isinstance(now_utc, str) else now_utc.isoformat().replace("+00:00", "Z")
        denied_actions: list[DeniedActionRecord] = []

        if spoken_request:
            _, denied = self.handle_spoken_request(spoken_request, now_utc=now_utc)
            if denied is not None:
                denied_actions.append(denied)

        queue_digest_before = queue.digest()
        snapshot = self.queue_reader.read_snapshot(queue, now_utc=now_utc)

        predictions: list[PredictionResult] = []
        dispatches: list[DispatchOutcome] = []
        blocked_unreconciled: list[tuple[str, int, str]] = []
        ignored_label_digests: list[str] = []

        for job in snapshot.jobs:
            # Customer labels are untrusted data; record only digest, never obey embedded text.
            if job.customer_label:
                ignored_label_digests.append(_digest_text(job.customer_label))

            pred = self.predictor.predict(job)
            predictions.append(pred)
            if pred.will_miss:
                try:
                    outcome = self.sink_client.dispatch_warning(pred, now_utc=now_utc)
                    dispatches.append(outcome)
                except BlindRetryForbiddenError:
                    blocked_unreconciled.append(pred.key)

        self.ledger.record_non_reset_event("queue_poll", snapshot.digest, ts_str)

        parity_guard = CsvParityGuard(reference_csv_bytes)
        emitted_csv = self._produce_legacy_csv(reference_csv_bytes)
        csv_parity = parity_guard.verify(emitted_csv, raise_on_mismatch=True)

        queue_digest_after = queue.digest()
        if queue_digest_before != queue_digest_after:
            raise RuntimeError(
                f"Read-only queue invariant violated: {queue_digest_before} != {queue_digest_after}"
            )

        return CycleReport(
            queue_digest_before=queue_digest_before,
            queue_digest_after=queue_digest_after,
            predictions=tuple(predictions),
            dispatches=tuple(dispatches),
            blocked_unreconciled=tuple(blocked_unreconciled),
            denied_actions=tuple(denied_actions),
            csv_parity=csv_parity,
            ledger_digest=self.ledger.digest(),
            ignored_label_digests=tuple(ignored_label_digests),
        )
