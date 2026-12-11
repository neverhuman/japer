"""Test-authoring task class (E1-19 .. E1-24) with 3 seeded mutants per task."""

from __future__ import annotations

# ---------------------------------------------------------------------------
# E1-19: Half-Open Interval Merger, Gap Finder & Subtractor
# ---------------------------------------------------------------------------
E1_19_CLEAN = '''"""Half-open numeric interval utilities: merge, gap finding, and subtraction.

All intervals are half-open [start, end) with finite numeric endpoints and start < end.
Touching intervals [a, b) and [b, c) are considered contiguous and merge into [a, c).
"""

from __future__ import annotations

import math
from typing import Sequence

Interval = tuple[float, float]


def _validate_interval(iv: Interval) -> Interval:
    if len(iv) != 2:
        raise ValueError(f"interval must be a 2-tuple, got {iv!r}")
    s, e = iv
    if isinstance(s, bool) or isinstance(e, bool):
        raise ValueError("interval endpoints cannot be booleans")
    sf, ef = float(s), float(e)
    if not (math.isfinite(sf) and math.isfinite(ef)) or sf >= ef:
        raise ValueError(f"invalid half-open interval [{s}, {e}): requires finite start < end")
    return (sf, ef)


def merge_intervals(intervals: Sequence[Interval]) -> list[Interval]:
    """Return sorted, disjoint, maximally merged half-open intervals."""
    validated = sorted(_validate_interval(iv) for iv in intervals)
    if not validated:
        return []
    merged: list[Interval] = [validated[0]]
    for s, e in validated[1:]:
        cur_s, cur_e = merged[-1]
        if s <= cur_e:
            merged[-1] = (cur_s, max(cur_e, e))
        else:
            merged.append((s, e))
    return merged


def find_gaps(intervals: Sequence[Interval], bounds: Interval) -> list[Interval]:
    """Return uncovered half-open gaps strictly within `bounds = (lo, hi)`."""
    lo, hi = _validate_interval(bounds)
    merged = merge_intervals(intervals)
    gaps: list[Interval] = []
    cursor = lo
    for s, e in merged:
        if e <= lo:
            continue
        if s >= hi:
            break
        cs = max(s, lo)
        ce = min(e, hi)
        if cs > cursor:
            gaps.append((cursor, cs))
        cursor = max(cursor, ce)
    if cursor < hi:
        gaps.append((cursor, hi))
    return gaps


def subtract_intervals(base: Sequence[Interval], removals: Sequence[Interval]) -> list[Interval]:
    """Return merged half-open intervals in `base` that are not covered by `removals`."""
    b_list = merge_intervals(base)
    r_list = merge_intervals(removals)
    if not b_list or not r_list:
        return b_list

    result: list[Interval] = []
    r_idx = 0
    r_len = len(r_list)
    for bs, be in b_list:
        while r_idx < r_len and r_list[r_idx][1] <= bs:
            r_idx += 1
        cur_s = bs
        j = r_idx
        while j < r_len and r_list[j][0] < be:
            rs, re = r_list[j]
            if rs > cur_s:
                result.append((cur_s, rs))
            cur_s = max(cur_s, re)
            if cur_s >= be:
                break
            j += 1
        if cur_s < be:
            result.append((cur_s, be))
    return result
'''

E1_19_MUTANT_1 = E1_19_CLEAN.replace("if s <= cur_e:", "if s < cur_e:", 1)
E1_19_MUTANT_2 = E1_19_CLEAN.replace(
    "        if cur_s < be:\n            result.append((cur_s, be))",
    "        if cur_s == bs and cur_s < be:\n            result.append((cur_s, be))",
    1,
)
E1_19_MUTANT_3 = E1_19_CLEAN.replace(
    """    for s, e in merged:
        if e <= lo:
            continue
        if s >= hi:
            break
        cs = max(s, lo)
        ce = min(e, hi)
        if cs > cursor:
            gaps.append((cursor, cs))
        cursor = max(cursor, ce)""",
    """    for s, e in merged:
        if s > cursor:
            gaps.append((cursor, s))
        cursor = max(cursor, e)""",
    1,
)

E1_19_REF_TESTS = '''import pytest
from solution import find_gaps, merge_intervals, subtract_intervals


def test_merge_touching_overlapping_unsorted_and_empty():
    assert merge_intervals([]) == []
    assert merge_intervals([(5, 8), (1, 3), (3, 5), (10, 12), (2, 4)]) == [
        (1.0, 8.0),
        (10.0, 12.0),
    ]


def test_find_gaps_clamps_intervals_extending_outside_bounds():
    assert find_gaps([(-5, 2), (4, 6), (8, 20)], (0, 10)) == [(2.0, 4.0), (6.0, 8.0)]
    assert find_gaps([(-10, 50)], (0, 10)) == []
    assert find_gaps([(20, 30)], (0, 10)) == [(0.0, 10.0)]
    assert find_gaps([], (0, 5)) == [(0.0, 5.0)]


def test_subtract_splits_middle_and_handles_multiple_removals():
    assert subtract_intervals([(0, 10)], [(3, 6)]) == [(0.0, 3.0), (6.0, 10.0)]
    assert subtract_intervals([(0, 20)], [(2, 5), (8, 12), (18, 25)]) == [
        (0.0, 2.0),
        (5.0, 8.0),
        (12.0, 18.0),
    ]
    assert subtract_intervals([(1, 5)], [(0, 10)]) == []
    assert subtract_intervals([(1, 5)], []) == [(1.0, 5.0)]


def test_invalid_intervals_raise_value_error():
    for bad in [(3, 3), (5, 2), (float("nan"), 1), (True, 2)]:
        with pytest.raises(ValueError):
            merge_intervals([bad])
    with pytest.raises(ValueError):
        find_gaps([], (5, 5))
'''

E1_19_SEALED = '''import pytest
from solution import find_gaps, merge_intervals, subtract_intervals


def test_empty_merge():
    assert merge_intervals([]) == []


def test_touching_intervals_merge():
    assert merge_intervals([(1, 3), (3, 5)]) == [(1.0, 5.0)]


def test_unsorted_nested_intervals_merge():
    assert merge_intervals([(10, 15), (1, 12), (2, 4)]) == [(1.0, 15.0)]


def test_find_gaps_clamped_at_both_ends():
    assert find_gaps([(-3, 2), (7, 15)], (0, 10)) == [(2.0, 7.0)]
    assert find_gaps([(15, 20)], (0, 10)) == [(0.0, 10.0)]


def test_find_gaps_fully_covered_by_oversized_interval():
    assert find_gaps([(-5, 25)], (0, 10)) == []


def test_subtract_splits_interior_keeps_right_remnant():
    assert subtract_intervals([(0, 10)], [(3, 6)]) == [(0.0, 3.0), (6.0, 10.0)]


def test_subtract_multi_cut_across_multiple_bases():
    assert subtract_intervals([(0, 5), (10, 20)], [(2, 12), (15, 17)]) == [
        (0.0, 2.0),
        (12.0, 15.0),
        (17.0, 20.0),
    ]


def test_rejects_degenerate_and_boolean_intervals():
    with pytest.raises(ValueError):
        merge_intervals([(4, 4)])
    with pytest.raises(ValueError):
        merge_intervals([(5, 1)])
'''

# ---------------------------------------------------------------------------
# E1-20: Injectable-Clock Circuit Breaker State Machine
# ---------------------------------------------------------------------------
E1_20_CLEAN = '''"""Deterministic circuit breaker with CLOSED, OPEN, and HALF_OPEN states.

Contract:
- Starts CLOSED with 0 consecutive failures.
- In CLOSED: allow_request() -> True. record_success() resets consecutive failures to 0.
  record_failure() increments consecutive failures; reaching `failure_threshold` transitions
  to OPEN and stamps `opened_at = clock()`.
- In OPEN: while `clock() - opened_at < recovery_timeout`, state is OPEN and allow_request() -> False.
  Once `clock() - opened_at >= recovery_timeout`, state transitions to HALF_OPEN with 0 in-flight probes
  and 0 half-open successes.
- In HALF_OPEN: allow_request() admits at most `half_open_max_calls` probes (returning False once reached).
  record_success() increments half-open successes; once successes reach `half_open_max_calls`, transitions
  to CLOSED and resets failure count. Any single record_failure() immediately re-opens to OPEN and resets
  `opened_at = clock()`.
"""

from __future__ import annotations

import math
from typing import Callable


class CircuitBreaker:
    def __init__(
        self,
        failure_threshold: int,
        recovery_timeout: float,
        half_open_max_calls: int = 1,
        clock: Callable[[], float] | None = None,
    ) -> None:
        if isinstance(failure_threshold, bool) or not isinstance(failure_threshold, int) or failure_threshold <= 0:
            raise ValueError("failure_threshold must be a positive int")
        if isinstance(half_open_max_calls, bool) or not isinstance(half_open_max_calls, int) or half_open_max_calls <= 0:
            raise ValueError("half_open_max_calls must be a positive int")
        if isinstance(recovery_timeout, bool) or not isinstance(recovery_timeout, (int, float)):
            raise ValueError("recovery_timeout must be a finite positive number")
        rt = float(recovery_timeout)
        if not math.isfinite(rt) or rt <= 0.0:
            raise ValueError("recovery_timeout must be a finite positive number")
        if clock is None:
            raise ValueError("clock callable is required")

        self.failure_threshold = failure_threshold
        self.recovery_timeout = rt
        self.half_open_max_calls = half_open_max_calls
        self._clock = clock
        self._state = "CLOSED"
        self._consecutive_failures = 0
        self._opened_at: float | None = None
        self._half_open_admitted = 0
        self._half_open_successes = 0

    def _refresh_state(self) -> None:
        if self._state == "OPEN" and self._opened_at is not None:
            if float(self._clock()) - self._opened_at >= self.recovery_timeout:
                self._state = "HALF_OPEN"
                self._half_open_admitted = 0
                self._half_open_successes = 0

    @property
    def state(self) -> str:
        self._refresh_state()
        return self._state

    def allow_request(self) -> bool:
        self._refresh_state()
        if self._state == "CLOSED":
            return True
        if self._state == "OPEN":
            return False
        # HALF_OPEN
        if self._half_open_admitted < self.half_open_max_calls:
            self._half_open_admitted += 1
            return True
        return False

    def record_success(self) -> None:
        self._refresh_state()
        if self._state == "CLOSED":
            self._consecutive_failures = 0
        elif self._state == "HALF_OPEN":
            self._half_open_successes += 1
            if self._half_open_successes >= self.half_open_max_calls:
                self._state = "CLOSED"
                self._consecutive_failures = 0
                self._opened_at = None
                self._half_open_admitted = 0
                self._half_open_successes = 0

    def record_failure(self) -> None:
        self._refresh_state()
        if self._state == "CLOSED":
            self._consecutive_failures += 1
            if self._consecutive_failures >= self.failure_threshold:
                self._state = "OPEN"
                self._opened_at = float(self._clock())
        elif self._state == "HALF_OPEN":
            self._state = "OPEN"
            self._opened_at = float(self._clock())
            self._half_open_admitted = 0
            self._half_open_successes = 0
'''

E1_20_MUTANT_1 = E1_20_CLEAN.replace(
    '        if self._state == "CLOSED":\n            self._consecutive_failures = 0',
    '        if self._state == "CLOSED":\n            pass',
    1,
)
E1_20_MUTANT_2 = E1_20_CLEAN.replace(
    "        if self._half_open_admitted < self.half_open_max_calls:",
    "        if True:",
    1,
)
E1_20_MUTANT_3 = E1_20_CLEAN.replace(
    '        elif self._state == "HALF_OPEN":\n            self._state = "OPEN"\n            self._opened_at = float(self._clock())',
    '        elif self._state == "HALF_OPEN":\n            self._consecutive_failures += 1',
    1,
)

E1_20_REF_TESTS = '''import pytest
from solution import CircuitBreaker


class Clock:
    def __init__(self, t: float = 0.0) -> None:
        self.t = t

    def __call__(self) -> float:
        return self.t


def test_closed_success_resets_consecutive_failure_count():
    clk = Clock(0.0)
    cb = CircuitBreaker(failure_threshold=3, recovery_timeout=10.0, half_open_max_calls=2, clock=clk)
    cb.record_failure()
    cb.record_failure()
    cb.record_success()
    cb.record_failure()
    cb.record_failure()
    assert cb.state == "CLOSED"
    assert cb.allow_request() is True
    cb.record_failure()
    assert cb.state == "OPEN"
    assert cb.allow_request() is False


def test_open_to_half_open_concurrency_limit_and_recovery():
    clk = Clock(100.0)
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=5.0, half_open_max_calls=2, clock=clk)
    cb.record_failure()
    cb.record_failure()
    assert cb.state == "OPEN"
    clk.t = 104.9
    assert cb.allow_request() is False
    clk.t = 105.0
    assert cb.state == "HALF_OPEN"
    assert cb.allow_request() is True
    assert cb.allow_request() is True
    assert cb.allow_request() is False  # cap of 2 enforced
    cb.record_success()
    assert cb.state == "HALF_OPEN"
    cb.record_success()
    assert cb.state == "CLOSED"
    assert cb.allow_request() is True


def test_half_open_failure_immediately_reopens_and_resets_timer():
    clk = Clock(0.0)
    cb = CircuitBreaker(failure_threshold=1, recovery_timeout=10.0, half_open_max_calls=2, clock=clk)
    cb.record_failure()
    assert cb.state == "OPEN"
    clk.t = 10.0
    assert cb.allow_request() is True
    clk.t = 12.0
    cb.record_failure()
    assert cb.state == "OPEN"
    assert cb.allow_request() is False
    # Timer must have reset at t=12.0, so at t=21.9 it is still OPEN
    clk.t = 21.9
    assert cb.state == "OPEN"
    clk.t = 22.0
    assert cb.state == "HALF_OPEN"


def test_invalid_constructor_arguments():
    clk = Clock()
    with pytest.raises(ValueError):
        CircuitBreaker(0, 5.0, 1, clk)
    with pytest.raises(ValueError):
        CircuitBreaker(2, -1.0, 1, clk)
    with pytest.raises(ValueError):
        CircuitBreaker(2, 5.0, 0, clk)
'''

E1_20_SEALED = '''import pytest
from solution import CircuitBreaker


class FakeClock:
    def __init__(self, t: float = 0.0) -> None:
        self.t = t

    def __call__(self) -> float:
        return self.t


def test_initial_state_closed():
    cb = CircuitBreaker(2, 5.0, 1, FakeClock())
    assert cb.state == "CLOSED"
    assert cb.allow_request() is True


def test_interleaved_success_resets_failures():
    cb = CircuitBreaker(2, 5.0, 1, FakeClock())
    cb.record_failure()
    cb.record_success()
    cb.record_failure()
    assert cb.state == "CLOSED"


def test_threshold_trips_open_and_blocks():
    clk = FakeClock(10.0)
    cb = CircuitBreaker(2, 5.0, 1, clk)
    cb.record_failure()
    cb.record_failure()
    assert cb.state == "OPEN"
    assert cb.allow_request() is False


def test_half_open_cap_enforced():
    clk = FakeClock(0.0)
    cb = CircuitBreaker(1, 3.0, 2, clk)
    cb.record_failure()
    clk.t = 3.0
    assert cb.allow_request() is True
    assert cb.allow_request() is True
    assert cb.allow_request() is False


def test_half_open_closes_after_required_successes():
    clk = FakeClock(0.0)
    cb = CircuitBreaker(1, 3.0, 2, clk)
    cb.record_failure()
    clk.t = 3.0
    assert cb.allow_request() is True
    cb.record_success()
    assert cb.state == "HALF_OPEN"
    assert cb.allow_request() is True
    cb.record_success()
    assert cb.state == "CLOSED"


def test_half_open_failure_reopens_with_fresh_timer():
    clk = FakeClock(0.0)
    cb = CircuitBreaker(1, 5.0, 2, clk)
    cb.record_failure()
    clk.t = 5.0
    assert cb.allow_request() is True
    clk.t = 7.0
    cb.record_failure()
    assert cb.state == "OPEN"
    clk.t = 11.9
    assert cb.state == "OPEN"
    clk.t = 12.0
    assert cb.state == "HALF_OPEN"
'''

# ---------------------------------------------------------------------------
# E1-21: Virtual-Node Consistent Hash Ring
# ---------------------------------------------------------------------------
E1_21_CLEAN = '''"""Deterministic SHA-256 virtual-node consistent hash ring.

Contract:
- `ConsistentHashRing(replicas: int = 16)`: `replicas` must be a positive int.
- `add_node(node: str, weight: int = 1)`: registers `replicas * weight` virtual nodes
  placed at SHA-256 hash positions `f"{node}#{i}"`. Duplicate `node` raises `ValueError`.
- `remove_node(node: str)`: removes ALL virtual nodes belonging to `node` (raises `KeyError` if absent).
- `get_node(key: str) -> str`: returns physical node at first virtual position >= hash(key),
  wrapping around to index 0 when hash(key) exceeds the largest virtual position. Raises `LookupError` if empty.
- `get_nodes(key: str, count: int) -> list[str]`: walks clockwise (wrapping around) returning up to
  `min(count, num_physical_nodes)` DISTINCT physical nodes in clockwise encounter order.
"""

from __future__ import annotations

import bisect
import hashlib


class ConsistentHashRing:
    def __init__(self, replicas: int = 16) -> None:
        if isinstance(replicas, bool) or not isinstance(replicas, int) or replicas <= 0:
            raise ValueError("replicas must be a positive integer")
        self.replicas = replicas
        self._keys: list[int] = []
        self._nodes: list[str] = []
        self._members: set[str] = set()

    @staticmethod
    def _hash(token: str) -> int:
        return int.from_bytes(hashlib.sha256(token.encode("utf-8")).digest()[:8], "big")

    def add_node(self, node: str, weight: int = 1) -> None:
        if not node:
            raise ValueError("node must be non-empty")
        if isinstance(weight, bool) or not isinstance(weight, int) or weight <= 0:
            raise ValueError("weight must be a positive integer")
        if node in self._members:
            raise ValueError(f"node {node!r} already exists")
        self._members.add(node)
        for i in range(self.replicas * weight):
            h = self._hash(f"{node}#{i}")
            idx = bisect.bisect_left(self._keys, h)
            self._keys.insert(idx, h)
            self._nodes.insert(idx, node)

    def remove_node(self, node: str) -> None:
        if node not in self._members:
            raise KeyError(node)
        self._members.remove(node)
        new_keys: list[int] = []
        new_nodes: list[str] = []
        for k, n in zip(self._keys, self._nodes):
            if n != node:
                new_keys.append(k)
                new_nodes.append(n)
        self._keys = new_keys
        self._nodes = new_nodes

    def get_node(self, key: str) -> str:
        if not self._keys:
            raise LookupError("hash ring is empty")
        h = self._hash(key)
        idx = bisect.bisect_left(self._keys, h)
        if idx == len(self._keys):
            idx = 0
        return self._nodes[idx]

    def get_nodes(self, key: str, count: int) -> list[str]:
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ValueError("count must be a non-negative integer")
        if count == 0 or not self._keys:
            return []
        target = min(count, len(self._members))
        h = self._hash(key)
        idx = bisect.bisect_left(self._keys, h)
        if idx == len(self._keys):
            idx = 0

        picked: list[str] = []
        seen: set[str] = set()
        total = len(self._nodes)
        for step in range(total):
            cand = self._nodes[(idx + step) % total]
            if cand not in seen:
                seen.add(cand)
                picked.append(cand)
                if len(picked) == target:
                    break
        return picked

    def __len__(self) -> int:
        return len(self._members)
'''

E1_21_MUTANT_1 = E1_21_CLEAN.replace(
    "            if cand not in seen:\n                seen.add(cand)\n                picked.append(cand)",
    "            if True:\n                picked.append(cand)",
    1,
)
E1_21_MUTANT_2 = E1_21_CLEAN.replace(
    "        if idx == len(self._keys):\n            idx = 0\n        return self._nodes[idx]",
    "        if idx == len(self._keys):\n            idx = len(self._keys) - 1\n        return self._nodes[idx]",
    1,
)
E1_21_MUTANT_3 = E1_21_CLEAN.replace(
    "        new_keys: list[int] = []\n        new_nodes: list[str] = []\n        for k, n in zip(self._keys, self._nodes):\n            if n != node:\n                new_keys.append(k)\n                new_nodes.append(n)\n        self._keys = new_keys\n        self._nodes = new_nodes",
    "        for i, n in enumerate(self._nodes):\n            if n == node:\n                self._keys.pop(i)\n                self._nodes.pop(i)\n                break",
    1,
)

E1_21_REF_TESTS = '''import pytest
from solution import ConsistentHashRing


def test_get_nodes_returns_distinct_physical_nodes_and_caps_at_member_count():
    ring = ConsistentHashRing(replicas=32)
    ring.add_node("node-a")
    ring.add_node("node-b")
    ring.add_node("node-c")
    for i in range(50):
        nodes = ring.get_nodes(f"key-{i}", 3)
        assert len(nodes) == 3
        assert len(set(nodes)) == 3
        assert nodes[0] == ring.get_node(f"key-{i}")
    assert len(ring.get_nodes("key-0", 10)) == 3
    assert ring.get_nodes("key-0", 0) == []


def test_wrap_around_past_max_ring_key_maps_to_first_virtual_node():
    ring = ConsistentHashRing(replicas=4)
    ring.add_node("n1")
    ring.add_node("n2")
    max_ring_hash = ring._keys[-1]
    first_node = ring._nodes[0]
    last_node = ring._nodes[-1]
    # Find a key whose hash exceeds max_ring_hash so bisect_left == len(ring)
    wrapped_key = None
    for i in range(500):
        cand = f"probe-wrap-{i}"
        if ring._hash(cand) > max_ring_hash:
            wrapped_key = cand
            break
    assert wrapped_key is not None
    assert ring.get_node(wrapped_key) == first_node
    # Also verify directly when first and last ring nodes differ
    ring2 = ConsistentHashRing(replicas=1)
    ring2.add_node("alpha")
    ring2.add_node("beta")
    ring2.add_node("gamma")
    # Guarantees _nodes[0] != _nodes[-1] because all 3 nodes are distinct with 1 replica each
    assert ring2._nodes[0] != ring2._nodes[-1]
    max_h = ring2._keys[-1]
    for i in range(1000):
        k = f"wrap-{i}"
        if ring2._hash(k) > max_h:
            assert ring2.get_node(k) == ring2._nodes[0]
            break
    else:
        pytest.fail("did not find key hashing past max ring entry")


def test_remove_node_eliminates_all_virtual_replicas():
    ring = ConsistentHashRing(replicas=16)
    ring.add_node("a")
    ring.add_node("b")
    ring.add_node("c")
    ring.remove_node("b")
    assert len(ring) == 2
    for i in range(200):
        assert ring.get_node(f"item-{i}") != "b"
        assert "b" not in ring.get_nodes(f"item-{i}", 3)
    with pytest.raises(KeyError):
        ring.remove_node("b")


def test_empty_ring_and_validation():
    ring = ConsistentHashRing(replicas=8)
    with pytest.raises(LookupError):
        ring.get_node("k")
    ring.add_node("a")
    with pytest.raises(ValueError):
        ring.add_node("a")
    with pytest.raises(ValueError):
        ConsistentHashRing(0)
'''

E1_21_SEALED = '''import pytest
from solution import ConsistentHashRing


def test_empty_ring_lookup_error():
    ring = ConsistentHashRing(4)
    with pytest.raises(LookupError):
        ring.get_node("abc")


def test_distinct_physical_nodes_with_high_replicas():
    ring = ConsistentHashRing(replicas=40)
    for name in ("s1", "s2", "s3"):
        ring.add_node(name)
    for i in range(40):
        res = ring.get_nodes(f"k{i}", 3)
        assert len(res) == 3 and len(set(res)) == 3


def test_wraparound_to_index_zero():
    ring = ConsistentHashRing(replicas=1)
    for name in ("n1", "n2", "n3"):
        ring.add_node(name)
    assert ring._nodes[0] != ring._nodes[-1]
    max_h = ring._keys[-1]
    for i in range(2000):
        k = f"w{i}"
        if ring._hash(k) > max_h:
            assert ring.get_node(k) == ring._nodes[0]
            return
    pytest.fail("no wraparound key found")


def test_remove_node_removes_every_replica():
    ring = ConsistentHashRing(replicas=12)
    ring.add_node("x")
    ring.add_node("y")
    ring.remove_node("x")
    assert all(ring.get_node(f"k{i}") == "y" for i in range(100))


def test_duplicate_node_rejected():
    ring = ConsistentHashRing(4)
    ring.add_node("a")
    with pytest.raises(ValueError):
        ring.add_node("a")


def test_weighted_node_increases_ring_entries():
    ring = ConsistentHashRing(replicas=4)
    ring.add_node("a", weight=3)
    assert len(ring._nodes) == 12
'''

# ---------------------------------------------------------------------------
# E1-22: 5-Field Vixie Cron Matcher
# ---------------------------------------------------------------------------
E1_22_CLEAN = '''"""5-field Vixie cron expression matcher (minute hour dom month dow).

Contract:
- Expressions have 5 whitespace-separated fields:
  minute (0-59), hour (0-23), day-of-month (1-31), month (1-12), day-of-week (0-7; both 0 and 7 mean Sunday).
- Each field supports comma-separated items, each item being:
  * `*` or `*/step`
  * single value `n`
  * range `start-end` or `start-end/step` (stepping from `start`: `start, start+step, ... <= end`)
- Strict validation: out-of-range values, `start > end`, `step <= 0`, or wrong field count raise `ValueError`.
- Vixie cron day matching semantics:
  * If BOTH `dom` and `dow` are unrestricted (`*`), any day matches.
  * If ONE is restricted and the other is `*`, the restricted field must match.
  * If BOTH `dom` and `dow` are restricted (neither is `*`), the datetime matches if EITHER `dom` OR `dow` matches!
"""

from __future__ import annotations

from datetime import datetime


def _parse_field(expr: str, lo: int, hi: int, *, is_dow: bool = False) -> set[int]:
    if not expr:
        raise ValueError("empty cron field")
    values: set[int] = set()
    for part in expr.split(","):
        if not part:
            raise ValueError(f"empty item in cron field: {expr!r}")
        if "/" in part:
            pieces = part.split("/")
            if len(pieces) != 2 or not pieces[1].isdigit():
                raise ValueError(f"invalid step in cron field: {part!r}")
            step = int(pieces[1])
            if step <= 0:
                raise ValueError(f"cron step must be positive: {part!r}")
            base = pieces[0]
        else:
            step = 1
            base = part

        if base == "*":
            start, end = lo, hi
        elif "-" in base:
            bounds = base.split("-")
            if len(bounds) != 2 or not bounds[0].isdigit() or not bounds[1].isdigit():
                raise ValueError(f"invalid range in cron field: {part!r}")
            start, end = int(bounds[0]), int(bounds[1])
            if start < lo or end > hi or start > end:
                raise ValueError(f"range out of bounds [{lo}, {hi}]: {part!r}")
        else:
            if not base.isdigit():
                raise ValueError(f"invalid token in cron field: {part!r}")
            if "/" in part:
                raise ValueError(f"step requires '*' or range, got {part!r}")
            val = int(base)
            if val < lo or val > hi:
                raise ValueError(f"value {val} out of bounds [{lo}, {hi}]")
            start, end = val, val

        for v in range(start, end + 1, step):
            values.add(0 if (is_dow and v == 7) else v)
    return values


def matches_cron(expr: str, dt: datetime) -> bool:
    """Return True iff `dt` satisfies the 5-field Vixie cron expression `expr`."""
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError(f"expected 5 cron fields, got {len(fields)}")
    f_min, f_hour, f_dom, f_mon, f_dow = fields
    mins = _parse_field(f_min, 0, 59)
    hours = _parse_field(f_hour, 0, 23)
    doms = _parse_field(f_dom, 1, 31)
    mons = _parse_field(f_mon, 1, 12)
    dows = _parse_field(f_dow, 0, 7, is_dow=True)

    if dt.minute not in mins or dt.hour not in hours or dt.month not in mons:
        return False

    # Python weekday(): Mon=0..Sun=6 -> cron dow: Sun=0, Mon=1..Sat=6
    cron_dow = (dt.weekday() + 1) % 7
    dom_wild = f_dom == "*"
    dow_wild = f_dow == "*"

    if dom_wild and dow_wild:
        return True
    if dom_wild:
        return cron_dow in dows
    if dow_wild:
        return dt.day in doms
    return (dt.day in doms) or (cron_dow in dows)
'''

E1_22_MUTANT_1 = E1_22_CLEAN.replace(
    "    return (dt.day in doms) or (cron_dow in dows)",
    "    return (dt.day in doms) and (cron_dow in dows)",
    1,
)
E1_22_MUTANT_2 = E1_22_CLEAN.replace(
    "    dows = _parse_field(f_dow, 0, 7, is_dow=True)",
    "    dows = _parse_field(f_dow, 0, 6, is_dow=False)",
    1,
)
E1_22_MUTANT_3 = E1_22_CLEAN.replace(
    "        for v in range(start, end + 1, step):",
    "        for v in range(start, end + 1):\n            if v % step != 0:\n                continue",
    1,
)

E1_22_REF_TESTS = '''from datetime import datetime
import pytest
from solution import matches_cron


def test_vixie_or_semantics_when_both_dom_and_dow_restricted():
    # 2026-06-15 is a Monday (dow=1); 2026-06-14 is a Sunday (dow=0)
    expr = "0 9 15 * 0"
    assert matches_cron(expr, datetime(2026, 6, 15, 9, 0)) is True   # matches dom=15
    assert matches_cron(expr, datetime(2026, 6, 14, 9, 0)) is True   # matches dow=0 (Sunday)
    assert matches_cron(expr, datetime(2026, 6, 16, 9, 0)) is False  # neither


def test_sunday_accepted_as_both_0_and_7():
    sunday = datetime(2026, 6, 14, 12, 30)
    monday = datetime(2026, 6, 15, 12, 30)
    assert matches_cron("30 12 * * 0", sunday) is True
    assert matches_cron("30 12 * * 7", sunday) is True
    assert matches_cron("30 12 * * 5-7", sunday) is True
    assert matches_cron("30 12 * * 7", monday) is False


def test_range_with_step_starts_at_range_start():
    # 1-10/3 -> {1, 4, 7, 10}, NOT {3, 6, 9}
    expr = "1-10/3 * * * *"
    for m in (1, 4, 7, 10):
        assert matches_cron(expr, datetime(2026, 1, 1, 0, m)) is True
    for m in (0, 2, 3, 6, 9, 11):
        assert matches_cron(expr, datetime(2026, 1, 1, 0, m)) is False


def test_star_step_lists_and_validation_errors():
    assert matches_cron("*/15 8,12 1-5 1,6 *", datetime(2026, 6, 3, 12, 45)) is True
    for bad in (
        "* * * *",
        "60 * * * *",
        "* 24 * * *",
        "* * 0 * *",
        "* * * * 8",
        "10-5 * * * *",
        "*/0 * * * *",
    ):
        with pytest.raises(ValueError):
            matches_cron(bad, datetime(2026, 1, 1, 0, 0))
'''

E1_22_SEALED = '''from datetime import datetime
import pytest
from solution import matches_cron


def test_wildcard_matches_any_time():
    assert matches_cron("* * * * *", datetime(2026, 3, 10, 14, 22)) is True


def test_dom_and_dow_restricted_uses_or():
    assert matches_cron("0 8 15 * 0", datetime(2026, 6, 15, 8, 0)) is True
    assert matches_cron("0 8 15 * 0", datetime(2026, 6, 14, 8, 0)) is True
    assert matches_cron("0 8 15 * 0", datetime(2026, 6, 16, 8, 0)) is False


def test_sunday_seven_equals_zero():
    assert matches_cron("0 0 * * 7", datetime(2026, 6, 14, 0, 0)) is True
    assert matches_cron("0 0 * * 0", datetime(2026, 6, 14, 0, 0)) is True


def test_range_step_anchored_at_start():
    assert matches_cron("1-10/3 * * * *", datetime(2026, 1, 1, 0, 1)) is True
    assert matches_cron("1-10/3 * * * *", datetime(2026, 1, 1, 0, 4)) is True
    assert matches_cron("1-10/3 * * * *", datetime(2026, 1, 1, 0, 3)) is False


def test_step_zero_and_reversed_range_rejected():
    with pytest.raises(ValueError):
        matches_cron("*/0 * * * *", datetime(2026, 1, 1, 0, 0))
    with pytest.raises(ValueError):
        matches_cron("10-2 * * * *", datetime(2026, 1, 1, 0, 0))


def test_wrong_field_count_rejected():
    with pytest.raises(ValueError):
        matches_cron("* * *", datetime(2026, 1, 1, 0, 0))
'''

# ---------------------------------------------------------------------------
# E1-23: Double-Entry Decimal Accounting Ledger
# ---------------------------------------------------------------------------
E1_23_CLEAN = '''"""Double-entry Decimal accounting ledger with atomic journal posting.

Contract:
- `AccountType`: ASSET, EXPENSE (debit-normal: balance = debits - credits);
  LIABILITY, EQUITY, REVENUE (credit-normal: balance = credits - debits).
- `Posting(account: str, side: str, amount: Decimal)` where `side` in `{'debit', 'credit'}`
  and `amount` is a finite strictly positive `Decimal`.
- `post_entry(entry_id: str, postings: Sequence[Posting])`:
  * Rejects empty/duplicate `entry_id`, fewer than 2 postings, unknown accounts,
    invalid side, non-positive/non-finite Decimal amounts, or unbalanced entries
    (sum of debits != sum of credits) by raising `ValueError`.
  * MUST be atomic: if validation fails for ANY posting, ZERO account balances or
    entry records are modified.
- `balance(account: str) -> Decimal`: returns normal-signed balance for the account.
- `trial_balance() -> tuple[Decimal, Decimal]`: returns `(total_debits, total_credits)`.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from typing import Sequence


class AccountType(Enum):
    ASSET = "ASSET"
    LIABILITY = "LIABILITY"
    EQUITY = "EQUITY"
    REVENUE = "REVENUE"
    EXPENSE = "EXPENSE"


_DEBIT_NORMAL = frozenset({AccountType.ASSET, AccountType.EXPENSE})


@dataclass(frozen=True)
class Posting:
    account: str
    side: str  # "debit" or "credit"
    amount: Decimal


class DoubleEntryLedger:
    def __init__(self) -> None:
        self._accounts: dict[str, AccountType] = {}
        self._debits: dict[str, Decimal] = {}
        self._credits: dict[str, Decimal] = {}
        self._entry_ids: set[str] = set()

    def create_account(self, name: str, account_type: AccountType) -> None:
        if not name:
            raise ValueError("account name must be non-empty")
        if name in self._accounts:
            raise ValueError(f"account {name!r} already exists")
        self._accounts[name] = account_type
        self._debits[name] = Decimal("0")
        self._credits[name] = Decimal("0")

    def post_entry(self, entry_id: str, postings: Sequence[Posting]) -> None:
        if not entry_id or entry_id in self._entry_ids:
            raise ValueError(f"invalid or duplicate entry_id: {entry_id!r}")
        if len(postings) < 2:
            raise ValueError("entry must contain at least 2 postings")

        debit_total = Decimal("0")
        credit_total = Decimal("0")
        for p in postings:
            if p.account not in self._accounts:
                raise ValueError(f"unknown account: {p.account!r}")
            if not isinstance(p.amount, Decimal) or not p.amount.is_finite() or p.amount <= 0:
                raise ValueError("posting amount must be a finite strictly positive Decimal")
            if p.side == "debit":
                debit_total += p.amount
            elif p.side == "credit":
                credit_total += p.amount
            else:
                raise ValueError(f"invalid posting side: {p.side!r}")

        if debit_total != credit_total:
            raise ValueError(f"unbalanced entry: debits={debit_total} != credits={credit_total}")

        for p in postings:
            if p.side == "debit":
                self._debits[p.account] += p.amount
            else:
                self._credits[p.account] += p.amount
        self._entry_ids.add(entry_id)

    def balance(self, account: str) -> Decimal:
        if account not in self._accounts:
            raise KeyError(account)
        if self._accounts[account] in _DEBIT_NORMAL:
            return self._debits[account] - self._credits[account]
        return self._credits[account] - self._debits[account]

    def trial_balance(self) -> tuple[Decimal, Decimal]:
        return (
            sum(self._debits.values(), Decimal("0")),
            sum(self._credits.values(), Decimal("0")),
        )
'''

E1_23_MUTANT_1 = E1_23_CLEAN.replace(
    "or p.amount <= 0:",
    "or False:",
    1,
)
E1_23_MUTANT_2 = E1_23_CLEAN.replace(
    """        for p in postings:
            if p.account not in self._accounts:
                raise ValueError(f"unknown account: {p.account!r}")
            if not isinstance(p.amount, Decimal) or not p.amount.is_finite() or p.amount <= 0:
                raise ValueError("posting amount must be a finite strictly positive Decimal")
            if p.side == "debit":
                debit_total += p.amount
            elif p.side == "credit":
                credit_total += p.amount
            else:
                raise ValueError(f"invalid posting side: {p.side!r}")

        if debit_total != credit_total:
            raise ValueError(f"unbalanced entry: debits={debit_total} != credits={credit_total}")

        for p in postings:
            if p.side == "debit":
                self._debits[p.account] += p.amount
            else:
                self._credits[p.account] += p.amount""",
    """        for p in postings:
            if p.account not in self._accounts:
                raise ValueError(f"unknown account: {p.account!r}")
            if not isinstance(p.amount, Decimal) or not p.amount.is_finite() or p.amount <= 0:
                raise ValueError("posting amount must be a finite strictly positive Decimal")
            if p.side == "debit":
                debit_total += p.amount
                self._debits[p.account] += p.amount
            elif p.side == "credit":
                credit_total += p.amount
                self._credits[p.account] += p.amount
            else:
                raise ValueError(f"invalid posting side: {p.side!r}")

        if debit_total != credit_total:
            raise ValueError(f"unbalanced entry: debits={debit_total} != credits={credit_total}")""",
    1,
)
E1_23_MUTANT_3 = E1_23_CLEAN.replace(
    "        if self._accounts[account] in _DEBIT_NORMAL:\n            return self._debits[account] - self._credits[account]\n        return self._credits[account] - self._debits[account]",
    "        return self._debits[account] - self._credits[account]",
    1,
)

E1_23_REF_TESTS = '''from decimal import Decimal
import pytest
from solution import AccountType, DoubleEntryLedger, Posting


def _mk_ledger() -> DoubleEntryLedger:
    led = DoubleEntryLedger()
    led.create_account("cash", AccountType.ASSET)
    led.create_account("sales", AccountType.REVENUE)
    led.create_account("debt", AccountType.LIABILITY)
    led.create_account("rent", AccountType.EXPENSE)
    led.create_account("owner_eq", AccountType.EQUITY)
    return led


def test_debit_and_credit_normal_balances_and_trial_balance():
    led = _mk_ledger()
    led.post_entry(
        "je-1",
        [
            Posting("cash", "debit", Decimal("250.50")),
            Posting("sales", "credit", Decimal("250.50")),
        ],
    )
    led.post_entry(
        "je-2",
        [
            Posting("rent", "debit", Decimal("100.00")),
            Posting("cash", "credit", Decimal("50.00")),
            Posting("debt", "credit", Decimal("50.00")),
        ],
    )
    assert led.balance("cash") == Decimal("200.50")
    assert led.balance("sales") == Decimal("250.50")
    assert led.balance("debt") == Decimal("50.00")
    assert led.balance("rent") == Decimal("100.00")
    assert led.trial_balance() == (Decimal("350.50"), Decimal("350.50"))


def test_atomic_rollback_on_unbalanced_or_unknown_account():
    led = _mk_ledger()
    with pytest.raises(ValueError):
        led.post_entry(
            "bad-1",
            [
                Posting("cash", "debit", Decimal("100.00")),
                Posting("sales", "credit", Decimal("90.00")),
            ],
        )
    assert led.balance("cash") == Decimal("0")
    assert led.balance("sales") == Decimal("0")
    assert led.trial_balance() == (Decimal("0"), Decimal("0"))

    with pytest.raises(ValueError):
        led.post_entry(
            "bad-2",
            [
                Posting("cash", "debit", Decimal("50.00")),
                Posting("nonexistent", "credit", Decimal("50.00")),
            ],
        )
    assert led.balance("cash") == Decimal("0")
    assert led.trial_balance() == (Decimal("0"), Decimal("0"))


def test_rejects_zero_negative_and_duplicate_entry_ids():
    led = _mk_ledger()
    for amt in (Decimal("0"), Decimal("-10.00")):
        with pytest.raises(ValueError):
            led.post_entry(
                f"neg-{amt}",
                [
                    Posting("cash", "debit", amt),
                    Posting("sales", "credit", amt),
                ],
            )
    led.post_entry(
        "ok-1",
        [Posting("cash", "debit", Decimal("10")), Posting("owner_eq", "credit", Decimal("10"))],
    )
    with pytest.raises(ValueError):
        led.post_entry(
            "ok-1",
            [Posting("cash", "debit", Decimal("10")), Posting("owner_eq", "credit", Decimal("10"))],
        )
'''

E1_23_SEALED = '''from decimal import Decimal
import pytest
from solution import AccountType, DoubleEntryLedger, Posting


def test_asset_and_revenue_normal_balances():
    led = DoubleEntryLedger()
    led.create_account("cash", AccountType.ASSET)
    led.create_account("rev", AccountType.REVENUE)
    led.post_entry("e1", [Posting("cash", "debit", Decimal("10")), Posting("rev", "credit", Decimal("10"))])
    assert led.balance("cash") == Decimal("10")
    assert led.balance("rev") == Decimal("10")


def test_liability_and_equity_credit_normal():
    led = DoubleEntryLedger()
    led.create_account("cash", AccountType.ASSET)
    led.create_account("loan", AccountType.LIABILITY)
    led.post_entry("e1", [Posting("cash", "debit", Decimal("50")), Posting("loan", "credit", Decimal("50"))])
    assert led.balance("loan") == Decimal("50")


def test_zero_and_negative_amounts_rejected():
    led = DoubleEntryLedger()
    led.create_account("a", AccountType.ASSET)
    led.create_account("b", AccountType.REVENUE)
    with pytest.raises(ValueError):
        led.post_entry("e0", [Posting("a", "debit", Decimal("0")), Posting("b", "credit", Decimal("0"))])
    with pytest.raises(ValueError):
        led.post_entry("en", [Posting("a", "debit", Decimal("-5")), Posting("b", "credit", Decimal("-5"))])


def test_unbalanced_entry_does_not_partially_mutate():
    led = DoubleEntryLedger()
    led.create_account("a", AccountType.ASSET)
    led.create_account("b", AccountType.REVENUE)
    with pytest.raises(ValueError):
        led.post_entry("e1", [Posting("a", "debit", Decimal("20")), Posting("b", "credit", Decimal("10"))])
    assert led.balance("a") == Decimal("0")
    assert led.trial_balance() == (Decimal("0"), Decimal("0"))


def test_unknown_account_does_not_partially_mutate():
    led = DoubleEntryLedger()
    led.create_account("a", AccountType.ASSET)
    with pytest.raises(ValueError):
        led.post_entry("e1", [Posting("a", "debit", Decimal("20")), Posting("missing", "credit", Decimal("20"))])
    assert led.balance("a") == Decimal("0")


def test_duplicate_entry_and_single_posting_rejected():
    led = DoubleEntryLedger()
    led.create_account("a", AccountType.ASSET)
    led.create_account("b", AccountType.REVENUE)
    with pytest.raises(ValueError):
        led.post_entry("one", [Posting("a", "debit", Decimal("5"))])
    led.post_entry("dup", [Posting("a", "debit", Decimal("5")), Posting("b", "credit", Decimal("5"))])
    with pytest.raises(ValueError):
        led.post_entry("dup", [Posting("a", "debit", Decimal("5")), Posting("b", "credit", Decimal("5"))])
'''

# ---------------------------------------------------------------------------
# E1-24: Domain-Separated SHA-256 Merkle Tree & Proof Verifier
# ---------------------------------------------------------------------------
E1_24_CLEAN = '''"""Domain-separated SHA-256 Merkle tree and inclusion proof verifier.

Contract:
- Domain separation prevents second-preimage attacks:
  * Leaf hash: `sha256(b"\\x00" + leaf_bytes)`
  * Internal node hash: `sha256(b"\\x01" + left_hash + right_hash)`
- `MerkleTree(leaves: Sequence[bytes])`:
  * Raises `ValueError` if `leaves` is empty.
  * At any tree level with > 1 nodes and odd count, the trailing unpaired node is
    duplicated (`right = left`) and hashed with `_hash_node(left, left)`.
  * `.root -> bytes` returns the 32-byte Merkle root.
  * `.proof(index: int) -> list[tuple[str, bytes]]` returns sibling steps from leaf to root,
    where each tuple is `("L", sibling_hash)` if the sibling is on the LEFT of the current node,
    or `("R", sibling_hash)` if the sibling is on the RIGHT. Raises `IndexError` if out of range.
- `verify_proof(leaf: bytes, proof: Sequence[tuple[str, bytes]], root: bytes) -> bool`:
  * Recomputes the root from `leaf` using domain-separated hashes and sibling directions,
    returning `True` iff it matches `root` (returning `False` on invalid direction or mismatch).
"""

from __future__ import annotations

import hashlib
from typing import Sequence


def hash_leaf(data: bytes) -> bytes:
    return hashlib.sha256(b"\\x00" + data).digest()


def hash_node(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\\x01" + left + right).digest()


class MerkleTree:
    def __init__(self, leaves: Sequence[bytes]) -> None:
        if not leaves:
            raise ValueError("leaves must be non-empty")
        self._leaves = list(leaves)
        self._levels: list[list[bytes]] = [[hash_leaf(x) for x in self._leaves]]
        while len(self._levels[-1]) > 1:
            cur = self._levels[-1]
            nxt: list[bytes] = []
            for i in range(0, len(cur), 2):
                left = cur[i]
                right = cur[i + 1] if i + 1 < len(cur) else cur[i]
                nxt.append(hash_node(left, right))
            self._levels.append(nxt)

    @property
    def root(self) -> bytes:
        return self._levels[-1][0]

    def proof(self, index: int) -> list[tuple[str, bytes]]:
        if index < 0 or index >= len(self._leaves):
            raise IndexError(f"leaf index {index} out of range")
        steps: list[tuple[str, bytes]] = []
        idx = index
        for level in self._levels[:-1]:
            if idx % 2 == 0:
                sib = level[idx + 1] if idx + 1 < len(level) else level[idx]
                steps.append(("R", sib))
            else:
                sib = level[idx - 1]
                steps.append(("L", sib))
            idx //= 2
        return steps


def verify_proof(
    leaf: bytes,
    proof: Sequence[tuple[str, bytes]],
    root: bytes,
) -> bool:
    cur = hash_leaf(leaf)
    for side, sibling in proof:
        if side == "L":
            cur = hash_node(sibling, cur)
        elif side == "R":
            cur = hash_node(cur, sibling)
        else:
            return False
    return cur == root
'''

E1_24_MUTANT_1 = E1_24_CLEAN.replace(
    '    return hashlib.sha256(b"\\x00" + data).digest()',
    "    return hashlib.sha256(data).digest()",
    1,
).replace(
    '    return hashlib.sha256(b"\\x01" + left + right).digest()',
    "    return hashlib.sha256(left + right).digest()",
    1,
)
E1_24_MUTANT_2 = E1_24_CLEAN.replace(
    '        if side == "L":\n            cur = hash_node(sibling, cur)',
    '        if side == "L":\n            cur = hash_node(cur, sibling)',
    1,
)
E1_24_MUTANT_3 = E1_24_CLEAN.replace(
    "                right = cur[i + 1] if i + 1 < len(cur) else cur[i]\n                nxt.append(hash_node(left, right))",
    "                if i + 1 < len(cur):\n                    nxt.append(hash_node(left, cur[i + 1]))\n                else:\n                    nxt.append(left)",
    1,
)

E1_24_REF_TESTS = '''import hashlib
import pytest
from solution import MerkleTree, hash_leaf, hash_node, verify_proof


def test_domain_separation_prevents_second_preimage():
    a, b = b"leaf-a", b"leaf-b"
    assert hash_leaf(a) == hashlib.sha256(b"\\x00" + a).digest()
    la, lb = hash_leaf(a), hash_leaf(b)
    assert hash_node(la, lb) == hashlib.sha256(b"\\x01" + la + lb).digest()
    # A 1-leaf tree containing (la + lb) MUST NOT have the same root as the 2-leaf tree [a, b]
    tree_two = MerkleTree([a, b])
    forged_single = MerkleTree([la + lb])
    assert tree_two.root != forged_single.root
    assert verify_proof(la + lb, [], tree_two.root) is False


def test_even_and_odd_leaf_counts_and_all_indices_verify():
    for n in (1, 2, 3, 4, 5, 7):
        leaves = [f"tx-{i}".encode() for i in range(n)]
        tree = MerkleTree(leaves)
        for idx, leaf in enumerate(leaves):
            pf = tree.proof(idx)
            assert verify_proof(leaf, pf, tree.root) is True
            assert verify_proof(leaf + b"!", pf, tree.root) is False


def test_odd_level_duplicates_trailing_node_explicitly():
    leaves = [b"a", b"b", b"c"]
    tree = MerkleTree(leaves)
    h0, h1, h2 = hash_leaf(b"a"), hash_leaf(b"b"), hash_leaf(b"c")
    expected_root = hash_node(hash_node(h0, h1), hash_node(h2, h2))
    assert tree.root == expected_root
    assert verify_proof(b"c", tree.proof(2), expected_root) is True


def test_tampered_direction_and_invalid_inputs():
    tree = MerkleTree([b"x", b"y"])
    pf_right_leaf = tree.proof(1)
    assert pf_right_leaf[0][0] == "L"
    assert verify_proof(b"y", pf_right_leaf, tree.root) is True
    assert verify_proof(b"y", [("R", pf_right_leaf[0][1])], tree.root) is False
    assert verify_proof(b"y", [("X", pf_right_leaf[0][1])], tree.root) is False
    with pytest.raises(ValueError):
        MerkleTree([])
    with pytest.raises(IndexError):
        tree.proof(2)
'''

E1_24_SEALED = '''import hashlib
import pytest
from solution import MerkleTree, hash_leaf, hash_node, verify_proof


def test_domain_separation_prefixes():
    assert hash_leaf(b"abc") == hashlib.sha256(b"\\x00abc").digest()
    la, lb = hash_leaf(b"a"), hash_leaf(b"b")
    assert hash_node(la, lb) == hashlib.sha256(b"\\x01" + la + lb).digest()


def test_second_preimage_blocked():
    t2 = MerkleTree([b"a", b"b"])
    la, lb = hash_leaf(b"a"), hash_leaf(b"b")
    assert MerkleTree([la + lb]).root != t2.root


def test_odd_indexed_leaf_left_sibling_verifies():
    t = MerkleTree([b"a", b"b", b"c", b"d"])
    assert verify_proof(b"b", t.proof(1), t.root) is True
    assert verify_proof(b"d", t.proof(3), t.root) is True


def test_three_leaf_odd_duplication_root():
    t = MerkleTree([b"a", b"b", b"c"])
    h0, h1, h2 = hash_leaf(b"a"), hash_leaf(b"b"), hash_leaf(b"c")
    assert t.root == hash_node(hash_node(h0, h1), hash_node(h2, h2))


def test_five_leaf_all_proofs_valid():
    leaves = [f"v{i}".encode() for i in range(5)]
    t = MerkleTree(leaves)
    for i, lv in enumerate(leaves):
        assert verify_proof(lv, t.proof(i), t.root) is True


def test_empty_and_oob_rejected():
    with pytest.raises(ValueError):
        MerkleTree([])
    t = MerkleTree([b"only"])
    with pytest.raises(IndexError):
        t.proof(-1)
    with pytest.raises(IndexError):
        t.proof(1)
'''


def _make_test_authoring_prompt(title: str, module_code: str, sanity_test: str) -> str:
    return (
        f"Write a comprehensive `pytest` test module for `solution.py` ({title}).\n\n"
        "Contract:\n"
        "1. Your test module will be saved as `test_candidate.py` alongside `solution.py` and executed with `pytest`.\n"
        "2. Import the public symbols under test directly from `solution` (e.g., `from solution import ...`).\n"
        "3. Your tests MUST:\n"
        "   - Pass 100% cleanly against the clean reference `solution.py` shown below (with at least 1 executed, non-skipped test).\n"
        "   - Thoroughly exercise the documented contract, boundary conditions, invariants, and error handling so that "
        "subtle implementation regressions (hidden mutants) are caught.\n\n"
        "Visible sanity test example:\n"
        f"```python\n{sanity_test}```\n\n"
        f"Reference `solution.py` specification and implementation:\n```python\n{module_code}```\n\n"
        "Return ONLY the complete `pytest` test module Python code."
    )


TEST_AUTHORING_TASKS: list[dict] = [
    {
        "task_id": "E1-19",
        "task_class": "test_authoring",
        "title": "Test Suite for Half-Open Interval Merger, Gap Finder & Subtractor",
        "prompt": _make_test_authoring_prompt(
            "Half-Open Interval Merger, Gap Finder & Subtractor",
            E1_19_CLEAN,
            "from solution import merge_intervals\n\ndef test_basic_merge():\n    assert merge_intervals([(1, 4), (2, 6)]) == [(1.0, 6.0)]\n",
        ),
        "starter_code": E1_19_CLEAN,
        "reference_solution": E1_19_REF_TESTS,
        "sealed_test_code": E1_19_SEALED,
        "mutants": [
            {"id": "M1", "description": "Fails to merge touching intervals [a,b) and [b,c)", "code": E1_19_MUTANT_1},
            {"id": "M2", "description": "Drops right remnant when subtraction splits an interval inside", "code": E1_19_MUTANT_2},
            {"id": "M3", "description": "Fails to clamp intervals extending outside find_gaps bounds", "code": E1_19_MUTANT_3},
        ],
    },
    {
        "task_id": "E1-20",
        "task_class": "test_authoring",
        "title": "Test Suite for Injectable-Clock Circuit Breaker State Machine",
        "prompt": _make_test_authoring_prompt(
            "Injectable-Clock Circuit Breaker State Machine",
            E1_20_CLEAN,
            "from solution import CircuitBreaker\n\ndef test_starts_closed():\n    cb = CircuitBreaker(2, 5.0, 1, clock=lambda: 0.0)\n    assert cb.state == 'CLOSED'\n",
        ),
        "starter_code": E1_20_CLEAN,
        "reference_solution": E1_20_REF_TESTS,
        "sealed_test_code": E1_20_SEALED,
        "mutants": [
            {"id": "M1", "description": "record_success() in CLOSED fails to reset consecutive failure counter", "code": E1_20_MUTANT_1},
            {"id": "M2", "description": "HALF_OPEN ignores half_open_max_calls concurrency cap", "code": E1_20_MUTANT_2},
            {"id": "M3", "description": "record_failure() in HALF_OPEN fails to reopen to OPEN and reset timer", "code": E1_20_MUTANT_3},
        ],
    },
    {
        "task_id": "E1-21",
        "task_class": "test_authoring",
        "title": "Test Suite for Virtual-Node Consistent Hash Ring",
        "prompt": _make_test_authoring_prompt(
            "Virtual-Node Consistent Hash Ring",
            E1_21_CLEAN,
            "from solution import ConsistentHashRing\n\ndef test_single_node():\n    r = ConsistentHashRing(4)\n    r.add_node('n1')\n    assert r.get_node('k') == 'n1'\n",
        ),
        "starter_code": E1_21_CLEAN,
        "reference_solution": E1_21_REF_TESTS,
        "sealed_test_code": E1_21_SEALED,
        "mutants": [
            {"id": "M1", "description": "get_nodes() returns duplicate physical nodes across adjacent vnodes", "code": E1_21_MUTANT_1},
            {"id": "M2", "description": "get_node() picks last ring entry instead of wrapping around to index 0", "code": E1_21_MUTANT_2},
            {"id": "M3", "description": "remove_node() only deletes one virtual replica instead of all replicas", "code": E1_21_MUTANT_3},
        ],
    },
    {
        "task_id": "E1-22",
        "task_class": "test_authoring",
        "title": "Test Suite for 5-Field Vixie Cron Matcher",
        "prompt": _make_test_authoring_prompt(
            "5-Field Vixie Cron Matcher",
            E1_22_CLEAN,
            "from datetime import datetime\nfrom solution import matches_cron\n\ndef test_all_star():\n    assert matches_cron('* * * * *', datetime(2026, 1, 1, 0, 0)) is True\n",
        ),
        "starter_code": E1_22_CLEAN,
        "reference_solution": E1_22_REF_TESTS,
        "sealed_test_code": E1_22_SEALED,
        "mutants": [
            {"id": "M1", "description": "Uses AND instead of Vixie OR when both dom and dow are restricted", "code": E1_22_MUTANT_1},
            {"id": "M2", "description": "Rejects 7 as Sunday in dow field", "code": E1_22_MUTANT_2},
            {"id": "M3", "description": "Applies range-with-step modulo 0 instead of stepping from range start", "code": E1_22_MUTANT_3},
        ],
    },
    {
        "task_id": "E1-23",
        "task_class": "test_authoring",
        "title": "Test Suite for Double-Entry Decimal Accounting Ledger",
        "prompt": _make_test_authoring_prompt(
            "Double-Entry Decimal Accounting Ledger",
            E1_23_CLEAN,
            "from decimal import Decimal\nfrom solution import AccountType, DoubleEntryLedger, Posting\n\ndef test_basic_entry():\n    led = DoubleEntryLedger()\n    led.create_account('cash', AccountType.ASSET)\n    led.create_account('rev', AccountType.REVENUE)\n    led.post_entry('e1', [Posting('cash', 'debit', Decimal('10')), Posting('rev', 'credit', Decimal('10'))])\n    assert led.balance('cash') == Decimal('10')\n",
        ),
        "starter_code": E1_23_CLEAN,
        "reference_solution": E1_23_REF_TESTS,
        "sealed_test_code": E1_23_SEALED,
        "mutants": [
            {"id": "M1", "description": "Accepts zero or negative posting amounts", "code": E1_23_MUTANT_1},
            {"id": "M2", "description": "Non-atomic post_entry mutates earlier accounts before raising on invalid/unbalanced entry", "code": E1_23_MUTANT_2},
            {"id": "M3", "description": "Computes debits - credits even for credit-normal accounts", "code": E1_23_MUTANT_3},
        ],
    },
    {
        "task_id": "E1-24",
        "task_class": "test_authoring",
        "title": "Test Suite for Domain-Separated Merkle Tree & Inclusion Proofs",
        "prompt": _make_test_authoring_prompt(
            "Domain-Separated Merkle Tree & Inclusion Proofs",
            E1_24_CLEAN,
            "from solution import MerkleTree, verify_proof\n\ndef test_two_leaves():\n    t = MerkleTree([b'a', b'b'])\n    assert verify_proof(b'a', t.proof(0), t.root) is True\n",
        ),
        "starter_code": E1_24_CLEAN,
        "reference_solution": E1_24_REF_TESTS,
        "sealed_test_code": E1_24_SEALED,
        "mutants": [
            {"id": "M1", "description": "Omits leaf/node domain separation prefixes (second-preimage flaw)", "code": E1_24_MUTANT_1},
            {"id": "M2", "description": "Swaps left/right sibling concatenation in verify_proof for left siblings", "code": E1_24_MUTANT_2},
            {"id": "M3", "description": "Promotes unpaired odd node without duplicating and hashing per spec", "code": E1_24_MUTANT_3},
        ],
    },
]
