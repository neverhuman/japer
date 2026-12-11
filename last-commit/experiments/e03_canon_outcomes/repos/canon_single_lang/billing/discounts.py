"""Discount rule evaluation engine for percent and fixed discounts."""
from __future__ import annotations

from typing import Any

from billing.models import (
    DiscountEntry,
    DiscountKind,
    DiscountResult,
    DiscountScope,
    round_half_up,
)


def apply_discounts(
    discounts: list[dict[str, Any]],
    subscription_cents: int,
    usage_cents: int,
    customer: dict[str, Any] | None = None,
) -> DiscountResult:
    """Evaluate discount rules and return total discount and per-code breakdown."""
    _ = customer
    subtotal_cents = subscription_cents + usage_cents
    total_discount = 0
    breakdown: list[DiscountEntry] = []

    for rule in discounts:
        code = str(rule.get("code", "DISCOUNT"))
        kind = str(rule.get("kind", DiscountKind.FIXED.value))
        scope = str(rule.get("applies_to", DiscountScope.ALL.value))
        value = int(rule.get("value", 0))

        if scope == DiscountScope.USAGE.value:
            base = max(0, usage_cents)
        elif scope == DiscountScope.SUBSCRIPTION.value:
            base = max(0, subscription_cents)
        else:
            base = max(0, subtotal_cents)

        if kind == DiscountKind.PERCENT.value:
            raw = round_half_up(base * value, 100)
        elif kind == DiscountKind.FIXED.value:
            raw = max(0, value)
        else:
            raw = 0

        remaining_total = max(0, subtotal_cents - total_discount)
        applied = min(raw, remaining_total)
        if applied > 0:
            total_discount += applied
            breakdown.append(DiscountEntry(code=code, amount_cents=applied))

    return DiscountResult(discount_cents=total_discount, breakdown=breakdown)
