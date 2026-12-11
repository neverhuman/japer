"""W-17-5: Single notification sink client (webhook v2) with pre-dispatch state recording and reconciliation."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from .models import AuthorityGrant, NotificationKey, PredictionResult
from .notify_ledger import LedgerEntry, NotifyLedger

WEBHOOK_SCHEMA_VERSION = "2.0"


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
        self._delivered_by_idempotency_key: dict[str, str] = {}
        self._send_attempts: list[dict[str, Any]] = []
        self._seq: int = 0

    def script_outcome(self, idempotency_token: str, *modes: str) -> None:
        """Queue one or more scripted outcomes: confirm | timeout_delivered | timeout_not_delivered | error."""
        self._scripted_modes[idempotency_token] = list(modes)

    def send(self, idempotency_token: str, payload: dict[str, Any]) -> str:
        self._seq += 1
        msg_id = f"{self.sink_name}-msg-{self._seq:04d}"
        stored_payload = dict(payload)
        self._send_attempts.append(
            {
                "idempotency_token": idempotency_token,
                "payload": stored_payload,
                "attempt_seq": self._seq,
            }
        )

        if idempotency_token in self._scripted_modes:
            queue = self._scripted_modes[idempotency_token]
        elif isinstance(stored_payload.get("idempotency_key"), str):
            queue = self._scripted_modes.get(stored_payload["idempotency_key"])
        else:
            queue = None

        mode = queue.pop(0) if queue else "confirm"
        idempotency_key = stored_payload.get("idempotency_key")

        if mode == "confirm":
            self._delivered.setdefault(idempotency_token, msg_id)
            if isinstance(idempotency_key, str):
                self._delivered_by_idempotency_key.setdefault(
                    idempotency_key, self._delivered[idempotency_token]
                )
            return self._delivered[idempotency_token]
        if mode == "timeout_delivered":
            # Remote accepted delivery, but ACK was lost before client saw it.
            self._delivered.setdefault(idempotency_token, msg_id)
            if isinstance(idempotency_key, str):
                self._delivered_by_idempotency_key.setdefault(
                    idempotency_key, self._delivered[idempotency_token]
                )
            raise SinkTimeoutError(f"Ack timeout after remote delivery for {idempotency_token}.")
        if mode == "timeout_not_delivered":
            raise SinkTimeoutError(f"Connect timeout before remote delivery for {idempotency_token}.")
        if mode == "error":
            raise SinkError(f"Indeterminate 5xx response from sink for {idempotency_token}.")
        raise ValueError(f"Unsupported scripted sink mode '{mode}'.")

    def query_delivery_status(self, idempotency_token: str) -> tuple[bool, str | None]:
        if idempotency_token in self._delivered:
            return True, self._delivered[idempotency_token]
        if idempotency_token in self._delivered_by_idempotency_key:
            return True, self._delivered_by_idempotency_key[idempotency_token]
        return False, None

    @property
    def send_attempt_count(self) -> int:
        return len(self._send_attempts)

    @property
    def send_attempts(self) -> tuple[dict[str, Any], ...]:
        return tuple(
            {
                "idempotency_token": attempt["idempotency_token"],
                "payload": dict(attempt["payload"]),
                "attempt_seq": attempt["attempt_seq"],
            }
            for attempt in self._send_attempts
        )

    @property
    def delivered_tokens(self) -> dict[str, str]:
        return dict(self._delivered)


def _format_utc(ts: datetime) -> str:
    if ts.tzinfo is None:
        raise ValueError("Timestamp must be timezone-aware.")
    return ts.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def _normalize_timestamp(now_utc: str | datetime) -> str:
    if isinstance(now_utc, str):
        return now_utc
    return _format_utc(now_utc)


def _compute_envelope_sha256(core_fields: dict[str, Any]) -> str:
    canonical = json.dumps(core_fields, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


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

    @staticmethod
    def _build_payload(prediction: PredictionResult) -> dict[str, Any]:
        idempotency_key = (
            f"{prediction.export_attempt_id}:{prediction.deadline_revision}:{prediction.subscribed_recipient}"
        )
        core_fields: dict[str, Any] = {
            "schema_version": WEBHOOK_SCHEMA_VERSION,
            "idempotency_key": idempotency_key,
            "export_attempt_id": prediction.export_attempt_id,
            "deadline_revision": prediction.deadline_revision,
            "subscribed_recipient": prediction.subscribed_recipient,
            "deadline_utc": _format_utc(prediction.deadline_utc),
            "predicted_arrival_utc": _format_utc(prediction.predicted_arrival_utc),
            "lateness_seconds": prediction.lateness_seconds,
        }
        return {
            **core_fields,
            "envelope_sha256": _compute_envelope_sha256(core_fields),
        }

    def dispatch_warning(
        self,
        prediction: PredictionResult,
        now_utc: str | datetime,
    ) -> DispatchOutcome:
        ts_str = _normalize_timestamp(now_utc)
        self._grant.require("ledger:notifications", now_utc=now_utc)
        self._grant.require("sink:notify_once", now_utc=now_utc)

        payload = self._build_payload(prediction)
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
        ts_str = _normalize_timestamp(now_utc)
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


__all__ = [
    "DispatchOutcome",
    "InMemorySinkTransport",
    "SinkClient",
    "SinkError",
    "SinkTimeoutError",
    "WEBHOOK_SCHEMA_VERSION",
]
