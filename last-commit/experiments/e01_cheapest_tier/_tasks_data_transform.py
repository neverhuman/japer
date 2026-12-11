"""Data-transform task class (E1-25 .. E1-30) for the E-1 sealed benchmark suite."""

from __future__ import annotations

E1_25_STARTER = '''"""Config deep-merge with deletion tombstones and configurable list strategies."""

from __future__ import annotations

from typing import Any, Mapping

DELETE = object()


def deep_merge(
    base: Mapping[str, Any],
    *overlays: Mapping[str, Any],
    list_strategy: str = "replace",
) -> dict[str, Any]:
    """Deeply merge `overlays` onto `base` without mutating any input."""
    # Stub: shallow update ignores nested dicts, DELETE tombstones, list strategies, and immutability
    out = dict(base)
    for ov in overlays:
        out.update(ov)
    return out
'''

E1_25_REFERENCE = '''"""Config deep-merge with deletion tombstones and configurable list strategies."""

from __future__ import annotations

import copy
from typing import Any, Mapping

DELETE = object()
_VALID_STRATEGIES = frozenset({"replace", "append", "unique_append"})


def _strict_equal(a: Any, b: Any) -> bool:
    if type(a) is bool or type(b) is bool:
        return type(a) is type(b) and a == b
    if isinstance(a, dict) and isinstance(b, dict):
        if a.keys() != b.keys():
            return False
        return all(_strict_equal(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_strict_equal(x, y) for x, y in zip(a, b))
    return a == b


def _sanitize(val: Any) -> Any:
    """Deep-copy `val` while stripping any nested DELETE tombstones."""
    if isinstance(val, Mapping):
        return {k: _sanitize(v) for k, v in val.items() if v is not DELETE}
    if isinstance(val, list):
        return [_sanitize(item) for item in val]
    return copy.deepcopy(val)


def _merge_lists(left: list[Any], right: list[Any], strategy: str) -> list[Any]:
    if strategy == "replace":
        return _sanitize(right)
    if strategy == "append":
        return _sanitize(left) + _sanitize(right)
    if strategy == "unique_append":
        merged = _sanitize(left)
        for item in right:
            clean = _sanitize(item)
            if not any(_strict_equal(existing, clean) for existing in merged):
                merged.append(clean)
        return merged
    raise ValueError(f"Unsupported list_strategy: {strategy!r}")


def _merge_two(acc: dict[str, Any], overlay: Mapping[str, Any], list_strategy: str) -> dict[str, Any]:
    for key, val in overlay.items():
        if val is DELETE:
            acc.pop(key, None)
            continue
        if key in acc and isinstance(acc[key], dict) and isinstance(val, Mapping):
            _merge_two(acc[key], val, list_strategy)
        elif key in acc and isinstance(acc[key], list) and isinstance(val, list):
            acc[key] = _merge_lists(acc[key], val, list_strategy)
        else:
            acc[key] = _sanitize(val)
    return acc


def deep_merge(
    base: Mapping[str, Any],
    *overlays: Mapping[str, Any],
    list_strategy: str = "replace",
) -> dict[str, Any]:
    """Deeply merge `overlays` onto `base` without mutating any input."""
    if list_strategy not in _VALID_STRATEGIES:
        raise ValueError(f"Unsupported list_strategy: {list_strategy!r}")
    result: dict[str, Any] = _sanitize(base)
    for ov in overlays:
        _merge_two(result, ov, list_strategy)
    return result
'''

E1_25_TESTS = '''import copy
import pytest
from solution import DELETE, deep_merge


def test_nested_merge_and_deletion_tombstones_with_resurrection():
    base = {"db": {"host": "localhost", "port": 5432, "ssl": True}, "debug": True}
    ov1 = {"db": {"ssl": DELETE, "timeout": 30}, "missing": DELETE}
    ov2 = {"db": {"ssl": "require", "port": 6432}}
    assert deep_merge(base, ov1, ov2) == {
        "db": {"host": "localhost", "port": 6432, "timeout": 30, "ssl": "require"},
        "debug": True,
    }


def test_deleting_all_children_preserves_empty_parent_dict():
    base = {"nested": {"a": 1, "b": 2}, "keep": 3}
    ov = {"nested": {"a": DELETE, "b": DELETE}}
    assert deep_merge(base, ov) == {"nested": {}, "keep": 3}
    # Deleting the parent directly removes it
    assert deep_merge(base, {"nested": DELETE}) == {"keep": 3}


def test_list_strategies_replace_append_and_unique_append_with_unhashables():
    base = {"items": [1, {"k": "a"}, True]}
    ov = {"items": [{"k": "a"}, 1, False, 2, {"k": "b"}]}
    assert deep_merge(base, ov, list_strategy="replace")["items"] == [
        {"k": "a"},
        1,
        False,
        2,
        {"k": "b"},
    ]
    assert deep_merge(base, ov, list_strategy="append")["items"] == [
        1,
        {"k": "a"},
        True,
        {"k": "a"},
        1,
        False,
        2,
        {"k": "b"},
    ]
    uniq = deep_merge(base, ov, list_strategy="unique_append")["items"]
    # True and 1 are distinct types; dict {"k": "a"} deduplicated by value equality
    assert uniq == [1, {"k": "a"}, True, False, 2, {"k": "b"}]
    assert type(uniq[0]) is int and type(uniq[2]) is bool


def test_type_conflicts_and_tombstone_sanitization_in_new_subdicts():
    base = {"a": 42, "b": {"x": 1}}
    ov = {"a": {"fresh": 1, "dead": DELETE}, "b": "now-scalar"}
    assert deep_merge(base, ov) == {"a": {"fresh": 1}, "b": "now-scalar"}


def test_strict_immutability_of_inputs_and_returned_nested_containers():
    base = {"cfg": {"tags": ["a"], "nested": {"k": 1}}}
    ov = {"cfg": {"tags": ["b"], "extra": {"m": 2}}}
    snap_b = copy.deepcopy(base)
    snap_o = copy.deepcopy(ov)

    res = deep_merge(base, ov, list_strategy="append")
    res["cfg"]["tags"].append("mutated")
    res["cfg"]["nested"]["k"] = 999
    res["cfg"]["extra"]["m"] = 888

    assert base == snap_b
    assert ov == snap_o


def test_invalid_list_strategy_raises_value_error():
    with pytest.raises(ValueError):
        deep_merge({}, {}, list_strategy="concat")
'''

E1_26_STARTER = '''"""Temporal point-in-time as-of join with direction, tolerance, and tie-breaking."""

from __future__ import annotations

from typing import Any, Mapping, Sequence


def asof_join(
    left: Sequence[Mapping[str, Any]],
    right: Sequence[Mapping[str, Any]],
    *,
    on: str,
    by: str | None = None,
    direction: str = "backward",
    tolerance: float | None = None,
    allow_exact: bool = True,
    right_suffix: str = "_right",
) -> list[dict[str, Any]]:
    raise NotImplementedError
'''

E1_26_REFERENCE = '''"""Temporal point-in-time as-of join with direction, tolerance, and tie-breaking."""

from __future__ import annotations

import bisect
import copy
import math
from collections import defaultdict
from typing import Any, Mapping, Sequence

_VALID_DIRECTIONS = frozenset({"backward", "forward", "nearest"})


def asof_join(
    left: Sequence[Mapping[str, Any]],
    right: Sequence[Mapping[str, Any]],
    *,
    on: str,
    by: str | None = None,
    direction: str = "backward",
    tolerance: float | None = None,
    allow_exact: bool = True,
    right_suffix: str = "_right",
) -> list[dict[str, Any]]:
    if direction not in _VALID_DIRECTIONS:
        raise ValueError(f"Unsupported direction: {direction!r}")
    if tolerance is not None:
        if isinstance(tolerance, bool) or not isinstance(tolerance, (int, float)):
            raise ValueError("tolerance must be a finite non-negative number")
        tol = float(tolerance)
        if not math.isfinite(tol) or tol < 0.0:
            raise ValueError("tolerance must be a finite non-negative number")
    else:
        tol = None

    # Collect ordered union of right keys (excluding `by`) for consistent null-filling
    right_keys: list[str] = []
    seen_rk: set[str] = set()
    # Per group: map timestamp -> latest right row in original right input order
    grouped_map: dict[Any, dict[float, Mapping[str, Any]]] = defaultdict(dict)

    for row in right:
        if on not in row:
            raise ValueError(f"right row missing join key {on!r}")
        if by is not None and by not in row:
            raise ValueError(f"right row missing group key {by!r}")
        for k in row.keys():
            if k != by and k not in seen_rk:
                seen_rk.add(k)
                right_keys.append(k)
        grp = None if by is None else row[by]
        ts = float(row[on])
        grouped_map[grp][ts] = row

    # Sort each group's unique timestamps once: O(M log M)
    grouped_sorted: dict[Any, tuple[list[float], list[Mapping[str, Any]]]] = {}
    for grp, ts_map in grouped_map.items():
        sorted_items = sorted(ts_map.items(), key=lambda pair: pair[0])
        grouped_sorted[grp] = ([p[0] for p in sorted_items], [p[1] for p in sorted_items])

    out: list[dict[str, Any]] = []
    for lrow in left:
        if on not in lrow:
            raise ValueError(f"left row missing join key {on!r}")
        if by is not None and by not in lrow:
            raise ValueError(f"left row missing group key {by!r}")

        merged = copy.deepcopy(dict(lrow))
        grp = None if by is None else lrow[by]
        lt = float(lrow[on])
        matched_row: Mapping[str, Any] | None = None

        if grp in grouped_sorted:
            ts_list, rows_list = grouped_sorted[grp]
            back_idx: int | None = None
            fwd_idx: int | None = None

            if allow_exact:
                bi = bisect.bisect_right(ts_list, lt) - 1
                if bi >= 0:
                    back_idx = bi
                fi = bisect.bisect_left(ts_list, lt)
                if fi < len(ts_list):
                    fwd_idx = fi
            else:
                bi = bisect.bisect_left(ts_list, lt) - 1
                if bi >= 0:
                    back_idx = bi
                fi = bisect.bisect_right(ts_list, lt)
                if fi < len(ts_list):
                    fwd_idx = fi

            chosen_idx: int | None = None
            if direction == "backward":
                chosen_idx = back_idx
            elif direction == "forward":
                chosen_idx = fwd_idx
            else:  # nearest (tie breaks to backward)
                if back_idx is not None and fwd_idx is not None:
                    d_back = lt - ts_list[back_idx]
                    d_fwd = ts_list[fwd_idx] - lt
                    chosen_idx = back_idx if d_back <= d_fwd else fwd_idx
                elif back_idx is not None:
                    chosen_idx = back_idx
                else:
                    chosen_idx = fwd_idx

            if chosen_idx is not None:
                diff = abs(ts_list[chosen_idx] - lt)
                if tol is None or diff <= tol:
                    matched_row = rows_list[chosen_idx]

        for rk in right_keys:
            dest_key = f"{rk}{right_suffix}" if rk in lrow else rk
            if matched_row is not None and rk in matched_row:
                merged[dest_key] = copy.deepcopy(matched_row[rk])
            else:
                merged[dest_key] = None
        out.append(merged)

    return out
'''

E1_26_TESTS = '''import copy
import pytest
from solution import asof_join


def test_unsorted_inputs_preserve_left_order_and_latest_duplicate_timestamp():
    left = [
        {"sym": "B", "ts": 15, "qty": 2},
        {"sym": "A", "ts": 10, "qty": 1},
        {"sym": "A", "ts": 25, "qty": 3},
    ]
    right = [
        {"sym": "A", "ts": 10, "px": 100, "src": "r1"},
        {"sym": "A", "ts": 10, "px": 105, "src": "r2"},  # later duplicate ts -> wins
        {"sym": "B", "ts": 12, "px": 50, "src": "r3"},
        {"sym": "A", "ts": 20, "px": 110, "src": "r4"},
    ]
    snap_l, snap_r = copy.deepcopy(left), copy.deepcopy(right)
    res = asof_join(left, right, on="ts", by="sym", direction="backward")
    assert left == snap_l and right == snap_r
    assert [(r["sym"], r["ts"], r["px"], r["src"], r["ts_right"]) for r in res] == [
        ("B", 15, 50, "r3", 12),
        ("A", 10, 105, "r2", 10),
        ("A", 25, 110, "r4", 20),
    ]


def test_allow_exact_false_excludes_equal_timestamps():
    left = [{"ts": 10}, {"ts": 20}]
    right = [{"ts": 10, "v": "at10"}, {"ts": 20, "v": "at20"}]
    back = asof_join(left, right, on="ts", direction="backward", allow_exact=False)
    assert [r["v"] for r in back] == [None, "at10"]
    fwd = asof_join(left, right, on="ts", direction="forward", allow_exact=False)
    assert [r["v"] for r in fwd] == ["at20", None]


def test_nearest_tie_breaks_to_backward_and_tolerance_inclusive():
    left = [{"ts": 15}, {"ts": 16}, {"ts": 50}]
    right = [{"ts": 10, "v": "early"}, {"ts": 20, "v": "late"}]
    res = asof_join(left, right, on="ts", direction="nearest", tolerance=5.0)
    # ts=15 equidistant to 10 and 20 -> tie picks backward ("early"); diff=5.0 <= 5.0 inclusive
    # ts=16 closer to 20 -> "late"
    # ts=50 outside tolerance 5.0 -> None
    assert [r["v"] for r in res] == ["early", "late", None]


def test_column_collision_uses_right_suffix_and_empty_right():
    left = [{"ts": 5, "val": "L"}]
    right = [{"ts": 4, "val": "R"}]
    res = asof_join(left, right, on="ts", right_suffix="_r")
    assert res == [{"ts": 5, "val": "L", "ts_r": 4, "val_r": "R"}]
    assert asof_join(left, [], on="ts") == [{"ts": 5, "val": "L"}]


def test_missing_group_produces_none_for_right_fields():
    left = [{"g": "missing", "ts": 10}]
    right = [{"g": "other", "ts": 5, "score": 99}]
    res = asof_join(left, right, on="ts", by="g")
    assert res == [{"g": "missing", "ts": 10, "ts_right": None, "score": None}]


def test_invalid_arguments_raise_value_error():
    with pytest.raises(ValueError):
        asof_join([], [], on="ts", direction="sideways")
    with pytest.raises(ValueError):
        asof_join([], [], on="ts", tolerance=-1.0)
    with pytest.raises(ValueError):
        asof_join([{"x": 1}], [], on="ts")
'''

E1_27_STARTER = '''"""Lossless nested record flattener and reversible unflattener."""

from __future__ import annotations

from typing import Any, Mapping


def flatten_record(obj: Mapping[str, Any], *, sep: str = ".") -> dict[str, Any]:
    raise NotImplementedError


def unflatten_record(flat: Mapping[str, Any], *, sep: str = ".") -> dict[str, Any]:
    raise NotImplementedError
'''

E1_27_REFERENCE = '''"""Lossless nested record flattener and reversible unflattener."""

from __future__ import annotations

import copy
from typing import Any, Mapping


def _validate_sep(sep: str) -> None:
    if not isinstance(sep, str) or len(sep) != 1 or sep in ("\\\\", "[", "]"):
        raise ValueError("sep must be a single character other than '\\\\', '[', or ']'")


def _escape_key(key: str, sep: str) -> str:
    if not isinstance(key, str) or not key:
        raise ValueError("dictionary keys must be non-empty strings")
    out: list[str] = []
    for ch in key:
        if ch in ("\\\\", sep, "[", "]"):
            out.append("\\\\")
        out.append(ch)
    return "".join(out)


def flatten_record(obj: Mapping[str, Any], *, sep: str = ".") -> dict[str, Any]:
    _validate_sep(sep)
    if not isinstance(obj, Mapping):
        raise TypeError("obj must be a mapping")
    result: dict[str, Any] = {}

    def _walk(val: Any, prefix: str) -> None:
        if isinstance(val, Mapping):
            if not val:
                if prefix:
                    result[prefix] = {}
                return
            for k, v in val.items():
                ek = _escape_key(k, sep)
                nxt = f"{prefix}{sep}{ek}" if prefix else ek
                _walk(v, nxt)
        elif isinstance(val, list):
            if not val:
                result[prefix] = []
                return
            for idx, item in enumerate(val):
                _walk(item, f"{prefix}[{idx}]")
        else:
            result[prefix] = copy.deepcopy(val)

    _walk(obj, "")
    return result


def _parse_path(path: str, sep: str) -> list[tuple[str, str | int]]:
    if not isinstance(path, str) or not path:
        raise ValueError("flat key path must be a non-empty string")
    tokens: list[tuple[str, str | int]] = []
    i = 0
    n = len(path)

    # Path must start with a dict key segment (top-level container is a dict)
    while i < n:
        if path[i] == "[":
            if not tokens:
                raise ValueError(f"top-level path cannot start with list index: {path!r}")
            close = path.find("]", i + 1)
            if close == -1:
                raise ValueError(f"unterminated '[' in path: {path!r}")
            idx_str = path[i + 1 : close]
            if not idx_str.isdigit():
                raise ValueError(f"invalid list index {idx_str!r} in path: {path!r}")
            tokens.append(("idx", int(idx_str)))
            i = close + 1
            if i < n:
                if path[i] == sep:
                    i += 1
                    if i == n:
                        raise ValueError(f"trailing separator in path: {path!r}")
                elif path[i] != "[":
                    raise ValueError(f"unexpected char {path[i]!r} after ']' in path: {path!r}")
            continue

        buf: list[str] = []
        while i < n:
            ch = path[i]
            if ch == "\\\\":
                if i + 1 >= n:
                    raise ValueError(f"trailing escape backslash in path: {path!r}")
                buf.append(path[i + 1])
                i += 2
            elif ch == sep:
                i += 1
                if i == n:
                    raise ValueError(f"trailing separator in path: {path!r}")
                break
            elif ch == "[":
                break
            elif ch == "]":
                raise ValueError(f"unescaped ']' in path: {path!r}")
            else:
                buf.append(ch)
                i += 1
        key = "".join(buf)
        if not key:
            raise ValueError(f"empty key segment in path: {path!r}")
        tokens.append(("key", key))

    return tokens


class _ListSlot:
    """Internal sparse holder validated to contiguous 0..k-1 before materializing."""

    def __init__(self) -> None:
        self.items: dict[int, Any] = {}


def _materialize(node: Any) -> Any:
    if isinstance(node, _ListSlot):
        if not node.items:
            return []
        expected = list(range(len(node.items)))
        actual = sorted(node.items.keys())
        if actual != expected:
            raise ValueError(f"sparse or non-contiguous list indices: {actual}")
        return [_materialize(node.items[i]) for i in expected]
    if isinstance(node, dict):
        return {k: _materialize(v) for k, v in node.items()}
    return node


def unflatten_record(flat: Mapping[str, Any], *, sep: str = ".") -> dict[str, Any]:
    _validate_sep(sep)
    if not isinstance(flat, Mapping):
        raise TypeError("flat must be a mapping")
    root: dict[str, Any] = {}

    for path, raw_val in flat.items():
        tokens = _parse_path(path, sep)
        val = copy.deepcopy(raw_val)
        cur: Any = root

        for pos, (kind, seg) in enumerate(tokens):
            is_last = pos == len(tokens) - 1
            if is_last:
                if kind == "key":
                    if not isinstance(cur, dict):
                        raise ValueError(f"path conflict at {path!r}: expected dict")
                    if seg in cur:
                        raise ValueError(f"path conflict at {path!r}: duplicate/overlapping key")
                    cur[seg] = val
                else:
                    if not isinstance(cur, _ListSlot):
                        raise ValueError(f"path conflict at {path!r}: expected list")
                    assert isinstance(seg, int)
                    if seg in cur.items:
                        raise ValueError(f"path conflict at {path!r}: duplicate/overlapping index")
                    cur.items[seg] = val
            else:
                next_kind = tokens[pos + 1][0]
                if kind == "key":
                    if not isinstance(cur, dict):
                        raise ValueError(f"path conflict at {path!r}: expected dict")
                    if seg not in cur:
                        cur[seg] = {} if next_kind == "key" else _ListSlot()
                    else:
                        existing = cur[seg]
                        if next_kind == "key" and not isinstance(existing, dict):
                            raise ValueError(f"path conflict at {path!r}: scalar/list vs dict")
                        if next_kind == "idx" and not isinstance(existing, _ListSlot):
                            raise ValueError(f"path conflict at {path!r}: scalar/dict vs list")
                    cur = cur[seg]
                else:
                    if not isinstance(cur, _ListSlot):
                        raise ValueError(f"path conflict at {path!r}: expected list")
                    assert isinstance(seg, int)
                    if seg not in cur.items:
                        cur.items[seg] = {} if next_kind == "key" else _ListSlot()
                    else:
                        existing = cur.items[seg]
                        if next_kind == "key" and not isinstance(existing, dict):
                            raise ValueError(f"path conflict at {path!r}: scalar/list vs dict")
                        if next_kind == "idx" and not isinstance(existing, _ListSlot):
                            raise ValueError(f"path conflict at {path!r}: scalar/dict vs list")
                    cur = cur.items[seg]

    return _materialize(root)
'''

E1_27_TESTS = '''import pytest
from solution import flatten_record, unflatten_record


def test_round_trip_nested_dicts_lists_and_matrices():
    record = {
        "service": "api",
        "matrix": [[1, 2], [3, 4]],
        "items": [{"name": "a", "tags": ["x", "y"]}, {"name": "b", "tags": []}],
        "empty_obj": {},
        "numeric_keys": {"0": "dict-zero", "1": "dict-one"},
    }
    flat = flatten_record(record)
    assert flat["matrix[0][1]"] == 2
    assert flat["items[0].tags[1]"] == "y"
    assert flat["items[1].tags"] == []
    assert flat["empty_obj"] == {}
    assert flat["numeric_keys.0"] == "dict-zero"
    assert unflatten_record(flat) == record


def test_escaping_keys_with_separator_brackets_and_backslashes():
    record = {
        "a.b": {"c[0]": 1, "d\\\\e": [10, 20]},
        "items[0]": "literal-dict-key",
        "items": ["real-list-elem"],
    }
    flat = flatten_record(record)
    assert "a\\\\.b.c\\\\[0\\\\]" in flat
    assert "items\\\\[0\\\\]" in flat
    assert "items[0]" in flat
    assert unflatten_record(flat) == record


def test_custom_separator_round_trip():
    rec = {"a/b": {"c": [1, {"d/e": 2}]}}
    flat = flatten_record(rec, sep="/")
    assert "a\\\\/b/c[1]/d\\\\/e" in flat
    assert unflatten_record(flat, sep="/") == rec


def test_empty_top_level_dict():
    assert flatten_record({}) == {}
    assert unflatten_record({}) == {}


def test_unflatten_rejects_path_conflicts_and_mixed_containers():
    for bad in (
        {"a": 1, "a.b": 2},
        {"a.b": 2, "a": 1},
        {"a.x": 1, "a[0]": 2},
        {"a[0]": 1, "a.x": 2},
    ):
        with pytest.raises(ValueError):
            unflatten_record(bad)


def test_unflatten_rejects_sparse_negative_and_malformed_paths():
    for bad in (
        {"arr[0]": "x", "arr[2]": "z"},
        {"arr[-1]": "x"},
        {"[0]": "x"},
        {"a[unclosed": 1},
        {"a.": 1},
        {"a\\\\": 1},
    ):
        with pytest.raises(ValueError):
            unflatten_record(bad)
'''

E1_28_STARTER = '''"""Hierarchical cost rollup and Hamilton largest-remainder shared pool allocator."""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Mapping, Sequence


def rollup_costs(
    nodes: Sequence[Mapping[str, Any]],
    direct_costs: Mapping[str, Decimal],
    shared_pools: Sequence[Mapping[str, Any]],
) -> dict[str, dict[str, Decimal]]:
    raise NotImplementedError
'''

E1_28_REFERENCE = '''"""Hierarchical cost rollup and Hamilton largest-remainder shared pool allocator."""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from typing import Any, Mapping, Sequence

_CENT = Decimal("0.01")
_ZERO = Decimal("0.00")


def _q(val: Decimal) -> Decimal:
    return val.quantize(_CENT, rounding=ROUND_HALF_UP)


def _check_nonneg_decimal(val: Any, label: str) -> Decimal:
    if not isinstance(val, Decimal) or not val.is_finite() or val < 0:
        raise ValueError(f"{label} must be a finite non-negative Decimal")
    return val


def _allocate_hamilton(amount: Decimal, weights: Mapping[str, Decimal]) -> dict[str, Decimal]:
    if not weights:
        raise ValueError("shared pool weights must be non-empty")
    frac_weights: dict[str, Fraction] = {}
    total_w = Fraction(0)
    for nid, w in weights.items():
        dw = _check_nonneg_decimal(w, f"weight for {nid}")
        fw = Fraction(dw)
        frac_weights[nid] = fw
        total_w += fw
    if total_w <= 0:
        raise ValueError("shared pool total weight must be strictly positive")

    total_cents = int((_q(amount) * 100).to_integral_exact())
    floors: dict[str, int] = {}
    remainders: list[tuple[Fraction, str]] = []
    allocated_cents = 0

    for nid, fw in frac_weights.items():
        if fw == 0:
            floors[nid] = 0
            continue
        exact = Fraction(total_cents) * fw / total_w
        fl = exact.numerator // exact.denominator
        floors[nid] = fl
        allocated_cents += fl
        remainders.append((exact - fl, nid))

    leftover = total_cents - allocated_cents
    # Sort descending by remainder, ascending by node_id for deterministic tie-breaking
    remainders.sort(key=lambda pair: (-pair[0], pair[1]))
    for i in range(leftover):
        _, nid = remainders[i]
        floors[nid] += 1

    return {nid: (Decimal(cents) / Decimal("100")).quantize(_CENT) for nid, cents in floors.items()}


def rollup_costs(
    nodes: Sequence[Mapping[str, Any]],
    direct_costs: Mapping[str, Decimal],
    shared_pools: Sequence[Mapping[str, Any]],
) -> dict[str, dict[str, Decimal]]:
    parents: dict[str, str | None] = {}
    children: dict[str, list[str]] = {}
    for node in nodes:
        nid = node["id"]
        pid = node.get("parent_id")
        if not isinstance(nid, str) or not nid:
            raise ValueError("node id must be a non-empty string")
        if nid in parents:
            raise ValueError(f"duplicate node id: {nid!r}")
        parents[nid] = pid
        children[nid] = []

    roots: list[str] = []
    for nid, pid in parents.items():
        if pid is None:
            roots.append(nid)
        else:
            if pid not in parents:
                raise ValueError(f"node {nid!r} references missing parent {pid!r}")
            children[pid].append(nid)

    # Verify acyclicity (every node reachable from some root)
    visited: set[str] = set()
    post_order: list[str] = []
    for r in roots:
        stack: list[tuple[str, bool]] = [(r, False)]
        while stack:
            u, expanded = stack.pop()
            if expanded:
                post_order.append(u)
                continue
            if u in visited:
                raise ValueError(f"cycle detected involving node {u!r}")
            visited.add(u)
            stack.append((u, True))
            for ch in children[u]:
                stack.append((ch, False))

    if len(visited) != len(parents):
        raise ValueError("cycle detected in node hierarchy")

    direct: dict[str, Decimal] = {nid: _ZERO for nid in parents}
    for nid, cost in direct_costs.items():
        if nid not in parents:
            raise ValueError(f"direct cost references unknown node {nid!r}")
        direct[nid] = _q(_check_nonneg_decimal(cost, f"direct cost for {nid}"))

    allocated: dict[str, Decimal] = {nid: _ZERO for nid in parents}
    for pool in shared_pools:
        amt = _check_nonneg_decimal(pool["amount"], "shared pool amount")
        weights = pool["weights"]
        for nid in weights:
            if nid not in parents:
                raise ValueError(f"shared pool references unknown node {nid!r}")
        shares = _allocate_hamilton(amt, weights)
        for nid, share in shares.items():
            allocated[nid] = _q(allocated[nid] + share)

    totals: dict[str, Decimal] = {}
    for nid in post_order:
        child_sum = sum((totals[ch] for ch in children[nid]), _ZERO)
        totals[nid] = _q(direct[nid] + allocated[nid] + child_sum)

    return {
        nid: {
            "direct": direct[nid],
            "allocated": allocated[nid],
            "total": totals[nid],
        }
        for nid in parents
    }
'''

E1_28_TESTS = '''from decimal import Decimal
import pytest
from solution import rollup_costs


def test_hamilton_exact_penny_conservation_and_tie_break():
    nodes = [
        {"id": "root", "parent_id": None},
        {"id": "c_leaf", "parent_id": "root"},
        {"id": "a_leaf", "parent_id": "root"},
        {"id": "b_leaf", "parent_id": "root"},
    ]
    # $1.00 split equally 3 ways -> 33.333... cents each; 1 leftover penny goes to "a_leaf" (lex smallest)
    pools = [{"pool_id": "p1", "amount": Decimal("1.00"), "weights": {"c_leaf": Decimal("1"), "a_leaf": Decimal("1"), "b_leaf": Decimal("1")}}]
    res = rollup_costs(nodes, {}, pools)
    assert res["a_leaf"]["allocated"] == Decimal("0.34")
    assert res["b_leaf"]["allocated"] == Decimal("0.33")
    assert res["c_leaf"]["allocated"] == Decimal("0.33")
    assert res["root"]["total"] == Decimal("1.00")


def test_largest_remainder_over_unequal_weights():
    nodes = [
        {"id": "org", "parent_id": None},
        {"id": "t1", "parent_id": "org"},
        {"id": "t2", "parent_id": "org"},
        {"id": "t3", "parent_id": "org"},
    ]
    # $10.00 with weights 1, 2, 4 (sum 7):
    # exact cents: 142.857..., 285.714..., 571.428... -> floors 142+285+571=998 (2 leftover)
    # largest remainders: t1 (0.857), t2 (0.714) get +1 cent -> 1.43, 2.86, 5.71 (sum 10.00!)
    pools = [{"pool_id": "cloud", "amount": Decimal("10.00"), "weights": {"t1": Decimal("1"), "t2": Decimal("2"), "t3": Decimal("4")}}]
    res = rollup_costs(nodes, {"org": Decimal("5.00"), "t3": Decimal("2.25")}, pools)
    assert res["t1"]["allocated"] == Decimal("1.43")
    assert res["t2"]["allocated"] == Decimal("2.86")
    assert res["t3"]["allocated"] == Decimal("5.71")
    assert res["t3"]["total"] == Decimal("7.96")
    assert res["org"]["total"] == Decimal("17.25")


def test_multi_level_forest_and_zero_weight_participant():
    nodes = [
        {"id": "r1", "parent_id": None},
        {"id": "m1", "parent_id": "r1"},
        {"id": "l1", "parent_id": "m1"},
        {"id": "r2", "parent_id": None},
    ]
    pools = [{"pool_id": "shared", "amount": Decimal("5.00"), "weights": {"l1": Decimal("1"), "r2": Decimal("0")}}]
    res = rollup_costs(nodes, {"m1": Decimal("3.00")}, pools)
    assert res["l1"]["allocated"] == Decimal("5.00")
    assert res["r2"]["allocated"] == Decimal("0.00")
    assert res["m1"]["total"] == Decimal("8.00")
    assert res["r1"]["total"] == Decimal("8.00")
    assert res["r2"]["total"] == Decimal("0.00")


def test_rejects_cycles_missing_parents_and_duplicate_nodes():
    with pytest.raises(ValueError):
        rollup_costs([{"id": "a", "parent_id": "b"}, {"id": "b", "parent_id": "a"}], {}, [])
    with pytest.raises(ValueError):
        rollup_costs([{"id": "a", "parent_id": "ghost"}], {}, [])
    with pytest.raises(ValueError):
        rollup_costs([{"id": "a", "parent_id": None}, {"id": "a", "parent_id": None}], {}, [])


def test_rejects_unknown_cost_nodes_negative_values_and_zero_weight_pool():
    nodes = [{"id": "a", "parent_id": None}]
    with pytest.raises(ValueError):
        rollup_costs(nodes, {"unknown": Decimal("1.00")}, [])
    with pytest.raises(ValueError):
        rollup_costs(nodes, {"a": Decimal("-1.00")}, [])
    with pytest.raises(ValueError):
        rollup_costs(nodes, {}, [{"pool_id": "p", "amount": Decimal("1.00"), "weights": {"a": Decimal("0")}}])


def test_empty_tree_returns_empty_dict():
    assert rollup_costs([], {}, []) == {}
'''

E1_29_STARTER = '''"""Multi-source out-of-order event deduplicator and sessionizer."""

from __future__ import annotations

from typing import Any, Mapping, Sequence


def sessionize_events(
    events: Sequence[Mapping[str, Any]],
    *,
    inactivity_gap_s: float,
    max_session_duration_s: float | None = None,
) -> list[dict[str, Any]]:
    raise NotImplementedError
'''

E1_29_REFERENCE = '''"""Multi-source out-of-order event deduplicator and sessionizer."""

from __future__ import annotations

import math
from collections import defaultdict
from typing import Any, Mapping, Sequence


def _check_nonneg_float(val: float, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite non-negative number")
    f = float(val)
    if not math.isfinite(f) or f < 0.0:
        raise ValueError(f"{name} must be a finite non-negative number")
    return f


def sessionize_events(
    events: Sequence[Mapping[str, Any]],
    *,
    inactivity_gap_s: float,
    max_session_duration_s: float | None = None,
) -> list[dict[str, Any]]:
    gap = _check_nonneg_float(inactivity_gap_s, "inactivity_gap_s")
    max_dur = None if max_session_duration_s is None else _check_nonneg_float(max_session_duration_s, "max_session_duration_s")

    # Deduplicate by event_id keeping earliest timestamp (tie: first seen in input)
    dedup: dict[str, tuple[float, int, str]] = {}  # event_id -> (ts, first_idx, user_id)
    for idx, ev in enumerate(events):
        eid = ev["event_id"]
        uid = ev["user_id"]
        ts = ev["ts"]
        if isinstance(ts, bool) or not isinstance(ts, (int, float)) or not math.isfinite(float(ts)):
            raise ValueError(f"invalid timestamp for event {eid!r}")
        fts = float(ts)
        prev = dedup.get(eid)
        if prev is None or fts < prev[0]:
            dedup[eid] = (fts, idx, uid)

    by_user: dict[str, list[tuple[float, str]]] = defaultdict(list)
    for eid, (fts, _, uid) in dedup.items():
        by_user[uid].append((fts, eid))

    sessions: list[dict[str, Any]] = []
    for uid, items in by_user.items():
        items.sort(key=lambda pair: (pair[0], pair[1]))
        sess_idx = 0
        cur_start = items[0][0]
        cur_end = items[0][0]
        cur_ids = [items[0][1]]

        for fts, eid in items[1:]:
            gap_exceeded = (fts - cur_end) > gap
            dur_exceeded = max_dur is not None and (fts - cur_start) > max_dur
            if gap_exceeded or dur_exceeded:
                sess_idx += 1
                sessions.append(
                    {
                        "session_id": f"{uid}:{sess_idx}",
                        "user_id": uid,
                        "start_ts": cur_start,
                        "end_ts": cur_end,
                        "duration_s": cur_end - cur_start,
                        "event_count": len(cur_ids),
                        "event_ids": cur_ids,
                    }
                )
                cur_start = fts
                cur_end = fts
                cur_ids = [eid]
            else:
                cur_end = fts
                cur_ids.append(eid)

        sess_idx += 1
        sessions.append(
            {
                "session_id": f"{uid}:{sess_idx}",
                "user_id": uid,
                "start_ts": cur_start,
                "end_ts": cur_end,
                "duration_s": cur_end - cur_start,
                "event_count": len(cur_ids),
                "event_ids": cur_ids,
            }
        )

    sessions.sort(key=lambda s: (s["start_ts"], s["user_id"], s["session_id"]))
    return sessions
'''

E1_29_TESTS = '''import math
import pytest
from solution import sessionize_events


def test_deduplication_keeps_earliest_timestamp_and_sorts_out_of_order():
    events = [
        {"event_id": "e2", "user_id": "u1", "ts": 20.0},
        {"event_id": "e1", "user_id": "u1", "ts": 15.0},  # later duplicate of e1
        {"event_id": "e1", "user_id": "u1", "ts": 10.0},  # earlier duplicate wins!
        {"event_id": "e3", "user_id": "u1", "ts": 20.0},  # same ts as e2 -> tie-break by event_id
    ]
    res = sessionize_events(events, inactivity_gap_s=10.0)
    assert len(res) == 1
    assert res[0] == {
        "session_id": "u1:1",
        "user_id": "u1",
        "start_ts": 10.0,
        "end_ts": 20.0,
        "duration_s": 10.0,
        "event_count": 3,
        "event_ids": ["e1", "e2", "e3"],
    }


def test_exact_inactivity_gap_boundary_stays_in_same_session():
    events = [
        {"event_id": "a", "user_id": "u1", "ts": 0.0},
        {"event_id": "b", "user_id": "u1", "ts": 30.0},   # diff == 30.0 -> same session
        {"event_id": "c", "user_id": "u1", "ts": 60.01},  # diff == 30.01 > 30.0 -> new session
    ]
    res = sessionize_events(events, inactivity_gap_s=30.0)
    assert len(res) == 2
    assert res[0]["event_ids"] == ["a", "b"]
    assert res[1]["session_id"] == "u1:2"
    assert res[1]["event_ids"] == ["c"]
    assert res[1]["duration_s"] == 0.0


def test_max_session_duration_caps_continuous_activity():
    events = [
        {"event_id": f"e{i}", "user_id": "u1", "ts": float(i * 10)}
        for i in range(6)  # 0, 10, 20, 30, 40, 50
    ]
    # gap=15 never exceeded, but max_session_duration_s=20 caps at [0, 10, 20], then [30, 40, 50]
    res = sessionize_events(events, inactivity_gap_s=15.0, max_session_duration_s=20.0)
    assert len(res) == 2
    assert res[0]["event_ids"] == ["e0", "e1", "e2"]
    assert math.isclose(res[0]["duration_s"], 20.0)
    assert res[1]["event_ids"] == ["e3", "e4", "e5"]
    assert math.isclose(res[1]["duration_s"], 20.0)


def test_multi_user_interleaved_and_global_sort_order():
    events = [
        {"event_id": "b1", "user_id": "bob", "ts": 5.0},
        {"event_id": "a1", "user_id": "alice", "ts": 5.0},
        {"event_id": "a2", "user_id": "alice", "ts": 50.0},
    ]
    res = sessionize_events(events, inactivity_gap_s=10.0)
    assert [s["session_id"] for s in res] == ["alice:1", "bob:1", "alice:2"]


def test_empty_input_and_single_event_zero_gap():
    assert sessionize_events([], inactivity_gap_s=10.0) == []
    res = sessionize_events(
        [{"event_id": "x", "user_id": "u", "ts": 7.0}, {"event_id": "y", "user_id": "u", "ts": 7.0}],
        inactivity_gap_s=0.0,
    )
    assert len(res) == 1 and res[0]["event_count"] == 2


def test_invalid_thresholds_raise_value_error():
    with pytest.raises(ValueError):
        sessionize_events([], inactivity_gap_s=-1.0)
    with pytest.raises(ValueError):
        sessionize_events([], inactivity_gap_s=1.0, max_session_duration_s=-0.5)
'''

E1_30_STARTER = '''"""Deterministic composite-key two-way table reconciliation and patch engine."""

from __future__ import annotations

from typing import Any, Mapping, Sequence


def reconcile_tables(
    source: Sequence[Mapping[str, Any]],
    target: Sequence[Mapping[str, Any]],
    *,
    key_fields: Sequence[str],
    ignore_fields: Sequence[str] = (),
    float_tol: float = 0.0,
) -> dict[str, Any]:
    raise NotImplementedError


def apply_patch(
    source: Sequence[Mapping[str, Any]],
    patch: Mapping[str, Any],
    *,
    key_fields: Sequence[str],
) -> list[dict[str, Any]]:
    raise NotImplementedError
'''

E1_30_REFERENCE = '''"""Deterministic composite-key two-way table reconciliation and patch engine."""

from __future__ import annotations

import copy
import math
from typing import Any, Mapping, Sequence


def _values_equal(a: Any, b: Any, float_tol: float) -> bool:
    if type(a) is bool or type(b) is bool:
        return type(a) is type(b) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        fa, fb = float(a), float(b)
        if math.isnan(fa) and math.isnan(fb):
            return True
        if math.isnan(fa) or math.isnan(fb):
            return False
        if math.isinf(fa) or math.isinf(fb):
            return fa == fb
        return abs(fa - fb) <= float_tol
    if isinstance(a, dict) and isinstance(b, dict):
        if a.keys() != b.keys():
            return False
        return all(_values_equal(a[k], b[k], float_tol) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_values_equal(x, y, float_tol) for x, y in zip(a, b))
    return a == b


def _index_rows(
    rows: Sequence[Mapping[str, Any]],
    key_fields: tuple[str, ...],
    label: str,
) -> dict[tuple[Any, ...], Mapping[str, Any]]:
    indexed: dict[tuple[Any, ...], Mapping[str, Any]] = {}
    for row in rows:
        for kf in key_fields:
            if kf not in row:
                raise ValueError(f"{label} row missing key field {kf!r}")
        key_tuple = tuple(row[kf] for kf in key_fields)
        if key_tuple in indexed:
            raise ValueError(f"duplicate key {key_tuple!r} in {label}")
        indexed[key_tuple] = row
    return indexed


def reconcile_tables(
    source: Sequence[Mapping[str, Any]],
    target: Sequence[Mapping[str, Any]],
    *,
    key_fields: Sequence[str],
    ignore_fields: Sequence[str] = (),
    float_tol: float = 0.0,
) -> dict[str, Any]:
    kf_tuple = tuple(key_fields)
    if not kf_tuple:
        raise ValueError("key_fields must be non-empty")
    if isinstance(float_tol, bool) or not isinstance(float_tol, (int, float)):
        raise ValueError("float_tol must be a finite non-negative number")
    tol = float(float_tol)
    if not math.isfinite(tol) or tol < 0.0:
        raise ValueError("float_tol must be a finite non-negative number")

    ignore_set = set(ignore_fields) | set(kf_tuple)
    src_map = _index_rows(source, kf_tuple, "source")
    tgt_map = _index_rows(target, kf_tuple, "target")

    inserts: list[dict[str, Any]] = []
    deletes: list[dict[str, Any]] = []
    updates: list[dict[str, Any]] = []
    unchanged_count = 0

    for key in sorted(tgt_map.keys()):
        if key not in src_map:
            inserts.append(copy.deepcopy(dict(tgt_map[key])))

    for key in sorted(src_map.keys()):
        if key not in tgt_map:
            deletes.append(copy.deepcopy(dict(src_map[key])))

    for key in sorted(src_map.keys() & tgt_map.keys()):
        srow = src_map[key]
        trow = tgt_map[key]
        all_fields = sorted((set(srow.keys()) | set(trow.keys())) - ignore_set)
        changes: dict[str, dict[str, Any]] = {}
        for field in all_fields:
            sval = srow.get(field)
            tval = trow.get(field)
            if not _values_equal(sval, tval, tol):
                changes[field] = {"old": copy.deepcopy(sval), "new": copy.deepcopy(tval)}
        if changes:
            updates.append(
                {
                    "key": {kf: copy.deepcopy(srow[kf]) for kf in kf_tuple},
                    "changes": changes,
                }
            )
        else:
            unchanged_count += 1

    return {
        "inserts": inserts,
        "deletes": deletes,
        "updates": updates,
        "unchanged_count": unchanged_count,
    }


def apply_patch(
    source: Sequence[Mapping[str, Any]],
    patch: Mapping[str, Any],
    *,
    key_fields: Sequence[str],
) -> list[dict[str, Any]]:
    kf_tuple = tuple(key_fields)
    if not kf_tuple:
        raise ValueError("key_fields must be non-empty")
    state: dict[tuple[Any, ...], dict[str, Any]] = {
        k: copy.deepcopy(dict(v)) for k, v in _index_rows(source, kf_tuple, "source").items()
    }

    for del_row in patch.get("deletes", ()):
        dk = tuple(del_row[kf] for kf in kf_tuple)
        if dk not in state:
            raise ValueError(f"cannot delete missing key {dk!r}")
        del state[dk]

    for upd in patch.get("updates", ()):
        uk = tuple(upd["key"][kf] for kf in kf_tuple)
        if uk not in state:
            raise ValueError(f"cannot update missing key {uk!r}")
        for field, delta in upd["changes"].items():
            state[uk][field] = copy.deepcopy(delta["new"])

    for ins_row in patch.get("inserts", ()):
        ik = tuple(ins_row[kf] for kf in kf_tuple)
        if ik in state:
            raise ValueError(f"cannot insert already-existing key {ik!r}")
        state[ik] = copy.deepcopy(dict(ins_row))

    return [state[k] for k in sorted(state.keys())]
'''

E1_30_TESTS = '''import copy
import math
import pytest
from solution import apply_patch, reconcile_tables


def test_composite_key_reconciliation_and_round_trip_apply_patch():
    src = [
        {"org": "a", "id": 2, "val": 10, "updated_at": "t1"},
        {"org": "a", "id": 1, "val": 20, "updated_at": "t1"},
        {"org": "b", "id": 1, "val": 30, "updated_at": "t1"},
    ]
    tgt = [
        {"org": "a", "id": 1, "val": 20, "updated_at": "t9"},  # unchanged (ignore updated_at)
        {"org": "a", "id": 2, "val": 99, "updated_at": "t9"},  # updated
        {"org": "c", "id": 1, "val": 40, "updated_at": "t9"},  # inserted
    ]
    snap_s, snap_t = copy.deepcopy(src), copy.deepcopy(tgt)
    patch = reconcile_tables(src, tgt, key_fields=("org", "id"), ignore_fields=("updated_at",))
    assert src == snap_s and tgt == snap_t
    assert patch["unchanged_count"] == 1
    assert patch["deletes"] == [{"org": "b", "id": 1, "val": 30, "updated_at": "t1"}]
    assert patch["inserts"] == [{"org": "c", "id": 1, "val": 40, "updated_at": "t9"}]
    assert patch["updates"] == [
        {"key": {"org": "a", "id": 2}, "changes": {"val": {"old": 10, "new": 99}}}
    ]

    patched = apply_patch(src, patch, key_fields=("org", "id"))
    assert [(r["org"], r["id"], r["val"]) for r in patched] == [
        ("a", 1, 20),
        ("a", 2, 99),
        ("c", 1, 40),
    ]


def test_bool_vs_int_distinguished_and_nan_equals_nan():
    src = [
        {"id": 1, "flag": True, "score": math.nan},
        {"id": 2, "flag": 0, "score": 1.000},
    ]
    tgt = [
        {"id": 1, "flag": 1, "score": math.nan},       # True != 1 -> update! NaN == NaN -> no change
        {"id": 2, "flag": False, "score": 1.0005},     # 0 != False -> update! score within tol -> no change
    ]
    patch = reconcile_tables(src, tgt, key_fields=("id",), float_tol=0.001)
    assert patch["unchanged_count"] == 0
    assert patch["updates"] == [
        {"key": {"id": 1}, "changes": {"flag": {"old": True, "new": 1}}},
        {"key": {"id": 2}, "changes": {"flag": {"old": 0, "new": False}}},
    ]


def test_float_tolerance_exact_boundary():
    src = [{"id": 1, "x": 10.0}, {"id": 2, "x": 10.0}]
    tgt = [{"id": 1, "x": 10.25}, {"id": 2, "x": 10.26}]
    patch = reconcile_tables(src, tgt, key_fields=("id",), float_tol=0.25)
    assert patch["unchanged_count"] == 1
    assert len(patch["updates"]) == 1
    assert patch["updates"][0]["key"] == {"id": 2}


def test_rejects_duplicate_keys_missing_keys_and_invalid_args():
    with pytest.raises(ValueError):
        reconcile_tables([{"id": 1}, {"id": 1}], [], key_fields=("id",))
    with pytest.raises(ValueError):
        reconcile_tables([], [{"id": 1}, {"id": 1}], key_fields=("id",))
    with pytest.raises(ValueError):
        reconcile_tables([{"other": 1}], [], key_fields=("id",))
    with pytest.raises(ValueError):
        reconcile_tables([], [], key_fields=())
    with pytest.raises(ValueError):
        reconcile_tables([], [], key_fields=("id",), float_tol=-0.1)


def test_apply_patch_immutability_and_missing_key_guard():
    src = [{"id": 1, "meta": {"a": 1}}]
    patch = {"inserts": [{"id": 2, "meta": {"b": 2}}], "deletes": [], "updates": []}
    out = apply_patch(src, patch, key_fields=("id",))
    out[0]["meta"]["a"] = 999
    out[1]["meta"]["b"] = 888
    assert src[0]["meta"]["a"] == 1
    assert patch["inserts"][0]["meta"]["b"] == 2
    with pytest.raises(ValueError):
        apply_patch(src, {"deletes": [{"id": 99}], "inserts": [], "updates": []}, key_fields=("id",))


def test_empty_tables_reconcile_cleanly():
    assert reconcile_tables([], [], key_fields=("id",)) == {
        "inserts": [],
        "deletes": [],
        "updates": [],
        "unchanged_count": 0,
    }
'''


DATA_TRANSFORM_TASKS: list[dict] = [
    {
        "task_id": "E1-25",
        "task_class": "data_transform",
        "title": "Config Deep-Merge with Deletion Tombstones & List Strategies",
        "prompt": (
            "Implement `DELETE` and `deep_merge` in `solution.py`.\n\n"
            "Contract:\n"
            "1. Export sentinel `DELETE = object()`.\n"
            "2. `deep_merge(base: Mapping[str, Any], *overlays: Mapping[str, Any], list_strategy: str = 'replace') -> dict[str, Any]`:\n"
            "   - Apply `overlays` left-to-right onto a deep copy of `base`. NEVER mutate `base`, any overlay, or share mutable nested references with the returned dict.\n"
            "   - When both existing and overlay values for a key are mappings, recursively deep-merge them.\n"
            "   - When an overlay maps a key to `DELETE`, delete that key if present (no-op if absent). "
            "Deleting all children of a nested dict leaves an empty dict `{}` (does NOT delete the parent key). "
            "A later overlay may re-create a key deleted by an earlier overlay. "
            "Also strip any `DELETE` tombstones appearing inside newly inserted nested dicts so `DELETE` never leaks into the result.\n"
            "   - When both existing and overlay values are `list`, merge according to `list_strategy`:\n"
            "     * `'replace'`: replace with deep copy of overlay list.\n"
            "     * `'append'`: concatenate deep copies `left + right`.\n"
            "     * `'unique_append'`: append items from `right` not already present in the accumulated list, preserving order, "
            "supporting unhashable dict/list elements by recursive value equality, and distinguishing `bool` from `int` (`True` != `1`, `False` != `0`).\n"
            "     * Raise `ValueError` for unknown `list_strategy`.\n"
            "   - On type conflicts (e.g., scalar vs dict, dict vs list), overlay replaces existing cleanly.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert deep_merge({'a': {'x': 1, 'y': 2}}, {'a': {'y': DELETE, 'z': 3}}) == {'a': {'x': 1, 'z': 3}}\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_25_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_25_STARTER,
        "reference_solution": E1_25_REFERENCE,
        "sealed_test_code": E1_25_TESTS,
    },
    {
        "task_id": "E1-26",
        "task_class": "data_transform",
        "title": "Temporal Point-in-Time As-Of Join with Tolerance & Tie-Breaking",
        "prompt": (
            "Implement `asof_join` in `solution.py`.\n\n"
            "Contract:\n"
            "`asof_join(left, right, *, on, by=None, direction='backward', tolerance=None, allow_exact=True, right_suffix='_right') -> list[dict[str, Any]]`\n"
            "1. Validate `direction in {'backward', 'forward', 'nearest'}` and `tolerance` (if not `None`) is a finite non-negative number (not `bool`), else `ValueError`. Validate every row has `on` (and `by` if specified).\n"
            "2. Handle UNSORTED `left` and `right` inputs while preserving the EXACT original order of `left` in the returned list, without mutating any input row.\n"
            "3. If `by` is specified, only match `right` rows with equal `row[by]`. If multiple `right` rows in the same group have the exact same timestamp `on`, the LAST one in original `right` input order wins.\n"
            "4. Matching rules for each `left` row timestamp `lt`:\n"
            "   - `'backward'`: largest `rt <= lt` (`rt < lt` if `allow_exact=False`).\n"
            "   - `'forward'`: smallest `rt >= lt` (`rt > lt` if `allow_exact=False`).\n"
            "   - `'nearest'`: candidate minimizing `abs(rt - lt)` among eligible backward/forward candidates; exact tie breaks to `'backward'`.\n"
            "   - If `tolerance is not None`, reject candidate when `abs(rt - lt) > tolerance` (inclusive boundary `<= tolerance`).\n"
            "5. Merging fields: let `right_keys` be all keys appearing across `right` excluding `by`. For each `rk` in `right_keys`, target key name is `f'{rk}{right_suffix}'` if `rk in left_row` else `rk`. Populate with deep-copied value from matched `right` row (or `None` when unmatched or absent in matched row).\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "res = asof_join([{'ts': 15}], [{'ts': 10, 'px': 42}], on='ts')\n"
            "assert res == [{'ts': 15, 'ts_right': 10, 'px': 42}]\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_26_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_26_STARTER,
        "reference_solution": E1_26_REFERENCE,
        "sealed_test_code": E1_26_TESTS,
    },
    {
        "task_id": "E1-27",
        "task_class": "data_transform",
        "title": "Lossless Nested Record Flattener & Unflattener with Key Escaping",
        "prompt": (
            "Implement lossless `flatten_record` and `unflatten_record` in `solution.py`.\n\n"
            "Contract:\n"
            "1. `sep` must be a single character other than `'\\\\'`, `'['`, or `']'` (else `ValueError`).\n"
            "2. `flatten_record(obj: Mapping[str, Any], *, sep: str = '.') -> dict[str, Any]`:\n"
            "   - Escape `'\\\\'`, `sep`, `'['`, and `']'` inside every dictionary key by prefixing `'\\\\'` (so a dict key `'items[0]'` becomes `'items\\\\[0\\\\]'` and never collides with list element `'items[0]'`).\n"
            "   - Join nested dict keys with `sep`; encode non-empty list items with `[0]`, `[1]`, ... (including nested lists `m[0][1]`).\n"
            "   - Preserve empty dicts `{}` and empty lists `[]` as explicit leaf values at their path (top-level `{}` returns `{}`).\n"
            "   - Distinguish dict key `'0'` (`a.0`) from list index `0` (`a[0]`). Deep-copy leaf values.\n"
            "3. `unflatten_record(flat: Mapping[str, Any], *, sep: str = '.') -> dict[str, Any]`:\n"
            "   - Reconstructs the exact original nested dict/list structure (`unflatten_record(flatten_record(x)) == x`).\n"
            "   - Raise `ValueError` on malformed paths (empty path, leading `[0]`, trailing `sep`, trailing lone `'\\\\'`, unclosed `'['`, unescaped `']'`, negative/non-digit index), sparse non-contiguous list indices (e.g., `[0]` and `[2]` without `[1]`), or path conflicts (`'a': 1` + `'a.b': 2`, or mixing dict key and list index at the same node).\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "rec = {'a': [{'b': 1}], 'c.d': 2}\n"
            "assert unflatten_record(flatten_record(rec)) == rec\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_27_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_27_STARTER,
        "reference_solution": E1_27_REFERENCE,
        "sealed_test_code": E1_27_TESTS,
    },
    {
        "task_id": "E1-28",
        "task_class": "data_transform",
        "title": "Hierarchical Cost Rollup & Largest-Remainder Shared Pool Allocation",
        "prompt": (
            "Implement `rollup_costs` in `solution.py`.\n\n"
            "Contract:\n"
            "`rollup_costs(nodes, direct_costs, shared_pools) -> dict[str, dict[str, Decimal]]`\n"
            "1. `nodes`: sequence of `{'id': str, 'parent_id': str | None}`. Validate non-empty unique IDs, all non-None `parent_id`s exist, and the hierarchy is an acyclic forest (raise `ValueError` on duplicate IDs, missing parents, or cycles).\n"
            "2. `direct_costs`: mapping `node_id -> Decimal`. Validate every key exists in `nodes` and every value is a finite non-negative `Decimal` (quantized to `Decimal('0.01')`, `ROUND_HALF_UP`). Omitted nodes default to `Decimal('0.00')`.\n"
            "3. `shared_pools`: sequence of `{'pool_id': str, 'amount': Decimal, 'weights': Mapping[str, Decimal]}`:\n"
            "   - Validate `amount >= 0`, every weight target exists in `nodes`, every weight `>= 0`, and sum of weights `> 0` (else `ValueError`).\n"
            "   - Allocate quantized `amount` (in exact cents) across positive-weight targets using the **Hamilton / Largest Remainder Method** (exact rational arithmetic): floor each target's exact cent share, then distribute the leftover pennies (+1 cent each) to targets with the largest fractional remainders, breaking exact remainder ties by ascending `node_id`. Allocated shares MUST sum exactly to quantized `amount`.\n"
            "4. Bottom-up rollup: for every node return `{'direct': Decimal, 'allocated': Decimal, 'total': Decimal}` where `total = direct + allocated + sum(child['total'])` (all 2dp `Decimal`).\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "from decimal import Decimal\n"
            "nodes = [{'id': 'r', 'parent_id': None}, {'id': 'a', 'parent_id': 'r'}, {'id': 'b', 'parent_id': 'r'}]\n"
            "out = rollup_costs(nodes, {'a': Decimal('2.00')}, [{'pool_id': 'p', 'amount': Decimal('1.00'), 'weights': {'a': Decimal('1'), 'b': Decimal('1')}}])\n"
            "assert out['r']['total'] == Decimal('3.00')\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_28_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_28_STARTER,
        "reference_solution": E1_28_REFERENCE,
        "sealed_test_code": E1_28_TESTS,
    },
    {
        "task_id": "E1-29",
        "task_class": "data_transform",
        "title": "Multi-Source Out-of-Order Event Deduplicator & Sessionizer",
        "prompt": (
            "Implement `sessionize_events` in `solution.py`.\n\n"
            "Contract:\n"
            "`sessionize_events(events, *, inactivity_gap_s, max_session_duration_s=None) -> list[dict[str, Any]]`\n"
            "1. Validate `inactivity_gap_s` (and `max_session_duration_s` if not `None`) are finite non-negative numbers (not `bool`), else `ValueError`.\n"
            "2. Each event has `'event_id': str`, `'user_id': str`, `'ts': float | int` (finite, non-bool).\n"
            "3. Deduplicate events by `'event_id'`: when the same `event_id` appears multiple times, keep the occurrence with the **smallest `ts`** (breaking timestamp ties by first seen in `events`).\n"
            "4. Group unique events by `user_id` and sort each user's events chronologically by `(ts, event_id)`.\n"
            "5. Start a new session for a user whenever `(ev_ts - prev_ev_ts) > inactivity_gap_s` (strict `>`; exact equality stays in same session) OR (`max_session_duration_s is not None` and `(ev_ts - session_start_ts) > max_session_duration_s`).\n"
            "6. Number each user's sessions starting at 1 (`session_id = f'{user_id}:{index}'`). Emit each session as:\n"
            "   `{'session_id', 'user_id', 'start_ts', 'end_ts', 'duration_s', 'event_count', 'event_ids'}` (timestamps and `duration_s = end_ts - start_ts` as `float`).\n"
            "7. Return all sessions sorted globally by `(start_ts, user_id, session_id)`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "evs = [{'event_id': 'e1', 'user_id': 'u', 'ts': 0}, {'event_id': 'e2', 'user_id': 'u', 'ts': 5}]\n"
            "assert sessionize_events(evs, inactivity_gap_s=10)[0]['event_ids'] == ['e1', 'e2']\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_29_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_29_STARTER,
        "reference_solution": E1_29_REFERENCE,
        "sealed_test_code": E1_29_TESTS,
    },
    {
        "task_id": "E1-30",
        "task_class": "data_transform",
        "title": "Composite-Key Table Reconciliation & Patch Engine",
        "prompt": (
            "Implement `reconcile_tables` and `apply_patch` in `solution.py`.\n\n"
            "Contract:\n"
            "1. `reconcile_tables(source, target, *, key_fields, ignore_fields=(), float_tol=0.0) -> dict[str, Any]`:\n"
            "   - Validate non-empty `key_fields`, finite `float_tol >= 0.0` (not `bool`), every row contains all `key_fields`, and composite keys are unique within `source` and unique within `target` (else `ValueError`).\n"
            "   - Never mutate `source` or `target`; return deep-copied data.\n"
            "   - Compare rows sharing a composite key over the sorted union of non-ignored non-key fields (missing fields treated as `None`):\n"
            "     * `bool` ONLY equals `bool` (`True` != `1`, `False` != `0`).\n"
            "     * Two finite numeric values (`int`/`float`, non-bool) are equal iff `abs(float(a) - float(b)) <= float_tol`.\n"
            "     * `NaN == NaN` is treated as equal.\n"
            "     * Dicts and lists compare recursively with the same rules.\n"
            "   - Return `{'inserts': [...], 'deletes': [...], 'updates': [...], 'unchanged_count': int}`:\n"
            "     * `inserts`: target rows not in source, sorted by composite key tuple.\n"
            "     * `deletes`: source rows not in target, sorted by composite key tuple.\n"
            "     * `updates`: list of `{'key': {kf: val, ...}, 'changes': {field: {'old': ..., 'new': ...}}}` sorted by composite key tuple.\n"
            "2. `apply_patch(source, patch, *, key_fields) -> list[dict[str, Any]]`:\n"
            "   - Apply `deletes`, `updates`, and `inserts` without mutating `source` or `patch`; raise `ValueError` on missing delete/update keys or duplicate insert keys; return resulting rows sorted by composite key tuple.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "p = reconcile_tables([{'id': 1, 'v': 10}], [{'id': 1, 'v': 20}], key_fields=('id',))\n"
            "assert apply_patch([{'id': 1, 'v': 10}], p, key_fields=('id',)) == [{'id': 1, 'v': 20}]\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_30_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_30_STARTER,
        "reference_solution": E1_30_REFERENCE,
        "sealed_test_code": E1_30_TESTS,
    },
]
