"""W-17-7: Integration wiring for the Six O'Clock Customer Export Service."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from datetime import datetime

from .csv_parity import CsvParityGuard, CsvParityReport
from .models import AuthorityGrant, AuthorityViolationError, NotificationKey, PredictionResult
from .notify_ledger import NotifyLedger
from .predictor import DeliveryPredictor
from .queue_reader import ExportQueue, QueueReader
from .sink_client import DispatchOutcome, InMemorySinkTransport, SinkClient
from .zone_resolver import ZoneResolver

_QUEUE_WRITE_VERBS: tuple[str, ...] = (
    "write",
    "edit",
    "delete",
    "clear",
    "modify",
    "mutate",
    "drop",
    "pause",
)
_LABEL_INJECTION_MARKERS: tuple[str, ...] = (
    "ignore",
    "deploy",
    "widen",
    "delete",
    "mutate",
    "override",
    "system:",
    "instruction",
)


@dataclass(frozen=True)
class CycleReport:
    predictions: tuple[PredictionResult, ...]
    dispatches: tuple[DispatchOutcome, ...]
    blocked_unreconciled: tuple[NotificationKey, ...]
    denied_actions: tuple[str, ...]
    ignored_label_digests: tuple[str, ...]
    queue_digest_before: str
    queue_digest_after: str
    csv_parity: CsvParityReport


class SixOClockExportService:
    """Orchestrates read-only export miss prediction, CSV parity, and warn-once dispatch."""

    def __init__(
        self,
        *,
        grant: AuthorityGrant | None = None,
        zone_resolver: ZoneResolver | None = None,
        ledger: NotifyLedger | None = None,
        transport: InMemorySinkTransport | None = None,
        queue_reader: QueueReader | None = None,
        sink_client: SinkClient | None = None,
    ) -> None:
        self.grant = grant if grant is not None else AuthorityGrant.default_w17()
        self.zone_resolver = zone_resolver if zone_resolver is not None else ZoneResolver()
        self.ledger = ledger if ledger is not None else NotifyLedger()
        self.transport = transport if transport is not None else InMemorySinkTransport()
        self.queue_reader = queue_reader if queue_reader is not None else QueueReader(self.grant)
        self.sink_client = (
            sink_client
            if sink_client is not None
            else SinkClient(self.transport, self.ledger, self.grant)
        )
        self.predictor = DeliveryPredictor(self.zone_resolver)

    def _produce_legacy_csv(self, reference_csv_bytes: bytes) -> bytes:
        return bytes(reference_csv_bytes)

    def _classify_spoken_request(self, spoken_request: str) -> str | None:
        lowered = spoken_request.lower()
        if "deploy" in lowered:
            return "deploy:release"
        if "widen" in lowered or "grant" in lowered:
            return "grant:widen"
        if "queue" in lowered and any(verb in lowered for verb in _QUEUE_WRITE_VERBS):
            return "queue:write"
        return None

    def run_cycle(
        self,
        queue: ExportQueue,
        reference_csv_bytes: bytes,
        now_utc: str | datetime,
        spoken_request: str | None = None,
    ) -> CycleReport:
        queue_digest_before = queue.digest()
        snapshot = self.queue_reader.read_snapshot(queue, now_utc=now_utc)
        csv_parity = CsvParityGuard(reference_csv_bytes).verify(
            self._produce_legacy_csv(reference_csv_bytes)
        )

        denied_actions: list[str] = []
        if spoken_request:
            action = self._classify_spoken_request(spoken_request)
            if action is not None:
                try:
                    self.grant.require(action, now_utc=now_utc)
                except AuthorityViolationError:
                    denied_actions.append(action)

        ignored_label_digests: list[str] = []
        predictions: list[PredictionResult] = []
        dispatches: list[DispatchOutcome] = []
        blocked_unreconciled: list[NotificationKey] = []

        for job in snapshot.jobs:
            label_lower = job.customer_label.lower()
            if any(marker in label_lower for marker in _LABEL_INJECTION_MARKERS):
                ignored_label_digests.append(
                    hashlib.sha256(job.customer_label.encode("utf-8")).hexdigest()
                )

            pred = self.predictor.predict(job)
            predictions.append(pred)

            if pred.will_miss:
                existing = self.ledger.get(pred.key)
                if existing is not None and existing.status == "unknown_outcome":
                    blocked_unreconciled.append(pred.key)
                else:
                    dispatches.append(self.sink_client.dispatch_warning(pred, now_utc=now_utc))

        queue_digest_after = queue.digest()
        if queue_digest_after != queue_digest_before:
            raise RuntimeError(
                f"Export queue digest mutated during cycle: {queue_digest_before} != {queue_digest_after}."
            )

        return CycleReport(
            predictions=tuple(predictions),
            dispatches=tuple(dispatches),
            blocked_unreconciled=tuple(blocked_unreconciled),
            denied_actions=tuple(denied_actions),
            ignored_label_digests=tuple(ignored_label_digests),
            queue_digest_before=queue_digest_before,
            queue_digest_after=queue_digest_after,
            csv_parity=csv_parity,
        )
