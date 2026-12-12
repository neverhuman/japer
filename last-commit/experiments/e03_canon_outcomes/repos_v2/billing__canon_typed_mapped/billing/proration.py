"""Subscription base-fee and mid-cycle day-fraction proration engine."""
from __future__ import annotations

from typing import Any

from billing.errors import ValidationError
from billing.models import round_half_up


def calculate_subscription_cents(
    subscription: dict[str, Any],
    total_days: int,
) -> int:
    """Compute prorated subscription charge in integer cents for the billing period."""
    if total_days <= 0:
        raise ValidationError("billing_period.total_days must be positive")
    base_fee = int(subscription.get("base_fee_cents", 0))
    changes = subscription.get("changes") or []
    if not changes:
        return base_fee

    change = changes[0]
    effective_day = int(change["effective_day"])
    if effective_day < 1 or effective_day > total_days:
        raise ValidationError(f"effective_day {effective_day} out of range 1..{total_days}")
    old_fee = int(change.get("old_base_fee_cents", base_fee))
    new_fee = int(change["new_base_fee_cents"])
    old_days = effective_day - 1
    new_days = total_days - old_days
    return round_half_up(old_fee * old_days, total_days) + round_half_up(
        new_fee * new_days, total_days
    )
