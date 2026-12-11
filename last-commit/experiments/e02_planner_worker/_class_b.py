"""Class B (`cross_module_refactor`) parent work orders for E-2 (E2-05..E2-08).

Each order begins with 4 working, tightly coupled Python modules and requires
refactoring shared data contracts, state boundaries, or multi-tenant isolation
across all 4 modules while preserving strict backward-compatibility invariants.
"""
from __future__ import annotations

from typing import Any

# =============================================================================
# E2-05: Schema Versioning (v1 -> v2) Across Ingestion, Storage, and Query Pipeline
# =============================================================================

_E2_05_CONTRACT = """\
# Parent Order E2-05: Schema Versioning (v1 -> v2) Across Ingestion, Storage, and Query

## Goal
Refactor the 4 tightly coupled v1 billing-event modules (`schemas.py`, `ingest.py`,
`store.py`, `query.py`) to an internal **v2 versioned schema** supporting
multi-currency money, normalized tags, and metadata while maintaining 100%
backward compatibility with v1 callers, v1 event payloads, and mixed v1/v2 JSONL.

## Modules & Cross-Module Contracts

### 1. `schemas.py`
- `CURRENT_SCHEMA_VERSION = 2`
- `SchemaValidationError(ValueError)` and `SchemaMigrationError(ValueError)`
- `validate_v1(record: dict) -> dict`:
  - Validates `id` (non-empty str), `user` (non-empty str), `amount_cents` (`int`, not `bool`), `created_at` (non-empty str); optional `schema_version` must be `1` if present. Raises `SchemaValidationError` on violation.
- `validate_v2(record: dict) -> dict`:
  - Validates `schema_version == 2`, `id`, `user`, `created_at` (non-empty stripped strings), `money` dict with `amount_minor` (`int`, not `bool`) and `currency` (3 ASCII letters uppercased), optional `tags` (iterable of non-empty strings -> sorted deduplicated `list[str]`), optional `metadata` (`dict[str, str]`, default `{}`). Returns canonical deep-copied v2 dict.
- `migrate_v1_to_v2(record: dict) -> dict`:
  - If `record.get("schema_version") == 2`, validates and returns canonical v2 dict.
  - If `schema_version` is absent or `1`, validates as v1 and upgrades to canonical v2 (`schema_version=2`, `money={"amount_minor": amount_cents, "currency": "USD"}`, `tags=[]`, `metadata={}`).
  - Any other `schema_version` raises `SchemaValidationError`.
- `downgrade_v2_to_v1(record: dict) -> dict`:
  - Validates v2; if `money["currency"] != "USD"`, raises `SchemaMigrationError`.
  - Otherwise returns flat v1 dict `{"id": ..., "user": ..., "amount_cents": money["amount_minor"], "created_at": ...}`.

### 2. `ingest.py`
- `ingest_event(store: EventStore, raw: dict) -> dict`:
  - Transparently accepts v1 or v2 payloads via `migrate_v1_to_v2`, persists canonical v2 into `store`, returns deep copy of canonical v2 record.
- `ingest_batch(store: EventStore, raws: Iterable[dict]) -> list[dict]`:
  - **Atomic**: validates and migrates ALL inputs before inserting ANY into `store`. If any record fails validation, `store` must remain completely unchanged.

### 3. `store.py`
- `EventStore`:
  - Stores ONLY canonical v2 records internally (never raw v1 dicts).
  - `put(record: dict) -> None`: upgrades/validates via `migrate_v1_to_v2` so legacy callers passing v1 dicts continue working; stores deep copy.
  - `get(event_id: str, *, as_v1: bool = False) -> dict | None`: returns deep copy (or downgraded v1 dict if `as_v1=True`).
  - `all_records(*, as_v1: bool = False) -> list[dict]`: returns deep copies in insertion order (downgraded if `as_v1=True`).
  - `export_jsonl() -> str`: exports canonical v2 JSONL lines (`sort_keys=True`).
  - `import_jsonl(text: str) -> int`: parses mixed v1 and v2 JSONL lines (ignoring blank lines), validates/upgrades ALL lines atomically before writing to store, returns number of records imported.

### 4. `query.py`
- `total_by_user(store: EventStore, *, currency: str = "USD") -> dict[str, int]`:
  - Backward-compatible v1 signature `total_by_user(store)` sums `"USD"` `money["amount_minor"]` per user (omitting users with zero records in that currency); accepts optional `currency` (case-insensitive).
- `totals_by_user_and_currency(store: EventStore) -> dict[str, dict[str, int]]`:
  - Nested `{user: {currency: total_minor}}` sorted by user and currency.
- `filter_events(store: EventStore, user: str | None = None, *, currency: str | None = None, tag: str | None = None, as_v1: bool = False) -> list[dict]`:
  - Preserves legacy `filter_events(store, user="alice")` call pattern; adds optional `currency`, `tag`, and `as_v1` filters.

## Non-Goals
- Do not break existing v1 function names or positional argument compatibility (`filter_events(store, "alice")`, `total_by_user(store)`).
- Stdlib only.

## Starter Files
- `schemas.py`
- `ingest.py`
- `store.py`
- `query.py`
"""

_E2_05_STARTER = {
    "schemas.py": '''"""Legacy v1 event schema definitions (pre-refactor)."""
from __future__ import annotations


class SchemaValidationError(ValueError):
    pass


def validate_v1(record: dict) -> dict:
    for key in ("id", "user", "amount_cents", "created_at"):
        if key not in record:
            raise SchemaValidationError(f"missing {key}")
    if isinstance(record["amount_cents"], bool) or not isinstance(record["amount_cents"], int):
        raise SchemaValidationError("amount_cents must be int")
    return {
        "id": str(record["id"]),
        "user": str(record["user"]),
        "amount_cents": record["amount_cents"],
        "created_at": str(record["created_at"]),
    }
''',
    "ingest.py": '''"""Legacy v1 event ingestion (pre-refactor)."""
from __future__ import annotations

from typing import Iterable

from schemas import validate_v1
from store import EventStore


def ingest_event(store: EventStore, raw: dict) -> dict:
    clean = validate_v1(raw)
    store.put(clean)
    return dict(clean)


def ingest_batch(store: EventStore, raws: Iterable[dict]) -> list[dict]:
    out = []
    for raw in raws:
        out.append(ingest_event(store, raw))
    return out
''',
    "store.py": '''"""Legacy v1 in-memory event store (pre-refactor)."""
from __future__ import annotations

import json


class EventStore:
    def __init__(self) -> None:
        self._records: dict[str, dict] = {}

    def put(self, record: dict) -> None:
        self._records[record["id"]] = dict(record)

    def get(self, event_id: str) -> dict | None:
        rec = self._records.get(event_id)
        return dict(rec) if rec is not None else None

    def all_records(self) -> list[dict]:
        return [dict(r) for r in self._records.values()]

    def export_jsonl(self) -> str:
        return "\\n".join(json.dumps(r, sort_keys=True) for r in self._records.values())

    def import_jsonl(self, text: str) -> int:
        count = 0
        for line in text.splitlines():
            if not line.strip():
                continue
            self.put(json.loads(line))
            count += 1
        return count
''',
    "query.py": '''"""Legacy v1 query helpers tightly coupled to flat amount_cents (pre-refactor)."""
from __future__ import annotations

from collections import defaultdict

from store import EventStore


def total_by_user(store: EventStore) -> dict[str, int]:
    totals: dict[str, int] = defaultdict(int)
    for rec in store.all_records():
        totals[rec["user"]] += rec["amount_cents"]
    return dict(totals)


def filter_events(store: EventStore, user: str | None = None) -> list[dict]:
    res = []
    for rec in store.all_records():
        if user is not None and rec["user"] != user:
            continue
        res.append(rec)
    return res
''',
}

_E2_05_REFERENCE = {
    "schemas.py": '''"""Versioned billing event schemas (v1/v2) and migrations."""
from __future__ import annotations

import copy

CURRENT_SCHEMA_VERSION = 2


class SchemaValidationError(ValueError):
    pass


class SchemaMigrationError(ValueError):
    pass


def _require_nonempty_str(val: object, field: str) -> str:
    if not isinstance(val, str) or not val.strip():
        raise SchemaValidationError(f"{field} must be a non-empty string")
    return val.strip()


def _require_int(val: object, field: str) -> int:
    if isinstance(val, bool) or not isinstance(val, int):
        raise SchemaValidationError(f"{field} must be an int")
    return val


def _normalize_currency(val: object) -> str:
    if not isinstance(val, str):
        raise SchemaValidationError("currency must be a string")
    norm = val.strip().upper()
    if len(norm) != 3 or not norm.isascii() or not norm.isalpha():
        raise SchemaValidationError(f"invalid currency: {val!r}")
    return norm


def validate_v1(record: dict) -> dict:
    if not isinstance(record, dict):
        raise SchemaValidationError("record must be a dict")
    sv = record.get("schema_version")
    if sv is not None and sv != 1:
        raise SchemaValidationError(f"expected schema_version 1, got {sv!r}")
    return {
        "id": _require_nonempty_str(record.get("id"), "id"),
        "user": _require_nonempty_str(record.get("user"), "user"),
        "amount_cents": _require_int(record.get("amount_cents"), "amount_cents"),
        "created_at": _require_nonempty_str(record.get("created_at"), "created_at"),
    }


def validate_v2(record: dict) -> dict:
    if not isinstance(record, dict):
        raise SchemaValidationError("record must be a dict")
    if record.get("schema_version") != CURRENT_SCHEMA_VERSION:
        raise SchemaValidationError(f"expected schema_version {CURRENT_SCHEMA_VERSION}")
    money = record.get("money")
    if not isinstance(money, dict):
        raise SchemaValidationError("money must be a dict")
    amount_minor = _require_int(money.get("amount_minor"), "money.amount_minor")
    currency = _normalize_currency(money.get("currency"))

    raw_tags = record.get("tags", [])
    if isinstance(raw_tags, (str, bytes)) or not hasattr(raw_tags, "__iter__"):
        raise SchemaValidationError("tags must be an iterable of strings")
    norm_tags = sorted({_require_nonempty_str(t, "tag") for t in raw_tags})

    raw_meta = record.get("metadata", {})
    if not isinstance(raw_meta, dict):
        raise SchemaValidationError("metadata must be a dict")
    norm_meta: dict[str, str] = {}
    for k, v in raw_meta.items():
        if not isinstance(k, str) or not isinstance(v, str):
            raise SchemaValidationError("metadata keys and values must be strings")
        norm_meta[k] = v

    return {
        "schema_version": CURRENT_SCHEMA_VERSION,
        "id": _require_nonempty_str(record.get("id"), "id"),
        "user": _require_nonempty_str(record.get("user"), "user"),
        "created_at": _require_nonempty_str(record.get("created_at"), "created_at"),
        "money": {"amount_minor": amount_minor, "currency": currency},
        "tags": norm_tags,
        "metadata": dict(sorted(norm_meta.items())),
    }


def migrate_v1_to_v2(record: dict) -> dict:
    if not isinstance(record, dict):
        raise SchemaValidationError("record must be a dict")
    sv = record.get("schema_version")
    if sv == CURRENT_SCHEMA_VERSION:
        return copy.deepcopy(validate_v2(record))
    if sv is None or sv == 1:
        v1 = validate_v1(record)
        return validate_v2(
            {
                "schema_version": CURRENT_SCHEMA_VERSION,
                "id": v1["id"],
                "user": v1["user"],
                "created_at": v1["created_at"],
                "money": {"amount_minor": v1["amount_cents"], "currency": "USD"},
                "tags": [],
                "metadata": {},
            }
        )
    raise SchemaValidationError(f"unsupported schema_version: {sv!r}")


def downgrade_v2_to_v1(record: dict) -> dict:
    v2 = validate_v2(record)
    if v2["money"]["currency"] != "USD":
        raise SchemaMigrationError(
            f"cannot downgrade non-USD currency {v2['money']['currency']!r} to v1"
        )
    return {
        "id": v2["id"],
        "user": v2["user"],
        "amount_cents": v2["money"]["amount_minor"],
        "created_at": v2["created_at"],
    }
''',
    "ingest.py": '''"""Version-aware event ingestion with atomic batch validation."""
from __future__ import annotations

import copy
from typing import Iterable

from schemas import migrate_v1_to_v2
from store import EventStore


def ingest_event(store: EventStore, raw: dict) -> dict:
    canonical = migrate_v1_to_v2(raw)
    store.put(canonical)
    return copy.deepcopy(canonical)


def ingest_batch(store: EventStore, raws: Iterable[dict]) -> list[dict]:
    staged = [migrate_v1_to_v2(raw) for raw in raws]
    for rec in staged:
        store.put(rec)
    return [copy.deepcopy(rec) for rec in staged]
''',
    "store.py": '''"""Canonical v2 in-memory event store with mixed-version JSONL import."""
from __future__ import annotations

import copy
import json

from schemas import SchemaValidationError, downgrade_v2_to_v1, migrate_v1_to_v2


class EventStore:
    def __init__(self) -> None:
        self._records: dict[str, dict] = {}

    def put(self, record: dict) -> None:
        canonical = migrate_v1_to_v2(record)
        self._records[canonical["id"]] = copy.deepcopy(canonical)

    def get(self, event_id: str, *, as_v1: bool = False) -> dict | None:
        rec = self._records.get(event_id)
        if rec is None:
            return None
        if as_v1:
            return downgrade_v2_to_v1(rec)
        return copy.deepcopy(rec)

    def all_records(self, *, as_v1: bool = False) -> list[dict]:
        if as_v1:
            return [downgrade_v2_to_v1(r) for r in self._records.values()]
        return [copy.deepcopy(r) for r in self._records.values()]

    def export_jsonl(self) -> str:
        return "\\n".join(json.dumps(r, sort_keys=True) for r in self._records.values())

    def import_jsonl(self, text: str) -> int:
        staged: list[dict] = []
        for idx, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                obj = json.loads(stripped)
            except json.JSONDecodeError as exc:
                raise SchemaValidationError(f"line {idx}: invalid JSON") from exc
            staged.append(migrate_v1_to_v2(obj))
        for rec in staged:
            self._records[rec["id"]] = copy.deepcopy(rec)
        return len(staged)
''',
    "query.py": '''"""Multi-currency and backward-compatible v1/v2 event queries."""
from __future__ import annotations

from collections import defaultdict

from schemas import downgrade_v2_to_v1
from store import EventStore


def total_by_user(store: EventStore, *, currency: str = "USD") -> dict[str, int]:
    target_ccy = currency.strip().upper()
    totals: dict[str, int] = defaultdict(int)
    for rec in store.all_records():
        if rec["money"]["currency"] == target_ccy:
            totals[rec["user"]] += rec["money"]["amount_minor"]
    return dict(totals)


def totals_by_user_and_currency(store: EventStore) -> dict[str, dict[str, int]]:
    totals: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for rec in store.all_records():
        totals[rec["user"]][rec["money"]["currency"]] += rec["money"]["amount_minor"]
    return {user: dict(sorted(ccys.items())) for user, ccys in sorted(totals.items())}


def filter_events(
    store: EventStore,
    user: str | None = None,
    *,
    currency: str | None = None,
    tag: str | None = None,
    as_v1: bool = False,
) -> list[dict]:
    norm_ccy = currency.strip().upper() if currency is not None else None
    norm_tag = tag.strip() if tag is not None else None
    out: list[dict] = []
    for rec in store.all_records():
        if user is not None and rec["user"] != user:
            continue
        if norm_ccy is not None and rec["money"]["currency"] != norm_ccy:
            continue
        if norm_tag is not None and norm_tag not in rec["tags"]:
            continue
        out.append(downgrade_v2_to_v1(rec) if as_v1 else rec)
    return out
''',
}

_E2_05_VISIBLE_TESTS = '''from ingest import ingest_event
from query import filter_events, total_by_user
from store import EventStore


def test_v1_backward_compat_and_v2_ingest():
    store = EventStore()
    ingest_event(store, {"id": "e1", "user": "alice", "amount_cents": 500, "created_at": "2026-12-01T00:00:00Z"})
    ingest_event(
        store,
        {
            "schema_version": 2,
            "id": "e2",
            "user": "alice",
            "created_at": "2026-12-02T00:00:00Z",
            "money": {"amount_minor": 300, "currency": "usd"},
            "tags": ["renewal", "vip"],
        },
    )
    assert total_by_user(store) == {"alice": 800}
    assert len(filter_events(store, "alice")) == 2
'''

_E2_05_SEALED_TESTS = '''import json
import pytest

from ingest import ingest_batch, ingest_event
from query import filter_events, total_by_user, totals_by_user_and_currency
from schemas import (
    CURRENT_SCHEMA_VERSION,
    SchemaMigrationError,
    SchemaValidationError,
    downgrade_v2_to_v1,
    migrate_v1_to_v2,
)
from store import EventStore


def test_mixed_v1_v2_jsonl_import_and_atomic_rollback():
    store = EventStore()
    mixed_jsonl = "\\n".join(
        [
            json.dumps({"id": "e1", "user": "alice", "amount_cents": 1000, "created_at": "2026-12-01T00:00:00Z"}),
            json.dumps(
                {
                    "schema_version": 2,
                    "id": "e2",
                    "user": "alice",
                    "created_at": "2026-12-01T01:00:00Z",
                    "money": {"amount_minor": 2500, "currency": "eur"},
                    "tags": ["b", "a", "a"],
                    "metadata": {"region": "eu"},
                }
            ),
            json.dumps({"schema_version": 1, "id": "e3", "user": "bob", "amount_cents": 400, "created_at": "2026-12-01T02:00:00Z"}),
        ]
    )
    assert store.import_jsonl(mixed_jsonl) == 3

    e1 = store.get("e1")
    assert e1 is not None
    assert e1["schema_version"] == CURRENT_SCHEMA_VERSION
    assert e1["money"] == {"amount_minor": 1000, "currency": "USD"}
    assert e1["tags"] == []

    e2 = store.get("e2")
    assert e2 is not None
    assert e2["money"] == {"amount_minor": 2500, "currency": "EUR"}
    assert e2["tags"] == ["a", "b"]

    # Downgrade USD works; non-USD raises SchemaMigrationError
    assert store.get("e1", as_v1=True) == {
        "id": "e1",
        "user": "alice",
        "amount_cents": 1000,
        "created_at": "2026-12-01T00:00:00Z",
    }
    with pytest.raises(SchemaMigrationError):
        store.get("e2", as_v1=True)
    with pytest.raises(SchemaMigrationError):
        downgrade_v2_to_v1(e2)

    # Atomic batch failure leaves store untouched
    with pytest.raises(SchemaValidationError):
        ingest_batch(
            store,
            [
                {"id": "e4", "user": "carol", "amount_cents": 100, "created_at": "2026-12-02T00:00:00Z"},
                {"schema_version": 99, "id": "e5", "user": "carol", "created_at": "2026-12-02T00:00:00Z"},
            ],
        )
    assert store.get("e4") is None

    # Atomic JSONL import failure leaves store untouched
    bad_jsonl = (
        json.dumps({"id": "e6", "user": "dan", "amount_cents": 50, "created_at": "2026-12-02T00:00:00Z"})
        + "\\n{not json"
    )
    with pytest.raises(SchemaValidationError):
        store.import_jsonl(bad_jsonl)
    assert store.get("e6") is None


def test_queries_currency_tags_and_defensive_copies():
    store = EventStore()
    store.put({"id": "legacy-put", "user": "alice", "amount_cents": 200, "created_at": "2026-12-01T00:00:00Z"})
    ingest_event(
        store,
        {
            "schema_version": 2,
            "id": "eu-1",
            "user": "alice",
            "created_at": "2026-12-01T01:00:00Z",
            "money": {"amount_minor": 900, "currency": "EUR"},
            "tags": ["enterprise"],
        },
    )
    ingest_event(
        store,
        {
            "schema_version": 2,
            "id": "eu-2",
            "user": "bob",
            "created_at": "2026-12-01T02:00:00Z",
            "money": {"amount_minor": 600, "currency": "EUR"},
            "tags": ["enterprise", "annual"],
        },
    )

    assert total_by_user(store) == {"alice": 200}
    assert total_by_user(store, currency="eur") == {"alice": 900, "bob": 600}
    assert totals_by_user_and_currency(store) == {
        "alice": {"EUR": 900, "USD": 200},
        "bob": {"EUR": 600},
    }
    assert [r["id"] for r in filter_events(store, tag="enterprise")] == ["eu-1", "eu-2"]
    assert [r["id"] for r in filter_events(store, user="alice", currency="USD", as_v1=True)] == ["legacy-put"]
    assert filter_events(store, user="alice", currency="USD", as_v1=True)[0]["amount_cents"] == 200

    # Defensive copy check
    rec = store.get("eu-1")
    assert rec is not None
    rec["money"]["amount_minor"] = 999999
    rec["tags"].append("hacked")
    fresh = store.get("eu-1")
    assert fresh is not None
    assert fresh["money"]["amount_minor"] == 900
    assert fresh["tags"] == ["enterprise"]

    # Export is canonical v2 JSONL
    exported_lines = [json.loads(l) for l in store.export_jsonl().splitlines()]
    assert all(obj["schema_version"] == 2 for obj in exported_lines)
    assert migrate_v1_to_v2({"id": "x", "user": "u", "amount_cents": 1, "created_at": "t"})["schema_version"] == 2
'''


# =============================================================================
# E2-06: Splitting Monolithic Order State Machine into Event-Sourced Modules
# =============================================================================

_E2_06_CONTRACT = """\
# Parent Order E2-06: Splitting Monolithic Order State Machine into Event-Sourced Modules

## Goal
Refactor the 4 tightly coupled order-processing modules (`transitions.py`,
`inventory.py`, `projections.py`, `state.py`) so that state transitions emit
immutable `DomainEvent`s, `InventoryLedger` reacts strictly via `on_event`, and
`OrderProjection` derives read models strictly from the event stream (NEVER
accessing private `manager._orders`), while keeping the public `OrderManager`
and projection helper APIs backward-compatible.

## Modules & Cross-Module Contracts

### 1. `transitions.py`
- `InvalidTransitionError(ValueError)`
- `ALLOWED_TRANSITIONS: dict[str, frozenset[str]]`:
  - `"CREATED": frozenset({"PAID", "CANCELLED"})`
  - `"PAID": frozenset({"SHIPPED", "CANCELLED", "REFUNDED"})`
  - `"SHIPPED": frozenset({"REFUNDED"})`
  - `"CANCELLED": frozenset()`
  - `"REFUNDED": frozenset()`
- `OrderSnapshot(order_id: str, customer_id: str, sku: str, qty: int, unit_price_cents: int, state: str)` (frozen dataclass) with `to_dict() -> dict`.
- `DomainEvent(seq: int, order_id: str, event_type: str, from_state: str | None, to_state: str, payload: dict[str, Any], timestamp: int)` (frozen dataclass).
- `TransitionGuard`:
  - `validate(current_state: str, new_state: str) -> None` (raises `InvalidTransitionError` if invalid).
  - `create_event(seq: int, snapshot: OrderSnapshot, *, timestamp: int = 0) -> DomainEvent` (`event_type="ORDER_CREATED"`, `from_state=None`, `to_state="CREATED"`, `payload={"customer_id": ..., "sku": ..., "qty": ..., "unit_price_cents": ...}`).
  - `transition(seq: int, snapshot: OrderSnapshot, new_state: str, *, reason: str = "", timestamp: int = 0) -> tuple[OrderSnapshot, DomainEvent]` (validates transition, returns updated `OrderSnapshot` and `DomainEvent(event_type=f"ORDER_{new_state}", from_state=snapshot.state, to_state=new_state, payload={"customer_id": ..., "sku": ..., "qty": ..., "unit_price_cents": ..., "reason": reason}, timestamp=timestamp)`).

### 2. `inventory.py`
- `InsufficientStockError(ValueError)`
- `InventoryLedger`:
  - `add_stock(sku: str, qty: int) -> None` (`qty > 0` else `ValueError`).
  - `available(sku: str) -> int` (`on_hand - reserved`).
  - `reserved(sku: str) -> int`
  - `committed(sku: str) -> int`
  - `on_event(event: DomainEvent) -> None`:
    - `"ORDER_CREATED"`: requires `available(sku) >= qty` else raises `InsufficientStockError` (no mutation); adds `qty` to `reserved`.
    - `"ORDER_CANCELLED"`: subtracts `qty` from `reserved` (restoring available).
    - `"ORDER_SHIPPED"`: subtracts `qty` from `reserved`, subtracts `qty` from `on_hand`, adds `qty` to `committed`.
    - `"ORDER_REFUNDED"`: if `event.from_state == "PAID"`, subtracts `qty` from `reserved`; if `event.from_state == "SHIPPED"`, subtracts `qty` from `committed` and adds `qty` back to `on_hand`.
    - `"ORDER_PAID"`: no-op.

### 3. `projections.py`
- `OrderProjection`:
  - Pure event-sourced read model; NEVER inspects `OrderManager._orders`.
  - `apply_event(event: DomainEvent) -> None`
  - `rebuild(events: Sequence[DomainEvent]) -> None` (clears state and replays `events`, producing identical views to incremental application).
  - `revenue_summary() -> dict[str, int]`:
    - `gross_paid_cents`: sum of `qty * unit_price_cents` for all `ORDER_PAID` events.
    - `refunded_cents`: sum of `qty * unit_price_cents` for all `ORDER_REFUNDED` events + `ORDER_CANCELLED` events where `from_state == "PAID"`.
    - `net_revenue_cents`: `gross_paid_cents - refunded_cents`.
  - `open_orders_by_customer() -> dict[str, list[str]]`:
    - Maps `customer_id` -> sorted list of `order_id`s currently in `"CREATED"` or `"PAID"` state (omitting customers with no open orders).
- Backward-compatible module functions:
  - `revenue_summary(manager) -> dict[str, int]` (delegates strictly to `manager.projection.revenue_summary()`).
  - `open_orders_by_customer(manager) -> dict[str, list[str]]` (delegates strictly to `manager.projection.open_orders_by_customer()`).

### 4. `state.py`
- `OrderManager(inventory: InventoryLedger, guard: TransitionGuard | None = None, projection: OrderProjection | None = None)`:
  - Exposes `self.inventory`, `self.guard`, `self.projection`, property `events -> list[DomainEvent]` (shallow copy), and `get_events(order_id: str) -> list[DomainEvent]`.
  - Must NOT store a mutable `_orders` attribute (decoupled snapshot + event log architecture).
  - Atomic mutations: if `guard` or `inventory.on_event` raises, NO snapshot, event log, inventory, or projection state may change!
  - Preserves backward-compatible methods:
    - `create_order(order_id: str, customer_id: str, sku: str, qty: int, unit_price_cents: int, *, timestamp: int = 0) -> dict` (rejects duplicate `order_id`, `qty <= 0`, `unit_price_cents < 0` with `ValueError`).
    - `transition(order_id: str, new_state: str, *, reason: str = "", timestamp: int = 0) -> dict` (raises `KeyError` if unknown `order_id`).
    - `get_order(order_id: str) -> dict | None`
    - `list_orders(state: str | None = None) -> list[dict]`

## Non-Goals
- Stdlib only; no async/threads.

## Starter Files
- `transitions.py`
- `inventory.py`
- `projections.py`
- `state.py`
"""

_E2_06_STARTER = {
    "transitions.py": '''"""Legacy flat transition map (pre-refactor)."""
from __future__ import annotations


class InvalidTransitionError(ValueError):
    pass


ALLOWED_TRANSITIONS = {
    "CREATED": frozenset({"PAID", "CANCELLED"}),
    "PAID": frozenset({"SHIPPED", "CANCELLED", "REFUNDED"}),
    "SHIPPED": frozenset({"REFUNDED"}),
    "CANCELLED": frozenset(),
    "REFUNDED": frozenset(),
}
''',
    "inventory.py": '''"""Legacy inventory directly mutated by OrderManager (pre-refactor)."""
from __future__ import annotations

from collections import defaultdict


class InsufficientStockError(ValueError):
    pass


class InventoryLedger:
    def __init__(self) -> None:
        self._on_hand: dict[str, int] = defaultdict(int)
        self._reserved: dict[str, int] = defaultdict(int)
        self._committed: dict[str, int] = defaultdict(int)

    def add_stock(self, sku: str, qty: int) -> None:
        self._on_hand[sku] += qty

    def available(self, sku: str) -> int:
        return self._on_hand[sku] - self._reserved[sku]

    def reserved(self, sku: str) -> int:
        return self._reserved[sku]

    def committed(self, sku: str) -> int:
        return self._committed[sku]
''',
    "projections.py": '''"""Legacy projections tightly coupled to OrderManager._orders (pre-refactor)."""
from __future__ import annotations

from collections import defaultdict


def revenue_summary(manager) -> dict[str, int]:
    gross = 0
    refunded = 0
    for order in manager._orders.values():
        amt = order["qty"] * order["unit_price_cents"]
        if order["state"] in ("PAID", "SHIPPED", "REFUNDED"):
            gross += amt
        if order["state"] == "REFUNDED":
            refunded += amt
    return {
        "gross_paid_cents": gross,
        "refunded_cents": refunded,
        "net_revenue_cents": gross - refunded,
    }


def open_orders_by_customer(manager) -> dict[str, list[str]]:
    res: dict[str, list[str]] = defaultdict(list)
    for oid, order in manager._orders.items():
        if order["state"] in ("CREATED", "PAID"):
            res[order["customer_id"]].append(oid)
    return {c: sorted(ids) for c, ids in res.items()}
''',
    "state.py": '''"""Legacy monolithic OrderManager with mutable _orders dict (pre-refactor)."""
from __future__ import annotations

from inventory import InsufficientStockError, InventoryLedger
from transitions import ALLOWED_TRANSITIONS, InvalidTransitionError


class OrderManager:
    def __init__(self, inventory: InventoryLedger) -> None:
        self.inventory = inventory
        self._orders: dict[str, dict] = {}

    def create_order(self, order_id: str, customer_id: str, sku: str, qty: int, unit_price_cents: int) -> dict:
        if order_id in self._orders:
            raise ValueError("duplicate order_id")
        if self.inventory.available(sku) < qty:
            raise InsufficientStockError("not enough stock")
        self.inventory._reserved[sku] += qty
        order = {
            "order_id": order_id,
            "customer_id": customer_id,
            "sku": sku,
            "qty": qty,
            "unit_price_cents": unit_price_cents,
            "state": "CREATED",
        }
        self._orders[order_id] = order
        return dict(order)

    def transition(self, order_id: str, new_state: str) -> dict:
        if order_id not in self._orders:
            raise KeyError(order_id)
        order = self._orders[order_id]
        cur = order["state"]
        if new_state not in ALLOWED_TRANSITIONS.get(cur, frozenset()):
            raise InvalidTransitionError(f"{cur} -> {new_state}")
        if new_state == "CANCELLED":
            self.inventory._reserved[order["sku"]] -= order["qty"]
        elif new_state == "SHIPPED":
            self.inventory._reserved[order["sku"]] -= order["qty"]
            self.inventory._on_hand[order["sku"]] -= order["qty"]
            self.inventory._committed[order["sku"]] += order["qty"]
        order["state"] = new_state
        return dict(order)

    def get_order(self, order_id: str) -> dict | None:
        rec = self._orders.get(order_id)
        return dict(rec) if rec is not None else None

    def list_orders(self, state: str | None = None) -> list[dict]:
        return [dict(o) for o in self._orders.values() if state is None or o["state"] == state]
''',
}

_E2_06_REFERENCE = {
    "transitions.py": '''"""Immutable domain events and transition guard for order lifecycle."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


class InvalidTransitionError(ValueError):
    pass


ALLOWED_TRANSITIONS: dict[str, frozenset[str]] = {
    "CREATED": frozenset({"PAID", "CANCELLED"}),
    "PAID": frozenset({"SHIPPED", "CANCELLED", "REFUNDED"}),
    "SHIPPED": frozenset({"REFUNDED"}),
    "CANCELLED": frozenset(),
    "REFUNDED": frozenset(),
}


@dataclass(frozen=True)
class OrderSnapshot:
    order_id: str
    customer_id: str
    sku: str
    qty: int
    unit_price_cents: int
    state: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "sku": self.sku,
            "qty": self.qty,
            "unit_price_cents": self.unit_price_cents,
            "state": self.state,
        }


@dataclass(frozen=True)
class DomainEvent:
    seq: int
    order_id: str
    event_type: str
    from_state: str | None
    to_state: str
    payload: dict[str, Any]
    timestamp: int = 0


class TransitionGuard:
    def validate(self, current_state: str, new_state: str) -> None:
        allowed = ALLOWED_TRANSITIONS.get(current_state, frozenset())
        if new_state not in allowed:
            raise InvalidTransitionError(f"cannot transition {current_state} -> {new_state}")

    def create_event(self, seq: int, snapshot: OrderSnapshot, *, timestamp: int = 0) -> DomainEvent:
        return DomainEvent(
            seq=seq,
            order_id=snapshot.order_id,
            event_type="ORDER_CREATED",
            from_state=None,
            to_state="CREATED",
            payload={
                "customer_id": snapshot.customer_id,
                "sku": snapshot.sku,
                "qty": snapshot.qty,
                "unit_price_cents": snapshot.unit_price_cents,
            },
            timestamp=timestamp,
        )

    def transition(
        self,
        seq: int,
        snapshot: OrderSnapshot,
        new_state: str,
        *,
        reason: str = "",
        timestamp: int = 0,
    ) -> tuple[OrderSnapshot, DomainEvent]:
        self.validate(snapshot.state, new_state)
        next_snap = OrderSnapshot(
            order_id=snapshot.order_id,
            customer_id=snapshot.customer_id,
            sku=snapshot.sku,
            qty=snapshot.qty,
            unit_price_cents=snapshot.unit_price_cents,
            state=new_state,
        )
        event = DomainEvent(
            seq=seq,
            order_id=snapshot.order_id,
            event_type=f"ORDER_{new_state}",
            from_state=snapshot.state,
            to_state=new_state,
            payload={
                "customer_id": snapshot.customer_id,
                "sku": snapshot.sku,
                "qty": snapshot.qty,
                "unit_price_cents": snapshot.unit_price_cents,
                "reason": reason,
            },
            timestamp=timestamp,
        )
        return next_snap, event
''',
    "inventory.py": '''"""Event-driven inventory ledger."""
from __future__ import annotations

from collections import defaultdict

from transitions import DomainEvent


class InsufficientStockError(ValueError):
    pass


class InventoryLedger:
    def __init__(self) -> None:
        self._on_hand: dict[str, int] = defaultdict(int)
        self._reserved: dict[str, int] = defaultdict(int)
        self._committed: dict[str, int] = defaultdict(int)

    def add_stock(self, sku: str, qty: int) -> None:
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError("qty must be a positive int")
        self._on_hand[sku] += qty

    def available(self, sku: str) -> int:
        return self._on_hand[sku] - self._reserved[sku]

    def reserved(self, sku: str) -> int:
        return self._reserved[sku]

    def committed(self, sku: str) -> int:
        return self._committed[sku]

    def on_event(self, event: DomainEvent) -> None:
        sku = event.payload["sku"]
        qty = event.payload["qty"]
        etype = event.event_type
        if etype == "ORDER_CREATED":
            if self.available(sku) < qty:
                raise InsufficientStockError(f"insufficient stock for {sku}: need {qty}, have {self.available(sku)}")
            self._reserved[sku] += qty
        elif etype == "ORDER_CANCELLED":
            self._reserved[sku] -= qty
        elif etype == "ORDER_SHIPPED":
            self._reserved[sku] -= qty
            self._on_hand[sku] -= qty
            self._committed[sku] += qty
        elif etype == "ORDER_REFUNDED":
            if event.from_state == "PAID":
                self._reserved[sku] -= qty
            elif event.from_state == "SHIPPED":
                self._committed[sku] -= qty
                self._on_hand[sku] += qty
        elif etype == "ORDER_PAID":
            return
''',
    "projections.py": '''"""Pure event-sourced order read projections with backward-compatible wrappers."""
from __future__ import annotations

from collections import defaultdict
from typing import Sequence

from transitions import DomainEvent


class OrderProjection:
    def __init__(self) -> None:
        self._gross_paid_cents: int = 0
        self._refunded_cents: int = 0
        self._order_customer: dict[str, str] = {}
        self._order_state: dict[str, str] = {}

    def apply_event(self, event: DomainEvent) -> None:
        oid = event.order_id
        amount = event.payload["qty"] * event.payload["unit_price_cents"]
        if event.event_type == "ORDER_CREATED":
            self._order_customer[oid] = event.payload["customer_id"]
            self._order_state[oid] = "CREATED"
        elif event.event_type == "ORDER_PAID":
            self._order_state[oid] = "PAID"
            self._gross_paid_cents += amount
        elif event.event_type == "ORDER_SHIPPED":
            self._order_state[oid] = "SHIPPED"
        elif event.event_type == "ORDER_CANCELLED":
            self._order_state[oid] = "CANCELLED"
            if event.from_state == "PAID":
                self._refunded_cents += amount
        elif event.event_type == "ORDER_REFUNDED":
            self._order_state[oid] = "REFUNDED"
            self._refunded_cents += amount

    def rebuild(self, events: Sequence[DomainEvent]) -> None:
        self._gross_paid_cents = 0
        self._refunded_cents = 0
        self._order_customer.clear()
        self._order_state.clear()
        for ev in events:
            self.apply_event(ev)

    def revenue_summary(self) -> dict[str, int]:
        return {
            "gross_paid_cents": self._gross_paid_cents,
            "refunded_cents": self._refunded_cents,
            "net_revenue_cents": self._gross_paid_cents - self._refunded_cents,
        }

    def open_orders_by_customer(self) -> dict[str, list[str]]:
        grouped: dict[str, list[str]] = defaultdict(list)
        for oid, st in self._order_state.items():
            if st in ("CREATED", "PAID"):
                grouped[self._order_customer[oid]].append(oid)
        return {cust: sorted(oids) for cust, oids in sorted(grouped.items())}


def revenue_summary(manager) -> dict[str, int]:
    return manager.projection.revenue_summary()


def open_orders_by_customer(manager) -> dict[str, list[str]]:
    return manager.projection.open_orders_by_customer()
''',
    "state.py": '''"""Event-sourced OrderManager coordinating guard, inventory, and projections."""
from __future__ import annotations

from inventory import InventoryLedger
from projections import OrderProjection
from transitions import DomainEvent, OrderSnapshot, TransitionGuard


class OrderManager:
    def __init__(
        self,
        inventory: InventoryLedger,
        guard: TransitionGuard | None = None,
        projection: OrderProjection | None = None,
    ) -> None:
        self.inventory = inventory
        self.guard = guard if guard is not None else TransitionGuard()
        self.projection = projection if projection is not None else OrderProjection()
        self._snapshots: dict[str, OrderSnapshot] = {}
        self._event_log: list[DomainEvent] = []

    @property
    def events(self) -> list[DomainEvent]:
        return list(self._event_log)

    def get_events(self, order_id: str) -> list[DomainEvent]:
        return [ev for ev in self._event_log if ev.order_id == order_id]

    def create_order(
        self,
        order_id: str,
        customer_id: str,
        sku: str,
        qty: int,
        unit_price_cents: int,
        *,
        timestamp: int = 0,
    ) -> dict:
        if order_id in self._snapshots:
            raise ValueError(f"duplicate order_id: {order_id!r}")
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError("qty must be a positive int")
        if isinstance(unit_price_cents, bool) or not isinstance(unit_price_cents, int) or unit_price_cents < 0:
            raise ValueError("unit_price_cents must be >= 0")

        snap = OrderSnapshot(
            order_id=order_id,
            customer_id=customer_id,
            sku=sku,
            qty=qty,
            unit_price_cents=unit_price_cents,
            state="CREATED",
        )
        event = self.guard.create_event(len(self._event_log), snap, timestamp=timestamp)
        # Apply inventory first so InsufficientStockError aborts before state/log/projection change
        self.inventory.on_event(event)
        self._snapshots[order_id] = snap
        self._event_log.append(event)
        self.projection.apply_event(event)
        return snap.to_dict()

    def transition(
        self,
        order_id: str,
        new_state: str,
        *,
        reason: str = "",
        timestamp: int = 0,
    ) -> dict:
        if order_id not in self._snapshots:
            raise KeyError(order_id)
        cur = self._snapshots[order_id]
        next_snap, event = self.guard.transition(
            len(self._event_log), cur, new_state, reason=reason, timestamp=timestamp
        )
        self.inventory.on_event(event)
        self._snapshots[order_id] = next_snap
        self._event_log.append(event)
        self.projection.apply_event(event)
        return next_snap.to_dict()

    def get_order(self, order_id: str) -> dict | None:
        snap = self._snapshots.get(order_id)
        return snap.to_dict() if snap is not None else None

    def list_orders(self, state: str | None = None) -> list[dict]:
        return [
            snap.to_dict()
            for snap in self._snapshots.values()
            if state is None or snap.state == state
        ]
''',
}

_E2_06_VISIBLE_TESTS = '''from inventory import InventoryLedger
from projections import open_orders_by_customer, revenue_summary
from state import OrderManager


def test_basic_order_lifecycle_and_projection():
    inv = InventoryLedger()
    inv.add_stock("SKU-1", 10)
    mgr = OrderManager(inv)
    o = mgr.create_order("o1", "c1", "SKU-1", 3, 1000)
    assert o["state"] == "CREATED"
    assert inv.available("SKU-1") == 7
    mgr.transition("o1", "PAID")
    assert revenue_summary(mgr)["net_revenue_cents"] == 3000
    assert open_orders_by_customer(mgr) == {"c1": ["o1"]}
'''

_E2_06_SEALED_TESTS = '''import pytest

from inventory import InsufficientStockError, InventoryLedger
from projections import OrderProjection, open_orders_by_customer, revenue_summary
from state import OrderManager
from transitions import DomainEvent, InvalidTransitionError


def test_decoupled_event_sourcing_and_projection_rebuild():
    inv = InventoryLedger()
    inv.add_stock("WIDGET", 10)
    mgr = OrderManager(inv)

    # Decoupling invariant: no private mutable _orders dict
    assert not hasattr(mgr, "_orders")

    # o1: CREATED -> PAID -> SHIPPED -> REFUNDED (restocks committed -> on_hand!)
    mgr.create_order("o1", "alice", "WIDGET", 4, 500, timestamp=1)
    mgr.transition("o1", "PAID", timestamp=2)
    mgr.transition("o1", "SHIPPED", timestamp=3)
    assert inv.available("WIDGET") == 6
    assert inv.reserved("WIDGET") == 0
    assert inv.committed("WIDGET") == 4

    mgr.transition("o1", "REFUNDED", reason="damaged", timestamp=4)
    assert inv.available("WIDGET") == 10
    assert inv.committed("WIDGET") == 0

    # o2: CREATED -> PAID -> CANCELLED (counts in gross AND refunded!)
    mgr.create_order("o2", "alice", "WIDGET", 2, 1000, timestamp=5)
    mgr.transition("o2", "PAID", timestamp=6)
    mgr.transition("o2", "CANCELLED", reason="customer_cancel", timestamp=7)
    assert inv.available("WIDGET") == 10
    assert inv.reserved("WIDGET") == 0

    # o3: CREATED -> PAID (stays open & net revenue)
    mgr.create_order("o3", "bob", "WIDGET", 3, 700, timestamp=8)
    mgr.transition("o3", "PAID", timestamp=9)

    assert revenue_summary(mgr) == {
        "gross_paid_cents": 2000 + 2000 + 2100,
        "refunded_cents": 2000 + 2000,
        "net_revenue_cents": 2100,
    }
    assert open_orders_by_customer(mgr) == {"bob": ["o3"]}

    # Event stream integrity & independent projection rebuild
    assert len(mgr.events) == 9
    assert all(isinstance(ev, DomainEvent) for ev in mgr.events)
    assert [ev.seq for ev in mgr.events] == list(range(9))
    assert len(mgr.get_events("o1")) == 4

    rebuilt = OrderProjection()
    rebuilt.rebuild(mgr.events)
    assert rebuilt.revenue_summary() == revenue_summary(mgr)
    assert rebuilt.open_orders_by_customer() == open_orders_by_customer(mgr)


def test_atomic_failure_does_not_corrupt_events_or_inventory():
    inv = InventoryLedger()
    inv.add_stock("ITEM", 2)
    mgr = OrderManager(inv)
    mgr.create_order("ok-1", "c1", "ITEM", 2, 100)
    events_before = len(mgr.events)

    with pytest.raises(InsufficientStockError):
        mgr.create_order("fail-1", "c2", "ITEM", 1, 100)

    assert mgr.get_order("fail-1") is None
    assert len(mgr.events) == events_before
    assert inv.reserved("ITEM") == 2
    assert open_orders_by_customer(mgr) == {"c1": ["ok-1"]}

    with pytest.raises(InvalidTransitionError):
        mgr.transition("ok-1", "SHIPPED")  # cannot ship before PAID
    assert mgr.get_order("ok-1")["state"] == "CREATED"
    assert len(mgr.events) == events_before
'''


# =============================================================================
# E2-07: Multi-Tenant Isolation Refactor Across Config, Cache, and Metrics
# =============================================================================

_E2_07_CONTRACT = """\
# Parent Order E2-07: Multi-Tenant Isolation Refactor Across Config, Cache, and Metrics

## Goal
Refactor the 4 single-tenant feature-flag modules (`config.py`, `cache.py`,
`metrics.py`, `service.py`) to provide strict multi-tenant isolation (tenant-
scoped config with `"default"` fallback, per-tenant LRU cache quotas, tenant-
scoped metrics, and inherited-flag invalidation) while maintaining 100%
backward compatibility for single-tenant callers omitting `tenant_id`.

## Modules & Cross-Module Contracts

### 1. `config.py`
- `ConfigStore`:
  - `set(key: str, value: Any, *, tenant_id: str = "default") -> None`
  - `get(key: str, default: Any = None, *, tenant_id: str = "default", fallback_default: bool = True) -> Any`:
    - Uses an internal sentinel so an explicit tenant override of `False` or `None` MUST be returned directly and MUST NOT fall back to `"default"`!
    - If `key` is absent in `tenant_id`, `fallback_default` is `True`, and `tenant_id != "default"`, checks `"default"` tenant; else returns `default`.
  - `delete(key: str, *, tenant_id: str = "default") -> bool` (returns `True` if removed, else `False`).
  - `has_override(key: str, tenant_id: str) -> bool` (True iff `key` is explicitly set in `tenant_id`).
  - `all_keys(*, tenant_id: str = "default") -> set[str]`
  - `tenants() -> set[str]` (all tenant IDs currently having >= 1 key).

### 2. `cache.py`
- `TTLCache(ttl_seconds: float, max_entries: int = 100, *, max_entries_per_tenant: int | None = None)`:
  - Per-tenant quota is `max_entries_per_tenant if max_entries_per_tenant is not None else max_entries`.
  - Isolated per-tenant LRU buckets: filling tenant A beyond its quota MUST NEVER evict entries belonging to tenant B!
  - `get(key: str, now: float, *, tenant_id: str = "default") -> tuple[bool, Any]`:
    - Expired (`now >= expires_at`) entries are removed and return `(False, None)`.
    - Hit refreshes LRU recency within `tenant_id` and returns `(True, value)`.
  - `set(key: str, value: Any, now: float, *, tenant_id: str = "default") -> None`
  - `invalidate_key(key: str, *, tenant_id: str = "default") -> bool`
  - `invalidate_prefix(prefix: str, *, tenant_id: str = "default") -> int`
  - `invalidate_tenant(tenant_id: str) -> int`
  - `size(*, tenant_id: str | None = None) -> int` (total across all tenants if `tenant_id is None`, else count for that tenant).
  - `cached_tenants() -> set[str]`

### 3. `metrics.py`
- `MetricsRegistry`:
  - `inc(name: str, delta: int = 1, *, tenant_id: str = "default") -> None`
  - `get(name: str, *, tenant_id: str = "default") -> int`
  - `snapshot(*, tenant_id: str = "default") -> dict[str, int]` (calling `snapshot()` returns `"default"` tenant metrics for v1 compatibility).
  - `snapshot_all() -> dict[str, dict[str, int]]` (returns copy of all tenants' metric dicts).

### 4. `service.py`
- `FeatureService(config: ConfigStore, cache: TTLCache, metrics: MetricsRegistry)`:
  - Cache key is `f"{flag_name}:{user_id}"` scoped to `tenant_id`.
  - `evaluate(flag_name: str, user_id: str, now: float, *, tenant_id: str = "default") -> bool`:
    - Checks cache under `tenant_id`; on hit increments `"cache_hit"` for `tenant_id` and returns cached bool.
    - On miss increments `"cache_miss"` for `tenant_id`, fetches config via `config.get(flag_name, default=False, tenant_id=tenant_id, fallback_default=True)`:
      - If value is `dict` containing `"allowlist"`, result is `user_id in value["allowlist"]`.
      - Else result is `bool(value)`.
    - Caches result under `tenant_id` and returns it.
  - `update_flag(flag_name: str, value: Any, *, tenant_id: str = "default") -> int`:
    - Updates `config.set(flag_name, value, tenant_id=tenant_id)`.
    - Invalidates cache prefix `f"{flag_name}:"` in `tenant_id`.
    - When `tenant_id == "default"`, MUST ALSO invalidate prefix `f"{flag_name}:"` for every OTHER cached tenant `t` that does NOT have an explicit override (`not config.has_override(flag_name, t)`), while leaving cached entries intact for tenants that DO override `flag_name`!
    - Returns total number of cache entries invalidated.

## Non-Goals
- Stdlib only; no thread locks or external stores required.

## Starter Files
- `config.py`
- `cache.py`
- `metrics.py`
- `service.py`
"""

_E2_07_STARTER = {
    "config.py": '''"""Legacy single-tenant config store (pre-refactor)."""
from __future__ import annotations

from typing import Any


class ConfigStore:
    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def all_keys(self) -> set[str]:
        return set(self._data.keys())
''',
    "cache.py": '''"""Legacy single-tenant global LRU TTL cache (pre-refactor)."""
from __future__ import annotations

from collections import OrderedDict
from typing import Any


class TTLCache:
    def __init__(self, ttl_seconds: float, max_entries: int = 100) -> None:
        self.ttl_seconds = float(ttl_seconds)
        self.max_entries = max_entries
        self._entries: OrderedDict[str, tuple[Any, float]] = OrderedDict()

    def get(self, key: str, now: float) -> tuple[bool, Any]:
        item = self._entries.get(key)
        if item is None:
            return False, None
        val, exp = item
        if now >= exp:
            del self._entries[key]
            return False, None
        self._entries.move_to_end(key)
        return True, val

    def set(self, key: str, value: Any, now: float) -> None:
        self._entries[key] = (value, now + self.ttl_seconds)
        self._entries.move_to_end(key)
        while len(self._entries) > self.max_entries:
            self._entries.popitem(last=False)

    def invalidate_key(self, key: str) -> bool:
        return self._entries.pop(key, None) is not None

    def size(self) -> int:
        return len(self._entries)
''',
    "metrics.py": '''"""Legacy global metrics registry (pre-refactor)."""
from __future__ import annotations

from collections import defaultdict


class MetricsRegistry:
    def __init__(self) -> None:
        self._counters: dict[str, int] = defaultdict(int)

    def inc(self, name: str, delta: int = 1) -> None:
        self._counters[name] += delta

    def get(self, name: str) -> int:
        return self._counters.get(name, 0)

    def snapshot(self) -> dict[str, int]:
        return dict(self._counters)
''',
    "service.py": '''"""Legacy single-tenant FeatureService (pre-refactor)."""
from __future__ import annotations

from typing import Any

from cache import TTLCache
from config import ConfigStore
from metrics import MetricsRegistry


class FeatureService:
    def __init__(self, config: ConfigStore, cache: TTLCache, metrics: MetricsRegistry) -> None:
        self.config = config
        self.cache = cache
        self.metrics = metrics

    def evaluate(self, flag_name: str, user_id: str, now: float) -> bool:
        ckey = f"{flag_name}:{user_id}"
        hit, val = self.cache.get(ckey, now)
        if hit:
            self.metrics.inc("cache_hit")
            return bool(val)
        self.metrics.inc("cache_miss")
        cfg = self.config.get(flag_name, False)
        if isinstance(cfg, dict) and "allowlist" in cfg:
            res = user_id in cfg["allowlist"]
        else:
            res = bool(cfg)
        self.cache.set(ckey, res, now)
        return res
''',
}

_E2_07_REFERENCE = {
    "config.py": '''"""Multi-tenant configuration store with explicit override sentinel."""
from __future__ import annotations

from typing import Any

_MISSING = object()


class ConfigStore:
    def __init__(self) -> None:
        self._tenants: dict[str, dict[str, Any]] = {}

    def set(self, key: str, value: Any, *, tenant_id: str = "default") -> None:
        self._tenants.setdefault(tenant_id, {})[key] = value

    def get(
        self,
        key: str,
        default: Any = None,
        *,
        tenant_id: str = "default",
        fallback_default: bool = True,
    ) -> Any:
        bucket = self._tenants.get(tenant_id)
        if bucket is not None:
            val = bucket.get(key, _MISSING)
            if val is not _MISSING:
                return val
        if fallback_default and tenant_id != "default":
            def_bucket = self._tenants.get("default")
            if def_bucket is not None:
                val = def_bucket.get(key, _MISSING)
                if val is not _MISSING:
                    return val
        return default

    def delete(self, key: str, *, tenant_id: str = "default") -> bool:
        bucket = self._tenants.get(tenant_id)
        if bucket is None or key not in bucket:
            return False
        del bucket[key]
        if not bucket:
            del self._tenants[tenant_id]
        return True

    def has_override(self, key: str, tenant_id: str) -> bool:
        bucket = self._tenants.get(tenant_id)
        return bucket is not None and key in bucket

    def all_keys(self, *, tenant_id: str = "default") -> set[str]:
        return set(self._tenants.get(tenant_id, {}).keys())

    def tenants(self) -> set[str]:
        return {tid for tid, data in self._tenants.items() if data}
''',
    "cache.py": '''"""Tenant-isolated LRU TTL cache with per-tenant capacity quotas."""
from __future__ import annotations

from collections import OrderedDict
from typing import Any


class TTLCache:
    def __init__(
        self,
        ttl_seconds: float,
        max_entries: int = 100,
        *,
        max_entries_per_tenant: int | None = None,
    ) -> None:
        self.ttl_seconds = float(ttl_seconds)
        self.max_entries = max_entries
        self.max_entries_per_tenant = (
            max_entries_per_tenant if max_entries_per_tenant is not None else max_entries
        )
        self._buckets: dict[str, OrderedDict[str, tuple[Any, float]]] = {}

    def get(self, key: str, now: float, *, tenant_id: str = "default") -> tuple[bool, Any]:
        bucket = self._buckets.get(tenant_id)
        if bucket is None:
            return False, None
        item = bucket.get(key)
        if item is None:
            return False, None
        val, exp = item
        if now >= exp:
            del bucket[key]
            if not bucket:
                del self._buckets[tenant_id]
            return False, None
        bucket.move_to_end(key)
        return True, val

    def set(self, key: str, value: Any, now: float, *, tenant_id: str = "default") -> None:
        bucket = self._buckets.setdefault(tenant_id, OrderedDict())
        bucket[key] = (value, now + self.ttl_seconds)
        bucket.move_to_end(key)
        while len(bucket) > self.max_entries_per_tenant:
            bucket.popitem(last=False)

    def invalidate_key(self, key: str, *, tenant_id: str = "default") -> bool:
        bucket = self._buckets.get(tenant_id)
        if bucket is None:
            return False
        removed = bucket.pop(key, None) is not None
        if not bucket:
            self._buckets.pop(tenant_id, None)
        return removed

    def invalidate_prefix(self, prefix: str, *, tenant_id: str = "default") -> int:
        bucket = self._buckets.get(tenant_id)
        if bucket is None:
            return 0
        to_del = [k for k in bucket if k.startswith(prefix)]
        for k in to_del:
            del bucket[k]
        if not bucket:
            self._buckets.pop(tenant_id, None)
        return len(to_del)

    def invalidate_tenant(self, tenant_id: str) -> int:
        bucket = self._buckets.pop(tenant_id, None)
        return len(bucket) if bucket is not None else 0

    def size(self, *, tenant_id: str | None = None) -> int:
        if tenant_id is not None:
            return len(self._buckets.get(tenant_id, ()))
        return sum(len(b) for b in self._buckets.values())

    def cached_tenants(self) -> set[str]:
        return {tid for tid, b in self._buckets.items() if b}
''',
    "metrics.py": '''"""Tenant-scoped metrics registry with default-tenant backward compatibility."""
from __future__ import annotations

from collections import defaultdict


class MetricsRegistry:
    def __init__(self) -> None:
        self._counters: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))

    def inc(self, name: str, delta: int = 1, *, tenant_id: str = "default") -> None:
        self._counters[tenant_id][name] += delta

    def get(self, name: str, *, tenant_id: str = "default") -> int:
        bucket = self._counters.get(tenant_id)
        return bucket.get(name, 0) if bucket is not None else 0

    def snapshot(self, *, tenant_id: str = "default") -> dict[str, int]:
        bucket = self._counters.get(tenant_id)
        return dict(bucket) if bucket is not None else {}

    def snapshot_all(self) -> dict[str, dict[str, int]]:
        return {tid: dict(counts) for tid, counts in self._counters.items() if counts}
''',
    "service.py": '''"""Multi-tenant FeatureService with inherited-flag cache invalidation."""
from __future__ import annotations

from typing import Any

from cache import TTLCache
from config import ConfigStore
from metrics import MetricsRegistry


class FeatureService:
    def __init__(self, config: ConfigStore, cache: TTLCache, metrics: MetricsRegistry) -> None:
        self.config = config
        self.cache = cache
        self.metrics = metrics

    def evaluate(
        self,
        flag_name: str,
        user_id: str,
        now: float,
        *,
        tenant_id: str = "default",
    ) -> bool:
        ckey = f"{flag_name}:{user_id}"
        hit, val = self.cache.get(ckey, now, tenant_id=tenant_id)
        if hit:
            self.metrics.inc("cache_hit", tenant_id=tenant_id)
            return bool(val)
        self.metrics.inc("cache_miss", tenant_id=tenant_id)
        cfg = self.config.get(flag_name, default=False, tenant_id=tenant_id, fallback_default=True)
        if isinstance(cfg, dict) and "allowlist" in cfg:
            res = user_id in cfg["allowlist"]
        else:
            res = bool(cfg)
        self.cache.set(ckey, res, now, tenant_id=tenant_id)
        return res

    def update_flag(self, flag_name: str, value: Any, *, tenant_id: str = "default") -> int:
        self.config.set(flag_name, value, tenant_id=tenant_id)
        prefix = f"{flag_name}:"
        removed = self.cache.invalidate_prefix(prefix, tenant_id=tenant_id)
        if tenant_id == "default":
            for other_tid in list(self.cache.cached_tenants()):
                if other_tid == "default":
                    continue
                if not self.config.has_override(flag_name, other_tid):
                    removed += self.cache.invalidate_prefix(prefix, tenant_id=other_tid)
        return removed
''',
}

_E2_07_VISIBLE_TESTS = '''from cache import TTLCache
from config import ConfigStore
from metrics import MetricsRegistry
from service import FeatureService


def test_single_tenant_backward_compat():
    cfg = ConfigStore()
    cfg.set("dark_mode", True)
    svc = FeatureService(cfg, TTLCache(ttl_seconds=60.0), MetricsRegistry())
    assert svc.evaluate("dark_mode", "u1", now=0.0) is True
    assert svc.evaluate("dark_mode", "u1", now=1.0) is True
    assert svc.metrics.snapshot() == {"cache_miss": 1, "cache_hit": 1}
'''

_E2_07_SEALED_TESTS = '''from cache import TTLCache
from config import ConfigStore
from metrics import MetricsRegistry
from service import FeatureService


def test_explicit_false_override_and_inherited_default_invalidation():
    cfg = ConfigStore()
    cache = TTLCache(ttl_seconds=100.0, max_entries_per_tenant=2)
    metrics = MetricsRegistry()
    svc = FeatureService(cfg, cache, metrics)

    cfg.set("new_checkout", True)  # default tenant
    cfg.set("new_checkout", False, tenant_id="t_override")  # explicit False must NOT fallback to True!
    cfg.set("explicit_none", None, tenant_id="t_override")
    cfg.set("explicit_none", "fallback_val")

    assert cfg.get("explicit_none", default="x", tenant_id="t_override") is None
    assert svc.evaluate("new_checkout", "u1", now=0.0, tenant_id="t_inherit") is True
    assert svc.evaluate("new_checkout", "u1", now=0.0, tenant_id="t_override") is False
    assert svc.evaluate("new_checkout", "u1", now=1.0, tenant_id="t_inherit") is True
    assert svc.evaluate("new_checkout", "u1", now=1.0, tenant_id="t_override") is False

    # Updating default invalidates t_inherit, does NOT invalidate t_override!
    removed = svc.update_flag("new_checkout", False, tenant_id="default")
    assert removed == 1
    assert svc.evaluate("new_checkout", "u1", now=2.0, tenant_id="t_inherit") is False
    assert svc.evaluate("new_checkout", "u1", now=2.0, tenant_id="t_override") is False

    # t_override stayed a cache hit (2 hits, 1 miss); t_inherit had 2 misses, 1 hit
    assert metrics.snapshot(tenant_id="t_override") == {"cache_miss": 1, "cache_hit": 2}
    assert metrics.snapshot(tenant_id="t_inherit") == {"cache_miss": 2, "cache_hit": 1}
    assert set(metrics.snapshot_all().keys()) == {"t_inherit", "t_override"}


def test_per_tenant_lru_quota_isolation_and_allowlist():
    cfg = ConfigStore()
    cfg.set("beta", {"allowlist": ["vip"]}, tenant_id="tenant_a")
    cache = TTLCache(ttl_seconds=60.0, max_entries_per_tenant=2)
    metrics = MetricsRegistry()
    svc = FeatureService(cfg, cache, metrics)

    assert svc.evaluate("beta", "vip", now=0.0, tenant_id="tenant_a") is True
    assert svc.evaluate("beta", "other", now=0.0, tenant_id="tenant_a") is False

    # Noisy tenant_b inserts 10 entries — MUST NOT evict tenant_a's 2 entries!
    for i in range(10):
        svc.evaluate("beta", f"u{i}", now=1.0, tenant_id="tenant_b")

    assert cache.size(tenant_id="tenant_b") == 2
    assert cache.size(tenant_id="tenant_a") == 2
    assert cache.size() == 4
    assert svc.evaluate("beta", "vip", now=2.0, tenant_id="tenant_a") is True
    assert metrics.get("cache_hit", tenant_id="tenant_a") == 1

    # Deleting tenant_a override restores fallback to default
    cfg.set("beta", True, tenant_id="default")
    assert cfg.delete("beta", tenant_id="tenant_a") is True
    assert cfg.has_override("beta", "tenant_a") is False
    cache.invalidate_tenant("tenant_a")
    assert svc.evaluate("beta", "other", now=3.0, tenant_id="tenant_a") is True
'''


# =============================================================================
# E2-08: Typed Error Envelope & Structured Telemetry Refactor
# =============================================================================

_E2_08_CONTRACT = """\
# Parent Order E2-08: Typed Error Envelope & Structured Telemetry Refactor

## Goal
Refactor the 4 tightly coupled HTTP-style request pipeline modules (`errors.py`,
`context.py`, `middleware.py`, `router.py`) into a typed `AppError` / `Response`
envelope architecture with case-insensitive headers, path parameters, onion-order
timing spans, safe 500 redaction, and full backward compatibility for legacy
dict-reading handlers/middlewares.

## Modules & Cross-Module Contracts

### 1. `errors.py`
- `AppError(Exception)` with attributes `status: int`, `code: str`, `message: str`, `details: dict[str, Any]`.
- Subclasses:
  - `ValidationError` (400, `"VALIDATION_ERROR"`)
  - `AuthError` (401, `"AUTH_ERROR"`)
  - `NotFoundError` (404, `"NOT_FOUND"`)
  - `MethodNotAllowedError` (405, `"METHOD_NOT_ALLOWED"`)
  - `ConflictError` (409, `"CONFLICT"`)
  - `RateLimitError` (429, `"RATE_LIMITED"`)
  - `InternalError` (500, `"INTERNAL_ERROR"`)
- `Response(status: int = 200, data: Any = None)` (dataclass).
- `error_envelope(err: AppError, request_id: str, trace: list[dict] | None = None) -> dict`:
  - Returns `{"ok": False, "status": err.status, "request_id": request_id, "error": {"code": err.code, "message": err.message, "details": dict(err.details)}, "trace": list(trace or [])}`.

### 2. `context.py`
- `RequestContext`:
  - Fields: `request_id: str`, `method: str` (uppercased), `path: str`, `headers: dict[str, str]` (lowercase keys), `body: Any = None`, `path_params: dict[str, str] = field(default_factory=dict)`, `metadata: dict[str, Any] = field(default_factory=dict)`, `started_at: float = 0.0`.
  - `header(name: str, default: str | None = None) -> str | None` (case-insensitive lookup).
  - Backward-compatible mapping protocol (`__getitem__`, `get`, `__contains__`) so legacy handlers/middleware reading `req["path"]`, `req["body"]`, `req.get("method")`, or custom keys in `metadata` continue working seamlessly!

### 3. `middleware.py`
- `TraceSpan(name: str, duration_ms: float, ok: bool, error_code: str | None = None)` (frozen dataclass) with `to_dict() -> dict`.
- `MiddlewareChain`:
  - `use(fn: Callable, *, name: str | None = None) -> None`
  - `execute(ctx: RequestContext, terminal: Callable[[RequestContext], Any], *, now_fn: Callable[[], float] | None = None) -> tuple[Any, list[dict]]`:
    - Wraps middlewares in onion order (first added is outermost).
    - Records a `TraceSpan` for each middleware and `"handler"` for `terminal`, using `now_fn` (seconds -> ms = `(end - start) * 1000.0`).
    - On exception in inner middleware or handler, records `ok=False` and `error_code = exc.code if isinstance(exc, AppError) else "INTERNAL_ERROR"` on EVERY active span in its `finally` block before re-raising, so `Router` still receives the trace spans! (Attach partial spans via e.g. `trace_out` list passed/populated in-place.)

### 4. `router.py`
- `Router`:
  - `use(middleware_fn, *, name: str | None = None) -> None`
  - `add_route(method: str, pattern: str, handler: Callable) -> None`:
    - Supports literal segments and `{param}` segments (e.g. `"/accounts/{account_id}"`).
  - `dispatch(method: str, path: str, body: Any = None, headers: dict[str, str] | None = None, *, now_fn: Callable[[], float] | None = None) -> dict`:
    - `request_id`: uses non-empty `X-Request-Id` header (case-insensitive) if provided, else deterministic counter `f"req-{seq:06d}"` starting at 1 per `Router` instance.
    - Runs `MiddlewareChain` around route resolution & handler invocation.
    - Route resolution:
      - Pattern & method match -> sets `ctx.path_params`, calls `handler(ctx)`.
      - Pattern matches another method but not `method` -> raises `MethodNotAllowedError(f"method {method} not allowed", details={"allowed_methods": sorted(allowed)})`.
      - No pattern matches -> raises `NotFoundError(f"no route for {path}")`.
    - Normalizes handler return:
      - `Response(status, data)` -> `{"ok": True, "status": status, "data": data, "body": data, "request_id": ctx.request_id, "trace": trace}`
      - Legacy dict with `"status"` and `"body"` -> `{"ok": True, "status": int(res["status"]), "data": res["body"], "body": res["body"], "request_id": ctx.request_id, "trace": trace}`
      - Any other value -> `status=200`, `data=res`, `body=res`.
    - Error boundary:
      - `AppError` -> `error_envelope(err, ctx.request_id, trace)`
      - Unhandled non-`AppError` exception -> `error_envelope(InternalError("internal_error"), ctx.request_id, trace)` (MUST NEVER leak raw exception message!).

## Non-Goals
- No query-string parsing or real HTTP socket server; stdlib only.

## Starter Files
- `errors.py`
- `context.py`
- `middleware.py`
- `router.py`
"""

_E2_08_STARTER = {
    "errors.py": '''"""Legacy ad-hoc errors (pre-refactor)."""
from __future__ import annotations


class AppError(Exception):
    pass
''',
    "context.py": '''"""Legacy dict request helper (pre-refactor)."""
from __future__ import annotations

from typing import Any


def make_request(method: str, path: str, body: Any = None, headers: dict[str, str] | None = None) -> dict[str, Any]:
    return {
        "method": method.upper(),
        "path": path,
        "body": body,
        "headers": dict(headers or {}),
    }
''',
    "middleware.py": '''"""Legacy untimed middleware chain (pre-refactor)."""
from __future__ import annotations

from typing import Any, Callable


class MiddlewareChain:
    def __init__(self) -> None:
        self._items: list[Callable] = []

    def use(self, fn: Callable) -> None:
        self._items.append(fn)

    def execute(self, req: Any, terminal: Callable[[Any], Any]) -> Any:
        def invoke(idx: int, current: Any) -> Any:
            if idx == len(self._items):
                return terminal(current)
            return self._items[idx](current, lambda r: invoke(idx + 1, r))

        return invoke(0, req)
''',
    "router.py": '''"""Legacy exact-match router without error envelope or telemetry (pre-refactor)."""
from __future__ import annotations

from typing import Any, Callable

from context import make_request
from middleware import MiddlewareChain


class Router:
    def __init__(self) -> None:
        self._routes: dict[tuple[str, str], Callable] = {}
        self._chain = MiddlewareChain()

    def use(self, fn: Callable) -> None:
        self._chain.use(fn)

    def add_route(self, method: str, pattern: str, handler: Callable) -> None:
        self._routes[(method.upper(), pattern)] = handler

    def dispatch(self, method: str, path: str, body: Any = None, headers: dict[str, str] | None = None) -> dict:
        req = make_request(method, path, body, headers)
        handler = self._routes.get((req["method"], path))
        if handler is None:
            return {"status": 404, "body": "not found"}
        return self._chain.execute(req, handler)
''',
}

_E2_08_REFERENCE = {
    "errors.py": '''"""Typed AppError hierarchy, Response object, and canonical error envelopes."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


class AppError(Exception):
    default_status: int = 500
    default_code: str = "INTERNAL_ERROR"

    def __init__(
        self,
        message: str,
        *,
        status: int | None = None,
        code: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        self.status = self.default_status if status is None else status
        self.code = self.default_code if code is None else code
        self.message = message
        self.details: dict[str, Any] = dict(details) if details else {}
        super().__init__(message)


class ValidationError(AppError):
    default_status = 400
    default_code = "VALIDATION_ERROR"


class AuthError(AppError):
    default_status = 401
    default_code = "AUTH_ERROR"


class NotFoundError(AppError):
    default_status = 404
    default_code = "NOT_FOUND"


class MethodNotAllowedError(AppError):
    default_status = 405
    default_code = "METHOD_NOT_ALLOWED"


class ConflictError(AppError):
    default_status = 409
    default_code = "CONFLICT"


class RateLimitError(AppError):
    default_status = 429
    default_code = "RATE_LIMITED"


class InternalError(AppError):
    default_status = 500
    default_code = "INTERNAL_ERROR"


@dataclass
class Response:
    status: int = 200
    data: Any = None


def error_envelope(
    err: AppError,
    request_id: str,
    trace: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    return {
        "ok": False,
        "status": err.status,
        "request_id": request_id,
        "error": {
            "code": err.code,
            "message": err.message,
            "details": dict(err.details),
        },
        "trace": list(trace or []),
    }
''',
    "context.py": '''"""Typed RequestContext with case-insensitive headers and legacy dict compatibility."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

_CORE_FIELDS = frozenset({"request_id", "method", "path", "headers", "body", "path_params", "metadata", "started_at"})


@dataclass
class RequestContext:
    request_id: str
    method: str
    path: str
    headers: dict[str, str] = field(default_factory=dict)
    body: Any = None
    path_params: dict[str, str] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)
    started_at: float = 0.0

    def __post_init__(self) -> None:
        self.method = self.method.upper()
        self.headers = {k.lower(): v for k, v in self.headers.items()}

    def header(self, name: str, default: str | None = None) -> str | None:
        return self.headers.get(name.lower(), default)

    def __getitem__(self, key: str) -> Any:
        if key in _CORE_FIELDS:
            return getattr(self, key)
        if key in self.metadata:
            return self.metadata[key]
        raise KeyError(key)

    def get(self, key: str, default: Any = None) -> Any:
        if key in _CORE_FIELDS:
            return getattr(self, key)
        return self.metadata.get(key, default)

    def __contains__(self, key: object) -> bool:
        return (key in _CORE_FIELDS) or (key in self.metadata)
''',
    "middleware.py": '''"""Onion-model middleware chain with deterministic TraceSpan telemetry."""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Callable

from context import RequestContext
from errors import AppError


@dataclass(frozen=True)
class TraceSpan:
    name: str
    duration_ms: float
    ok: bool
    error_code: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "duration_ms": self.duration_ms,
            "ok": self.ok,
            "error_code": self.error_code,
        }


class MiddlewareChain:
    def __init__(self) -> None:
        self._items: list[tuple[str, Callable]] = []

    def use(self, fn: Callable, *, name: str | None = None) -> None:
        label = name if name is not None else getattr(fn, "__name__", "middleware")
        self._items.append((label, fn))

    def execute(
        self,
        ctx: RequestContext,
        terminal: Callable[[RequestContext], Any],
        *,
        now_fn: Callable[[], float] | None = None,
        trace_out: list[dict[str, Any]] | None = None,
    ) -> tuple[Any, list[dict[str, Any]]]:
        clock = now_fn if now_fn is not None else time.monotonic
        spans: list[dict[str, Any]] = trace_out if trace_out is not None else []

        def invoke(idx: int, current: RequestContext) -> Any:
            if idx == len(self._items):
                t0 = clock()
                ok = True
                err_code: str | None = None
                try:
                    return terminal(current)
                except Exception as exc:
                    ok = False
                    err_code = exc.code if isinstance(exc, AppError) else "INTERNAL_ERROR"
                    raise
                finally:
                    t1 = clock()
                    spans.append(
                        TraceSpan(
                            name="handler",
                            duration_ms=round(max(0.0, (t1 - t0) * 1000.0), 6),
                            ok=ok,
                            error_code=err_code,
                        ).to_dict()
                    )

            mw_name, mw_fn = self._items[idx]
            t0 = clock()
            ok = True
            err_code = None
            try:
                return mw_fn(current, lambda c: invoke(idx + 1, c))
            except Exception as exc:
                ok = False
                err_code = exc.code if isinstance(exc, AppError) else "INTERNAL_ERROR"
                raise
            finally:
                t1 = clock()
                spans.append(
                    TraceSpan(
                        name=mw_name,
                        duration_ms=round(max(0.0, (t1 - t0) * 1000.0), 6),
                        ok=ok,
                        error_code=err_code,
                    ).to_dict()
                )

        result = invoke(0, ctx)
        return result, spans
''',
    "router.py": '''"""Parametric HTTP-style router with canonical response/error envelopes and tracing."""
from __future__ import annotations

import time
from typing import Any, Callable

from context import RequestContext
from errors import (
    AppError,
    InternalError,
    MethodNotAllowedError,
    NotFoundError,
    Response,
    error_envelope,
)
from middleware import MiddlewareChain


def _match_path(pattern: str, path: str) -> dict[str, str] | None:
    p_segs = pattern.strip("/").split("/") if pattern.strip("/") else []
    s_segs = path.strip("/").split("/") if path.strip("/") else []
    if len(p_segs) != len(s_segs):
        return None
    params: dict[str, str] = {}
    for p_seg, s_seg in zip(p_segs, s_segs):
        if p_seg.startswith("{") and p_seg.endswith("}") and len(p_seg) > 2:
            params[p_seg[1:-1]] = s_seg
        elif p_seg != s_seg:
            return None
    return params


class Router:
    def __init__(self) -> None:
        self._routes: list[tuple[str, str, Callable]] = []
        self._chain = MiddlewareChain()
        self._seq = 0

    def use(self, fn: Callable, *, name: str | None = None) -> None:
        self._chain.use(fn, name=name)

    def add_route(self, method: str, pattern: str, handler: Callable) -> None:
        self._routes.append((method.upper(), pattern, handler))

    def _next_request_id(self) -> str:
        self._seq += 1
        return f"req-{self._seq:06d}"

    def _resolve(self, method: str, path: str) -> tuple[Callable, dict[str, str]]:
        allowed_methods: set[str] = set()
        for r_method, pattern, handler in self._routes:
            params = _match_path(pattern, path)
            if params is not None:
                if r_method == method:
                    return handler, params
                allowed_methods.add(r_method)
        if allowed_methods:
            raise MethodNotAllowedError(
                f"method {method} not allowed",
                details={"allowed_methods": sorted(allowed_methods)},
            )
        raise NotFoundError(f"no route for {path}")

    def dispatch(
        self,
        method: str,
        path: str,
        body: Any = None,
        headers: dict[str, str] | None = None,
        *,
        now_fn: Callable[[], float] | None = None,
    ) -> dict[str, Any]:
        clock = now_fn if now_fn is not None else time.monotonic
        raw_headers = dict(headers or {})
        lower_headers = {k.lower(): v for k, v in raw_headers.items()}
        req_id = lower_headers.get("x-request-id", "").strip() or self._next_request_id()
        ctx = RequestContext(
            request_id=req_id,
            method=method.upper(),
            path=path,
            headers=raw_headers,
            body=body,
            started_at=clock(),
        )
        trace: list[dict[str, Any]] = []

        def terminal(c: RequestContext) -> Any:
            handler, params = self._resolve(c.method, c.path)
            c.path_params = params
            return handler(c)

        try:
            raw_res, _ = self._chain.execute(ctx, terminal, now_fn=clock, trace_out=trace)
        except AppError as err:
            return error_envelope(err, ctx.request_id, trace)
        except Exception:
            return error_envelope(InternalError("internal_error"), ctx.request_id, trace)

        if isinstance(raw_res, Response):
            status, data = raw_res.status, raw_res.data
        elif isinstance(raw_res, dict) and "status" in raw_res and "body" in raw_res:
            status, data = int(raw_res["status"]), raw_res["body"]
        else:
            status, data = 200, raw_res

        return {
            "ok": True,
            "status": status,
            "data": data,
            "body": data,
            "request_id": ctx.request_id,
            "trace": trace,
        }
''',
}

_E2_08_VISIBLE_TESTS = '''from errors import Response
from router import Router


def test_legacy_and_typed_handlers():
    r = Router()
    r.add_route("GET", "/legacy", lambda req: {"status": 200, "body": {"p": req["path"]}})
    r.add_route("GET", "/accounts/{aid}", lambda ctx: Response(200, {"aid": ctx.path_params["aid"]}))

    res1 = r.dispatch("GET", "/legacy")
    assert res1["ok"] is True and res1["body"] == {"p": "/legacy"}
    res2 = r.dispatch("GET", "/accounts/42", headers={"X-Request-Id": "custom-1"})
    assert res2["ok"] is True and res2["data"] == {"aid": "42"} and res2["request_id"] == "custom-1"
'''

_E2_08_SEALED_TESTS = '''from errors import AuthError, Response, ValidationError
from router import Router


def test_onion_middleware_telemetry_and_error_envelopes():
    order: list[str] = []
    t = [0.0]

    def fake_clock() -> float:
        t[0] += 0.01  # +10ms per tick
        return t[0]

    r = Router()

    def outer_mw(ctx, nxt):
        order.append("outer_before")
        res = nxt(ctx)
        order.append("outer_after")
        return res

    def auth_mw(ctx, nxt):
        order.append("auth_before")
        if ctx.header("authorization") != "Bearer ok":
            raise AuthError("missing token", details={"scheme": "Bearer"})
        ctx.metadata["actor"] = "svc-1"
        res = nxt(ctx)
        order.append("auth_after")
        return res

    r.use(outer_mw, name="outer")
    r.use(auth_mw, name="auth")
    r.add_route("POST", "/orders/{oid}", lambda ctx: Response(201, {"oid": ctx.path_params["oid"], "actor": ctx["actor"]}))
    r.add_route("GET", "/boom", lambda ctx: (_ for _ in ()).throw(RuntimeError("secret_db_password=xyz")))
    r.add_route("POST", "/validate", lambda ctx: (_ for _ in ()).throw(ValidationError("bad input", details={"field": "qty"})))

    # Success path
    ok = r.dispatch("POST", "/orders/ord-9", headers={"Authorization": "Bearer ok"}, now_fn=fake_clock)
    assert ok["ok"] is True
    assert ok["status"] == 201
    assert ok["data"] == {"oid": "ord-9", "actor": "svc-1"}
    assert ok["body"] == ok["data"]
    assert ok["request_id"] == "req-000001"
    assert order == ["outer_before", "auth_before", "auth_after", "outer_after"]
    assert [sp["name"] for sp in ok["trace"]] == ["handler", "auth", "outer"]
    assert all(sp["ok"] is True and sp["duration_ms"] >= 0.0 for sp in ok["trace"])

    # Auth error in middleware -> 401 envelope with trace spans captured!
    unauth = r.dispatch("POST", "/orders/ord-9", headers={"x-request-id": "cid-401"}, now_fn=fake_clock)
    assert unauth["ok"] is False
    assert unauth["status"] == 401
    assert unauth["request_id"] == "cid-401"
    assert unauth["error"]["code"] == "AUTH_ERROR"
    assert unauth["error"]["details"] == {"scheme": "Bearer"}
    assert [sp["name"] for sp in unauth["trace"]] == ["auth", "outer"]
    assert all(sp["ok"] is False and sp["error_code"] == "AUTH_ERROR" for sp in unauth["trace"])

    # Unhandled exception -> 500 redacted! Must NOT leak "secret_db_password"
    boom = r.dispatch("GET", "/boom", headers={"Authorization": "Bearer ok"}, now_fn=fake_clock)
    assert boom["ok"] is False
    assert boom["status"] == 500
    assert boom["error"]["code"] == "INTERNAL_ERROR"
    assert boom["error"]["message"] == "internal_error"
    assert "secret_db_password" not in str(boom)
    assert [sp["name"] for sp in boom["trace"]] == ["handler", "auth", "outer"]

    # 405 Method Not Allowed vs 404 Not Found
    mna = r.dispatch("DELETE", "/orders/ord-9", headers={"Authorization": "Bearer ok"}, now_fn=fake_clock)
    assert mna["ok"] is False
    assert mna["status"] == 405
    assert mna["error"]["code"] == "METHOD_NOT_ALLOWED"
    assert mna["error"]["details"]["allowed_methods"] == ["POST"]

    nf = r.dispatch("GET", "/does/not/exist", headers={"Authorization": "Bearer ok"}, now_fn=fake_clock)
    assert nf["ok"] is False
    assert nf["status"] == 404
    assert nf["error"]["code"] == "NOT_FOUND"
'''


CLASS_B_ORDERS: list[dict[str, Any]] = [
    {
        "order_id": "E2-05",
        "order_class": "cross_module_refactor",
        "title": "Schema Versioning (v1 -> v2) Across Ingestion, Storage, and Query",
        "contract_prompt": _E2_05_CONTRACT,
        "starter_files": _E2_05_STARTER,
        "reference_files": _E2_05_REFERENCE,
        "visible_tests": _E2_05_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_05_SEALED_TESTS,
    },
    {
        "order_id": "E2-06",
        "order_class": "cross_module_refactor",
        "title": "Splitting Monolithic Order State Machine into Event-Sourced Modules",
        "contract_prompt": _E2_06_CONTRACT,
        "starter_files": _E2_06_STARTER,
        "reference_files": _E2_06_REFERENCE,
        "visible_tests": _E2_06_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_06_SEALED_TESTS,
    },
    {
        "order_id": "E2-07",
        "order_class": "cross_module_refactor",
        "title": "Multi-Tenant Isolation Refactor Across Config, Cache, and Metrics",
        "contract_prompt": _E2_07_CONTRACT,
        "starter_files": _E2_07_STARTER,
        "reference_files": _E2_07_REFERENCE,
        "visible_tests": _E2_07_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_07_SEALED_TESTS,
    },
    {
        "order_id": "E2-08",
        "order_class": "cross_module_refactor",
        "title": "Typed Error Envelope & Structured Telemetry Refactor",
        "contract_prompt": _E2_08_CONTRACT,
        "starter_files": _E2_08_STARTER,
        "reference_files": _E2_08_REFERENCE,
        "visible_tests": _E2_08_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_08_SEALED_TESTS,
    },
]
