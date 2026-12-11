"""W-17-2: Clean-room stdlib zoneinfo deadline resolver."""

from __future__ import annotations

import re
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

COMPONENT_ID = "zone_resolver_stdlib_v2"
GRANT_ID = "grant-stdlib-zoneinfo-v2"

_DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}\Z")
_TIME_RE = re.compile(r"^[0-9]{2}:[0-9]{2}\Z")


def resolve_deadline_utc(
    service_date: str,
    deadline_local: str,
    customer_tz: str,
) -> datetime:
    """Resolve a customer-local YYYY-MM-DD HH:MM deadline in an IANA zone to aware UTC."""
    if not isinstance(service_date, str) or not _DATE_RE.fullmatch(service_date):
        raise ValueError(f"Invalid service_date {service_date!r}; expected 'YYYY-MM-DD'.")
    try:
        parsed_date = date.fromisoformat(service_date)
    except ValueError as exc:
        raise ValueError(f"Invalid calendar service_date {service_date!r}.") from exc

    if not isinstance(deadline_local, str) or not _TIME_RE.fullmatch(deadline_local):
        raise ValueError(f"Invalid deadline_local {deadline_local!r}; expected 'HH:MM'.")
    hour_str, minute_str = deadline_local.split(":")
    hour = int(hour_str)
    minute = int(minute_str)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(f"Out-of-range deadline_local {deadline_local!r}; expected 00:00..23:59.")

    if not isinstance(customer_tz, str) or not customer_tz or customer_tz.strip() != customer_tz:
        raise ValueError(f"Invalid customer_tz {customer_tz!r}; expected non-empty IANA zone name.")
    try:
        tz = ZoneInfo(customer_tz)
    except (ZoneInfoNotFoundError, KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"Unknown or invalid IANA time zone {customer_tz!r}.") from exc

    local_dt = datetime(
        parsed_date.year,
        parsed_date.month,
        parsed_date.day,
        hour,
        minute,
        tzinfo=tz,
    )
    return local_dt.astimezone(timezone.utc)


class ZoneResolver:
    """Clean-room stdlib zoneinfo deadline resolver."""

    component_id: str = COMPONENT_ID
    grant_id: str = GRANT_ID

    def resolve_deadline_utc(
        self,
        service_date: str,
        deadline_local: str,
        customer_tz: str,
    ) -> datetime:
        return resolve_deadline_utc(service_date, deadline_local, customer_tz)
