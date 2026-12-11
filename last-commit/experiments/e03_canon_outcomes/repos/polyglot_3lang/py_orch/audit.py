"""Python anomaly audit checks."""
from __future__ import annotations

from typing import Any

DEFAULT_MAX_SINGLE_EVENT_QTY = 100000
DEFAULT_MAX_INVOICE_CENTS = 5000000


def run_audit(
    valid_events: list[dict[str, Any]],
    total_cents: int,
    audit_config: dict[str, Any] | None,
    billing_period: dict[str, Any] | None = None,
    prior_anomalies: list[dict[str, str]] | None = None,
) -> list[dict[str, str]]:
    """Run post-calculation anomaly checks and return ordered anomaly dicts."""
    _ = billing_period
    cfg = audit_config or {}
    max_single_qty = int(cfg.get("max_single_event_qty", DEFAULT_MAX_SINGLE_EVENT_QTY))
    max_invoice_cents = int(cfg.get("max_invoice_cents", DEFAULT_MAX_INVOICE_CENTS))

    anomalies = list(prior_anomalies or [])
    for event in valid_events:
        qty = int(event["quantity"])
        if qty > max_single_qty:
            anomalies.append(
                {
                    "code": "SINGLE_EVENT_SPIKE",
                    "severity": "warning",
                    "message": (
                        f"Event {event['event_id']} exceeded max single quantity "
                        f"({qty} > {max_single_qty})"
                    ),
                }
            )

    if total_cents > max_invoice_cents:
        anomalies.append(
            {
                "code": "INVOICE_CAP_EXCEEDED",
                "severity": "critical",
                "message": f"Invoice total {total_cents} exceeded cap {max_invoice_cents}",
            }
        )

    return anomalies
