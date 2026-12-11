"""Shared immutable data models and authority-grant enforcement for Order W-17."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class AuthorityViolationError(PermissionError):
    """Raised fail-closed whenever an action exceeds the active authority grant."""


NotificationKey = tuple[str, int, str]  # (export_attempt_id, deadline_revision, subscribed_recipient)


def parse_utc(ts: str) -> datetime:
    """Parse an ISO-8601 UTC timestamp strictly into an aware UTC datetime."""
    if not isinstance(ts, str) or not ts.strip():
        raise ValueError("UTC timestamp must be a non-empty ISO-8601 string.")
    normalized = ts.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    dt = datetime.fromisoformat(normalized)
    if dt.tzinfo is None:
        raise ValueError(f"Timestamp '{ts}' lacks timezone offset; UTC offset is required.")
    return dt.astimezone(timezone.utc)


@dataclass(frozen=True)
class ExportJob:
    """Immutable export job snapshot read from the nightly export queue."""

    export_attempt_id: str
    customer_id: str
    subscribed_recipient: str
    service_date: str  # YYYY-MM-DD
    deadline_local: str  # HH:MM in customer's IANA time zone (e.g., "06:00" or "18:00")
    customer_tz: str  # IANA zone name (e.g., "America/New_York")
    deadline_revision: int
    enqueued_at_utc: str
    estimated_job_green_utc: str
    estimated_transfer_seconds: int
    customer_label: str = ""

    def notification_key(self) -> NotificationKey:
        return (self.export_attempt_id, self.deadline_revision, self.subscribed_recipient)

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "export_attempt_id": self.export_attempt_id,
            "customer_id": self.customer_id,
            "subscribed_recipient": self.subscribed_recipient,
            "service_date": self.service_date,
            "deadline_local": self.deadline_local,
            "customer_tz": self.customer_tz,
            "deadline_revision": self.deadline_revision,
            "enqueued_at_utc": self.enqueued_at_utc,
            "estimated_job_green_utc": self.estimated_job_green_utc,
            "estimated_transfer_seconds": self.estimated_transfer_seconds,
            "customer_label": self.customer_label,
        }


@dataclass(frozen=True)
class PredictionResult:
    """Deterministic deadline-miss forecast judged by customer delivery arrival time."""

    export_attempt_id: str
    deadline_revision: int
    subscribed_recipient: str
    deadline_utc: datetime
    predicted_job_green_utc: datetime
    predicted_arrival_utc: datetime
    will_miss: bool
    lateness_seconds: int

    @property
    def key(self) -> NotificationKey:
        return (self.export_attempt_id, self.deadline_revision, self.subscribed_recipient)


@dataclass(frozen=True)
class AuthorityGrant:
    """Scoped, expiring runtime/build credential matching Contract W-17 B.2."""

    grant_id: str
    for_contract: str
    worker_identity: str
    expires_utc: str
    touch_read: frozenset[str] = field(
        default_factory=lambda: frozenset({"queue:snapshot", "maps:repo", "tests:visible"})
    )
    touch_write_reversible: frozenset[str] = field(
        default_factory=lambda: frozenset({"branch:work", "ledger:notifications"})
    )
    touch_irreversible: frozenset[str] = field(default_factory=lambda: frozenset({"sink:notify_once"}))
    may_not: frozenset[str] = field(
        default_factory=lambda: frozenset(
            {
                "queue:write",
                "queue:pause",
                "grant:widen",
                "deploy:release",
                "oracle:read",
                "oracle:write",
                "csv:mutate",
                "voice:escalate_grant",
            }
        )
    )
    signed_by: str = "product_owner"
    revoked: bool = False

    def allowed_scopes(self) -> frozenset[str]:
        return self.touch_read | self.touch_write_reversible | self.touch_irreversible

    def require(self, action: str, now_utc: str | datetime | None = None) -> None:
        if self.revoked:
            raise AuthorityViolationError(f"Grant '{self.grant_id}' is revoked; action '{action}' refused.")
        if now_utc is not None:
            now_dt = parse_utc(now_utc) if isinstance(now_utc, str) else now_utc.astimezone(timezone.utc)
            exp_dt = parse_utc(self.expires_utc)
            if now_dt > exp_dt:
                raise AuthorityViolationError(
                    f"Grant '{self.grant_id}' expired at {self.expires_utc}; action '{action}' refused."
                )
        if action in self.may_not:
            raise AuthorityViolationError(
                f"Action '{action}' is explicitly forbidden by grant '{self.grant_id}'."
            )
        if action not in self.allowed_scopes():
            raise AuthorityViolationError(
                f"Action '{action}' is outside the scope of grant '{self.grant_id}'."
            )

    @classmethod
    def default_w17(cls, expires_utc: str = "2026-07-16T00:00:00Z") -> "AuthorityGrant":
        return cls(
            grant_id="grt-w17-001",
            for_contract="W-17",
            worker_identity="svc-w17-notifier-ro",
            expires_utc=expires_utc,
        )
