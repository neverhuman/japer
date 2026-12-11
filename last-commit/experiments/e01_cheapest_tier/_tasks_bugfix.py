"""Bugfix task class (E1-01 .. E1-06) for the E-1 sealed benchmark suite."""

from __future__ import annotations

E1_01_STARTER = '''"""DST-aware and leap-year-safe recurring schedule calculator."""

from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

VALID_CADENCES = ("daily", "weekly", "monthly", "yearly")


def add_months_clamped(d: date, months: int) -> date:
    """Shift date `d` by `months` (positive, zero, or negative), clamping day to month end."""
    # BUG: fails on month wrap/negative months and crashes on shorter target months
    month = d.month + months
    year = d.year + (month - 1) // 12
    month = ((month - 1) % 12) + 1
    return date(year, month, d.day)


def next_occurrence(
    anchor: datetime,
    after: datetime,
    cadence: str,
    tz_name: str,
) -> datetime:
    """Return the earliest occurrence k >= 0 from `anchor` strictly after `after` in `tz_name`."""
    if cadence not in VALID_CADENCES:
        raise ValueError(f"Unsupported cadence: {cadence!r}")
    tz = ZoneInfo(tz_name)
    # BUG: does not validate timezone awareness, shifts by fixed UTC timedelta,
    # loses original anchor day after clamping, and uses >= instead of strict >
    cur = anchor.astimezone(tz)
    while cur < after.astimezone(tz):
        if cadence == "daily":
            cur = cur + timedelta(days=1)
        elif cadence == "weekly":
            cur = cur + timedelta(weeks=1)
        elif cadence == "monthly":
            nxt = add_months_clamped(cur.date(), 1)
            cur = cur.replace(year=nxt.year, month=nxt.month, day=nxt.day)
        elif cadence == "yearly":
            cur = cur.replace(year=cur.year + 1)
    return cur
'''

E1_01_REFERENCE = '''"""DST-aware and leap-year-safe recurring schedule calculator."""

from __future__ import annotations

import calendar
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

VALID_CADENCES = ("daily", "weekly", "monthly", "yearly")


def add_months_clamped(d: date, months: int) -> date:
    """Shift date `d` by `months` (positive, zero, or negative), clamping day to month end."""
    total_months = (d.year * 12 + (d.month - 1)) + months
    year, month_zero = divmod(total_months, 12)
    month = month_zero + 1
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, min(d.day, last_day))


def _resolve_local(d: date, wall_time: time, tz: ZoneInfo) -> datetime:
    """Attach `tz` at fold=0; resolve nonexistent spring-forward wall times by forward-shift."""
    naive_attached = datetime(
        d.year,
        d.month,
        d.day,
        wall_time.hour,
        wall_time.minute,
        wall_time.second,
        wall_time.microsecond,
        tzinfo=tz,
        fold=0,
    )
    # Round-tripping through UTC preserves normal & fold=0 ambiguous wall times
    # and shifts spring-forward nonexistent wall times forward by the DST gap.
    return naive_attached.astimezone(timezone.utc).astimezone(tz)


def _occurrence_at(anchor_date: date, wall_time: time, cadence: str, k: int, tz: ZoneInfo) -> datetime:
    if cadence == "daily":
        target_date = anchor_date + timedelta(days=k)
    elif cadence == "weekly":
        target_date = anchor_date + timedelta(weeks=k)
    elif cadence == "monthly":
        target_date = add_months_clamped(anchor_date, k)
    elif cadence == "yearly":
        target_date = add_months_clamped(anchor_date, 12 * k)
    else:
        raise ValueError(f"Unsupported cadence: {cadence!r}")
    return _resolve_local(target_date, wall_time, tz)


def next_occurrence(
    anchor: datetime,
    after: datetime,
    cadence: str,
    tz_name: str,
) -> datetime:
    """Return the earliest occurrence k >= 0 from `anchor` strictly after `after` in `tz_name`."""
    if cadence not in VALID_CADENCES:
        raise ValueError(f"Unsupported cadence: {cadence!r}")
    if anchor.tzinfo is None or anchor.utcoffset() is None:
        raise ValueError("anchor must be timezone-aware")
    if after.tzinfo is None or after.utcoffset() is None:
        raise ValueError("after must be timezone-aware")

    tz = ZoneInfo(tz_name)
    anchor_local = anchor.astimezone(tz)
    after_utc = after.astimezone(timezone.utc)
    after_local = after_utc.astimezone(tz)

    anchor_date = anchor_local.date()
    wall_time = anchor_local.time()

    if cadence == "daily":
        k = max(0, (after_local.date() - anchor_date).days - 2)
    elif cadence == "weekly":
        k = max(0, ((after_local.date() - anchor_date).days // 7) - 2)
    elif cadence == "monthly":
        months_diff = (after_local.year - anchor_date.year) * 12 + (after_local.month - anchor_date.month)
        k = max(0, months_diff - 2)
    else:  # yearly
        k = max(0, (after_local.year - anchor_date.year) - 2)

    while True:
        candidate = _occurrence_at(anchor_date, wall_time, cadence, k, tz)
        if candidate.astimezone(timezone.utc) > after_utc:
            return candidate
        k += 1
'''

E1_01_TESTS = '''from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo
import pytest
from solution import add_months_clamped, next_occurrence


def test_add_months_clamped_leap_and_negative():
    assert add_months_clamped(date(2024, 1, 31), 1) == date(2024, 2, 29)
    assert add_months_clamped(date(2025, 1, 31), 1) == date(2025, 2, 28)
    assert add_months_clamped(date(2024, 3, 31), -1) == date(2024, 2, 29)
    assert add_months_clamped(date(2024, 1, 15), -13) == date(2022, 12, 15)


def test_strict_greater_than_after_boundary():
    tz = ZoneInfo("America/New_York")
    anchor = datetime(2026, 1, 10, 9, 0, tzinfo=tz)
    nxt = next_occurrence(anchor, anchor, "daily", "America/New_York")
    assert nxt == datetime(2026, 1, 11, 9, 0, tzinfo=tz)
    before = datetime(2026, 1, 10, 8, 59, tzinfo=tz)
    assert next_occurrence(anchor, before, "daily", "America/New_York") == anchor


def test_daily_preserves_wall_clock_across_spring_forward():
    tz = ZoneInfo("America/New_York")
    anchor = datetime(2026, 3, 7, 9, 0, tzinfo=tz)
    # 2026-03-08 is US spring-forward day (23-hour local day)
    after = datetime(2026, 3, 7, 9, 0, tzinfo=tz)
    nxt = next_occurrence(anchor, after, "daily", "America/New_York")
    assert (nxt.year, nxt.month, nxt.day, nxt.hour, nxt.minute) == (2026, 3, 8, 9, 0)
    assert nxt.utcoffset().total_seconds() == -4 * 3600


def test_spring_forward_nonexistent_wall_time_shifts_forward():
    tz = ZoneInfo("America/New_York")
    anchor = datetime(2026, 3, 7, 2, 30, tzinfo=tz)
    nxt = next_occurrence(anchor, anchor, "daily", "America/New_York")
    # 02:30 does not exist on 2026-03-08; forward-shifted by 1h gap to 03:30 EDT
    assert (nxt.year, nxt.month, nxt.day, nxt.hour, nxt.minute) == (2026, 3, 8, 3, 30)
    assert nxt.utcoffset().total_seconds() == -4 * 3600
    # Next day resumes original 02:30 wall clock
    nxt2 = next_occurrence(anchor, nxt, "daily", "America/New_York")
    assert (nxt2.year, nxt2.month, nxt2.day, nxt2.hour, nxt2.minute) == (2026, 3, 9, 2, 30)


def test_fall_back_ambiguous_hour_fires_once_at_fold_zero():
    tz = ZoneInfo("America/New_York")
    anchor = datetime(2026, 10, 31, 1, 30, tzinfo=tz)
    # 2026-11-01 01:30 occurs twice; fold=0 is EDT (-04:00)
    occ = next_occurrence(anchor, anchor, "daily", "America/New_York")
    assert (occ.year, occ.month, occ.day, occ.hour, occ.minute) == (2026, 11, 1, 1, 30)
    assert occ.fold == 0
    assert occ.utcoffset().total_seconds() == -4 * 3600
    # Asking strictly after the fold=0 instant advances to Nov 2 (not fold=1 on Nov 1)
    occ_next = next_occurrence(anchor, occ, "daily", "America/New_York")
    assert (occ_next.year, occ_next.month, occ_next.day, occ_next.hour, occ_next.minute) == (2026, 11, 2, 1, 30)


def test_monthly_preserves_anchor_day_across_short_months():
    tz = ZoneInfo("UTC")
    anchor = datetime(2025, 1, 31, 12, 0, tzinfo=tz)
    feb = next_occurrence(anchor, anchor, "monthly", "UTC")
    assert feb == datetime(2025, 2, 28, 12, 0, tzinfo=tz)
    mar = next_occurrence(anchor, feb, "monthly", "UTC")
    assert mar == datetime(2025, 3, 31, 12, 0, tzinfo=tz)
    apr = next_occurrence(anchor, mar, "monthly", "UTC")
    assert apr == datetime(2025, 4, 30, 12, 0, tzinfo=tz)


def test_yearly_leap_day_restores_feb_29():
    tz = ZoneInfo("Europe/London")
    anchor = datetime(2024, 2, 29, 8, 15, tzinfo=tz)
    y25 = next_occurrence(anchor, anchor, "yearly", "Europe/London")
    assert (y25.year, y25.month, y25.day) == (2025, 2, 28)
    y28 = next_occurrence(anchor, datetime(2027, 3, 1, 0, 0, tzinfo=timezone.utc), "yearly", "Europe/London")
    assert (y28.year, y28.month, y28.day, y28.hour, y28.minute) == (2028, 2, 29, 8, 15)


def test_rejects_naive_datetimes_and_bad_cadence():
    tz = ZoneInfo("UTC")
    aware = datetime(2026, 1, 1, 0, 0, tzinfo=tz)
    naive = datetime(2026, 1, 1, 0, 0)
    with pytest.raises(ValueError):
        next_occurrence(naive, aware, "daily", "UTC")
    with pytest.raises(ValueError):
        next_occurrence(aware, naive, "daily", "UTC")
    with pytest.raises(ValueError):
        next_occurrence(aware, aware, "hourly", "UTC")
'''

E1_02_STARTER = '''"""In-memory LRU cache with per-entry TTL and injectable clock."""

from __future__ import annotations

from collections import OrderedDict
from typing import Any, Callable


class TTLLRUCache:
    def __init__(self, capacity: int, default_ttl: float, clock: Callable[[], float]) -> None:
        self.capacity = capacity
        self.default_ttl = default_ttl
        self._clock = clock
        self._data: OrderedDict[Any, tuple[Any, float]] = OrderedDict()
        self._hits = 0
        self._misses = 0
        self._evictions_lru = 0
        self._evictions_expired = 0

    def get(self, key: Any, default: Any = None) -> Any:
        if key not in self._data:
            self._misses += 1
            return default
        value, expires_at = self._data[key]
        # BUG: strict > instead of >=, and leaves expired zombie entry without updating stats
        if self._clock() > expires_at:
            return default
        self._data.move_to_end(key)
        self._hits += 1
        return value

    def put(self, key: Any, value: Any, ttl: float | None = None) -> None:
        eff_ttl = self.default_ttl if ttl is None else ttl
        expires_at = self._clock() + eff_ttl
        # BUG: evicts live LRU even when updating an existing key or when expired entries exist
        if len(self._data) >= self.capacity:
            self._data.popitem(last=False)
            self._evictions_lru += 1
        self._data[key] = (value, expires_at)

    def delete(self, key: Any) -> bool:
        return self._data.pop(key, None) is not None

    def purge_expired(self) -> int:
        now = self._clock()
        expired = [k for k, (_, exp) in self._data.items() if now > exp]
        for k in expired:
            del self._data[k]
        return len(expired)

    def __len__(self) -> int:
        return len(self._data)

    def stats(self) -> dict[str, int]:
        return {
            "hits": self._hits,
            "misses": self._misses,
            "evictions_lru": self._evictions_lru,
            "evictions_expired": self._evictions_expired,
        }
'''

E1_02_REFERENCE = '''"""In-memory LRU cache with per-entry TTL and injectable clock."""

from __future__ import annotations

import math
from collections import OrderedDict
from typing import Any, Callable


class TTLLRUCache:
    def __init__(self, capacity: int, default_ttl: float, clock: Callable[[], float]) -> None:
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._validate_ttl(default_ttl)
        self.capacity = capacity
        self.default_ttl = float(default_ttl)
        self._clock = clock
        self._data: OrderedDict[Any, tuple[Any, float]] = OrderedDict()
        self._hits = 0
        self._misses = 0
        self._evictions_lru = 0
        self._evictions_expired = 0

    @staticmethod
    def _validate_ttl(ttl: float) -> float:
        if isinstance(ttl, bool) or not isinstance(ttl, (int, float)):
            raise ValueError("ttl must be a finite non-negative number")
        val = float(ttl)
        if not math.isfinite(val) or val < 0.0:
            raise ValueError("ttl must be a finite non-negative number")
        return val

    def purge_expired(self) -> int:
        now = self._clock()
        expired = [k for k, (_, exp) in self._data.items() if now >= exp]
        for k in expired:
            del self._data[k]
        self._evictions_expired += len(expired)
        return len(expired)

    def get(self, key: Any, default: Any = None) -> Any:
        entry = self._data.get(key)
        if entry is None:
            self._misses += 1
            return default
        value, expires_at = entry
        if self._clock() >= expires_at:
            del self._data[key]
            self._evictions_expired += 1
            self._misses += 1
            return default
        self._data.move_to_end(key)
        self._hits += 1
        return value

    def put(self, key: Any, value: Any, ttl: float | None = None) -> None:
        eff_ttl = self.default_ttl if ttl is None else self._validate_ttl(ttl)
        now = self._clock()
        expires_at = now + eff_ttl

        if key in self._data:
            _, old_exp = self._data[key]
            if now >= old_exp:
                del self._data[key]
                self._evictions_expired += 1
            else:
                if eff_ttl == 0.0:
                    del self._data[key]
                    self._evictions_expired += 1
                    return
                self._data[key] = (value, expires_at)
                self._data.move_to_end(key)
                return

        if eff_ttl == 0.0:
            self._evictions_expired += 1
            return

        if len(self._data) >= self.capacity:
            self.purge_expired()
        while len(self._data) >= self.capacity:
            self._data.popitem(last=False)
            self._evictions_lru += 1

        self._data[key] = (value, expires_at)

    def delete(self, key: Any) -> bool:
        entry = self._data.pop(key, None)
        if entry is None:
            return False
        _, exp = entry
        if self._clock() >= exp:
            self._evictions_expired += 1
            return False
        return True

    def __len__(self) -> int:
        self.purge_expired()
        return len(self._data)

    def stats(self) -> dict[str, int]:
        return {
            "hits": self._hits,
            "misses": self._misses,
            "evictions_lru": self._evictions_lru,
            "evictions_expired": self._evictions_expired,
        }
'''

E1_02_TESTS = '''import math
import pytest
from solution import TTLLRUCache


class FakeClock:
    def __init__(self, t: float = 100.0) -> None:
        self.t = t

    def __call__(self) -> float:
        return self.t

    def advance(self, dt: float) -> None:
        self.t += dt


def test_put_purges_expired_before_lru_eviction():
    clk = FakeClock(0.0)
    c = TTLLRUCache(capacity=2, default_ttl=10.0, clock=clk)
    c.put("short", 1, ttl=2.0)
    c.put("long", 2, ttl=20.0)
    clk.advance(5.0)
    # "short" is expired; inserting "new" must evict "short" as expired, NOT "long" as LRU
    c.put("new", 3, ttl=20.0)
    assert c.get("long") == 2
    assert c.get("new") == 3
    assert c.stats()["evictions_lru"] == 0
    assert c.stats()["evictions_expired"] == 1


def test_updating_existing_key_at_capacity_moves_to_mru_without_eviction():
    clk = FakeClock(0.0)
    c = TTLLRUCache(capacity=2, default_ttl=10.0, clock=clk)
    c.put("a", 1)
    c.put("b", 2)
    c.put("a", 10)  # updates "a" and promotes it to MRU; "b" becomes LRU
    assert c.stats()["evictions_lru"] == 0
    c.put("c", 3)  # should evict "b", keeping "a" and "c"
    assert c.get("b") is None
    assert c.get("a") == 10
    assert c.get("c") == 3
    assert c.stats()["evictions_lru"] == 1


def test_exact_ttl_boundary_expires_and_updates_stats():
    clk = FakeClock(50.0)
    c = TTLLRUCache(capacity=2, default_ttl=5.0, clock=clk)
    c.put("k", "v")
    clk.advance(4.999)
    assert c.get("k") == "v"
    clk.advance(0.001)  # now == 55.0 == expires_at -> expired
    assert c.get("k", "missing") == "missing"
    st = c.stats()
    assert st["hits"] == 1
    assert st["misses"] == 1
    assert st["evictions_expired"] == 1
    # Second get must not double-count expiration
    assert c.get("k") is None
    assert c.stats()["evictions_expired"] == 1
    assert c.stats()["misses"] == 2


def test_len_and_delete_exclude_expired_entries():
    clk = FakeClock(0.0)
    c = TTLLRUCache(capacity=3, default_ttl=5.0, clock=clk)
    c.put("a", 1, ttl=2.0)
    c.put("b", 2, ttl=10.0)
    clk.advance(3.0)
    assert len(c) == 1
    assert c.delete("a") is False
    assert c.delete("b") is True
    assert len(c) == 0


def test_zero_ttl_never_serves_and_evicts_existing():
    clk = FakeClock(0.0)
    c = TTLLRUCache(capacity=2, default_ttl=10.0, clock=clk)
    c.put("x", 1)
    c.put("x", 2, ttl=0.0)
    assert c.get("x") is None
    assert len(c) == 0
    c.put("y", 9, ttl=0.0)
    assert c.get("y") is None


def test_lru_order_updated_by_get():
    clk = FakeClock(0.0)
    c = TTLLRUCache(capacity=2, default_ttl=100.0, clock=clk)
    c.put("a", 1)
    c.put("b", 2)
    assert c.get("a") == 1  # "a" becomes MRU
    c.put("c", 3)  # evicts "b"
    assert c.get("b") is None
    assert c.get("a") == 1
    assert c.get("c") == 3


def test_invalid_arguments_raise():
    clk = FakeClock(0.0)
    with pytest.raises(ValueError):
        TTLLRUCache(0, 5.0, clk)
    with pytest.raises(ValueError):
        TTLLRUCache(-2, 5.0, clk)
    with pytest.raises(ValueError):
        TTLLRUCache(2, -1.0, clk)
    with pytest.raises(ValueError):
        TTLLRUCache(2, math.nan, clk)
    c = TTLLRUCache(2, 5.0, clk)
    with pytest.raises(ValueError):
        c.put("a", 1, ttl=-0.5)
    with pytest.raises(ValueError):
        c.put("a", 1, ttl=math.inf)
'''

E1_03_STARTER = '''"""Incremental payment order lifecycle state machine with idempotency."""

from __future__ import annotations

from dataclasses import dataclass


class InvalidTransitionError(ValueError):
    """Raised when an event is illegal in the current order state."""


class IdempotencyConflictError(ValueError):
    """Raised when an event_id is replayed with a different action or amount."""


@dataclass(frozen=True)
class AuditEntry:
    event_id: str
    action: str
    amount_cents: int | None
    from_state: str
    to_state: str


class OrderStateMachine:
    def __init__(self, order_id: str, total_cents: int) -> None:
        if total_cents <= 0:
            raise ValueError("total_cents must be positive")
        self.order_id = order_id
        self.total_cents = total_cents
        self.state = "DRAFT"
        self.authorized_cents = 0
        self.captured_cents = 0
        self.refunded_cents = 0
        self.history: list[AuditEntry] = []
        self._seen: dict[str, tuple[str, int | None]] = {}

    def apply(self, event_id: str, action: str, amount_cents: int | None = None) -> str:
        # BUG: ignores idempotency conflict check and mutates fields before validation
        if event_id in self._seen:
            return self.state

        prev = self.state
        if action == "submit":
            if self.state != "DRAFT":
                raise InvalidTransitionError("can only submit from DRAFT")
            self.state = "PENDING"
        elif action == "authorize":
            if self.state != "PENDING":
                raise InvalidTransitionError("can only authorize from PENDING")
            self.authorized_cents = amount_cents or self.total_cents
            self.state = "AUTHORIZED"
        elif action == "capture":
            if self.state != "AUTHORIZED":
                raise InvalidTransitionError("can only capture from AUTHORIZED")
            self.captured_cents = amount_cents or self.authorized_cents
            self.state = "CAPTURED"
        elif action == "settle":
            if self.state != "CAPTURED":
                raise InvalidTransitionError("can only settle from CAPTURED")
            self.state = "SETTLED"
        elif action == "refund":
            # BUG: allows refund > captured_cents and never reaches REFUNDED on exact remainder
            amt = amount_cents or 0
            self.refunded_cents += amt
            if self.state not in ("CAPTURED", "SETTLED", "PARTIALLY_REFUNDED"):
                raise InvalidTransitionError("cannot refund in current state")
            self.state = "PARTIALLY_REFUNDED"
        elif action == "cancel":
            # BUG: allows cancelling already captured/settled orders
            self.state = "CANCELLED"
        elif action == "fail":
            if self.state not in ("PENDING", "AUTHORIZED"):
                raise InvalidTransitionError("cannot fail in current state")
            self.state = "FAILED"
        else:
            raise InvalidTransitionError(f"unknown action: {action}")

        self._seen[event_id] = (action, amount_cents)
        self.history.append(AuditEntry(event_id, action, amount_cents, prev, self.state))
        return self.state
'''

E1_03_REFERENCE = '''"""Incremental payment order lifecycle state machine with idempotency."""

from __future__ import annotations

from dataclasses import dataclass


class InvalidTransitionError(ValueError):
    """Raised when an event is illegal in the current order state."""


class IdempotencyConflictError(ValueError):
    """Raised when an event_id is replayed with a different action or amount."""


@dataclass(frozen=True)
class AuditEntry:
    event_id: str
    action: str
    amount_cents: int | None
    from_state: str
    to_state: str


class OrderStateMachine:
    def __init__(self, order_id: str, total_cents: int) -> None:
        if not order_id:
            raise ValueError("order_id must be non-empty")
        if isinstance(total_cents, bool) or not isinstance(total_cents, int) or total_cents <= 0:
            raise ValueError("total_cents must be a positive integer")
        self.order_id = order_id
        self.total_cents = total_cents
        self.state = "DRAFT"
        self.authorized_cents = 0
        self.captured_cents = 0
        self.refunded_cents = 0
        self.history: list[AuditEntry] = []
        self._seen: dict[str, tuple[str, int | None, str]] = {}

    @staticmethod
    def _validate_positive_int(val: int | None, field_name: str) -> int:
        if val is None or isinstance(val, bool) or not isinstance(val, int) or val <= 0:
            raise InvalidTransitionError(f"{field_name} must be a positive integer")
        return val

    def apply(self, event_id: str, action: str, amount_cents: int | None = None) -> str:
        if not event_id:
            raise ValueError("event_id must be non-empty")

        if event_id in self._seen:
            seen_action, seen_amount, recorded_state = self._seen[event_id]
            if seen_action != action or seen_amount != amount_cents:
                raise IdempotencyConflictError(
                    f"event_id {event_id!r} already used for ({seen_action!r}, {seen_amount!r})"
                )
            return recorded_state

        prev = self.state
        new_state = prev
        new_auth = self.authorized_cents
        new_cap = self.captured_cents
        new_ref = self.refunded_cents

        if action == "submit":
            if prev != "DRAFT" or amount_cents is not None:
                raise InvalidTransitionError("submit requires DRAFT state and amount_cents=None")
            new_state = "PENDING"
        elif action == "authorize":
            if prev != "PENDING":
                raise InvalidTransitionError("authorize requires PENDING state")
            amt = self.total_cents if amount_cents is None else self._validate_positive_int(amount_cents, "amount_cents")
            if amt > self.total_cents:
                raise InvalidTransitionError("authorized amount cannot exceed total_cents")
            new_auth = amt
            new_state = "AUTHORIZED"
        elif action == "capture":
            if prev != "AUTHORIZED":
                raise InvalidTransitionError("capture requires AUTHORIZED state")
            amt = self.authorized_cents if amount_cents is None else self._validate_positive_int(amount_cents, "amount_cents")
            if amt > self.authorized_cents:
                raise InvalidTransitionError("captured amount cannot exceed authorized_cents")
            new_cap = amt
            new_state = "CAPTURED"
        elif action == "settle":
            if prev != "CAPTURED" or amount_cents is not None:
                raise InvalidTransitionError("settle requires CAPTURED state and amount_cents=None")
            new_state = "SETTLED"
        elif action == "refund":
            if prev not in ("CAPTURED", "SETTLED", "PARTIALLY_REFUNDED"):
                raise InvalidTransitionError(f"cannot refund from state {prev}")
            remaining = self.captured_cents - self.refunded_cents
            amt = remaining if amount_cents is None else self._validate_positive_int(amount_cents, "amount_cents")
            if amt > remaining:
                raise InvalidTransitionError("refund exceeds remaining captured balance")
            new_ref = self.refunded_cents + amt
            new_state = "REFUNDED" if new_ref == self.captured_cents else "PARTIALLY_REFUNDED"
        elif action == "cancel":
            if prev not in ("DRAFT", "PENDING", "AUTHORIZED") or amount_cents is not None:
                raise InvalidTransitionError(f"cannot cancel from state {prev}")
            new_state = "CANCELLED"
        elif action == "fail":
            if prev not in ("PENDING", "AUTHORIZED") or amount_cents is not None:
                raise InvalidTransitionError(f"cannot fail from state {prev}")
            new_state = "FAILED"
        else:
            raise InvalidTransitionError(f"unknown action: {action!r}")

        self.state = new_state
        self.authorized_cents = new_auth
        self.captured_cents = new_cap
        self.refunded_cents = new_ref
        self._seen[event_id] = (action, amount_cents, new_state)
        self.history.append(AuditEntry(event_id, action, amount_cents, prev, new_state))
        return new_state
'''

E1_03_TESTS = '''import pytest
from solution import IdempotencyConflictError, InvalidTransitionError, OrderStateMachine


def test_happy_path_with_partial_and_final_refund():
    sm = OrderStateMachine("ord-1", 1000)
    assert sm.apply("e1", "submit") == "PENDING"
    assert sm.apply("e2", "authorize", 900) == "AUTHORIZED"
    assert sm.apply("e3", "capture", 800) == "CAPTURED"
    assert sm.apply("e4", "settle") == "SETTLED"
    assert sm.apply("e5", "refund", 300) == "PARTIALLY_REFUNDED"
    assert sm.refunded_cents == 300
    assert sm.apply("e6", "refund", 500) == "REFUNDED"
    assert sm.refunded_cents == 800
    assert len(sm.history) == 6


def test_idempotent_replay_returns_original_result_without_duplicating_history():
    sm = OrderStateMachine("ord-2", 500)
    assert sm.apply("e1", "submit") == "PENDING"
    assert sm.apply("e2", "authorize", 500) == "AUTHORIZED"
    # Replaying e1 after state moved to AUTHORIZED returns e1's recorded result ("PENDING")
    assert sm.apply("e1", "submit") == "PENDING"
    assert sm.state == "AUTHORIZED"
    assert len(sm.history) == 2


def test_idempotency_conflict_raises_without_mutating_state():
    sm = OrderStateMachine("ord-3", 500)
    sm.apply("e1", "submit")
    with pytest.raises(IdempotencyConflictError):
        sm.apply("e1", "cancel")
    with pytest.raises(IdempotencyConflictError):
        sm.apply("e1", "submit", 100)
    assert sm.state == "PENDING"
    assert len(sm.history) == 1


def test_over_refund_is_atomic_and_preserves_state():
    sm = OrderStateMachine("ord-4", 1000)
    sm.apply("e1", "submit")
    sm.apply("e2", "authorize", 1000)
    sm.apply("e3", "capture", 600)
    sm.apply("e4", "refund", 400)
    with pytest.raises(InvalidTransitionError):
        sm.apply("e5", "refund", 201)
    assert sm.state == "PARTIALLY_REFUNDED"
    assert sm.refunded_cents == 400
    assert len(sm.history) == 4
    # Event id e5 was NOT recorded because transition failed; valid retry with e5 succeeds
    assert sm.apply("e5", "refund", 200) == "REFUNDED"


def test_cannot_cancel_after_capture_or_settle():
    sm = OrderStateMachine("ord-5", 400)
    sm.apply("e1", "submit")
    sm.apply("e2", "authorize")
    sm.apply("e3", "capture")
    with pytest.raises(InvalidTransitionError):
        sm.apply("e4", "cancel")
    assert sm.state == "CAPTURED"


def test_zero_or_negative_amounts_and_over_capture_rejected():
    sm = OrderStateMachine("ord-6", 500)
    sm.apply("e1", "submit")
    with pytest.raises(InvalidTransitionError):
        sm.apply("e2", "authorize", 0)
    with pytest.raises(InvalidTransitionError):
        sm.apply("e3", "authorize", 600)
    sm.apply("e4", "authorize", 400)
    with pytest.raises(InvalidTransitionError):
        sm.apply("e5", "capture", 401)
    with pytest.raises(InvalidTransitionError):
        sm.apply("e6", "capture", -10)
    assert sm.state == "AUTHORIZED"
    assert sm.captured_cents == 0


def test_refund_none_refunds_exact_remaining_balance():
    sm = OrderStateMachine("ord-7", 1000)
    sm.apply("e1", "submit")
    sm.apply("e2", "authorize", 1000)
    sm.apply("e3", "capture", 750)
    sm.apply("e4", "refund", 250)
    assert sm.apply("e5", "refund") == "REFUNDED"
    assert sm.refunded_cents == 750
    with pytest.raises(InvalidTransitionError):
        sm.apply("e6", "refund", 1)
'''

E1_04_STARTER = '''"""Monotonic token-bucket rate limiter with injectable clock."""

from __future__ import annotations

from typing import Callable


class TokenBucketLimiter:
    def __init__(self, rate_per_sec: float, burst: float, clock: Callable[[], float]) -> None:
        self.rate_per_sec = rate_per_sec
        self.burst = burst
        self._clock = clock
        self._tokens = float(burst)
        self._last_ts = clock()

    def _refill(self) -> None:
        now = self._clock()
        # BUG: backward clock jump drains tokens and rewinds _last_ts
        dt = now - self._last_ts
        self._tokens = min(self.burst, self._tokens + dt * self.rate_per_sec)
        self._last_ts = now

    def available(self) -> float:
        self._refill()
        return self._tokens

    def allow(self, cost: float = 1.0) -> bool:
        self._refill()
        # BUG: deducts before checking, fails to validate cost
        self._tokens -= cost
        if self._tokens >= 0:
            return True
        return False

    def time_until_available(self, cost: float = 1.0) -> float:
        self._refill()
        if self._tokens >= cost:
            return 0.0
        return (cost - self._tokens) / self.rate_per_sec
'''

E1_04_REFERENCE = '''"""Monotonic token-bucket rate limiter with injectable clock."""

from __future__ import annotations

import math
from typing import Callable

_EPS = 1e-12


class TokenBucketLimiter:
    def __init__(self, rate_per_sec: float, burst: float, clock: Callable[[], float]) -> None:
        self._validate_positive(rate_per_sec, "rate_per_sec")
        self._validate_positive(burst, "burst")
        self.rate_per_sec = float(rate_per_sec)
        self.burst = float(burst)
        self._clock = clock
        self._tokens = float(burst)
        self._last_ts = float(clock())

    @staticmethod
    def _validate_positive(val: float, name: str) -> float:
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            raise ValueError(f"{name} must be a finite positive number")
        f = float(val)
        if not math.isfinite(f) or f <= 0.0:
            raise ValueError(f"{name} must be a finite positive number")
        return f

    def _refill(self) -> None:
        now = float(self._clock())
        if now <= self._last_ts:
            # Guard against backward clock jumps: do not drain tokens or rewind watermark.
            return
        dt = now - self._last_ts
        self._last_ts = now
        self._tokens = min(self.burst, self._tokens + dt * self.rate_per_sec)

    def available(self) -> float:
        self._refill()
        return self._tokens

    def allow(self, cost: float = 1.0) -> bool:
        c = self._validate_positive(cost, "cost")
        self._refill()
        if c > self.burst + _EPS:
            return False
        if self._tokens + _EPS >= c:
            self._tokens = max(0.0, self._tokens - c)
            return True
        return False

    def time_until_available(self, cost: float = 1.0) -> float:
        c = self._validate_positive(cost, "cost")
        if c > self.burst + _EPS:
            raise ValueError("cost exceeds bucket burst capacity")
        self._refill()
        if self._tokens + _EPS >= c:
            return 0.0
        return (c - self._tokens) / self.rate_per_sec
'''

E1_04_TESTS = '''import math
import pytest
from solution import TokenBucketLimiter


class ManualClock:
    def __init__(self, t: float = 10.0) -> None:
        self.t = t

    def __call__(self) -> float:
        return self.t


def test_backward_clock_jump_does_not_drain_or_rewind():
    clk = ManualClock(100.0)
    lim = TokenBucketLimiter(rate_per_sec=2.0, burst=10.0, clock=clk)
    assert lim.allow(6.0) is True
    assert math.isclose(lim.available(), 4.0)
    # Clock jumps backward by 50 seconds
    clk.t = 50.0
    assert math.isclose(lim.available(), 4.0)
    # Clock recovers to 100.0 (still not past watermark 100.0 -> zero phantom refill!)
    clk.t = 100.0
    assert math.isclose(lim.available(), 4.0)
    # Advancing to 101.5 refills 3.0 tokens -> 7.0
    clk.t = 101.5
    assert math.isclose(lim.available(), 7.0)


def test_rejected_allow_does_not_consume_tokens():
    clk = ManualClock(0.0)
    lim = TokenBucketLimiter(rate_per_sec=1.0, burst=5.0, clock=clk)
    assert lim.allow(4.0) is True
    assert lim.allow(2.0) is False  # only 1.0 available -> must NOT deduct
    assert math.isclose(lim.available(), 1.0)
    assert lim.allow(1.0) is True
    assert math.isclose(lim.available(), 0.0)


def test_cost_exceeding_burst_rejected_cleanly():
    clk = ManualClock(0.0)
    lim = TokenBucketLimiter(rate_per_sec=10.0, burst=5.0, clock=clk)
    assert lim.allow(6.0) is False
    assert math.isclose(lim.available(), 5.0)
    with pytest.raises(ValueError):
        lim.time_until_available(6.0)


def test_refill_caps_at_burst_and_exact_floating_point_fit():
    clk = ManualClock(0.0)
    lim = TokenBucketLimiter(rate_per_sec=3.0, burst=1.0, clock=clk)
    assert lim.allow(1.0) is True
    clk.t = 100.0
    assert math.isclose(lim.available(), 1.0)
    # Fractional 0.1 * 10 accumulation test
    for _ in range(10):
        assert lim.allow(0.1) is True
    assert lim.allow(0.1) is False


def test_time_until_available_non_mutating_and_exact():
    clk = ManualClock(0.0)
    lim = TokenBucketLimiter(rate_per_sec=4.0, burst=8.0, clock=clk)
    assert lim.allow(8.0) is True
    wait = lim.time_until_available(3.0)
    assert math.isclose(wait, 0.75)
    assert math.isclose(lim.available(), 0.0)
    clk.t += wait
    assert lim.time_until_available(3.0) == 0.0
    assert lim.allow(3.0) is True


def test_invalid_parameters_raise_value_error():
    clk = ManualClock(0.0)
    for bad in (0, -1.0, math.nan, math.inf, True):
        with pytest.raises(ValueError):
            TokenBucketLimiter(bad, 5.0, clk)
        with pytest.raises(ValueError):
            TokenBucketLimiter(5.0, bad, clk)
    lim = TokenBucketLimiter(5.0, 5.0, clk)
    for bad in (0, -0.1, math.nan, math.inf, False):
        with pytest.raises(ValueError):
            lim.allow(bad)
        with pytest.raises(ValueError):
            lim.time_until_available(bad)
'''

E1_05_STARTER = '''"""Exponential retry backoff with jitter clamping and retry budget."""

from __future__ import annotations

import random
from typing import Callable


def compute_retry_delay(
    attempt: int,
    base_delay: float,
    max_delay: float,
    *,
    factor: float = 2.0,
    jitter: str = "full",
    rng: Callable[[], float] | None = None,
    min_delay: float = 0.0,
) -> float:
    """Compute clamped retry delay for 0-based `attempt`."""
    rand = random.random if rng is None else rng
    # BUG: overflows for large attempt, wrong 1-based exponent, ignores min_delay clamping
    raw = base_delay * (factor ** (attempt + 1))
    cap = min(max_delay, raw)
    if jitter == "none":
        return cap
    if jitter == "full":
        return rand() * cap
    if jitter == "equal":
        return (cap / 2.0) + rand() * cap
    raise ValueError(f"Unknown jitter mode: {jitter}")


class RetryBudget:
    def __init__(self, max_attempts: int, max_total_delay: float) -> None:
        self.max_attempts = max_attempts
        self.max_total_delay = max_total_delay
        self.attempts_used = 0
        self.delay_used = 0.0

    def next_delay(self, proposed_delay: float, min_delay: float = 0.0) -> float | None:
        # BUG: off-by-one on max_attempts and ignores remaining budget truncation
        if self.attempts_used > self.max_attempts:
            return None
        self.attempts_used += 1
        self.delay_used += proposed_delay
        return proposed_delay
'''

E1_05_REFERENCE = '''"""Exponential retry backoff with jitter clamping and retry budget."""

from __future__ import annotations

import math
import random
from typing import Callable

VALID_JITTER = ("none", "full", "equal")


def _check_finite(val: float, name: str, *, allow_zero: bool = True) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    f = float(val)
    if not math.isfinite(f) or (f < 0.0 if allow_zero else f <= 0.0):
        raise ValueError(f"{name} out of valid range")
    return f


def _safe_exponential_cap(attempt: int, base_delay: float, max_delay: float, factor: float) -> float:
    if base_delay == 0.0 or max_delay == 0.0:
        return 0.0
    if base_delay >= max_delay:
        return max_delay
    if factor <= 1.0:
        # factor == 1.0 never grows; factor in (0, 1) shrinks safely without overflow
        if factor == 1.0:
            return min(base_delay, max_delay)
        try:
            return min(max_delay, base_delay * (factor ** attempt))
        except OverflowError:
            return max_delay
    # Avoid OverflowError for huge attempt by comparing in log space
    max_exp = math.log(max_delay / base_delay) / math.log(factor)
    if attempt >= max_exp:
        return max_delay
    return min(max_delay, base_delay * (factor ** attempt))


def compute_retry_delay(
    attempt: int,
    base_delay: float,
    max_delay: float,
    *,
    factor: float = 2.0,
    jitter: str = "full",
    rng: Callable[[], float] | None = None,
    min_delay: float = 0.0,
) -> float:
    """Compute clamped retry delay for 0-based `attempt`."""
    if isinstance(attempt, bool) or not isinstance(attempt, int) or attempt < 0:
        raise ValueError("attempt must be a non-negative integer")
    base = _check_finite(base_delay, "base_delay", allow_zero=True)
    mx = _check_finite(max_delay, "max_delay", allow_zero=True)
    mn = _check_finite(min_delay, "min_delay", allow_zero=True)
    fac = _check_finite(factor, "factor", allow_zero=False)
    if mn > mx:
        raise ValueError("min_delay cannot exceed max_delay")
    if jitter not in VALID_JITTER:
        raise ValueError(f"Unknown jitter mode: {jitter!r}")

    cap = _safe_exponential_cap(attempt, base, mx, fac)
    cap = max(mn, min(mx, cap))

    if jitter == "none":
        return cap

    rand = random.random if rng is None else rng
    u = float(rand())
    if not math.isfinite(u) or u < 0.0 or u > 1.0:
        raise ValueError("rng() must return a finite float in [0.0, 1.0]")

    if jitter == "full":
        val = mn + u * (cap - mn)
    else:  # equal
        half = cap / 2.0
        lo = max(mn, half)
        val = lo + u * (cap - lo)

    return max(mn, min(cap, val))


class RetryBudget:
    def __init__(self, max_attempts: int, max_total_delay: float) -> None:
        if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 0:
            raise ValueError("max_attempts must be a non-negative integer")
        self.max_attempts = max_attempts
        self.max_total_delay = _check_finite(max_total_delay, "max_total_delay", allow_zero=True)
        self.attempts_used = 0
        self.delay_used = 0.0

    def next_delay(self, proposed_delay: float, min_delay: float = 0.0) -> float | None:
        prop = _check_finite(proposed_delay, "proposed_delay", allow_zero=True)
        mn = _check_finite(min_delay, "min_delay", allow_zero=True)
        if self.attempts_used >= self.max_attempts:
            return None
        remaining = self.max_total_delay - self.delay_used
        if remaining + 1e-12 < mn or (remaining <= 0.0 and prop > 0.0):
            return None
        actual = min(prop, max(0.0, remaining))
        if actual + 1e-12 < mn:
            return None
        self.attempts_used += 1
        self.delay_used += actual
        return actual
'''

E1_05_TESTS = '''import math
import pytest
from solution import RetryBudget, compute_retry_delay


def test_zero_based_attempt_no_jitter():
    assert math.isclose(compute_retry_delay(0, 1.0, 30.0, jitter="none"), 1.0)
    assert math.isclose(compute_retry_delay(1, 1.0, 30.0, jitter="none"), 2.0)
    assert math.isclose(compute_retry_delay(4, 1.0, 30.0, jitter="none"), 16.0)
    assert math.isclose(compute_retry_delay(5, 1.0, 30.0, jitter="none"), 30.0)


def test_huge_attempt_does_not_overflow():
    val = compute_retry_delay(5000, 0.5, 60.0, factor=2.0, jitter="none")
    assert math.isclose(val, 60.0)
    val_j = compute_retry_delay(10000, 0.5, 60.0, factor=3.0, jitter="full", rng=lambda: 0.5)
    assert math.isclose(val_j, 30.0)


def test_equal_jitter_bounds_never_exceed_cap_or_drop_below_half_or_min():
    # attempt=2, base=1.0 -> cap=4.0; equal jitter in [2.0, 4.0]
    assert math.isclose(compute_retry_delay(2, 1.0, 10.0, jitter="equal", rng=lambda: 0.0), 2.0)
    assert math.isclose(compute_retry_delay(2, 1.0, 10.0, jitter="equal", rng=lambda: 1.0), 4.0)
    assert math.isclose(compute_retry_delay(2, 1.0, 10.0, jitter="equal", rng=lambda: 0.5), 3.0)
    # min_delay > cap/2 clamps lower bound to min_delay
    assert math.isclose(
        compute_retry_delay(2, 1.0, 10.0, jitter="equal", rng=lambda: 0.0, min_delay=3.5), 3.5
    )


def test_full_jitter_respects_min_delay_and_base_over_max():
    assert math.isclose(
        compute_retry_delay(0, 1.0, 10.0, jitter="full", rng=lambda: 0.0, min_delay=0.25), 0.25
    )
    assert math.isclose(
        compute_retry_delay(0, 1.0, 10.0, jitter="full", rng=lambda: 1.0, min_delay=0.25), 1.0
    )
    # base_delay > max_delay must clamp to max_delay
    assert math.isclose(
        compute_retry_delay(0, 50.0, 10.0, jitter="full", rng=lambda: 1.0, min_delay=2.0), 10.0
    )


def test_retry_budget_exact_attempt_count_and_truncation():
    b = RetryBudget(max_attempts=3, max_total_delay=5.0)
    assert math.isclose(b.next_delay(2.0), 2.0)
    assert math.isclose(b.next_delay(2.0), 2.0)
    # Remaining budget is 1.0; proposed 4.0 is truncated to 1.0 (>= min_delay=0.5)
    assert math.isclose(b.next_delay(4.0, min_delay=0.5), 1.0)
    # Attempts exhausted (3/3)
    assert b.next_delay(0.0) is None


def test_retry_budget_stops_when_remaining_below_min_delay():
    b = RetryBudget(max_attempts=5, max_total_delay=3.0)
    assert math.isclose(b.next_delay(2.6, min_delay=0.5), 2.6)
    # Remaining is 0.4 < min_delay 0.5 -> must return None without consuming attempt
    assert b.next_delay(1.0, min_delay=0.5) is None
    assert b.attempts_used == 1
    assert math.isclose(b.delay_used, 2.6)


def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        compute_retry_delay(-1, 1.0, 10.0)
    with pytest.raises(ValueError):
        compute_retry_delay(0, 1.0, 5.0, min_delay=6.0)
    with pytest.raises(ValueError):
        compute_retry_delay(0, 1.0, 5.0, factor=0.0)
    with pytest.raises(ValueError):
        compute_retry_delay(0, 1.0, 5.0, jitter="decorrelated")
    with pytest.raises(ValueError):
        compute_retry_delay(0, 1.0, 5.0, jitter="full", rng=lambda: 1.5)
'''

E1_06_STARTER = '''"""Deterministic topological build-order resolver with cycle diagnostics."""

from __future__ import annotations

from collections import deque
from typing import Mapping, Sequence


class CycleError(ValueError):
    """Raised when the dependency graph contains a cycle."""

    def __init__(self, cycle: list[str]) -> None:
        self.cycle = cycle
        super().__init__(f"Dependency cycle detected: {' -> '.join(cycle)}")


def resolve_build_order(deps: Mapping[str, Sequence[str]]) -> list[str]:
    """Return lexicographically smallest valid build order (dependencies before dependents)."""
    # BUG: misses nodes only listed as dependencies, fails on duplicate deps,
    # uses FIFO deque instead of min-heap, and reports entire remaining graph on cycle
    in_degree = {node: len(req) for node, req in deps.items()}
    adj: dict[str, list[str]] = {node: [] for node in deps}
    for node, reqs in deps.items():
        for r in reqs:
            if r in adj:
                adj[r].append(node)

    q = deque(n for n, deg in in_degree.items() if deg == 0)
    order: list[str] = []
    while q:
        cur = q.popleft()
        order.append(cur)
        for nxt in adj[cur]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                q.append(nxt)

    if len(order) != len(deps):
        remaining = [n for n in deps if n not in order]
        raise CycleError(remaining)
    return order
'''

E1_06_REFERENCE = '''"""Deterministic topological build-order resolver with cycle diagnostics."""

from __future__ import annotations

import heapq
from typing import Mapping, Sequence


class CycleError(ValueError):
    """Raised when the dependency graph contains a cycle."""

    def __init__(self, cycle: list[str]) -> None:
        self.cycle = cycle
        super().__init__(f"Dependency cycle detected: {' -> '.join(cycle)}")


def _find_cycle(nodes: list[str], dep_map: dict[str, list[str]]) -> list[str]:
    """Find a deterministic simple cycle in dependent -> dependency direction,
    returned as [u, ..., u] where each node depends on the next node."""
    color: dict[str, int] = {n: 0 for n in nodes}  # 0=unvisited, 1=visiting, 2=done
    stack: list[str] = []
    pos_in_stack: dict[str, int] = {}

    for start in nodes:
        if color[start] != 0:
            continue
        # Iterative DFS to avoid recursion limit issues
        frames: list[tuple[str, int]] = [(start, 0)]
        color[start] = 1
        pos_in_stack[start] = len(stack)
        stack.append(start)

        while frames:
            u, idx = frames[-1]
            neighbors = dep_map[u]
            if idx < len(neighbors):
                frames[-1] = (u, idx + 1)
                v = neighbors[idx]
                if color[v] == 1:
                    cycle_start = pos_in_stack[v]
                    raw_cycle = stack[cycle_start:] + [v]
                    # Canonicalize cycle rotation to start at lexicographically smallest node
                    body = raw_cycle[:-1]
                    min_idx = min(range(len(body)), key=lambda i: body[i])
                    rotated = body[min_idx:] + body[:min_idx]
                    return rotated + [rotated[0]]
                if color[v] == 0:
                    color[v] = 1
                    pos_in_stack[v] = len(stack)
                    stack.append(v)
                    frames.append((v, 0))
            else:
                frames.pop()
                color[u] = 2
                stack.pop()
                del pos_in_stack[u]
    return []


def resolve_build_order(deps: Mapping[str, Sequence[str]]) -> list[str]:
    """Return lexicographically smallest valid build order (dependencies before dependents)."""
    all_nodes_set: set[str] = set(deps.keys())
    for reqs in deps.values():
        all_nodes_set.update(reqs)
    all_nodes = sorted(all_nodes_set)

    # Deduplicate dependencies per node and sort for deterministic cycle search
    dep_map: dict[str, list[str]] = {n: [] for n in all_nodes}
    dependents: dict[str, list[str]] = {n: [] for n in all_nodes}
    in_degree: dict[str, int] = {n: 0 for n in all_nodes}

    for node, reqs in deps.items():
        unique_reqs = sorted(set(reqs))
        dep_map[node] = unique_reqs
        in_degree[node] = len(unique_reqs)
        for req in unique_reqs:
            dependents[req].append(node)

    heap: list[str] = [n for n in all_nodes if in_degree[n] == 0]
    heapq.heapify(heap)
    order: list[str] = []

    while heap:
        cur = heapq.heappop(heap)
        order.append(cur)
        for nxt in dependents[cur]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                heapq.heappush(heap, nxt)

    if len(order) != len(all_nodes):
        cycle = _find_cycle(all_nodes, dep_map)
        raise CycleError(cycle)
    return order
'''

E1_06_TESTS = '''import pytest
from solution import CycleError, resolve_build_order


def test_includes_implicit_leaf_dependencies():
    order = resolve_build_order({"app": ["lib"], "lib": ["core"]})
    assert order == ["core", "lib", "app"]


def test_lexicographically_smallest_tie_breaking():
    deps = {
        "z": [],
        "a": [],
        "m": ["z"],
        "b": ["z"],
        "c": ["a"],
    }
    # Initially ready: a, z -> pick a (unlocks c) -> ready: c, z -> pick c -> pick z (unlocks b, m) -> pick b -> pick m
    assert resolve_build_order(deps) == ["a", "c", "z", "b", "m"]


def test_duplicate_dependencies_do_not_cause_false_cycle():
    deps = {
        "pkg": ["base", "base", "util"],
        "util": ["base", "base"],
    }
    assert resolve_build_order(deps) == ["base", "util", "pkg"]


def test_self_loop_reports_exact_two_element_cycle():
    with pytest.raises(CycleError) as exc:
        resolve_build_order({"a": ["b"], "b": ["b"]})
    assert exc.value.cycle == ["b", "b"]


def test_cycle_excludes_non_cycle_prefix_and_tail_nodes():
    # entry -> x -> y -> z -> x, plus leaf -> (no deps), and z -> leaf
    deps = {
        "entry": ["x"],
        "x": ["y"],
        "y": ["z"],
        "z": ["x", "leaf"],
        "leaf": [],
        "unrelated": ["leaf"],
    }
    with pytest.raises(CycleError) as exc:
        resolve_build_order(deps)
    cyc = exc.value.cycle
    assert cyc[0] == cyc[-1]
    assert len(cyc) == 4
    assert set(cyc[:-1]) == {"x", "y", "z"}
    assert "entry" not in cyc
    assert "leaf" not in cyc
    assert "unrelated" not in cyc
    # Verify every consecutive edge (u -> v) in cycle is a true dependency: v in deps[u]
    for u, v in zip(cyc, cyc[1:]):
        assert v in deps[u]
    # Canonical start at lexicographically smallest node in cycle
    assert cyc[0] == "x"


def test_empty_graph_and_disconnected_components():
    assert resolve_build_order({}) == []
    assert resolve_build_order({"d": ["c"], "b": ["a"]}) == ["a", "b", "c", "d"]


def test_deep_acyclic_chain_no_recursion_error():
    deps = {f"n{i:04d}": [f"n{i-1:04d}"] for i in range(1, 1200)}
    order = resolve_build_order(deps)
    assert len(order) == 1200
    assert order[0] == "n0000"
    assert order[-1] == "n1199"
'''


BUGFIX_TASKS: list[dict] = [
    {
        "task_id": "E1-01",
        "task_class": "bugfix",
        "title": "DST-Aware & Leap-Year Recurring Schedule Bugfix",
        "prompt": (
            "Fix the bugs in `solution.py`, which computes recurring calendar occurrences across "
            "IANA timezones, DST transitions, and leap-year month boundaries.\n\n"
            "Contract:\n"
            "1. `add_months_clamped(d: date, months: int) -> date`: Shift `d` by `months` "
            "(positive, zero, or negative). If `d.day` exceeds the last day of the target month, "
            "clamp to that month's last day (e.g., 2024-01-31 + 1 month -> 2024-02-29; "
            "2025-01-31 + 1 month -> 2025-02-28).\n"
            "2. `next_occurrence(anchor: datetime, after: datetime, cadence: str, tz_name: str) -> datetime`:\n"
            "   - Valid `cadence` values: `'daily'`, `'weekly'`, `'monthly'`, `'yearly'`. Raise `ValueError` otherwise.\n"
            "   - Both `anchor` and `after` MUST be timezone-aware (`tzinfo is not None` and `utcoffset() is not None`); "
            "raise `ValueError` if either is naive.\n"
            "   - Convert `anchor` to `tz = ZoneInfo(tz_name)`. Define occurrences `k = 0, 1, 2, ...` from `anchor`'s "
            "original local date and wall-clock time (`hour`, `minute`, `second`, `microsecond`) in `tz`:\n"
            "     * `'daily'`: `anchor_date + timedelta(days=k)`\n"
            "     * `'weekly'`: `anchor_date + timedelta(weeks=k)`\n"
            "     * `'monthly'`: `add_months_clamped(anchor_date, k)` (preserving original anchor day-of-month, never drifting)\n"
            "     * `'yearly'`: `add_months_clamped(anchor_date, 12 * k)` (leap day Feb 29 clamps to Feb 28 in non-leap years and restores Feb 29 in leap years)\n"
            "   - DST wall-clock resolution in `tz`:\n"
            "     * Ambiguous fall-back wall times fire ONCE at `fold=0` (the first occurrence).\n"
            "     * Nonexistent spring-forward gap wall times shift forward by the DST gap (equivalent to attaching `tz` with `fold=0` and round-tripping through UTC back to `tz`, e.g. `02:30` on spring-forward day becomes `03:30` post-transition).\n"
            "   - Return the earliest occurrence `k >= 0` in `tz` whose UTC instant is **strictly greater** than `after`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "from datetime import date, datetime\n"
            "from zoneinfo import ZoneInfo\n"
            "assert add_months_clamped(date(2025, 1, 31), 1) == date(2025, 2, 28)\n"
            "tz = ZoneInfo('UTC')\n"
            "a = datetime(2026, 1, 1, 9, 0, tzinfo=tz)\n"
            "assert next_occurrence(a, a, 'daily', 'UTC') == datetime(2026, 1, 2, 9, 0, tzinfo=tz)\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_01_STARTER}```\n\n"
            "Return the complete fixed `solution.py` Python module."
        ),
        "starter_code": E1_01_STARTER,
        "reference_solution": E1_01_REFERENCE,
        "sealed_test_code": E1_01_TESTS,
    },
    {
        "task_id": "E1-02",
        "task_class": "bugfix",
        "title": "LRU + TTL Cache Eviction & Refresh Race Bugfix",
        "prompt": (
            "Fix the bugs in `TTLLRUCache` in `solution.py`.\n\n"
            "Contract:\n"
            "1. `__init__(capacity: int, default_ttl: float, clock: Callable[[], float])`: "
            "Validate `capacity` is a positive `int` (not `bool`) and `default_ttl` is a finite non-negative number "
            "(not `bool`, `NaN`, `inf`, or `< 0`), raising `ValueError` otherwise.\n"
            "2. Expiry boundary: an entry expires when `clock() >= expires_at` (`expires_at = put_time + ttl`). "
            "A `ttl == 0` entry expires immediately and is never returned by `get()`.\n"
            "3. `get(key, default=None)`: If missing, increment `misses` and return `default`. If present and expired, "
            "remove the entry, increment BOTH `evictions_expired` and `misses`, and return `default`. If live, "
            "promote to most-recently-used (MRU), increment `hits`, and return the value.\n"
            "4. `put(key, value, ttl=None)`: Validate custom `ttl` (finite, `>= 0`).\n"
            "   - Updating an existing live key replaces its value and TTL, promotes it to MRU, and MUST NOT trigger LRU eviction "
            "(unless `ttl == 0`, in which case remove it and count `evictions_expired += 1`).\n"
            "   - Inserting a new key with `ttl == 0` counts `evictions_expired += 1` without storing it or evicting anything.\n"
            "   - When at capacity for a new live key, purge all expired entries FIRST (incrementing `evictions_expired`) "
            "before evicting the least-recently-used live entry (incrementing `evictions_lru`).\n"
            "5. `delete(key) -> bool`: Remove key if present; return `True` ONLY if the entry existed and was not expired "
            "(if expired, remove it, increment `evictions_expired`, and return `False`).\n"
            "6. `purge_expired() -> int`: Remove all expired entries, add count to `evictions_expired`, and return removed count.\n"
            "7. `__len__() -> int`: Purge expired entries and return the count of currently live entries.\n"
            "8. `stats() -> dict[str, int]`: Return `{'hits', 'misses', 'evictions_lru', 'evictions_expired'}`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "t = [0.0]\n"
            "c = TTLLRUCache(capacity=2, default_ttl=5.0, clock=lambda: t[0])\n"
            "c.put('a', 1); assert c.get('a') == 1\n"
            "t[0] = 5.0; assert c.get('a') is None\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_02_STARTER}```\n\n"
            "Return the complete fixed `solution.py` Python module."
        ),
        "starter_code": E1_02_STARTER,
        "reference_solution": E1_02_REFERENCE,
        "sealed_test_code": E1_02_TESTS,
    },
    {
        "task_id": "E1-03",
        "task_class": "bugfix",
        "title": "Incremental Order-Lifecycle State Machine Bugfix",
        "prompt": (
            "Fix the bugs in `OrderStateMachine` in `solution.py`.\n\n"
            "Contract:\n"
            "1. States: `DRAFT`, `PENDING`, `AUTHORIZED`, `CAPTURED`, `SETTLED`, `PARTIALLY_REFUNDED`, "
            "`REFUNDED`, `CANCELLED`, `FAILED`. Initial state is `DRAFT`.\n"
            "2. Allowed transitions via `apply(event_id: str, action: str, amount_cents: int | None = None) -> str`:\n"
            "   - `'submit'`: `DRAFT -> PENDING` (`amount_cents` must be `None`).\n"
            "   - `'authorize'`: `PENDING -> AUTHORIZED` (`amount_cents` defaults to `total_cents`; must be positive int `<= total_cents`).\n"
            "   - `'capture'`: `AUTHORIZED -> CAPTURED` (`amount_cents` defaults to `authorized_cents`; must be positive int `<= authorized_cents`).\n"
            "   - `'settle'`: `CAPTURED -> SETTLED` (`amount_cents` must be `None`).\n"
            "   - `'refund'`: from `CAPTURED`, `SETTLED`, or `PARTIALLY_REFUNDED`. `amount_cents` defaults to remaining "
            "`captured_cents - refunded_cents`; must be positive int `<= remaining`. Adds to `refunded_cents`; "
            "transitions to `REFUNDED` if `refunded_cents == captured_cents`, else `PARTIALLY_REFUNDED`.\n"
            "   - `'cancel'`: from `DRAFT`, `PENDING`, or `AUTHORIZED` ONLY (`amount_cents` must be `None`) -> `CANCELLED`.\n"
            "   - `'fail'`: from `PENDING` or `AUTHORIZED` ONLY (`amount_cents` must be `None`) -> `FAILED`.\n"
            "3. Idempotency:\n"
            "   - Replaying an already-succeeded `event_id` with the EXACT same `(action, amount_cents)` MUST be a no-op "
            "that returns the `to_state` originally recorded for that `event_id` without altering current state or `history`.\n"
            "   - Replaying a succeeded `event_id` with a DIFFERENT `action` or `amount_cents` MUST raise `IdempotencyConflictError`.\n"
            "4. Atomicity: Any failed validation or illegal transition raises `InvalidTransitionError` (or `ValueError` for empty `event_id`) "
            "with ZERO mutation to `state`, amounts, `history`, or seen `event_id` table.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "sm = OrderStateMachine('o1', 1000)\n"
            "assert sm.apply('e1', 'submit') == 'PENDING'\n"
            "assert sm.apply('e1', 'submit') == 'PENDING'\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_03_STARTER}```\n\n"
            "Return the complete fixed `solution.py` Python module."
        ),
        "starter_code": E1_03_STARTER,
        "reference_solution": E1_03_REFERENCE,
        "sealed_test_code": E1_03_TESTS,
    },
    {
        "task_id": "E1-04",
        "task_class": "bugfix",
        "title": "Monotonic Token-Bucket Rate Limiter Bugfix",
        "prompt": (
            "Fix the bugs in `TokenBucketLimiter` in `solution.py`.\n\n"
            "Contract:\n"
            "1. `__init__(rate_per_sec: float, burst: float, clock: Callable[[], float])`: "
            "Validate `rate_per_sec` and `burst` are finite positive numbers (not `bool`), starting full at `burst` tokens.\n"
            "2. Monotonic clock safety: If `clock()` returns a timestamp earlier than the highest timestamp seen so far, "
            "clamp elapsed time to `0.0` and DO NOT rewind the internal high-watermark timestamp (so no tokens are drained "
            "and no phantom refill occurs when the clock recovers).\n"
            "3. `available() -> float`: Refill tokens (capped at `burst`) and return current available tokens.\n"
            "4. `allow(cost: float = 1.0) -> bool`: Validate `cost` is a finite positive number (raise `ValueError` otherwise). "
            "Refill first. If `cost > burst`, return `False` without deducting tokens. If `available + 1e-12 >= cost`, "
            "deduct `cost` (clamped `>= 0.0`) and return `True`; otherwise do NOT deduct tokens and return `False`.\n"
            "5. `time_until_available(cost: float = 1.0) -> float`: Validate `cost` is finite positive; raise `ValueError` if "
            "`cost > burst`. Refill first without consuming tokens; return `0.0` if immediately satisfiable (`available + 1e-12 >= cost`), "
            "otherwise `(cost - available) / rate_per_sec`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "t = [0.0]\n"
            "lim = TokenBucketLimiter(rate_per_sec=2.0, burst=5.0, clock=lambda: t[0])\n"
            "assert lim.allow(5.0) is True\n"
            "assert lim.allow(1.0) is False\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_04_STARTER}```\n\n"
            "Return the complete fixed `solution.py` Python module."
        ),
        "starter_code": E1_04_STARTER,
        "reference_solution": E1_04_REFERENCE,
        "sealed_test_code": E1_04_TESTS,
    },
    {
        "task_id": "E1-05",
        "task_class": "bugfix",
        "title": "Retry Backoff & Jitter Clamping Bugfix",
        "prompt": (
            "Fix the bugs in `compute_retry_delay` and `RetryBudget` in `solution.py`.\n\n"
            "Contract:\n"
            "1. `compute_retry_delay(attempt, base_delay, max_delay, *, factor=2.0, jitter='full', rng=None, min_delay=0.0) -> float`:\n"
            "   - `attempt` is a **0-based** non-negative `int` (not `bool`). Validate `base_delay >= 0`, `max_delay >= 0`, "
            "`min_delay >= 0`, `min_delay <= max_delay`, `factor > 0` (all finite, non-bool), and `jitter in {'none', 'full', 'equal'}`.\n"
            "   - Compute exponential cap `cap = max(min_delay, min(max_delay, base_delay * (factor ** attempt)))` "
            "WITHOUT raising `OverflowError` for very large `attempt` (e.g., `attempt=10000`).\n"
            "   - `rng` returns a float `u` in `[0.0, 1.0]` (raise `ValueError` if out of range or non-finite).\n"
            "   - Jitter formulas:\n"
            "     * `'none'`: `cap`\n"
            "     * `'full'`: `min_delay + u * (cap - min_delay)` (clamped to `[min_delay, cap]`)\n"
            "     * `'equal'`: `lo = max(min_delay, cap / 2.0)`, result `lo + u * (cap - lo)` (clamped to `[lo, cap]`)\n"
            "2. `RetryBudget(max_attempts: int, max_total_delay: float)`:\n"
            "   - Validate `max_attempts >= 0` (int, not bool) and `max_total_delay >= 0` (finite).\n"
            "   - `next_delay(proposed_delay: float, min_delay: float = 0.0) -> float | None`: "
            "If `attempts_used >= max_attempts`, return `None`. Let `remaining = max_total_delay - delay_used`. "
            "Truncate `actual = min(proposed_delay, max(0.0, remaining))`. If `actual + 1e-12 < min_delay` or "
            "(`remaining <= 0` and `proposed_delay > 0`), return `None` without modifying `attempts_used` or `delay_used`. "
            "Otherwise increment `attempts_used` by 1, add `actual` to `delay_used`, and return `actual`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert compute_retry_delay(0, 1.0, 10.0, jitter='none') == 1.0\n"
            "assert compute_retry_delay(1, 1.0, 10.0, jitter='none') == 2.0\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_05_STARTER}```\n\n"
            "Return the complete fixed `solution.py` Python module."
        ),
        "starter_code": E1_05_STARTER,
        "reference_solution": E1_05_REFERENCE,
        "sealed_test_code": E1_05_TESTS,
    },
    {
        "task_id": "E1-06",
        "task_class": "bugfix",
        "title": "Topological Sort & Minimal Cycle Diagnostics Bugfix",
        "prompt": (
            "Fix the bugs in `resolve_build_order` and `CycleError` in `solution.py`.\n\n"
            "Contract:\n"
            "1. Input `deps: Mapping[str, Sequence[str]]` maps each target node `u` to the sequence of dependency nodes "
            "`v` that MUST be built BEFORE `u`.\n"
            "2. Nodes appearing only in dependency lists (not as top-level keys in `deps`) are implicit leaf nodes with "
            "zero dependencies and MUST appear in the returned build order.\n"
            "3. Duplicate entries in `deps[u]` (e.g., `{'b': ['a', 'a']}`) MUST be deduplicated and not corrupt in-degrees.\n"
            "4. When the graph is acyclic, return the **lexicographically smallest** valid topological order "
            "(Kahn's algorithm using a min-heap over currently ready nodes). Handle chains of depth > 1,000 without `RecursionError`.\n"
            "5. When the graph contains one or more cycles, raise `CycleError(cycle)` where `cycle: list[str]` is a "
            "**simple cycle** `[c0, c1, ..., ck, c0]` containing ONLY nodes on the cycle (NO non-cycle prefix/tail nodes):\n"
            "   - Every consecutive pair `(ci, ci+1)` satisfies `ci+1 in deps[ci]` (dependent -> dependency direction).\n"
            "   - A self-loop `x` depending on `x` reports `['x', 'x']`.\n"
            "   - Rotate the cycle canonically so `c0` is the lexicographically smallest node in the cycle.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert resolve_build_order({'app': ['lib'], 'lib': []}) == ['lib', 'app']\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_06_STARTER}```\n\n"
            "Return the complete fixed `solution.py` Python module."
        ),
        "starter_code": E1_06_STARTER,
        "reference_solution": E1_06_REFERENCE,
        "sealed_test_code": E1_06_TESTS,
    },
]
