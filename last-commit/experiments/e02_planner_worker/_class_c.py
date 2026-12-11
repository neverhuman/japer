"""Class C (`stateful_bugfix`) parent work orders for E-2 (E2-09..E2-12).

Each order contains subtle multi-file stateful bugs spanning 3-4 interacting
modules where local single-file fixes fail cross-boundary integration tests.
"""
from __future__ import annotations

from typing import Any

# =============================================================================
# E2-09: Stale Cache Invalidation & Version Skew Across Store, Cache, and Service
# =============================================================================

_E2_09_CONTRACT = """\
# Parent Order E2-09: Stale Cache Invalidation & Version Skew Bugfix

## Problem Statement
The 3-module catalog read-through cache (`store.py`, `cache.py`, `service.py`)
suffers from stale reads, ABA version collisions after delete+recreate, missed
bulk-upsert invalidations, and mutable-reference corruption across the store/cache
boundary.

## Required Fixes & Cross-Module Invariants

### 1. `store.py` (`VersionedRecordStore`)
- Maintain a **strictly monotonic per-key version watermark** that NEVER resets on `delete(key)`:
  - `put(key: str, value: dict) -> int`: increments version by 1 (even if key was previously deleted!), stores a **deep copy** of `value`, returns new version (`>= 1`).
  - `put_batch(items: dict[str, dict]) -> dict[str, int]`: applies `put` to each item and returns `{key: new_version}`.
  - `delete(key: str) -> tuple[bool, int]`: if key currently exists, deletes live value, **increments** its monotonic version watermark (tombstone version), and returns `(True, tombstone_version)`. If key is not currently live, returns `(False, current_version_or_0)` without incrementing.
  - `get(key: str) -> tuple[dict | None, int]`: returns `(deep_copy_or_None, latest_version_or_0)` (returns tombstone version if deleted, `0` if never existed).
  - `version_of(key: str) -> int`: returns latest live or tombstone version (`0` if unseen).

### 2. `cache.py` (`ReadThroughCache`)
- Track cached entries as either live `(value_deep_copy, version)` or negative-cache tombstones `(TOMBSTONE, version)` with strict monotonic version gating:
  - `get(key: str) -> tuple[bool, dict | None, int]`: returns `(hit, deep_copy_or_None, version)`. A cached tombstone returns `(True, None, tombstone_version)`. A cache miss returns `(False, None, 0)`.
  - `put_if_newer(key: str, value: dict, version: int) -> bool`: rejects `version <= 0` and rejects any `version <= cached_version` (strictly `version > cached_version` required!); stores a **deep copy** of `value` and returns `True` if updated, else `False`.
  - `put_tombstone(key: str, version: int) -> bool`: rejects `version <= 0` and any `version <= cached_version`; records tombstone at `version` and returns `True` if updated, else `False`.
  - `invalidate(key: str) -> None`: removes cached payload (next `get` is a miss) while retaining a monotonic version watermark so delayed stale `put_if_newer` with `version < watermark` is STILL rejected (while a fresh store read at `version >= watermark` can repopulate).

### 3. `service.py` (`CatalogService`)
- `get_item(key: str) -> dict | None`:
  - Checks cache first; on cache hit (live OR tombstone) returns cached value (`dict` deep copy or `None`) without calling `store.get`.
  - On cache miss, reads `(val, ver) = store.get(key)`. If `val is not None`, caches via `cache.put_if_newer(key, val, ver)`; if `val is None and ver > 0`, caches tombstone via `cache.put_tombstone(key, ver)` (never caches `version == 0` unseen keys).
- `upsert_item(key: str, value: dict) -> int`: writes to `store.put`, immediately updates cache via `cache.put_if_newer(key, value, ver)`, returns `ver`.
- `bulk_upsert(items: dict[str, dict]) -> dict[str, int]`: writes via `store.put_batch` AND updates cache via `cache.put_if_newer` for EVERY updated key!
- `delete_item(key: str) -> bool`: deletes from `store.delete(key)` -> `(deleted, ver)`; if `deleted`, records tombstone in cache via `cache.put_tombstone(key, ver)` so deleted items are never served stale!
- `get_many(keys: Iterable[str]) -> dict[str, dict]`: returns `{k: val}` for all existing keys using `get_item` (omitting missing/deleted keys).
- `hydrate_from_snapshot(key: str, value: dict, version: int) -> bool`: applies a delayed async read-repair snapshot to cache via `cache.put_if_newer(key, value, version)` — MUST return `False` and NOT overwrite newer live values or tombstones!

## Non-Goals
- Stdlib only; preserve public class and method names.

## Starter Files
- `store.py`
- `cache.py`
- `service.py`
"""

_E2_09_STARTER = {
    "store.py": '''"""Versioned record store (buggy starter: resets version on delete, shallow refs)."""
from __future__ import annotations


class VersionedRecordStore:
    def __init__(self) -> None:
        self._data: dict[str, dict] = {}
        self._versions: dict[str, int] = {}
        self.read_count: int = 0

    def put(self, key: str, value: dict) -> int:
        ver = self._versions.get(key, 0) + 1
        self._data[key] = value
        self._versions[key] = ver
        return ver

    def put_batch(self, items: dict[str, dict]) -> dict[str, int]:
        return {k: self.put(k, v) for k, v in items.items()}

    def delete(self, key: str) -> tuple[bool, int]:
        if key not in self._data:
            return False, self._versions.get(key, 0)
        del self._data[key]
        # BUG: drops version history so recreate resets to version 1!
        del self._versions[key]
        return True, 0

    def get(self, key: str) -> tuple[dict | None, int]:
        self.read_count += 1
        if key not in self._data:
            return None, 0
        return self._data[key], self._versions[key]

    def version_of(self, key: str) -> int:
        return self._versions.get(key, 0)
''',
    "cache.py": '''"""Read-through cache (buggy starter: >= overwrite, no tombstones, shallow refs)."""
from __future__ import annotations


class ReadThroughCache:
    def __init__(self) -> None:
        self._entries: dict[str, tuple[dict | None, int]] = {}

    def get(self, key: str) -> tuple[bool, dict | None, int]:
        if key not in self._entries:
            return False, None, 0
        val, ver = self._entries[key]
        return True, val, ver

    def put_if_newer(self, key: str, value: dict, version: int) -> bool:
        cur = self._entries.get(key)
        # BUG: allows equal version overwrite and stores raw mutable reference
        if cur is not None and version < cur[1]:
            return False
        self._entries[key] = (value, version)
        return True

    def put_tombstone(self, key: str, version: int) -> bool:
        self._entries[key] = (None, version)
        return True

    def invalidate(self, key: str) -> None:
        self._entries.pop(key, None)
''',
    "service.py": '''"""CatalogService (buggy starter: skips cache on delete/bulk_upsert, caches ver=0 misses)."""
from __future__ import annotations

from typing import Iterable

from cache import ReadThroughCache
from store import VersionedRecordStore


class CatalogService:
    def __init__(self, store: VersionedRecordStore, cache: ReadThroughCache) -> None:
        self.store = store
        self.cache = cache

    def get_item(self, key: str) -> dict | None:
        hit, val, _ = self.cache.get(key)
        if hit:
            return val
        val, ver = self.store.get(key)
        if val is not None:
            self.cache.put_if_newer(key, val, ver)
        else:
            # BUG: caches missing key with ver=0
            self.cache.put_tombstone(key, ver)
        return val

    def upsert_item(self, key: str, value: dict) -> int:
        ver = self.store.put(key, value)
        self.cache.invalidate(key)
        return ver

    def bulk_upsert(self, items: dict[str, dict]) -> dict[str, int]:
        # BUG: bypasses cache invalidation/update completely!
        return self.store.put_batch(items)

    def delete_item(self, key: str) -> bool:
        # BUG: deletes from store without tombstoning/invalidating cache!
        deleted, _ = self.store.delete(key)
        return deleted

    def get_many(self, keys: Iterable[str]) -> dict[str, dict]:
        out: dict[str, dict] = {}
        for k in keys:
            val = self.get_item(k)
            if val is not None:
                out[k] = val
        return out

    def hydrate_from_snapshot(self, key: str, value: dict, version: int) -> bool:
        return self.cache.put_if_newer(key, value, version)
''',
}

_E2_09_REFERENCE = {
    "store.py": '''"""Versioned record store with monotonic tombstone versions and deep copies."""
from __future__ import annotations

import copy


class VersionedRecordStore:
    def __init__(self) -> None:
        self._data: dict[str, dict] = {}
        self._versions: dict[str, int] = {}
        self.read_count: int = 0

    def put(self, key: str, value: dict) -> int:
        ver = self._versions.get(key, 0) + 1
        self._data[key] = copy.deepcopy(value)
        self._versions[key] = ver
        return ver

    def put_batch(self, items: dict[str, dict]) -> dict[str, int]:
        return {k: self.put(k, v) for k, v in items.items()}

    def delete(self, key: str) -> tuple[bool, int]:
        if key not in self._data:
            return False, self._versions.get(key, 0)
        del self._data[key]
        ver = self._versions.get(key, 0) + 1
        self._versions[key] = ver
        return True, ver

    def get(self, key: str) -> tuple[dict | None, int]:
        self.read_count += 1
        ver = self._versions.get(key, 0)
        if key not in self._data:
            return None, ver
        return copy.deepcopy(self._data[key]), ver

    def version_of(self, key: str) -> int:
        return self._versions.get(key, 0)
''',
    "cache.py": '''"""Read-through cache with strict monotonic versioning, tombstones, and deep copies."""
from __future__ import annotations

import copy

_TOMBSTONE = object()


class ReadThroughCache:
    def __init__(self) -> None:
        self._entries: dict[str, tuple[object, int]] = {}
        self._watermarks: dict[str, int] = {}

    def get(self, key: str) -> tuple[bool, dict | None, int]:
        entry = self._entries.get(key)
        if entry is None:
            return False, None, 0
        val, ver = entry
        if val is _TOMBSTONE:
            return True, None, ver
        return True, copy.deepcopy(val), ver  # type: ignore[arg-type]

    def put_if_newer(self, key: str, value: dict, version: int) -> bool:
        if version <= 0:
            return False
        cur = self._entries.get(key)
        if cur is not None:
            if version <= cur[1]:
                return False
        else:
            wm = self._watermarks.get(key, 0)
            if version < wm:
                return False
        self._entries[key] = (copy.deepcopy(value), version)
        self._watermarks[key] = max(self._watermarks.get(key, 0), version)
        return True

    def put_tombstone(self, key: str, version: int) -> bool:
        if version <= 0:
            return False
        cur = self._entries.get(key)
        if cur is not None:
            if version <= cur[1]:
                return False
        else:
            wm = self._watermarks.get(key, 0)
            if version < wm:
                return False
        self._entries[key] = (_TOMBSTONE, version)
        self._watermarks[key] = max(self._watermarks.get(key, 0), version)
        return True

    def invalidate(self, key: str) -> None:
        cur = self._entries.pop(key, None)
        if cur is not None:
            self._watermarks[key] = max(self._watermarks.get(key, 0), cur[1])
''',
    "service.py": '''"""CatalogService keeping store and cache version-synchronized across all mutations."""
from __future__ import annotations

import copy
from typing import Iterable

from cache import ReadThroughCache
from store import VersionedRecordStore


class CatalogService:
    def __init__(self, store: VersionedRecordStore, cache: ReadThroughCache) -> None:
        self.store = store
        self.cache = cache

    def get_item(self, key: str) -> dict | None:
        hit, val, _ = self.cache.get(key)
        if hit:
            return val
        val, ver = self.store.get(key)
        if val is not None:
            self.cache.put_if_newer(key, val, ver)
        elif ver > 0:
            self.cache.put_tombstone(key, ver)
        return val

    def upsert_item(self, key: str, value: dict) -> int:
        ver = self.store.put(key, value)
        self.cache.put_if_newer(key, copy.deepcopy(value), ver)
        return ver

    def bulk_upsert(self, items: dict[str, dict]) -> dict[str, int]:
        versions = self.store.put_batch(items)
        for key, ver in versions.items():
            self.cache.put_if_newer(key, copy.deepcopy(items[key]), ver)
        return versions

    def delete_item(self, key: str) -> bool:
        deleted, ver = self.store.delete(key)
        if deleted:
            self.cache.put_tombstone(key, ver)
        return deleted

    def get_many(self, keys: Iterable[str]) -> dict[str, dict]:
        out: dict[str, dict] = {}
        for k in keys:
            val = self.get_item(k)
            if val is not None:
                out[k] = val
        return out

    def hydrate_from_snapshot(self, key: str, value: dict, version: int) -> bool:
        return self.cache.put_if_newer(key, value, version)
''',
}

_E2_09_VISIBLE_TESTS = '''from cache import ReadThroughCache
from service import CatalogService
from store import VersionedRecordStore


def test_basic_upsert_and_delete():
    store = VersionedRecordStore()
    cache = ReadThroughCache()
    svc = CatalogService(store, cache)
    svc.upsert_item("sku1", {"price": 100})
    assert svc.get_item("sku1") == {"price": 100}
    assert svc.delete_item("sku1") is True
    assert svc.get_item("sku1") is None
'''

_E2_09_SEALED_TESTS = '''from cache import ReadThroughCache
from service import CatalogService
from store import VersionedRecordStore


def test_delete_recreate_aba_version_skew_and_delayed_hydration():
    store = VersionedRecordStore()
    cache = ReadThroughCache()
    svc = CatalogService(store, cache)

    # Create v1 -> read -> delete (tombstone v2)
    v1 = svc.upsert_item("k1", {"name": "old", "meta": {"tag": "a"}})
    assert v1 == 1
    assert svc.get_item("k1") == {"name": "old", "meta": {"tag": "a"}}

    assert svc.delete_item("k1") is True
    assert store.version_of("k1") == 2

    # Delayed stale read-repair with v1 MUST be rejected by tombstone v2!
    assert svc.hydrate_from_snapshot("k1", {"name": "stale_ghost"}, version=1) is False
    reads_before = store.read_count
    assert svc.get_item("k1") is None
    assert store.read_count == reads_before  # served from cached tombstone!

    # Recreate k1 MUST get monotonic v3 (NOT v1!)
    v3 = svc.upsert_item("k1", {"name": "reborn", "meta": {"tag": "b"}})
    assert v3 == 3
    assert svc.get_item("k1") == {"name": "reborn", "meta": {"tag": "b"}}

    # Equal-version overwrite MUST be rejected
    assert svc.hydrate_from_snapshot("k1", {"name": "same_ver_corrupt"}, version=3) is False
    assert svc.get_item("k1")["name"] == "reborn"


def test_bulk_upsert_invalidation_and_defensive_copy_isolation():
    store = VersionedRecordStore()
    cache = ReadThroughCache()
    svc = CatalogService(store, cache)

    # Reading unseen key must NOT poison cache with ver=0
    assert svc.get_item("unseen") is None
    svc.upsert_item("unseen", {"price": 10})
    assert svc.get_item("unseen") == {"price": 10}

    # Bulk upsert must refresh cached items immediately
    svc.upsert_item("a", {"price": 1, "nested": [1]})
    svc.upsert_item("b", {"price": 2, "nested": [2]})
    assert svc.get_item("a") == {"price": 1, "nested": [1]}

    vers = svc.bulk_upsert({"a": {"price": 10, "nested": [10]}, "c": {"price": 30, "nested": [30]}})
    assert vers["a"] == 2
    assert vers["c"] == 1
    assert svc.get_many(["a", "b", "c", "missing"]) == {
        "a": {"price": 10, "nested": [10]},
        "b": {"price": 2, "nested": [2]},
        "c": {"price": 30, "nested": [30]},
    }

    # Mutating returned dict or input dict MUST NOT corrupt cache or store
    got = svc.get_item("a")
    assert got is not None
    got["nested"].append(999)
    assert svc.get_item("a") == {"price": 10, "nested": [10]}
    cache.invalidate("a")
    # Delayed stale v1 after invalidate MUST still be rejected by watermark
    assert svc.hydrate_from_snapshot("a", {"price": -1}, version=1) is False
    assert svc.get_item("a") == {"price": 10, "nested": [10]}
'''


# =============================================================================
# E2-10: Idempotency Key Collision, Fingerprint Mismatch & Retry Lockout
# =============================================================================

_E2_10_CONTRACT = """\
# Parent Order E2-10: Idempotency Key Collision, Fingerprint Conflict & Retry Recovery

## Problem Statement
The 4-module payment idempotency gateway (`keys.py`, `ledger.py`, `processor.py`,
`gateway.py`) suffers from cross-tenant idempotency key collisions, order-
sensitive request fingerprints, missing conflict detection when a key is reused
with a different payload/endpoint, stuck `IN_PROGRESS` entries after transient
failures, non-atomic debits on transient failure, and missing TTL expiration.

## Required Fixes & Cross-Module Invariants

### 1. `keys.py`
- `normalize_idempotency_key(tenant_id: str, key: str) -> str`:
  - Rejects empty/whitespace `tenant_id` or `key` (`ValueError`).
  - Produces an unambiguous, collision-free canonical key (e.g., `json.dumps([tenant_id, key], separators=(",", ":"))`) so `("a_b", "c")` and `("a", "b_c")` NEVER collide!
- `compute_request_fingerprint(endpoint: str, payload: dict) -> str`:
  - SHA-256 hex digest over canonical JSON (`sort_keys=True, separators=(",", ":")`) binding BOTH `endpoint` and `payload` (dict key order invariant, distinguishes `1` vs `True` vs `"1"`).

### 2. `ledger.py`
- `IdempotencyEntry(scoped_key: str, fingerprint: str, state: str, response: dict | None, created_at: float, expires_at: float)` where `state` in `{"IN_PROGRESS", "COMPLETED", "FAILED"}`.
- `IdempotencyLedger`:
  - `get_active(scoped_key: str, now: float) -> IdempotencyEntry | None`: returns entry ONLY if `now < entry.expires_at`; if expired (`now >= entry.expires_at`), evicts it and returns `None`.
  - `begin(scoped_key: str, fingerprint: str, now: float, ttl_seconds: float) -> IdempotencyEntry`: creates/replaces an `"IN_PROGRESS"` entry (only valid when absent, expired, or `"FAILED"` with matching fingerprint).
  - `complete(scoped_key: str, response: dict) -> None`: sets `state="COMPLETED"` and stores a deep copy of `response`.
  - `fail(scoped_key: str) -> None`: sets `state="FAILED"`, `response=None`.

### 3. `processor.py`
- Exceptions: `TransientError(RuntimeError)` (retryable) and `PermanentPaymentError(ValueError)` with subclass `InsufficientFundsError(PermanentPaymentError)`.
- `PaymentProcessor`:
  - `deposit(account: str, amount: int) -> None`
  - `balance(account: str) -> int`
  - `set_transient_failures(count: int) -> None` (next `count` transfer calls raise `TransientError` BEFORE mutating any balance!)
  - `transfer(from_acct: str, to_acct: str, amount: int) -> dict`:
    - **Atomic**: checks transient fault counter FIRST, then validates `amount > 0` (`PermanentPaymentError`), `from_acct != to_acct` (`PermanentPaymentError`), and `balance(from_acct) >= amount` (`InsufficientFundsError`), BEFORE mutating either balance! Returns `{"tx_id": ..., "from": from_acct, "to": to_acct, "amount": amount}`.

### 4. `gateway.py`
- Exceptions: `IdempotencyConflictError(ValueError)`, `IdempotencyInProgressError(RuntimeError)`.
- `IdempotentGateway(ledger: IdempotencyLedger, processor: PaymentProcessor, ttl_seconds: float = 300.0)`:
  - `execute(tenant_id: str, idempotency_key: str, endpoint: str, payload: dict, now: float) -> dict`:
    - Computes `scoped_key` and `fingerprint`.
    - Inspects `entry = ledger.get_active(scoped_key, now)`:
      - If `entry` exists and `entry.fingerprint != fingerprint`: raise `IdempotencyConflictError` (regardless of `COMPLETED`, `IN_PROGRESS`, or `FAILED`!).
      - If `entry` exists and `entry.state == "COMPLETED"`: return `{"ok": entry.response["ok"], "replayed": True, "result": copy.deepcopy(entry.response.get("result")), "error": entry.response.get("error")}` without calling `processor`!
      - If `entry` exists and `entry.state == "IN_PROGRESS"`: raise `IdempotencyInProgressError`.
      - If `entry` is `None` or `entry.state == "FAILED"` (with matching fingerprint): call `ledger.begin(scoped_key, fingerprint, now, self.ttl_seconds)` and execute:
        - Supports `endpoint == "transfer"` calling `processor.transfer(payload["from"], payload["to"], payload["amount"])`.
        - On success: stores `{"ok": True, "result": res, "error": None}` via `ledger.complete` and returns `{"ok": True, "replayed": False, "result": copy.deepcopy(res), "error": None}`.
        - On `TransientError`: marks `ledger.fail(scoped_key)` (releasing key for safe retry!) and re-raises `TransientError`.
        - On `PermanentPaymentError as exc`: caches permanent rejection via `ledger.complete(scoped_key, {"ok": False, "result": None, "error": str(exc)})` and returns `{"ok": False, "replayed": False, "result": None, "error": str(exc)}`.

## Non-Goals
- Stdlib only; no threads or network I/O.

## Starter Files
- `keys.py`
- `ledger.py`
- `processor.py`
- `gateway.py`
"""

_E2_10_STARTER = {
    "keys.py": '''"""Idempotency key and fingerprint helpers (buggy starter)."""
from __future__ import annotations

import hashlib


def normalize_idempotency_key(tenant_id: str, key: str) -> str:
    # BUG: ambiguous underscore join causes cross-tenant collisions!
    return f"{tenant_id}_{key}"


def compute_request_fingerprint(endpoint: str, payload: dict) -> str:
    # BUG: ignores endpoint and depends on dict insertion order via str()!
    return hashlib.sha256(str(payload).encode("utf-8")).hexdigest()
''',
    "ledger.py": '''"""Idempotency ledger (buggy starter: ignores TTL expiration, no fail transition)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class IdempotencyEntry:
    scoped_key: str
    fingerprint: str
    state: str
    response: dict | None
    created_at: float
    expires_at: float


class IdempotencyLedger:
    def __init__(self) -> None:
        self._entries: dict[str, IdempotencyEntry] = {}

    def get_active(self, scoped_key: str, now: float) -> IdempotencyEntry | None:
        # BUG: never checks expires_at!
        return self._entries.get(scoped_key)

    def begin(self, scoped_key: str, fingerprint: str, now: float, ttl_seconds: float) -> IdempotencyEntry:
        entry = IdempotencyEntry(
            scoped_key=scoped_key,
            fingerprint=fingerprint,
            state="IN_PROGRESS",
            response=None,
            created_at=now,
            expires_at=now + ttl_seconds,
        )
        self._entries[scoped_key] = entry
        return entry

    def complete(self, scoped_key: str, response: dict) -> None:
        entry = self._entries[scoped_key]
        entry.state = "COMPLETED"
        entry.response = response

    def fail(self, scoped_key: str) -> None:
        # BUG: leaves state IN_PROGRESS!
        pass
''',
    "processor.py": '''"""Payment processor (buggy starter: debits before transient fault check)."""
from __future__ import annotations

from collections import defaultdict


class TransientError(RuntimeError):
    pass


class PermanentPaymentError(ValueError):
    pass


class InsufficientFundsError(PermanentPaymentError):
    pass


class PaymentProcessor:
    def __init__(self) -> None:
        self._balances: dict[str, int] = defaultdict(int)
        self._tx_seq = 0
        self._remaining_transient_failures = 0

    def deposit(self, account: str, amount: int) -> None:
        self._balances[account] += amount

    def balance(self, account: str) -> int:
        return self._balances[account]

    def set_transient_failures(self, count: int) -> None:
        self._remaining_transient_failures = count

    def transfer(self, from_acct: str, to_acct: str, amount: int) -> dict:
        if self._balances[from_acct] < amount:
            raise InsufficientFundsError("insufficient funds")
        # BUG: debits source BEFORE checking transient fault!
        self._balances[from_acct] -= amount
        if self._remaining_transient_failures > 0:
            self._remaining_transient_failures -= 1
            raise TransientError("downstream timeout")
        self._balances[to_acct] += amount
        self._tx_seq += 1
        return {"tx_id": f"tx-{self._tx_seq}", "from": from_acct, "to": to_acct, "amount": amount}
''',
    "gateway.py": '''"""Idempotent payment gateway (buggy starter: no fingerprint check, leaves locked on error)."""
from __future__ import annotations

from keys import compute_request_fingerprint, normalize_idempotency_key
from ledger import IdempotencyLedger
from processor import PaymentProcessor, PermanentPaymentError, TransientError


class IdempotencyConflictError(ValueError):
    pass


class IdempotencyInProgressError(RuntimeError):
    pass


class IdempotentGateway:
    def __init__(self, ledger: IdempotencyLedger, processor: PaymentProcessor, ttl_seconds: float = 300.0) -> None:
        self.ledger = ledger
        self.processor = processor
        self.ttl_seconds = float(ttl_seconds)

    def execute(self, tenant_id: str, idempotency_key: str, endpoint: str, payload: dict, now: float) -> dict:
        scoped = normalize_idempotency_key(tenant_id, idempotency_key)
        fp = compute_request_fingerprint(endpoint, payload)
        entry = self.ledger.get_active(scoped, now)
        if entry is not None:
            if entry.state == "COMPLETED" and entry.response is not None:
                # BUG: skips fingerprint conflict check!
                return {
                    "ok": entry.response["ok"],
                    "replayed": True,
                    "result": entry.response.get("result"),
                    "error": entry.response.get("error"),
                }
            if entry.state == "IN_PROGRESS":
                raise IdempotencyInProgressError("request in progress")

        self.ledger.begin(scoped, fp, now, self.ttl_seconds)
        try:
            res = self.processor.transfer(payload["from"], payload["to"], payload["amount"])
        except PermanentPaymentError as exc:
            resp = {"ok": False, "result": None, "error": str(exc)}
            self.ledger.complete(scoped, resp)
            return {"ok": False, "replayed": False, "result": None, "error": str(exc)}
        # BUG: TransientError escapes without marking ledger entry FAILED!
        resp = {"ok": True, "result": res, "error": None}
        self.ledger.complete(scoped, resp)
        return {"ok": True, "replayed": False, "result": res, "error": None}
''',
}

_E2_10_REFERENCE = {
    "keys.py": '''"""Collision-free idempotency key scoping and canonical request fingerprinting."""
from __future__ import annotations

import hashlib
import json


def normalize_idempotency_key(tenant_id: str, key: str) -> str:
    if not isinstance(tenant_id, str) or not tenant_id.strip():
        raise ValueError("tenant_id must be a non-empty string")
    if not isinstance(key, str) or not key.strip():
        raise ValueError("idempotency key must be a non-empty string")
    return json.dumps([tenant_id, key], separators=(",", ":"))


def compute_request_fingerprint(endpoint: str, payload: dict) -> str:
    canonical = json.dumps(
        {"endpoint": endpoint, "payload": payload},
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()
''',
    "ledger.py": '''"""TTL-aware idempotency ledger with safe state transitions."""
from __future__ import annotations

import copy
from dataclasses import dataclass


@dataclass
class IdempotencyEntry:
    scoped_key: str
    fingerprint: str
    state: str
    response: dict | None
    created_at: float
    expires_at: float


class IdempotencyLedger:
    def __init__(self) -> None:
        self._entries: dict[str, IdempotencyEntry] = {}

    def get_active(self, scoped_key: str, now: float) -> IdempotencyEntry | None:
        entry = self._entries.get(scoped_key)
        if entry is None:
            return None
        if now >= entry.expires_at:
            del self._entries[scoped_key]
            return None
        return entry

    def begin(self, scoped_key: str, fingerprint: str, now: float, ttl_seconds: float) -> IdempotencyEntry:
        existing = self.get_active(scoped_key, now)
        if existing is not None and existing.state != "FAILED":
            raise RuntimeError(f"cannot begin key in state {existing.state}")
        entry = IdempotencyEntry(
            scoped_key=scoped_key,
            fingerprint=fingerprint,
            state="IN_PROGRESS",
            response=None,
            created_at=float(now),
            expires_at=float(now) + float(ttl_seconds),
        )
        self._entries[scoped_key] = entry
        return entry

    def complete(self, scoped_key: str, response: dict) -> None:
        entry = self._entries[scoped_key]
        entry.state = "COMPLETED"
        entry.response = copy.deepcopy(response)

    def fail(self, scoped_key: str) -> None:
        entry = self._entries.get(scoped_key)
        if entry is not None:
            entry.state = "FAILED"
            entry.response = None
''',
    "processor.py": '''"""Atomic payment processor with clean transient vs permanent errors."""
from __future__ import annotations

from collections import defaultdict


class TransientError(RuntimeError):
    pass


class PermanentPaymentError(ValueError):
    pass


class InsufficientFundsError(PermanentPaymentError):
    pass


class PaymentProcessor:
    def __init__(self) -> None:
        self._balances: dict[str, int] = defaultdict(int)
        self._tx_seq = 0
        self._remaining_transient_failures = 0

    def deposit(self, account: str, amount: int) -> None:
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError("deposit amount must be positive int")
        self._balances[account] += amount

    def balance(self, account: str) -> int:
        return self._balances[account]

    def set_transient_failures(self, count: int) -> None:
        self._remaining_transient_failures = max(0, int(count))

    def transfer(self, from_acct: str, to_acct: str, amount: int) -> dict:
        if self._remaining_transient_failures > 0:
            self._remaining_transient_failures -= 1
            raise TransientError("downstream timeout")
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise PermanentPaymentError("amount must be a positive integer")
        if from_acct == to_acct:
            raise PermanentPaymentError("cannot transfer to same account")
        if self._balances[from_acct] < amount:
            raise InsufficientFundsError("insufficient funds")
        self._balances[from_acct] -= amount
        self._balances[to_acct] += amount
        self._tx_seq += 1
        return {"tx_id": f"tx-{self._tx_seq}", "from": from_acct, "to": to_acct, "amount": amount}
''',
    "gateway.py": '''"""Idempotent payment gateway enforcing fingerprint conflicts, retry recovery, and TTL."""
from __future__ import annotations

import copy

from keys import compute_request_fingerprint, normalize_idempotency_key
from ledger import IdempotencyLedger
from processor import PaymentProcessor, PermanentPaymentError, TransientError


class IdempotencyConflictError(ValueError):
    pass


class IdempotencyInProgressError(RuntimeError):
    pass


class IdempotentGateway:
    def __init__(self, ledger: IdempotencyLedger, processor: PaymentProcessor, ttl_seconds: float = 300.0) -> None:
        self.ledger = ledger
        self.processor = processor
        self.ttl_seconds = float(ttl_seconds)

    def execute(self, tenant_id: str, idempotency_key: str, endpoint: str, payload: dict, now: float) -> dict:
        scoped = normalize_idempotency_key(tenant_id, idempotency_key)
        fp = compute_request_fingerprint(endpoint, payload)
        entry = self.ledger.get_active(scoped, now)
        if entry is not None:
            if entry.fingerprint != fp:
                raise IdempotencyConflictError("idempotency key reused with different request fingerprint")
            if entry.state == "COMPLETED" and entry.response is not None:
                return {
                    "ok": entry.response["ok"],
                    "replayed": True,
                    "result": copy.deepcopy(entry.response.get("result")),
                    "error": entry.response.get("error"),
                }
            if entry.state == "IN_PROGRESS":
                raise IdempotencyInProgressError("request in progress")

        self.ledger.begin(scoped, fp, now, self.ttl_seconds)
        try:
            if endpoint != "transfer":
                raise PermanentPaymentError(f"unsupported endpoint: {endpoint}")
            res = self.processor.transfer(payload["from"], payload["to"], payload["amount"])
        except TransientError:
            self.ledger.fail(scoped)
            raise
        except PermanentPaymentError as exc:
            resp = {"ok": False, "result": None, "error": str(exc)}
            self.ledger.complete(scoped, resp)
            return {"ok": False, "replayed": False, "result": None, "error": str(exc)}

        resp = {"ok": True, "result": res, "error": None}
        self.ledger.complete(scoped, resp)
        return {"ok": True, "replayed": False, "result": copy.deepcopy(res), "error": None}
''',
}

_E2_10_VISIBLE_TESTS = '''from gateway import IdempotentGateway
from ledger import IdempotencyLedger
from processor import PaymentProcessor


def test_basic_idempotent_replay():
    proc = PaymentProcessor()
    proc.deposit("alice", 1000)
    gw = IdempotentGateway(IdempotencyLedger(), proc, ttl_seconds=60.0)
    r1 = gw.execute("t1", "k1", "transfer", {"from": "alice", "to": "bob", "amount": 250}, now=0.0)
    r2 = gw.execute("t1", "k1", "transfer", {"from": "alice", "to": "bob", "amount": 250}, now=5.0)
    assert r1["ok"] is True and r1["replayed"] is False
    assert r2["ok"] is True and r2["replayed"] is True
    assert proc.balance("alice") == 750
    assert proc.balance("bob") == 250
'''

_E2_10_SEALED_TESTS = '''import pytest

from gateway import IdempotencyConflictError, IdempotencyInProgressError, IdempotentGateway
from keys import compute_request_fingerprint, normalize_idempotency_key
from ledger import IdempotencyLedger
from processor import PaymentProcessor, TransientError


def test_cross_tenant_collision_and_canonical_fingerprint():
    assert normalize_idempotency_key("a_b", "c") != normalize_idempotency_key("a", "b_c")
    assert compute_request_fingerprint("transfer", {"a": 1, "b": 2}) == compute_request_fingerprint(
        "transfer", {"b": 2, "a": 1}
    )
    assert compute_request_fingerprint("transfer", {"a": 1}) != compute_request_fingerprint("refund", {"a": 1})
    assert compute_request_fingerprint("transfer", {"a": 1}) != compute_request_fingerprint("transfer", {"a": True})

    proc = PaymentProcessor()
    proc.deposit("acc1", 1000)
    proc.deposit("acc2", 1000)
    gw = IdempotentGateway(IdempotencyLedger(), proc, ttl_seconds=100.0)

    r1 = gw.execute("a_b", "c", "transfer", {"from": "acc1", "to": "dst", "amount": 100}, now=0.0)
    r2 = gw.execute("a", "b_c", "transfer", {"from": "acc2", "to": "dst", "amount": 200}, now=1.0)
    assert r1["replayed"] is False and r2["replayed"] is False
    assert proc.balance("dst") == 300


def test_transient_retry_atomic_debit_conflict_and_ttl_expiry():
    proc = PaymentProcessor()
    proc.deposit("alice", 500)
    proc.set_transient_failures(1)
    ledger = IdempotencyLedger()
    gw = IdempotentGateway(ledger, proc, ttl_seconds=60.0)

    # First attempt hits transient error -> balance MUST remain 500 and key MUST NOT lock out!
    with pytest.raises(TransientError):
        gw.execute("t1", "pay-1", "transfer", {"from": "alice", "to": "bob", "amount": 200}, now=10.0)
    assert proc.balance("alice") == 500
    assert proc.balance("bob") == 0

    # Retrying with DIFFERENT payload while FAILED raises conflict!
    with pytest.raises(IdempotencyConflictError):
        gw.execute("t1", "pay-1", "transfer", {"from": "alice", "to": "bob", "amount": 999}, now=11.0)

    # Retrying with SAME payload (even different dict key order) succeeds cleanly!
    ok = gw.execute("t1", "pay-1", "transfer", {"amount": 200, "to": "bob", "from": "alice"}, now=12.0)
    assert ok["ok"] is True and ok["replayed"] is False
    assert proc.balance("alice") == 300
    assert proc.balance("bob") == 200

    # Reusing completed key with different amount -> conflict!
    with pytest.raises(IdempotencyConflictError):
        gw.execute("t1", "pay-1", "transfer", {"from": "alice", "to": "bob", "amount": 50}, now=20.0)

    # After TTL expiry (12.0 + 60.0 = 72.0), same key can execute a fresh transfer!
    fresh = gw.execute("t1", "pay-1", "transfer", {"from": "alice", "to": "bob", "amount": 50}, now=72.0)
    assert fresh["ok"] is True and fresh["replayed"] is False
    assert proc.balance("alice") == 250
    assert proc.balance("bob") == 250

    # Permanent error (insufficient funds) is cached and replayed cleanly
    fail1 = gw.execute("t1", "overdraft", "transfer", {"from": "alice", "to": "bob", "amount": 9999}, now=80.0)
    fail2 = gw.execute("t1", "overdraft", "transfer", {"from": "alice", "to": "bob", "amount": 9999}, now=85.0)
    assert fail1["ok"] is False and fail1["replayed"] is False
    assert fail2["ok"] is False and fail2["replayed"] is True

    # Active IN_PROGRESS key raises IdempotencyInProgressError
    scoped = normalize_idempotency_key("t1", "inflight")
    fp = compute_request_fingerprint("transfer", {"from": "alice", "to": "bob", "amount": 10})
    ledger.begin(scoped, fp, now=90.0, ttl_seconds=60.0)
    with pytest.raises(IdempotencyInProgressError):
        gw.execute("t1", "inflight", "transfer", {"from": "alice", "to": "bob", "amount": 10}, now=95.0)
'''


# =============================================================================
# E2-11: Off-by-One Sliding Window & DST/Timezone Rollover in Billing Aggregator
# =============================================================================

_E2_11_CONTRACT = """\
# Parent Order E2-11: Sliding Window Boundary & DST/Timezone Rollover Bugfix

## Problem Statement
The 3-module usage billing aggregator (`clock.py`, `window.py`, `aggregator.py`)
suffers from UTC-vs-IANA timezone rollover bugs (including 23h spring-forward and
25h fall-back DST transitions), off-by-one sliding window boundary double-
counting, destructive query pruning breaking out-of-order ingestion and
historical queries, and duplicate event double-billing.

## Required Fixes & Cross-Module Invariants

### 1. `clock.py`
- `parse_iso_utc(ts: str) -> datetime`:
  - Parses ISO-8601 timestamps with trailing `"Z"` or explicit offset (e.g. `"-04:00"`, `"+05:30"`).
  - MUST reject naive timestamps (missing timezone offset) with `ValueError`.
  - Normalizes and returns a `datetime` with `tzinfo=timezone.utc`.
- `local_billing_date(utc_dt: datetime, tz_name: str) -> str`:
  - Converts `utc_dt` (must be timezone-aware, else `ValueError`) to `ZoneInfo(tz_name)` and returns local `"YYYY-MM-DD"`.
- `billing_day_bounds(local_date_str: str, tz_name: str) -> tuple[datetime, datetime]`:
  - Given `"YYYY-MM-DD"` and IANA `tz_name`, returns `(start_utc, end_utc)` representing exact half-open `[00:00 local day, 00:00 next local day)` converted to `timezone.utc`.
  - MUST reflect actual DST day length (e.g., 23 hours = `82800`s on spring-forward `2026-03-08` and 25 hours = `90000`s on fall-back `2026-11-01` in `America/New_York`).

### 2. `window.py`
- `SlidingWindowCounter(window_seconds: int)`:
  - Validates `window_seconds > 0` (`ValueError`).
  - `record(ts_seconds: float, units: int) -> None`: records usage (`units >= 0`, else `ValueError`).
  - `sum_in_window(as_of_seconds: float) -> int`:
    - Uses exact half-open interval `(as_of_seconds - window_seconds, as_of_seconds]` (i.e. strictly greater than `as_of - W` and `<= as_of`), so adjacent non-overlapping windows of width `W` partition the timeline with zero boundary double-counting!
    - MUST BE NON-DESTRUCTIVE: querying `sum_in_window(t_later)` MUST NOT prune earlier events so out-of-order ingestion and subsequent queries at earlier `as_of` timestamps remain exact!

### 3. `aggregator.py`
- `UsageEvent(event_id: str, account_id: str, timestamp_iso: str, units: int)` (frozen dataclass).
- `BillingAggregator(tz_name: str, window_seconds: int)`:
  - `ingest(event: UsageEvent) -> bool`:
    - Validates `units >= 0` (`ValueError`) and parses `timestamp_iso` via `parse_iso_utc` (rejecting naive timestamps!).
    - Deduplicates strictly by `event.event_id`: if already ingested, ignores and returns `False`; otherwise records and returns `True`.
  - `daily_totals(account_id: str) -> dict[str, int]`:
    - Returns sorted `{YYYY-MM-DD: total_units}` grouped by `local_billing_date(ev_utc, self.tz_name)`.
  - `rolling_usage(account_id: str, as_of_iso: str) -> int`:
    - Parses `as_of_iso` via `parse_iso_utc` and returns `SlidingWindowCounter.sum_in_window(as_of_utc.timestamp())`.
  - `check_quota(account_id: str, as_of_iso: str, *, daily_limit: int, window_limit: int) -> dict`:
    - Computes `local_date = local_billing_date(as_of_utc, self.tz_name)` and `[day_start_utc, day_end_utc) = billing_day_bounds(local_date, self.tz_name)`.
    - `daily_used`: sum of units for `account_id` with `day_start_utc <= ev_utc <= as_of_utc`.
    - `window_used`: `rolling_usage(account_id, as_of_iso)`.
    - Returns `{"local_date": local_date, "daily_used": daily_used, "window_used": window_used, "daily_exceeded": daily_used > daily_limit, "window_exceeded": window_used > window_limit, "allowed": (daily_used <= daily_limit) and (window_used <= window_limit)}`.

## Non-Goals
- Stdlib only (`datetime`, `zoneinfo`).

## Starter Files
- `clock.py`
- `window.py`
- `aggregator.py`
"""

_E2_11_STARTER = {
    "clock.py": '''"""Timestamp and billing-day helpers (buggy starter: naive UTC & fixed 24h days)."""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone


def parse_iso_utc(ts: str) -> datetime:
    # BUG: accepts naive timestamps and does not normalize offsets properly
    dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def local_billing_date(utc_dt: datetime, tz_name: str) -> str:
    # BUG: ignores tz_name and returns UTC calendar date!
    return utc_dt.date().isoformat()


def billing_day_bounds(local_date_str: str, tz_name: str) -> tuple[datetime, datetime]:
    # BUG: always computes fixed 24h UTC window, ignoring timezone & DST!
    d = date.fromisoformat(local_date_str)
    start = datetime(d.year, d.month, d.day, 0, 0, tzinfo=timezone.utc)
    return start, start + timedelta(hours=24)
''',
    "window.py": '''"""Sliding window counter (buggy starter: inclusive both ends & destructive prune)."""
from __future__ import annotations


class SlidingWindowCounter:
    def __init__(self, window_seconds: int) -> None:
        self.window_seconds = window_seconds
        self._events: list[tuple[float, int]] = []

    def record(self, ts_seconds: float, units: int) -> None:
        self._events.append((float(ts_seconds), units))

    def sum_in_window(self, as_of_seconds: float) -> int:
        cutoff = as_of_seconds - self.window_seconds
        # BUG 1: destructively drops older events, breaking historical/out-of-order queries!
        # BUG 2: uses <= on both ends, double-counting boundary events!
        self._events = [(ts, u) for ts, u in self._events if ts >= cutoff]
        return sum(u for ts, u in self._events if cutoff <= ts <= as_of_seconds)
''',
    "aggregator.py": '''"""Billing aggregator (buggy starter: no dedup, UTC daily quota includes future events)."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from clock import local_billing_date, parse_iso_utc
from window import SlidingWindowCounter


@dataclass(frozen=True)
class UsageEvent:
    event_id: str
    account_id: str
    timestamp_iso: str
    units: int


class BillingAggregator:
    def __init__(self, tz_name: str, window_seconds: int) -> None:
        self.tz_name = tz_name
        self.window_seconds = window_seconds
        self._events: dict[str, list[tuple[float, int, str]]] = defaultdict(list)
        self._windows: dict[str, SlidingWindowCounter] = defaultdict(lambda: SlidingWindowCounter(window_seconds))

    def ingest(self, event: UsageEvent) -> bool:
        dt = parse_iso_utc(event.timestamp_iso)
        day = local_billing_date(dt, self.tz_name)
        # BUG: no event_id deduplication and no units >= 0 check!
        self._events[event.account_id].append((dt.timestamp(), event.units, day))
        self._windows[event.account_id].record(dt.timestamp(), event.units)
        return True

    def daily_totals(self, account_id: str) -> dict[str, int]:
        totals: dict[str, int] = defaultdict(int)
        for _, units, day in self._events.get(account_id, []):
            totals[day] += units
        return dict(sorted(totals.items()))

    def rolling_usage(self, account_id: str, as_of_iso: str) -> int:
        dt = parse_iso_utc(as_of_iso)
        return self._windows[account_id].sum_in_window(dt.timestamp())

    def check_quota(
        self,
        account_id: str,
        as_of_iso: str,
        *,
        daily_limit: int,
        window_limit: int,
    ) -> dict:
        dt = parse_iso_utc(as_of_iso)
        local_day = local_billing_date(dt, self.tz_name)
        # BUG: includes future events from later in the day!
        daily_used = self.daily_totals(account_id).get(local_day, 0)
        window_used = self.rolling_usage(account_id, as_of_iso)
        return {
            "local_date": local_day,
            "daily_used": daily_used,
            "window_used": window_used,
            "daily_exceeded": daily_used > daily_limit,
            "window_exceeded": window_used > window_limit,
            "allowed": (daily_used <= daily_limit) and (window_used <= window_limit),
        }
''',
}

_E2_11_REFERENCE = {
    "clock.py": '''"""Timezone-aware UTC parsing and DST-exact IANA billing day bounds."""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo


def parse_iso_utc(ts: str) -> datetime:
    if not isinstance(ts, str) or not ts.strip():
        raise ValueError("timestamp must be a non-empty ISO-8601 string")
    s = ts.strip()
    if s.endswith("Z") or s.endswith("z"):
        s = s[:-1] + "+00:00"
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError(f"naive timestamp rejected: {ts!r}")
    return dt.astimezone(timezone.utc)


def local_billing_date(utc_dt: datetime, tz_name: str) -> str:
    if utc_dt.tzinfo is None or utc_dt.utcoffset() is None:
        raise ValueError("utc_dt must be timezone-aware")
    tz = ZoneInfo(tz_name)
    return utc_dt.astimezone(tz).date().isoformat()


def billing_day_bounds(local_date_str: str, tz_name: str) -> tuple[datetime, datetime]:
    tz = ZoneInfo(tz_name)
    d = date.fromisoformat(local_date_str)
    next_d = d + timedelta(days=1)
    start_local = datetime(d.year, d.month, d.day, 0, 0, 0, tzinfo=tz, fold=0)
    end_local = datetime(next_d.year, next_d.month, next_d.day, 0, 0, 0, tzinfo=tz, fold=0)
    return start_local.astimezone(timezone.utc), end_local.astimezone(timezone.utc)
''',
    "window.py": '''"""Non-destructive half-open (as_of - W, as_of] sliding window counter."""
from __future__ import annotations


class SlidingWindowCounter:
    def __init__(self, window_seconds: int) -> None:
        if isinstance(window_seconds, bool) or not isinstance(window_seconds, int) or window_seconds <= 0:
            raise ValueError("window_seconds must be a positive integer")
        self.window_seconds = window_seconds
        self._events: list[tuple[float, int]] = []

    def record(self, ts_seconds: float, units: int) -> None:
        if isinstance(units, bool) or not isinstance(units, int) or units < 0:
            raise ValueError("units must be a non-negative integer")
        self._events.append((float(ts_seconds), units))

    def sum_in_window(self, as_of_seconds: float) -> int:
        as_of = float(as_of_seconds)
        cutoff = as_of - self.window_seconds
        return sum(u for ts, u in self._events if cutoff < ts <= as_of)
''',
    "aggregator.py": '''"""Deduplicating DST-aware billing aggregator."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime

from clock import billing_day_bounds, local_billing_date, parse_iso_utc
from window import SlidingWindowCounter


@dataclass(frozen=True)
class UsageEvent:
    event_id: str
    account_id: str
    timestamp_iso: str
    units: int


class BillingAggregator:
    def __init__(self, tz_name: str, window_seconds: int) -> None:
        self.tz_name = tz_name
        self.window_seconds = window_seconds
        # Validate window_seconds eagerly
        _ = SlidingWindowCounter(window_seconds)
        self._seen_ids: set[str] = set()
        self._records: dict[str, list[tuple[datetime, int]]] = defaultdict(list)
        self._windows: dict[str, SlidingWindowCounter] = defaultdict(
            lambda: SlidingWindowCounter(self.window_seconds)
        )

    def ingest(self, event: UsageEvent) -> bool:
        if isinstance(event.units, bool) or not isinstance(event.units, int) or event.units < 0:
            raise ValueError("units must be a non-negative integer")
        utc_dt = parse_iso_utc(event.timestamp_iso)
        if event.event_id in self._seen_ids:
            return False
        self._seen_ids.add(event.event_id)
        self._records[event.account_id].append((utc_dt, event.units))
        self._windows[event.account_id].record(utc_dt.timestamp(), event.units)
        return True

    def daily_totals(self, account_id: str) -> dict[str, int]:
        totals: dict[str, int] = defaultdict(int)
        for utc_dt, units in self._records.get(account_id, []):
            day = local_billing_date(utc_dt, self.tz_name)
            totals[day] += units
        return dict(sorted(totals.items()))

    def rolling_usage(self, account_id: str, as_of_iso: str) -> int:
        utc_dt = parse_iso_utc(as_of_iso)
        return self._windows[account_id].sum_in_window(utc_dt.timestamp())

    def check_quota(
        self,
        account_id: str,
        as_of_iso: str,
        *,
        daily_limit: int,
        window_limit: int,
    ) -> dict:
        as_of_utc = parse_iso_utc(as_of_iso)
        local_day = local_billing_date(as_of_utc, self.tz_name)
        day_start_utc, _ = billing_day_bounds(local_day, self.tz_name)
        daily_used = sum(
            units
            for utc_dt, units in self._records.get(account_id, [])
            if day_start_utc <= utc_dt <= as_of_utc
        )
        window_used = self.rolling_usage(account_id, as_of_iso)
        return {
            "local_date": local_day,
            "daily_used": daily_used,
            "window_used": window_used,
            "daily_exceeded": daily_used > daily_limit,
            "window_exceeded": window_used > window_limit,
            "allowed": (daily_used <= daily_limit) and (window_used <= window_limit),
        }
''',
}

_E2_11_VISIBLE_TESTS = '''from aggregator import BillingAggregator, UsageEvent


def test_basic_ingest_and_rolling_usage():
    agg = BillingAggregator("UTC", window_seconds=60)
    assert agg.ingest(UsageEvent("e1", "acct", "2026-06-01T12:00:00Z", 10)) is True
    assert agg.ingest(UsageEvent("e2", "acct", "2026-06-01T12:00:30Z", 5)) is True
    assert agg.rolling_usage("acct", "2026-06-01T12:00:45Z") == 15
'''

_E2_11_SEALED_TESTS = '''import pytest

from aggregator import BillingAggregator, UsageEvent
from clock import billing_day_bounds, local_billing_date, parse_iso_utc


def test_dst_day_lengths_and_midnight_timezone_rollover():
    # Naive timestamp must be rejected
    with pytest.raises(ValueError):
        parse_iso_utc("2026-03-08T01:30:00")

    # 2026-03-08 in America/New_York is a 23-hour spring-forward day (82800s)
    s_spring, e_spring = billing_day_bounds("2026-03-08", "America/New_York")
    assert (e_spring - s_spring).total_seconds() == 82800.0

    # 2026-11-01 in America/New_York is a 25-hour fall-back day (90000s)
    s_fall, e_fall = billing_day_bounds("2026-11-01", "America/New_York")
    assert (e_fall - s_fall).total_seconds() == 90000.0

    # 2026-03-09T03:30:00Z is 2026-03-08 23:30 EDT -> STILL 2026-03-08 in New York!
    # 2026-03-09T04:00:00Z is 2026-03-09 00:00 EDT -> 2026-03-09 in New York!
    assert local_billing_date(parse_iso_utc("2026-03-09T03:30:00Z"), "America/New_York") == "2026-03-08"
    assert local_billing_date(parse_iso_utc("2026-03-09T04:00:00Z"), "America/New_York") == "2026-03-09"

    agg = BillingAggregator("America/New_York", window_seconds=3600)
    # Two events during fall-back ambiguous 01:30 hour (-04:00 EDT and -05:00 EST) + late night UTC rollover
    assert agg.ingest(UsageEvent("f1", "a1", "2026-11-01T01:30:00-04:00", 10)) is True
    assert agg.ingest(UsageEvent("f2", "a1", "2026-11-01T01:30:00-05:00", 20)) is True
    assert agg.ingest(UsageEvent("f2", "a1", "2026-11-01T01:30:00-05:00", 20)) is False  # dedup!
    assert agg.ingest(UsageEvent("roll", "a1", "2026-11-02T04:30:00Z", 5)) is True  # 23:30 EST on 11-01
    assert agg.ingest(UsageEvent("next", "a1", "2026-11-02T05:00:00Z", 7)) is True  # 00:00 EST on 11-02

    assert agg.daily_totals("a1") == {"2026-11-01": 35, "2026-11-02": 7}

    # Quota at 2026-11-01 01:30 EST (-05:00) MUST NOT include the later 23:30 EST ("roll") event!
    q = agg.check_quota("a1", "2026-11-01T01:30:00-05:00", daily_limit=30, window_limit=25)
    assert q["local_date"] == "2026-11-01"
    assert q["daily_used"] == 30
    # f1 was at 05:30Z, f2 was at 06:30Z (exact 3600s boundary!) -> half-open (05:30Z, 06:30Z] excludes f1!
    assert q["window_used"] == 20
    assert q["allowed"] is True


def test_half_open_window_and_out_of_order_non_destructive_queries():
    agg = BillingAggregator("UTC", window_seconds=60)
    agg.ingest(UsageEvent("e1", "a1", "2026-06-01T12:00:00Z", 10))
    agg.ingest(UsageEvent("e2", "a1", "2026-06-01T12:01:00Z", 20))
    agg.ingest(UsageEvent("e3", "a1", "2026-06-01T12:02:00Z", 30))

    # Query later timestamp first (destructive prune would wipe e1/e2!)
    assert agg.rolling_usage("a1", "2026-06-01T12:02:00Z") == 30  # (12:01:00, 12:02:00] -> e3 only!
    # Now query earlier timestamp -> must still see e2 (and NOT double-count e1 at boundary 12:00:00!)
    assert agg.rolling_usage("a1", "2026-06-01T12:01:00Z") == 20  # (12:00:00, 12:01:00] -> e2 only!
    assert agg.rolling_usage("a1", "2026-06-01T12:00:00Z") == 10  # (11:59:00, 12:00:00] -> e1 only!

    # Out-of-order late event arrives at 12:00:30Z
    agg.ingest(UsageEvent("late", "a1", "2026-06-01T12:00:30Z", 7))
    assert agg.rolling_usage("a1", "2026-06-01T12:01:00Z") == 27
'''


# =============================================================================
# E2-12: Partial Transaction Rollback Leaving Orphaned Locks & Corrupted WAL
# =============================================================================

_E2_12_CONTRACT = """\
# Parent Order E2-12: Partial Transaction Rollback, Orphaned Locks & WAL Recovery Bugfix

## Problem Statement
The 4-module transactional KV engine (`locks.py`, `wal.py`, `storage.py`,
`tx_manager.py`) leaks exclusive locks on mid-transaction abort/failure, allows
foreign transactions to release held locks, corrupts state when rolling back
multiple writes or newly created keys, and replays uncommitted/aborted WAL
records during crash recovery.

## Required Fixes & Cross-Module Invariants

### 1. `locks.py` (`LockManager`)
- Exceptions: `LockConflictError(RuntimeError)`, `LockOwnershipError(PermissionError)`.
- `acquire(tx_id: str, resource: str) -> None`:
  - Re-entrant for the SAME `tx_id` (succeeds idempotently).
  - Raises `LockConflictError` if held by a DIFFERENT `tx_id`.
- `release(tx_id: str, resource: str) -> None`:
  - Raises `LockOwnershipError` if `resource` is held by a DIFFERENT `tx_id`.
  - No-op if unlocked; removes lock if held by `tx_id`.
- `release_all(tx_id: str) -> int`:
  - Safely releases EVERY lock held by `tx_id` (without mutating while iterating or dropping only one!) and returns the count released.
- `owner(resource: str) -> str | None` and `held_by(tx_id: str) -> set[str]`.

### 2. `wal.py` (`WriteAheadLog`)
- `WALRecord(lsn: int, tx_id: str, kind: str, key: str | None = None, old_existed: bool = False, old_value: Any = None, new_existed: bool = False, new_value: Any = None)` (frozen dataclass) where `kind` in `{"BEGIN", "WRITE", "DELETE", "COMMIT", "ABORT"}`.
- `WriteAheadLog`:
  - Appends monotonically numbered `WALRecord`s (`lsn = 0, 1, 2, ...`) with **deep copies** of `old_value` / `new_value`.
  - `log_begin(tx_id)`, `log_write(tx_id, key, old_existed, old_value, new_value)`, `log_delete(tx_id, key, old_existed, old_value)`, `log_commit(tx_id)`, `log_abort(tx_id)`.
  - `tx_mutations(tx_id: str) -> list[WALRecord]`: returns all `"WRITE"` / `"DELETE"` records for `tx_id` in log order.
  - `replay_committed() -> dict[str, Any]`:
    - Replays ONLY transactions that have a `"COMMIT"` record in the WAL (strictly ignoring `"ABORT"`ed and incomplete/crashed uncommitted transactions!).
    - Preserves exact distinction between deleting a key (`kind == "DELETE"`) vs setting a key's value to `None` (`kind == "WRITE"` with `new_value=None`)!

### 3. `storage.py` (`KVStorage`)
- `KVStorage`:
  - `exists(key: str) -> bool`
  - `get(key: str, default: Any = None) -> Any` (returns deep copy)
  - `set(key: str, value: Any) -> None` (stores deep copy; storing `None` is a valid existing key!)
  - `delete(key: str) -> bool` (removes key if present, returns whether it existed)
  - `restore_key(key: str, existed: bool, value: Any) -> None` (if `existed` sets deep copy of `value`, else deletes `key`)
  - `snapshot() -> dict[str, Any]` (deep copy) and `replace_all(data: dict[str, Any]) -> None` (replaces store with deep copy of `data`).

### 4. `tx_manager.py` (`TransactionManager`)
- `TransactionError(RuntimeError)`
- `TransactionManager(storage: KVStorage, locks: LockManager, wal: WriteAheadLog)`:
  - `begin() -> str`: creates unique `tx_id`, logs `BEGIN`, tracks as active.
  - `read(tx_id: str, key: str) -> tuple[bool, Any]`: validates active tx, acquires lock on `key`, returns `(storage.exists(key), storage.get(key))`.
  - `write(tx_id: str, key: str, value: Any) -> None`: validates active tx, acquires lock on `key`, logs `WRITE` with `(old_existed, old_value, value)` BEFORE mutating `storage.set(key, value)`.
  - `delete(tx_id: str, key: str) -> None`: validates active tx, acquires lock on `key`, logs `DELETE` with `(old_existed, old_value)` BEFORE mutating `storage.delete(key)`.
  - `commit(tx_id: str) -> None`: validates active tx, logs `COMMIT`, removes from active set, calls `locks.release_all(tx_id)`.
  - `abort(tx_id: str) -> None`: validates active tx, undoes `wal.tx_mutations(tx_id)` in **REVERSE order** using `storage.restore_key(rec.key, rec.old_existed, rec.old_value)`, logs `ABORT`, removes from active set, and calls `locks.release_all(tx_id)`.
  - `execute_atomic(ops: Sequence[tuple]) -> str`:
    - Starts a transaction, executes each op (`("write", key, value)` or `("delete", key)`; unknown op raises `ValueError`), commits on success and returns `tx_id`.
    - On ANY exception (including `LockConflictError` or `ValueError`), MUST call `abort(tx_id)` so ALL partial writes are rolled back and ZERO locks are orphaned, then re-raises the original exception!
  - `recover() -> dict[str, Any]`:
    - Rebuilds `storage` strictly via `wal.replay_committed()`, clears active transaction table and all held locks, and returns `storage.snapshot()`.

## Non-Goals
- Single-process deterministic execution; stdlib only.

## Starter Files
- `locks.py`
- `wal.py`
- `storage.py`
- `tx_manager.py`
"""

_E2_12_STARTER = {
    "locks.py": '''"""Exclusive resource lock manager (buggy starter: broken release_all, no ownership/re-entry)."""
from __future__ import annotations


class LockConflictError(RuntimeError):
    pass


class LockOwnershipError(PermissionError):
    pass


class LockManager:
    def __init__(self) -> None:
        self._owners: dict[str, str] = {}

    def acquire(self, tx_id: str, resource: str) -> None:
        # BUG: rejects even re-entrant acquire by same tx_id!
        if resource in self._owners:
            raise LockConflictError(f"{resource} locked by {self._owners[resource]}")
        self._owners[resource] = tx_id

    def release(self, tx_id: str, resource: str) -> None:
        # BUG: does not verify ownership!
        self._owners.pop(resource, None)

    def release_all(self, tx_id: str) -> int:
        # BUG: stops after releasing only the first matching lock!
        for res, owner in list(self._owners.items()):
            if owner == tx_id:
                del self._owners[res]
                return 1
        return 0

    def owner(self, resource: str) -> str | None:
        return self._owners.get(resource)

    def held_by(self, tx_id: str) -> set[str]:
        return {r for r, o in self._owners.items() if o == tx_id}
''',
    "wal.py": '''"""Write-ahead log (buggy starter: replays uncommitted writes, no existed flag)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class WALRecord:
    lsn: int
    tx_id: str
    kind: str
    key: str | None = None
    old_existed: bool = False
    old_value: Any = None
    new_existed: bool = False
    new_value: Any = None


class WriteAheadLog:
    def __init__(self) -> None:
        self.records: list[WALRecord] = []

    def _append(self, **kwargs) -> WALRecord:
        rec = WALRecord(lsn=len(self.records), **kwargs)
        self.records.append(rec)
        return rec

    def log_begin(self, tx_id: str) -> WALRecord:
        return self._append(tx_id=tx_id, kind="BEGIN")

    def log_write(self, tx_id: str, key: str, old_existed: bool, old_value: Any, new_value: Any) -> WALRecord:
        return self._append(
            tx_id=tx_id,
            kind="WRITE",
            key=key,
            old_existed=old_existed,
            old_value=old_value,
            new_existed=True,
            new_value=new_value,
        )

    def log_delete(self, tx_id: str, key: str, old_existed: bool, old_value: Any) -> WALRecord:
        return self._append(
            tx_id=tx_id,
            kind="DELETE",
            key=key,
            old_existed=old_existed,
            old_value=old_value,
            new_existed=False,
            new_value=None,
        )

    def log_commit(self, tx_id: str) -> WALRecord:
        return self._append(tx_id=tx_id, kind="COMMIT")

    def log_abort(self, tx_id: str) -> WALRecord:
        return self._append(tx_id=tx_id, kind="ABORT")

    def tx_mutations(self, tx_id: str) -> list[WALRecord]:
        return [r for r in self.records if r.tx_id == tx_id and r.kind in ("WRITE", "DELETE")]

    def replay_committed(self) -> dict[str, Any]:
        # BUG: replays ALL writes including aborted and uncommitted transactions!
        state: dict[str, Any] = {}
        for rec in self.records:
            if rec.kind == "WRITE" and rec.key is not None:
                state[rec.key] = rec.new_value
            elif rec.kind == "DELETE" and rec.key is not None:
                state.pop(rec.key, None)
        return state
''',
    "storage.py": '''"""In-memory KV storage (buggy starter: shallow refs, naive restore)."""
from __future__ import annotations

from typing import Any


class KVStorage:
    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    def exists(self, key: str) -> bool:
        return key in self._data

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value

    def delete(self, key: str) -> bool:
        return self._data.pop(key, None) is not None

    def restore_key(self, key: str, existed: bool, value: Any) -> None:
        # BUG: writes None instead of deleting newly created keys!
        self._data[key] = value

    def snapshot(self) -> dict[str, Any]:
        return dict(self._data)

    def replace_all(self, data: dict[str, Any]) -> None:
        self._data = dict(data)
''',
    "tx_manager.py": '''"""Transaction manager (buggy starter: forward undo order, leaked locks on execute_atomic)."""
from __future__ import annotations

from typing import Any, Sequence

from locks import LockManager
from storage import KVStorage
from wal import WriteAheadLog


class TransactionError(RuntimeError):
    pass


class TransactionManager:
    def __init__(self, storage: KVStorage, locks: LockManager, wal: WriteAheadLog) -> None:
        self.storage = storage
        self.locks = locks
        self.wal = wal
        self._active: set[str] = set()
        self._seq = 0

    def begin(self) -> str:
        self._seq += 1
        tx_id = f"tx-{self._seq}"
        self._active.add(tx_id)
        self.wal.log_begin(tx_id)
        return tx_id

    def _require_active(self, tx_id: str) -> None:
        if tx_id not in self._active:
            raise TransactionError(f"transaction not active: {tx_id}")

    def read(self, tx_id: str, key: str) -> tuple[bool, Any]:
        self._require_active(tx_id)
        self.locks.acquire(tx_id, key)
        return self.storage.exists(key), self.storage.get(key)

    def write(self, tx_id: str, key: str, value: Any) -> None:
        self._require_active(tx_id)
        self.locks.acquire(tx_id, key)
        old_existed = self.storage.exists(key)
        old_val = self.storage.get(key)
        self.wal.log_write(tx_id, key, old_existed, old_val, value)
        self.storage.set(key, value)

    def delete(self, tx_id: str, key: str) -> None:
        self._require_active(tx_id)
        self.locks.acquire(tx_id, key)
        old_existed = self.storage.exists(key)
        old_val = self.storage.get(key)
        self.wal.log_delete(tx_id, key, old_existed, old_val)
        self.storage.delete(key)

    def commit(self, tx_id: str) -> None:
        self._require_active(tx_id)
        self.wal.log_commit(tx_id)
        self._active.remove(tx_id)
        self.locks.release_all(tx_id)

    def abort(self, tx_id: str) -> None:
        self._require_active(tx_id)
        # BUG: replays undo in FORWARD order instead of REVERSE order!
        for rec in self.wal.tx_mutations(tx_id):
            if rec.key is not None:
                self.storage.restore_key(rec.key, rec.old_existed, rec.old_value)
        self.wal.log_abort(tx_id)
        self._active.remove(tx_id)
        self.locks.release_all(tx_id)

    def execute_atomic(self, ops: Sequence[tuple]) -> str:
        tx_id = self.begin()
        # BUG: does not abort / release locks on failure!
        for op in ops:
            kind = op[0]
            if kind == "write":
                self.write(tx_id, op[1], op[2])
            elif kind == "delete":
                self.delete(tx_id, op[1])
            else:
                raise ValueError(f"unknown op: {kind}")
        self.commit(tx_id)
        return tx_id

    def recover(self) -> dict[str, Any]:
        rebuilt = self.wal.replay_committed()
        self.storage.replace_all(rebuilt)
        self._active.clear()
        return self.storage.snapshot()
''',
}

_E2_12_REFERENCE = {
    "locks.py": '''"""Re-entrant, ownership-checked exclusive resource lock manager."""
from __future__ import annotations


class LockConflictError(RuntimeError):
    pass


class LockOwnershipError(PermissionError):
    pass


class LockManager:
    def __init__(self) -> None:
        self._owners: dict[str, str] = {}

    def acquire(self, tx_id: str, resource: str) -> None:
        cur = self._owners.get(resource)
        if cur is not None and cur != tx_id:
            raise LockConflictError(f"{resource} locked by {cur}")
        self._owners[resource] = tx_id

    def release(self, tx_id: str, resource: str) -> None:
        cur = self._owners.get(resource)
        if cur is None:
            return
        if cur != tx_id:
            raise LockOwnershipError(f"{resource} is owned by {cur}, not {tx_id}")
        del self._owners[resource]

    def release_all(self, tx_id: str) -> int:
        owned = [res for res, owner in self._owners.items() if owner == tx_id]
        for res in owned:
            del self._owners[res]
        return len(owned)

    def clear_all(self) -> None:
        self._owners.clear()

    def owner(self, resource: str) -> str | None:
        return self._owners.get(resource)

    def held_by(self, tx_id: str) -> set[str]:
        return {r for r, o in self._owners.items() if o == tx_id}
''',
    "wal.py": '''"""Write-ahead log with committed-only crash replay and deep-copied records."""
from __future__ import annotations

import copy
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class WALRecord:
    lsn: int
    tx_id: str
    kind: str
    key: str | None = None
    old_existed: bool = False
    old_value: Any = None
    new_existed: bool = False
    new_value: Any = None


class WriteAheadLog:
    def __init__(self) -> None:
        self.records: list[WALRecord] = []

    def _append(self, **kwargs) -> WALRecord:
        rec = WALRecord(lsn=len(self.records), **kwargs)
        self.records.append(rec)
        return rec

    def log_begin(self, tx_id: str) -> WALRecord:
        return self._append(tx_id=tx_id, kind="BEGIN")

    def log_write(self, tx_id: str, key: str, old_existed: bool, old_value: Any, new_value: Any) -> WALRecord:
        return self._append(
            tx_id=tx_id,
            kind="WRITE",
            key=key,
            old_existed=old_existed,
            old_value=copy.deepcopy(old_value),
            new_existed=True,
            new_value=copy.deepcopy(new_value),
        )

    def log_delete(self, tx_id: str, key: str, old_existed: bool, old_value: Any) -> WALRecord:
        return self._append(
            tx_id=tx_id,
            kind="DELETE",
            key=key,
            old_existed=old_existed,
            old_value=copy.deepcopy(old_value),
            new_existed=False,
            new_value=None,
        )

    def log_commit(self, tx_id: str) -> WALRecord:
        return self._append(tx_id=tx_id, kind="COMMIT")

    def log_abort(self, tx_id: str) -> WALRecord:
        return self._append(tx_id=tx_id, kind="ABORT")

    def tx_mutations(self, tx_id: str) -> list[WALRecord]:
        return [r for r in self.records if r.tx_id == tx_id and r.kind in ("WRITE", "DELETE")]

    def replay_committed(self) -> dict[str, Any]:
        committed = {r.tx_id for r in self.records if r.kind == "COMMIT"}
        state: dict[str, Any] = {}
        for rec in self.records:
            if rec.tx_id not in committed:
                continue
            if rec.kind == "WRITE" and rec.key is not None:
                state[rec.key] = copy.deepcopy(rec.new_value)
            elif rec.kind == "DELETE" and rec.key is not None:
                state.pop(rec.key, None)
        return state
''',
    "storage.py": '''"""Deep-copying KV storage with exact absence/presence restore semantics."""
from __future__ import annotations

import copy
from typing import Any


class KVStorage:
    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    def exists(self, key: str) -> bool:
        return key in self._data

    def get(self, key: str, default: Any = None) -> Any:
        if key not in self._data:
            return default
        return copy.deepcopy(self._data[key])

    def set(self, key: str, value: Any) -> None:
        self._data[key] = copy.deepcopy(value)

    def delete(self, key: str) -> bool:
        if key not in self._data:
            return False
        del self._data[key]
        return True

    def restore_key(self, key: str, existed: bool, value: Any) -> None:
        if existed:
            self._data[key] = copy.deepcopy(value)
        else:
            self._data.pop(key, None)

    def snapshot(self) -> dict[str, Any]:
        return copy.deepcopy(self._data)

    def replace_all(self, data: dict[str, Any]) -> None:
        self._data = copy.deepcopy(data)
''',
    "tx_manager.py": '''"""Atomic transaction manager with reverse-order undo, leak-free locks, and crash recovery."""
from __future__ import annotations

from typing import Any, Sequence

from locks import LockManager
from storage import KVStorage
from wal import WriteAheadLog


class TransactionError(RuntimeError):
    pass


class TransactionManager:
    def __init__(self, storage: KVStorage, locks: LockManager, wal: WriteAheadLog) -> None:
        self.storage = storage
        self.locks = locks
        self.wal = wal
        self._active: set[str] = set()
        self._seq = 0

    def begin(self) -> str:
        self._seq += 1
        tx_id = f"tx-{self._seq}"
        self._active.add(tx_id)
        self.wal.log_begin(tx_id)
        return tx_id

    def _require_active(self, tx_id: str) -> None:
        if tx_id not in self._active:
            raise TransactionError(f"transaction not active: {tx_id}")

    def read(self, tx_id: str, key: str) -> tuple[bool, Any]:
        self._require_active(tx_id)
        self.locks.acquire(tx_id, key)
        return self.storage.exists(key), self.storage.get(key)

    def write(self, tx_id: str, key: str, value: Any) -> None:
        self._require_active(tx_id)
        self.locks.acquire(tx_id, key)
        old_existed = self.storage.exists(key)
        old_val = self.storage.get(key)
        self.wal.log_write(tx_id, key, old_existed, old_val, value)
        self.storage.set(key, value)

    def delete(self, tx_id: str, key: str) -> None:
        self._require_active(tx_id)
        self.locks.acquire(tx_id, key)
        old_existed = self.storage.exists(key)
        old_val = self.storage.get(key)
        self.wal.log_delete(tx_id, key, old_existed, old_val)
        self.storage.delete(key)

    def commit(self, tx_id: str) -> None:
        self._require_active(tx_id)
        self.wal.log_commit(tx_id)
        self._active.remove(tx_id)
        self.locks.release_all(tx_id)

    def abort(self, tx_id: str) -> None:
        self._require_active(tx_id)
        for rec in reversed(self.wal.tx_mutations(tx_id)):
            if rec.key is not None:
                self.storage.restore_key(rec.key, rec.old_existed, rec.old_value)
        self.wal.log_abort(tx_id)
        self._active.remove(tx_id)
        self.locks.release_all(tx_id)

    def execute_atomic(self, ops: Sequence[tuple]) -> str:
        tx_id = self.begin()
        try:
            for op in ops:
                kind = op[0]
                if kind == "write":
                    self.write(tx_id, op[1], op[2])
                elif kind == "delete":
                    self.delete(tx_id, op[1])
                else:
                    raise ValueError(f"unknown op: {kind}")
        except Exception:
            if tx_id in self._active:
                self.abort(tx_id)
            raise
        self.commit(tx_id)
        return tx_id

    def recover(self) -> dict[str, Any]:
        rebuilt = self.wal.replay_committed()
        self.storage.replace_all(rebuilt)
        for active_tx in list(self._active):
            self.locks.release_all(active_tx)
        self._active.clear()
        return self.storage.snapshot()
''',
}

_E2_12_VISIBLE_TESTS = '''from locks import LockManager
from storage import KVStorage
from tx_manager import TransactionManager
from wal import WriteAheadLog


def test_basic_commit_and_lock_release():
    st = KVStorage()
    lm = LockManager()
    wal = WriteAheadLog()
    tm = TransactionManager(st, lm, wal)
    tm.execute_atomic([("write", "k1", 1), ("write", "k2", 2)])
    assert st.snapshot() == {"k1": 1, "k2": 2}
    assert lm.owner("k1") is None and lm.owner("k2") is None
'''

_E2_12_SEALED_TESTS = '''import pytest

from locks import LockConflictError, LockManager, LockOwnershipError
from storage import KVStorage
from tx_manager import TransactionManager
from wal import WriteAheadLog


def test_multi_write_reverse_undo_newly_created_keys_and_none_value():
    st = KVStorage()
    lm = LockManager()
    wal = WriteAheadLog()
    tm = TransactionManager(st, lm, wal)

    # Seed committed state including explicit None value
    tm.execute_atomic([("write", "x", "v0"), ("write", "null_key", None)])
    assert st.exists("null_key") is True and st.get("null_key") is None

    # Single transaction mutates x twice, deletes null_key, and creates brand_new -> then aborts!
    tx = tm.begin()
    tm.write(tx, "x", "v1")
    tm.write(tx, "x", "v2")  # re-entrant lock on x!
    tm.delete(tx, "null_key")
    tm.write(tx, "brand_new", {"nested": [1, 2]})
    tm.abort(tx)

    assert st.get("x") == "v0"
    assert st.exists("null_key") is True and st.get("null_key") is None
    assert st.exists("brand_new") is False  # MUST be deleted, NOT set to None!
    assert lm.held_by(tx) == set()  # ALL 3 locks released!


def test_execute_atomic_conflict_leaves_zero_orphaned_locks_and_recovery_ignores_uncommitted():
    st = KVStorage()
    lm = LockManager()
    wal = WriteAheadLog()
    tm = TransactionManager(st, lm, wal)

    tm.execute_atomic([("write", "a", 10), ("write", "b", 20), ("write", "c", 30)])

    # tx_holder locks "c"
    tx_holder = tm.begin()
    tm.write(tx_holder, "c", 999)

    # Foreign tx cannot steal/release tx_holder's lock
    with pytest.raises(LockOwnershipError):
        lm.release("tx-other", "c")

    # execute_atomic acquires a and b, then hits LockConflictError on c -> MUST roll back a & b AND release locks on a & b!
    with pytest.raises(LockConflictError):
        tm.execute_atomic([("write", "a", 111), ("write", "b", 222), ("write", "c", 333)])

    assert st.get("a") == 10
    assert st.get("b") == 20
    assert lm.owner("a") is None
    assert lm.owner("b") is None
    assert lm.owner("c") == tx_holder

    # Simulate crash while tx_holder is still UNCOMMITTED (has BEGIN + WRITE in WAL, no COMMIT)
    # Also simulate a second aborted batch
    with pytest.raises(ValueError):
        tm.execute_atomic([("write", "a", 555), ("bogus_op", "b", 0)])
    assert lm.owner("a") is None

    # Crash recovery MUST restore only committed state (a=10, b=20, c=30), discarding tx_holder's uncommitted c=999!
    recovered = tm.recover()
    assert recovered == {"a": 10, "b": 20, "c": 30}
    assert st.snapshot() == {"a": 10, "b": 20, "c": 30}
    assert lm.owner("c") is None
'''


CLASS_C_ORDERS: list[dict[str, Any]] = [
    {
        "order_id": "E2-09",
        "order_class": "stateful_bugfix",
        "title": "Stale Cache Invalidation & Version Skew Across Store, Cache, and Service",
        "contract_prompt": _E2_09_CONTRACT,
        "starter_files": _E2_09_STARTER,
        "reference_files": _E2_09_REFERENCE,
        "visible_tests": _E2_09_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_09_SEALED_TESTS,
    },
    {
        "order_id": "E2-10",
        "order_class": "stateful_bugfix",
        "title": "Idempotency Key Collision, Fingerprint Conflict & Retry Recovery",
        "contract_prompt": _E2_10_CONTRACT,
        "starter_files": _E2_10_STARTER,
        "reference_files": _E2_10_REFERENCE,
        "visible_tests": _E2_10_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_10_SEALED_TESTS,
    },
    {
        "order_id": "E2-11",
        "order_class": "stateful_bugfix",
        "title": "Sliding Window Boundary & DST/Timezone Rollover in Billing Aggregator",
        "contract_prompt": _E2_11_CONTRACT,
        "starter_files": _E2_11_STARTER,
        "reference_files": _E2_11_REFERENCE,
        "visible_tests": _E2_11_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_11_SEALED_TESTS,
    },
    {
        "order_id": "E2-12",
        "order_class": "stateful_bugfix",
        "title": "Partial Transaction Rollback, Orphaned Locks & WAL Crash Recovery",
        "contract_prompt": _E2_12_CONTRACT,
        "starter_files": _E2_12_STARTER,
        "reference_files": _E2_12_REFERENCE,
        "visible_tests": _E2_12_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_12_SEALED_TESTS,
    },
]
