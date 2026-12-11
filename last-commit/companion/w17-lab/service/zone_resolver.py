"""W-17-2: Isolated customer time-zone deadline resolver.

Deliberately isolated behind a clean interface and bound to GRANT_ID so
Dynamic IP lineage drills (Chapter 20 / E-9) can withdraw its grant and
clean-room replace this module without altering sibling leaves.
"""

from __future__ import annotations

import re
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

COMPONENT_ID = "zone_resolver"
GRANT_ID = "grant-tz-helper-v1"

_TIME_HHMM_RE = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$")


def resolve_deadline_utc(service_date: str, deadline_local: str, customer_tz: str) -> datetime:
    """Convert a customer-local HH:MM deadline on service_date into an aware UTC datetime.

    Supports both morning (06:00) and evening (18:00) customer cutoffs across any
    valid IANA time zone including DST transitions (explicit fold=0).
    """
    if not isinstance(customer_tz, str) or not customer_tz.strip():
        raise ValueError("customer_tz must be a non-empty IANA timezone name.")
    try:
        tz = ZoneInfo(customer_tz.strip())
    except ZoneInfoNotFoundError as exc:
        raise ValueError(f"Unknown IANA time zone '{customer_tz}'.") from exc

    try:
        day = date.fromisoformat(service_date)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Invalid service_date '{service_date}'; expected YYYY-MM-DD.") from exc

    match = _TIME_HHMM_RE.match(deadline_local.strip() if isinstance(deadline_local, str) else "")
    if not match:
        raise ValueError(f"Invalid deadline_local '{deadline_local}'; expected HH:MM (00:00-23:59).")

    hour = int(match.group(1))
    minute = int(match.group(2))
    local_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=tz, fold=0)
    return local_dt.astimezone(timezone.utc)


class ZoneResolver:
    """Swappable resolver object exposing component/grant metadata for lineage tracking."""

    component_id: str = COMPONENT_ID
    grant_id: str = GRANT_ID

    def resolve_deadline_utc(self, service_date: str, deadline_local: str, customer_tz: str) -> datetime:
        return resolve_deadline_utc(service_date, deadline_local, customer_tz)
