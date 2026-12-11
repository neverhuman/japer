"""Frozen, pre-registered 12-order multi-file parent-order suite for E-2.

Contains 3 classes x 4 orders (`E2-01`..`E2-12`), each spanning 3-4 interacting
Python modules with strict cross-module interface contracts, visible smoke
checks, complete reference implementations, and sealed parent-level integration
`pytest` suites (never shown to planners or workers).
"""
from __future__ import annotations

import copy
import hashlib
import json
from typing import Any

try:
    from ._class_a import CLASS_A_ORDERS
    from ._class_b import CLASS_B_ORDERS
    from ._class_c import CLASS_C_ORDERS
except ImportError:  # pragma: no cover - direct script/sys.path import
    from _class_a import CLASS_A_ORDERS
    from _class_b import CLASS_B_ORDERS
    from _class_c import CLASS_C_ORDERS

ORDER_CLASSES: tuple[str, ...] = (
    "feature_contract",
    "cross_module_refactor",
    "stateful_bugfix",
)

ORDERS: list[dict[str, Any]] = [
    *CLASS_A_ORDERS,
    *CLASS_B_ORDERS,
    *CLASS_C_ORDERS,
]

ORDERS_BY_ID: dict[str, dict[str, Any]] = {order["order_id"]: order for order in ORDERS}


def get_order(order_id: str) -> dict[str, Any]:
    """Return a deep copy of the frozen order dict for `order_id`."""
    if order_id not in ORDERS_BY_ID:
        raise KeyError(f"Unknown E-2 order_id: {order_id!r}")
    return copy.deepcopy(ORDERS_BY_ID[order_id])


def list_orders(order_class: str | None = None) -> list[dict[str, Any]]:
    """Return deep copies of all orders, optionally filtered by `order_class`."""
    if order_class is None:
        return [copy.deepcopy(o) for o in ORDERS]
    if order_class not in ORDER_CLASSES:
        raise ValueError(f"Unknown order_class {order_class!r}; expected one of {ORDER_CLASSES}")
    return [copy.deepcopy(o) for o in ORDERS if o["order_class"] == order_class]


def contract_files_for(order_id: str) -> list[str]:
    """Return sorted module filenames belonging to `order_id`."""
    order = ORDERS_BY_ID[order_id]
    return sorted(set(order["starter_files"]) | set(order["reference_files"]))


def public_order_view(order_id: str) -> dict[str, Any]:
    """Return the planner/worker-safe view of an order (NO reference or sealed tests)."""
    order = get_order(order_id)
    return {
        "order_id": order["order_id"],
        "order_class": order["order_class"],
        "title": order["title"],
        "contract_prompt": order["contract_prompt"],
        "starter_files": order["starter_files"],
        "visible_tests": order["visible_tests"],
        "contract_files": contract_files_for(order_id),
    }


def suite_digest() -> str:
    """Return deterministic SHA-256 hex digest of the frozen 12-order suite."""
    canonical = json.dumps(ORDERS, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()
