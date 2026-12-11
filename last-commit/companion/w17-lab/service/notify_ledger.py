"""W-17-4: Warn-once idempotency notification ledger.

Enforces strict once-per-tuple deduplication keyed on
(export_attempt_id, deadline_revision, subscribed_recipient) with zero silent reset.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any

from .models import NotificationKey


class BlindRetryForbiddenError(RuntimeError):
    """Raised when code attempts to re-dispatch an unconfirmed key before reconciliation."""


VALID_STATUSES = frozenset({"pending", "confirmed", "unknown_outcome", "reconciled_absent"})
NON_RESET_EVENTS = frozenset(
    {
        "forecast_refresh",
        "model_release",
        "config_change",
        "replayed_spoken_request",
        "queue_poll",
    }
)


@dataclass
class LedgerEntry:
    export_attempt_id: str
    deadline_revision: int
    subscribed_recipient: str
    status: str  # pending | confirmed | unknown_outcome | reconciled_absent
    payload_digest: str
    attempts: int
    updated_at_utc: str
    sink_message_id: str | None = None
    last_error: str | None = None

    @property
    def key(self) -> NotificationKey:
        return (self.export_attempt_id, self.deadline_revision, self.subscribed_recipient)

    @property
    def idempotency_token(self) -> str:
        return f"{self.export_attempt_id}:rev{self.deadline_revision}:{self.subscribed_recipient}"

    def to_dict(self) -> dict[str, Any]:
        return {
            "export_attempt_id": self.export_attempt_id,
            "deadline_revision": self.deadline_revision,
            "subscribed_recipient": self.subscribed_recipient,
            "status": self.status,
            "payload_digest": self.payload_digest,
            "attempts": self.attempts,
            "updated_at_utc": self.updated_at_utc,
            "sink_message_id": self.sink_message_id,
            "last_error": self.last_error,
        }


class NotifyLedger:
    """Append-oriented service-owned notification ledger with no silent tuple resets."""

    def __init__(self) -> None:
        self._entries: dict[NotificationKey, LedgerEntry] = {}
        self._non_reset_events: list[dict[str, str]] = []

    def get(self, key: NotificationKey) -> LedgerEntry | None:
        return self._entries.get(key)

    def all_entries(self) -> tuple[LedgerEntry, ...]:
        return tuple(self._entries[k] for k in sorted(self._entries))

    def claim_for_dispatch(
        self,
        key: NotificationKey,
        payload_digest: str,
        timestamp_utc: str,
    ) -> tuple[bool, LedgerEntry]:
        """Claim a tuple for dispatch, persisting 'pending' before any sink call.

        Returns (True, entry) when dispatch is authorized, (False, entry) when already
        confirmed, and raises BlindRetryForbiddenError if key is pending or unknown_outcome.
        """
        existing = self._entries.get(key)
        if existing is None:
            attempt_id, revision, recipient = key
            entry = LedgerEntry(
                export_attempt_id=attempt_id,
                deadline_revision=revision,
                subscribed_recipient=recipient,
                status="pending",
                payload_digest=payload_digest,
                attempts=1,
                updated_at_utc=timestamp_utc,
            )
            self._entries[key] = entry
            return True, entry

        if existing.status == "confirmed":
            return False, existing

        if existing.status in {"pending", "unknown_outcome"}:
            raise BlindRetryForbiddenError(
                f"Cannot dispatch key {key} while status is '{existing.status}'; reconcile first."
            )

        if existing.status == "reconciled_absent":
            existing.status = "pending"
            existing.payload_digest = payload_digest
            existing.attempts += 1
            existing.updated_at_utc = timestamp_utc
            existing.last_error = None
            return True, existing

        raise ValueError(f"Unsupported ledger status '{existing.status}'.")

    def mark_confirmed(
        self,
        key: NotificationKey,
        sink_message_id: str,
        timestamp_utc: str,
    ) -> LedgerEntry:
        entry = self._require_entry(key)
        entry.status = "confirmed"
        entry.sink_message_id = sink_message_id
        entry.updated_at_utc = timestamp_utc
        entry.last_error = None
        return entry

    def mark_unknown_outcome(
        self,
        key: NotificationKey,
        error_reason: str,
        timestamp_utc: str,
    ) -> LedgerEntry:
        entry = self._require_entry(key)
        entry.status = "unknown_outcome"
        entry.last_error = error_reason
        entry.updated_at_utc = timestamp_utc
        return entry

    def reconcile(
        self,
        key: NotificationKey,
        sink_confirmed: bool,
        sink_message_id: str | None,
        timestamp_utc: str,
    ) -> LedgerEntry:
        entry = self._require_entry(key)
        if entry.status not in {"unknown_outcome", "pending"}:
            return entry
        if sink_confirmed:
            if not sink_message_id:
                raise ValueError("sink_message_id is required when sink_confirmed is True.")
            entry.status = "confirmed"
            entry.sink_message_id = sink_message_id
            entry.last_error = None
        else:
            entry.status = "reconciled_absent"
        entry.updated_at_utc = timestamp_utc
        return entry

    def record_non_reset_event(self, event_type: str, detail: str, timestamp_utc: str) -> None:
        """Record operational refreshes that MUST NEVER clear or reset warn-once tuples."""
        if event_type not in NON_RESET_EVENTS:
            raise ValueError(f"Unknown non-reset event '{event_type}'.")
        self._non_reset_events.append(
            {"event_type": event_type, "detail": detail, "timestamp_utc": timestamp_utc}
        )

    @property
    def non_reset_events(self) -> tuple[dict[str, str], ...]:
        return tuple(self._non_reset_events)

    def digest(self) -> str:
        payload = [e.to_dict() for e in self.all_entries()]
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
        return "sha256:" + hashlib.sha256(raw).hexdigest()

    def _require_entry(self, key: NotificationKey) -> LedgerEntry:
        entry = self._entries.get(key)
        if entry is None:
            raise KeyError(f"Ledger entry not found for key {key}.")
        return entry
