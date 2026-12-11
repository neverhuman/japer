"""W-17-2: Clean-room IANA customer deadline resolver built on Python 3.12 stdlib zoneinfo."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timezone
import re
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

GRANT_ID: str = "grant-stdlib-zoneinfo-v2"

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_TIME_RE = re.compile(r"^\d{2}:\d{2}(?::\d{2})?$")


class ZoneResolutionError(ValueError):
    """Base error raised when resolving a customer-local deadline fails."""


class InvalidDeadlineInputError(ZoneResolutionError):
    """Raised for malformed service dates, local deadline times, or timezone strings."""


class UnknownTimeZoneError(ZoneResolutionError, ZoneInfoNotFoundError):
    """Raised when an IANA timezone name cannot be found in zoneinfo."""

    def __str__(self) -> str:
        return Exception.__str__(self)


class NonExistentLocalTimeError(ZoneResolutionError):
    """Raised under strict_dst=True when local time falls inside a spring-forward DST gap."""


class AmbiguousLocalTimeError(ZoneResolutionError):
    """Raised under strict_dst=True when local time occurs twice in a fall-back DST fold."""


@dataclass(frozen=True)
class ResolvedDeadline:
    """Immutable result of resolving a customer-local deadline into UTC."""

    service_date: str
    deadline_local: str
    customer_tz: str
    deadline_utc: datetime
    utc_offset_seconds: int
    is_dst: bool
    fold: int = 0
    grant_id: str = GRANT_ID


class ZoneResolver:
    """Resolves customer-local contractual deadlines into timezone-aware UTC datetimes."""

    grant_id: str = GRANT_ID

    def __init__(self, *, default_fold: int = 0, strict_dst: bool = False) -> None:
        if default_fold not in (0, 1):
            raise InvalidDeadlineInputError(f"default_fold must be 0 or 1, got {default_fold!r}.")
        self._default_fold = default_fold
        self._strict_dst = bool(strict_dst)

    @property
    def default_fold(self) -> int:
        return self._default_fold

    @property
    def strict_dst(self) -> bool:
        return self._strict_dst

    def resolve_deadline(
        self,
        service_date: str,
        deadline_local: str,
        customer_tz: str,
    ) -> ResolvedDeadline:
        if not isinstance(service_date, str):
            raise InvalidDeadlineInputError("service_date must be a string in YYYY-MM-DD format.")
        date_str = service_date.strip()
        if not _DATE_RE.match(date_str):
            raise InvalidDeadlineInputError(
                f"Invalid service_date '{service_date}'; expected YYYY-MM-DD."
            )
        try:
            parsed_date = date.fromisoformat(date_str)
        except ValueError as exc:
            raise InvalidDeadlineInputError(f"Invalid calendar date '{service_date}': {exc}") from exc

        if not isinstance(deadline_local, str):
            raise InvalidDeadlineInputError(
                "deadline_local must be a string in HH:MM or HH:MM:SS format."
            )
        time_str = deadline_local.strip()
        if not _TIME_RE.match(time_str):
            raise InvalidDeadlineInputError(
                f"Invalid deadline_local '{deadline_local}'; expected HH:MM or HH:MM:SS without offset."
            )
        try:
            parsed_time = time.fromisoformat(time_str)
        except ValueError as exc:
            raise InvalidDeadlineInputError(f"Invalid local time '{deadline_local}': {exc}") from exc
        if parsed_time.tzinfo is not None:
            raise InvalidDeadlineInputError("deadline_local must not include a timezone offset.")

        if not isinstance(customer_tz, str):
            raise InvalidDeadlineInputError("customer_tz must be a non-empty IANA timezone string.")
        tz_name = customer_tz.strip()
        if not tz_name or any(ch.isspace() for ch in tz_name):
            raise InvalidDeadlineInputError(f"Invalid customer_tz '{customer_tz}'.")

        try:
            tz = ZoneInfo(tz_name)
        except ZoneInfoNotFoundError as exc:
            raise UnknownTimeZoneError(f"Unknown IANA time zone '{tz_name}'.") from exc
        except ValueError as exc:
            raise InvalidDeadlineInputError(f"Invalid IANA time zone '{tz_name}': {exc}") from exc

        naive_dt = datetime.combine(parsed_date, parsed_time)
        local_dt = naive_dt.replace(tzinfo=tz, fold=self._default_fold)

        if self._strict_dst:
            round_trip = local_dt.astimezone(timezone.utc).astimezone(tz).replace(tzinfo=None)
            if round_trip != naive_dt:
                raise NonExistentLocalTimeError(
                    f"Local time {date_str} {time_str} does not exist in zone '{tz_name}' (DST gap)."
                )
            dt0_utc = naive_dt.replace(tzinfo=tz, fold=0).astimezone(timezone.utc)
            dt1_utc = naive_dt.replace(tzinfo=tz, fold=1).astimezone(timezone.utc)
            if dt0_utc != dt1_utc:
                raise AmbiguousLocalTimeError(
                    f"Local time {date_str} {time_str} is ambiguous in zone '{tz_name}' (DST fold)."
                )

        deadline_utc = local_dt.astimezone(timezone.utc)
        offset_td = local_dt.utcoffset()
        utc_offset_seconds = int(offset_td.total_seconds()) if offset_td is not None else 0
        dst_td = local_dt.dst()
        is_dst = bool(dst_td and dst_td.total_seconds() != 0)

        return ResolvedDeadline(
            service_date=date_str,
            deadline_local=time_str,
            customer_tz=tz_name,
            deadline_utc=deadline_utc,
            utc_offset_seconds=utc_offset_seconds,
            is_dst=is_dst,
            fold=self._default_fold,
            grant_id=self.grant_id,
        )

    def resolve_deadline_utc(
        self,
        service_date: str,
        deadline_local: str,
        customer_tz: str,
    ) -> datetime:
        """Resolve a customer-local deadline into a timezone.utc-aware datetime."""
        return self.resolve_deadline(
            service_date=service_date,
            deadline_local=deadline_local,
            customer_tz=customer_tz,
        ).deadline_utc


def resolve_deadline_utc(
    service_date: str,
    deadline_local: str,
    customer_tz: str,
) -> datetime:
    """Module-level convenience wrapper delegating to ZoneResolver().resolve_deadline_utc."""
    return ZoneResolver().resolve_deadline_utc(
        service_date=service_date,
        deadline_local=deadline_local,
        customer_tz=customer_tz,
    )
