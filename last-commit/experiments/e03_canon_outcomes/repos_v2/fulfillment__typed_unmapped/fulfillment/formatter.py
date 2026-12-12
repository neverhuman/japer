"""Deterministic plain-text fulfillment manifest formatter."""
from __future__ import annotations

from typing import Any


def format_cents(cents: int) -> str:
    """Format an integer-cent USD amount."""
    sign = "-" if cents < 0 else ""
    abs_cents = abs(cents)
    return f"{sign}${abs_cents // 100}.{abs_cents % 100:02d}"


def format_weight(weight_grams: int) -> str:
    """Format a shipment weight in grams."""
    return f"{weight_grams}g"


def render_manifest(result: dict[str, Any]) -> str:
    """Render a structured fulfillment batch response into deterministic plain text."""
    lines = [f"FULFILLMENT BATCH {result['batch_id']}"]

    for order in result.get("orders") or []:
        lines.append(
            f"Order {order['order_id']} [{order['status']}]: "
            f"Subtotal {format_cents(int(order['subtotal_cents']))} "
            f"Shipping {format_cents(int(order['shipping_cents']))} "
            f"Total {format_cents(int(order['total_cents']))}"
        )
        for ship in order.get("shipments") or []:
            unit_count = sum(int(it["quantity"]) for it in ship["items"])
            lines.append(
                f"  Shipment [{ship['warehouse_id']}]: "
                f"{unit_count} units ({format_weight(int(ship['weight_grams']))})"
            )

    alerts = result.get("alerts") or []
    if alerts:
        lines.append(f"Alerts: {len(alerts)}")

    return "\n".join(lines)
