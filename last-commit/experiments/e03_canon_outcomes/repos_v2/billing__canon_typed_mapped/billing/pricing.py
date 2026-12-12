"""Metered usage pricing engine supporting flat and graduated tier models."""
from __future__ import annotations

from typing import Any

from billing.errors import PricingConfigError
from billing.models import LineItem, PricingModel


def price_metric(metric: str, quantity: int, spec: dict[str, Any]) -> int:
    """Compute integer-cent usage charge for one metric."""
    model_raw = spec.get("model")
    if model_raw == PricingModel.FLAT.value:
        unit_price = int(spec["unit_price_cents"])
        return quantity * unit_price

    if model_raw == PricingModel.GRADUATED.value:
        tiers = spec.get("tiers")
        if not isinstance(tiers, list) or not tiers:
            raise PricingConfigError(f"Graduated metric '{metric}' missing tiers")
        remaining = quantity
        total_cents = 0
        for tier in tiers:
            if remaining <= 0:
                break
            up_to = tier.get("up_to")
            unit_price = int(tier["unit_price_cents"])
            if up_to is None:
                units_in_tier = remaining
            else:
                units_in_tier = min(remaining, int(up_to))
            total_cents += units_in_tier * unit_price
            remaining -= units_in_tier
        return total_cents

    raise PricingConfigError(f"Unsupported pricing model '{model_raw}' for '{metric}'")


def price_usage(
    usage_by_metric: dict[str, int],
    pricing_catalog: dict[str, dict[str, Any]],
) -> tuple[list[LineItem], int]:
    """Price all aggregated metrics in deterministic alphabetical order."""
    items: list[LineItem] = []
    usage_cents = 0
    for metric in sorted(usage_by_metric):
        quantity = usage_by_metric[metric]
        if quantity == 0:
            continue
        if metric not in pricing_catalog:
            raise PricingConfigError(f"Metric '{metric}' not found in pricing catalog")
        amount = price_metric(metric, quantity, pricing_catalog[metric])
        items.append(
            LineItem(
                category="usage",
                code=metric,
                description=f"Usage: {metric}",
                quantity=quantity,
                amount_cents=amount,
            )
        )
        usage_cents += amount
    return items, usage_cents
