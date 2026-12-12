"""Typed domain models, enums, and exact integer rounding helpers."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class PricingModel(str, Enum):
    """Supported usage pricing models."""

    FLAT = "flat"
    GRADUATED = "graduated"


class DiscountKind(str, Enum):
    """Supported discount rule kinds."""

    PERCENT = "percent"
    FIXED = "fixed"


class DiscountScope(str, Enum):
    """Eligible subtotal scope for a discount rule."""

    ALL = "all"
    USAGE = "usage"
    SUBSCRIPTION = "subscription"


class AnomalySeverity(str, Enum):
    """Severity levels for billing audit anomalies."""

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


def round_half_up(numerator: int, denominator: int) -> int:
    """Exact integer half-away-from-zero division for monetary calculations."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    if numerator < 0:
        return -round_half_up(-numerator, denominator)
    quotient, remainder = divmod(numerator, denominator)
    return quotient + (1 if remainder * 2 >= denominator else 0)


@dataclass(frozen=True)
class LineItem:
    """Single billable line item on an invoice."""

    category: str
    code: str
    description: str
    quantity: int
    amount_cents: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "category": self.category,
            "code": self.code,
            "description": self.description,
            "quantity": self.quantity,
            "amount_cents": self.amount_cents,
        }


@dataclass(frozen=True)
class Anomaly:
    """Structured billing audit finding."""

    code: str
    severity: AnomalySeverity
    message: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "severity": self.severity.value,
            "message": self.message,
        }


@dataclass(frozen=True)
class DiscountEntry:
    """Recorded deduction applied by one discount rule."""

    code: str
    amount_cents: int

    def to_dict(self) -> dict[str, Any]:
        return {"code": self.code, "amount_cents": self.amount_cents}


@dataclass(frozen=True)
class IngestionReport:
    """Aggregated output of the event ingestion stage."""

    ingested_count: int
    duplicate_count: int
    rejected_count: int
    usage_by_metric: dict[str, int]
    valid_events: list[dict[str, Any]]
    anomalies: list[Anomaly] = field(default_factory=list)


@dataclass(frozen=True)
class DiscountResult:
    """Result of evaluating all discount rules."""

    discount_cents: int
    breakdown: list[DiscountEntry]
