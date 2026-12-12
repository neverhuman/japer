"""Typed domain models, enums, errors, and exact rounding helpers."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class FulfillmentError(Exception):
    """Base error for all OrderFlow fulfillment domain failures."""


class ValidationError(FulfillmentError):
    """Raised when a fulfillment batch payload violates schema invariants."""


class CatalogError(FulfillmentError):
    """Raised when an order references an unknown SKU in the product catalog."""


class OrderStatus(str, Enum):
    """Lifecycle outcome status for an allocated order."""

    ALLOCATED = "allocated"
    PARTIAL = "partial"
    BACKORDERED = "backordered"


class AlertSeverity(str, Enum):
    """Severity levels for fulfillment operational alerts."""

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


def round_half_up(numerator: int, denominator: int) -> int:
    """Exact integer half-away-from-zero division."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    if numerator < 0:
        return -round_half_up(-numerator, denominator)
    quotient, remainder = divmod(numerator, denominator)
    return quotient + (1 if remainder * 2 >= denominator else 0)


@dataclass(frozen=True)
class Alert:
    """Structured operational alert emitted during fulfillment."""

    code: str
    severity: AlertSeverity
    message: str
    warehouse_id: str | None = None
    sku: str | None = None

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "code": self.code,
            "severity": self.severity.value,
            "message": self.message,
        }
        if self.warehouse_id is not None:
            out["warehouse_id"] = self.warehouse_id
        if self.sku is not None:
            out["sku"] = self.sku
        return out


@dataclass(frozen=True)
class ReservationSummary:
    """Aggregated result of evaluating active and expired inventory holds."""

    active_ids: list[str]
    expired_ids: list[str]
    held_by_bin: dict[tuple[str, str], int]
    held_by_order: dict[tuple[str, str, str], int] = field(default_factory=dict)
    alerts: list[Alert] = field(default_factory=list)


@dataclass(frozen=True)
class Shipment:
    """Single warehouse shipment created for an order."""

    warehouse_id: str
    items: list[dict[str, Any]]
    weight_grams: int
    subtotal_cents: int
    shipping_cents: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "warehouse_id": self.warehouse_id,
            "items": self.items,
            "weight_grams": self.weight_grams,
            "subtotal_cents": self.subtotal_cents,
            "shipping_cents": self.shipping_cents,
        }
