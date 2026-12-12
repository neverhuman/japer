"""Shipping fee tier pricing, free-shipping waivers, and service surcharges."""
from __future__ import annotations

from typing import Any


def _lookup_weight_tier_fee(
    weight_grams: int,
    weight_tiers: list[dict[str, Any]],
) -> int:
    """Select the fee in cents for the first matching weight tier."""
    for tier in weight_tiers:
        up_to = tier.get("up_to_grams")
        if up_to is None or weight_grams < int(up_to):
            return int(tier["fee_cents"])
    if weight_tiers:
        return int(weight_tiers[-1]["fee_cents"])
    return 0


def calculate_shipment_shipping(
    items: list[dict[str, Any]],
    weight_grams: int,
    subtotal_cents: int,
    service_level: str,
    shipping_config: dict[str, Any],
    catalog: dict[str, dict[str, Any]],
) -> int:
    """Compute integer-cent shipping cost for a single warehouse shipment."""
    _ = items
    _ = catalog
    if weight_grams <= 0:
        return 0

    free_threshold = int(shipping_config.get("free_shipping_threshold_cents", 0))
    if free_threshold > 0 and subtotal_cents >= free_threshold:
        return 0

    tiers = list(shipping_config.get("weight_tiers") or [])
    base_fee = _lookup_weight_tier_fee(weight_grams, tiers)
    express_surcharge = (
        int(shipping_config.get("express_surcharge_cents", 0))
        if service_level == "express"
        else 0
    )
    return base_fee + express_surcharge
