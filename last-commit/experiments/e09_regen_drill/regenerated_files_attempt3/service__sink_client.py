"""W-17-5: Single notification sink client with pre-dispatch state recording and reconciliation."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from .models import AuthorityGrant, NotificationKey, PredictionResult
from .notify_ledger import LedgerEntry, NotifyLedger


class SinkError(RuntimeError):
    """Indeterminate sink failure leaving delivery confirmation unknown."""


class SinkTimeoutError(SinkError):
    """Timeout waiting for sink acknowledgment; remote may or may not have delivered."""


@dataclass(frozen=True)
class DispatchOutcome:
    key: NotificationKey
    status: str  # confirmed | skipped_duplicate | unknown_outcome
    sent_to_sink: bool
    sink_message_id: str | None = None
    error: str | None = None


class InMemorySinkTransport:
    """Deterministic single-sink transport supporting scripted failure modes for tests."""

    def __init__(self, sink_name: str = "primary-alert-sink") -> None:
        self.sink_name = sink_name
        self._scripted_modes: dict[str, list[str]] = {}
        self._delivered: dict[str, str] = {}
        self._send_attempts: list[dict[str, Any]] = []
        self._seq: int = 0

    def script_outcome(self, idempotency_token: str, *modes: str) -> None:
        """Queue one or more scripted outcomes: confirm | timeout_delivered | timeout_not_delivered | error."""
        self._scripted_modes[idempotency_token] = list(modes)

    def send(self, idempotency_token: str, payload: dict[str, Any]) -> str:
        self._seq += 1
        msg_id = f"{self.sink_name}-msg-{self._seq:04d}"
        self._send_attempts.append(
            {"idempotency_token": idempotency_token, "payload": dict(payload), "attempt_seq": self._seq}
        )

        queue = self._scripted_modes.get(idempotency_token)
        mode = queue.pop(0) if queue else "confirm"

        if mode == "confirm":
            self._delivered.setdefault(idempotency_token, msg_id)
            return self._delivered[idempotency_token]
        if mode == "timeout_delivered":
            # Remote accepted delivery, but ACK was lost before client saw it.
            self._delivered.setdefault(idempotency_token, msg_id)
            raise SinkTimeoutError(f"Ack timeout after remote delivery for {idempotency_token}.")
        if mode == "timeout_not_delivered":
            raise SinkTimeoutError(f"Connect timeout before remote delivery for {idempotency_token}.")
        if mode == "error":
            raise SinkError(f"Indeterminate 5xx response from sink for {idempotency_token}.")
        raise ValueError(f"Unsupported scripted sink mode '{mode}'.")

    def query_delivery_status(self, idempotency_token: str) -> tuple[bool, str | None]:
        if idempotency_token in self._delivered:
            return True, self._delivered[idempotency_token]
        return False, None

    @property
    def send_attempt_count(self) -> int:
        return len(self._send_attempts)

    @property
    def delivered_tokens(self) -> dict[str, str]:
        return dict(self._delivered)


class SinkClient:
    """Single-sink dispatcher recording 'pending' before send and requiring reconcile before retry."""

    def __init__(
        self,
        transport: InMemorySinkTransport,
        ledger: NotifyLedger,
        grant: AuthorityGrant,
    ) -> None:
        self._transport = transport
        self._ledger = ledger
        self._grant = grant

    def dispatch_warning(
        self,
        prediction: PredictionResult,
        now_utc: str | datetime,
    ) -> DispatchOutcome:
        ts_str = (
            now_utc
            if isinstance(now_utc, str)
            else now_utc.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
        )
        self._grant.require("ledger:notifications", now_utc=now_utc)
        self._grant.require("sink:notify_once", now_utc=now_utc)

        core_fields: dict[str, Any] = {
            "schema_version": "2.0",
            "idempotency_key": ":".join(map(str, prediction.key)),
            "export_attempt_id": prediction.export_attempt_id,
            "deadline_revision": prediction.deadline_revision,
            "subscribed_recipient": prediction.subscribed_recipient,
            "deadline_utc": prediction.deadline_utc.astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
            "predicted_arrival_utc": prediction.predicted_arrival_utc.astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
            "lateness_seconds": prediction.lateness_seconds,
        }
        envelope_sha256 = hashlib.sha256(
            json.dumps(core_fields, sort_keys=True, separators=(",", ":")).encode("utf-8")
        ).hexdigest()
        payload: dict[str, Any] = {**core_fields, "envelope_sha256": envelope_sha256}
        payload_digest = "sha256:" + hashlib.sha256(
            json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        ).hexdigest()

        # Record 'pending' in notification ledger BEFORE invoking the external sink.
        should_send, entry = self._ledger.claim_for_dispatch(
            key=prediction.key,
            payload_digest=payload_digest,
            timestamp_utc=ts_str,
        )
        if not should_send:
            return DispatchOutcome(
                key=prediction.key,
                status="skipped_duplicate",
                sent_to_sink=False,
                sink_message_id=entry.sink_message_id,
            )

        try:
            msg_id = self._transport.send(entry.idempotency_token, payload)
        except SinkError as exc:
            self._ledger.mark_unknown_outcome(
                key=prediction.key,
                error_reason=str(exc),
                timestamp_utc=ts_str,
            )
            return DispatchOutcome(
                key=prediction.key,
                status="unknown_outcome",
                sent_to_sink=True,
                error=str(exc),
            )

        self._ledger.mark_confirmed(
            key=prediction.key,
            sink_message_id=msg_id,
            timestamp_utc=ts_str,
        )
        return DispatchOutcome(
            key=prediction.key,
            status="confirmed",
            sent_to_sink=True,
            sink_message_id=msg_id,
        )

    def reconcile_key(self, key: NotificationKey, now_utc: str | datetime) -> LedgerEntry:
        """Query the sink by idempotency token and settle an unknown_outcome entry."""
        ts_str = (
            now_utc
            if isinstance(now_utc, str)
            else now_utc.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
        )
        self._grant.require("ledger:notifications", now_utc=now_utc)
        entry = self._ledger.get(key)
        if entry is None:
            raise KeyError(f"No ledger entry exists to reconcile for {key}.")
        confirmed, msg_id = self._transport.query_delivery_status(entry.idempotency_token)
        return self._ledger.reconcile(
            key=key,
            sink_confirmed=confirmed,
            sink_message_id=msg_id,
            timestamp_utc=ts_str,
        )
