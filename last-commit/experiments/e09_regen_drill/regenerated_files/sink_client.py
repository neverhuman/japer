"""W-17-5: Single notification sink client with Webhook Envelope v2, pre-dispatch state recording, and reconciliation."""

from __future__ import annotations

import hashlib
import hmac
import json
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from .models import AuthorityGrant, NotificationKey, PredictionResult
from .notify_ledger import LedgerEntry, NotifyLedger

WEBHOOK_SCHEMA_VERSION = "2.0"
_HEX_LOWER_CHARS = frozenset("0123456789abcdef")
_REQUIRED_V2_FIELDS = frozenset(
    {
        "schema_version",
        "idempotency_key",
        "export_attempt_id",
        "deadline_revision",
        "subscribed_recipient",
        "deadline_utc",
        "predicted_arrival_utc",
        "lateness_seconds",
        "envelope_sha256",
    }
)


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


def _format_utc_z(dt: datetime) -> str:
    if dt.tzinfo is None:
        aware = dt.replace(tzinfo=timezone.utc)
    else:
        aware = dt.astimezone(timezone.utc)
    return aware.isoformat().replace("+00:00", "Z")


def build_idempotency_key(
    export_attempt_id: str,
    deadline_revision: int,
    subscribed_recipient: str,
) -> str:
    """Build the Webhook Envelope v2 idempotency key from the 3-tuple warning key."""
    return f"{export_attempt_id}:{deadline_revision}:{subscribed_recipient}"


def compute_envelope_sha256(envelope: Mapping[str, Any]) -> str:
    """Compute lowercase 64-hex SHA-256 over canonical JSON of all core fields excluding envelope_sha256."""
    core = {k: v for k, v in envelope.items() if k != "envelope_sha256"}
    canonical = json.dumps(
        core,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def build_webhook_envelope_v2(prediction: PredictionResult) -> dict[str, Any]:
    """Construct a signed Webhook Envelope v2 payload from a PredictionResult."""
    core_fields: dict[str, Any] = {
        "schema_version": WEBHOOK_SCHEMA_VERSION,
        "idempotency_key": build_idempotency_key(
            prediction.export_attempt_id,
            prediction.deadline_revision,
            prediction.subscribed_recipient,
        ),
        "export_attempt_id": prediction.export_attempt_id,
        "deadline_revision": prediction.deadline_revision,
        "subscribed_recipient": prediction.subscribed_recipient,
        "deadline_utc": _format_utc_z(prediction.deadline_utc),
        "predicted_arrival_utc": _format_utc_z(prediction.predicted_arrival_utc),
        "lateness_seconds": prediction.lateness_seconds,
    }
    envelope_sha256 = compute_envelope_sha256(core_fields)
    return {**core_fields, "envelope_sha256": envelope_sha256}


def verify_webhook_envelope_v2(payload: Mapping[str, Any]) -> bool:
    """Verify required fields, idempotency_key formatting, and canonical envelope_sha256."""
    if not isinstance(payload, Mapping):
        return False
    if not _REQUIRED_V2_FIELDS.issubset(payload.keys()):
        return False
    if payload.get("schema_version") != WEBHOOK_SCHEMA_VERSION:
        return False

    attempt_id = payload.get("export_attempt_id")
    revision = payload.get("deadline_revision")
    recipient = payload.get("subscribed_recipient")
    if not isinstance(attempt_id, str) or isinstance(revision, bool) or not isinstance(revision, int):
        return False
    if not isinstance(recipient, str):
        return False

    expected_key = build_idempotency_key(attempt_id, revision, recipient)
    if payload.get("idempotency_key") != expected_key:
        return False

    digest = payload.get("envelope_sha256")
    if not isinstance(digest, str) or len(digest) != 64:
        return False
    if any(ch not in _HEX_LOWER_CHARS for ch in digest):
        return False

    expected_digest = compute_envelope_sha256(payload)
    return hmac.compare_digest(digest, expected_digest)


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
        payload_copy = dict(payload)
        self._send_attempts.append(
            {
                "idempotency_token": idempotency_token,
                "payload": payload_copy,
                "attempt_seq": self._seq,
            }
        )

        idempotency_key = payload_copy.get("idempotency_key")
        queue = self._scripted_modes.get(idempotency_token)
        if queue is None and isinstance(idempotency_key, str):
            queue = self._scripted_modes.get(idempotency_key)
        mode = queue.pop(0) if queue else "confirm"

        if mode == "confirm":
            delivered_id = self._delivered.setdefault(idempotency_token, msg_id)
            if isinstance(idempotency_key, str):
                self._delivered_by_idempotency_key.setdefault(idempotency_key, delivered_id)
            return delivered_id
        if mode == "timeout_delivered":
            # Remote accepted delivery, but ACK was lost before client saw it.
            delivered_id = self._delivered.setdefault(idempotency_token, msg_id)
            if isinstance(idempotency_key, str):
                self._delivered_by_idempotency_key.setdefault(idempotency_key, delivered_id)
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
    def delivered_tokens(self) -> dict[str, str]:
        return dict(self._delivered)

    @property
    def send_attempts(self) -> tuple[dict[str, Any], ...]:
        return tuple({**attempt, "payload": dict(attempt["payload"])} for attempt in self._send_attempts)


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
        ts_str = now_utc if isinstance(now_utc, str) else _format_utc_z(now_utc)
        self._grant.require("ledger:notifications", now_utc=now_utc)
        self._grant.require("sink:notify_once", now_utc=now_utc)

        payload = build_webhook_envelope_v2(prediction)
        payload_digest = "sha256:" + hashlib.sha256(
            json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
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
        ts_str = now_utc if isinstance(now_utc, str) else _format_utc_z(now_utc)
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
