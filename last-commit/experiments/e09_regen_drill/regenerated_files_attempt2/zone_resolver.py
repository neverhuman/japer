"""W-17-2: Clean-room customer IANA time-zone deadline resolver (stdlib zoneinfo)."""

from __future__ import annotations

import re
from datetime import date, datetime, time, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

COMPONENT_ID = "W-17-2"
GRANT_ID = "grant-stdlib-zoneinfo-v2"

_DATE_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
_TIME_RE = re.compile(r"^(\d{2}):(\d{2})(?::(\d{2}))?$")


class UnknownTimeZoneError(ZoneInfoNotFoundError, ValueError):
    """Raised when an IANA time-zone identifier cannot be resolved."""

    def __str__(self) -> str:
        return " ".join(str(arg) for arg in self.args) if self.args else ""


def _parse_service_date(service_date: str | date) -> date:
    if isinstance(service_date, datetime):
        raise ValueError("service_date must be a YYYY-MM-DD string or date, not datetime.")
    if isinstance(service_date, date):
        return service_date
    if not isinstance(service_date, str) or not service_date.strip():
        raise ValueError("service_date must be a non-empty YYYY-MM-DD string.")
    normalized = service_date.strip()
    if not _DATE_RE.match(normalized):
        raise ValueError(f"Invalid service_date '{service_date}'; expected YYYY-MM-DD.")
    return date.fromisoformat(normalized)


def _parse_deadline_local(deadline_local: str | time) -> time:
    if isinstance(deadline_local, time):
        if deadline_local.tzinfo is not None:
            raise ValueError("deadline_local must be a naive local time without tzinfo.")
        return deadline_local
    if not isinstance(deadline_local, str) or not deadline_local.strip():
        raise ValueError("deadline_local must be a non-empty HH:MM or HH:MM:SS string.")
    normalized = deadline_local.strip()
    match = _TIME_RE.match(normalized)
    if not match:
        raise ValueError(f"Invalid deadline_local '{deadline_local}'; expected HH:MM or HH:MM:SS.")
    hour = int(match.group(1))
    minute = int(match.group(2))
    second = int(match.group(3)) if match.group(3) is not None else 0
    if not (0 <= hour <= 23 and 0 <= minute <= 59 and 0 <= second <= 59):
        raise ValueError(f"Out-of-range deadline_local '{deadline_local}'.")
    return time(hour=hour, minute=minute, second=second)


def _load_zone(customer_tz: str) -> ZoneInfo:
    if not isinstance(customer_tz, str) or not customer_tz.strip():
        raise ValueError("customer_tz must be a non-empty IANA time-zone string.")
    tz_name = customer_tz.strip()
    try:
        return ZoneInfo(tz_name)
    except ZoneInfoNotFoundError as exc:
        raise UnknownTimeZoneError(f"Unknown IANA time zone '{tz_name}'.") from exc


class ZoneResolver:
    """Resolves customer-local contractual deadlines in IANA time zones to UTC."""

    component_id: str = COMPONENT_ID
    grant_id: str = GRANT_ID

    def get_zone(self, customer_tz: str) -> ZoneInfo:
        """Validate and return the stdlib ZoneInfo object for an IANA zone key."""
        return _load_zone(customer_tz)

    def resolve_local_datetime(
        self,
        service_date: str | date,
        deadline_local: str | time,
        customer_tz: str,
    ) -> datetime:
        """Combine service_date and deadline_local into an aware datetime in customer_tz."""
        parsed_date = _parse_service_date(service_date)
        parsed_time = _parse_deadline_local(deadline_local)
        zone = self.get_zone(customer_tz)
        return datetime.combine(parsed_date, parsed_time, tzinfo=zone)

    def resolve_deadline_utc(
        self,
        service_date: str | date,
        deadline_local: str | time,
        customer_tz: str,
    ) -> datetime:
        """Resolve a customer-local contractual deadline into an aware UTC datetime."""
        local_dt = self.resolve_local_datetime(
            service_date=service_date,
            deadline_local=deadline_local,
            customer_tz=customer_tz,
        )
        return local_dt.astimezone(timezone.utc)


_DEFAULT_RESOLVER = ZoneResolver()


def resolve_deadline_utc(
    service_date: str | date,
    deadline_local: str | time,
    customer_tz: str,
) -> datetime:
    """Resolve a customer-local contractual deadline into an aware UTC datetime."""
    return _DEFAULT_RESOLVER.resolve_deadline_utc(
        service_date=service_date,
        deadline_local=deadline_local,
        customer_tz=customer_tz,
    )


__all__ = [
    "COMPONENT_ID",
    "GRANT_ID",
    "UnknownTimeZoneError",
    "ZoneResolver",
    "resolve_deadline_utc",
]
