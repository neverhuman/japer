"""Deterministic plain-text invoice renderer."""
from __future__ import annotations

from typing import Any


def format_cents(cents: int, currency: str = "USD") -> str:
    """Format an integer-cent monetary amount as a printable currency string."""
    _ = currency
    dollars = cents // 100
    rem = cents % 100
    return f"${dollars}.{rem:02d}"


def render_invoice_text(invoice: dict[str, Any], customer_name: str) -> str:
    """Render a structured billing response dictionary into plain text."""
    currency = str(invoice.get("currency", "USD"))
    customer_id = str(invoice["customer_id"])
    period = invoice["period"]

    lines = [
        f"INVOICE {invoice['invoice_id']}",
        f"Customer: {customer_name} ({customer_id})",
        f"Period: {period['start']} to {period['end']}",
    ]
    for item in invoice["line_items"]:
        lines.append(
            f"- {item['description']}: {format_cents(int(item['amount_cents']), currency)}"
        )
    lines.append(f"Subtotal: {format_cents(int(invoice['subtotal_cents']), currency)}")
    lines.append(f"Discounts: -{format_cents(int(invoice['discount_cents']), currency)}")
    lines.append(f"Total: {format_cents(int(invoice['total_cents']), currency)}")
    anomalies = invoice.get("anomalies") or []
    if anomalies:
        lines.append(f"Anomalies: {len(anomalies)}")
    return "\n".join(lines)
