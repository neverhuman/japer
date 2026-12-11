"""Post-ingestion and post-total anomaly detection checks."""
from __future__ import annotations

from typing import Any

from billing.models import Anomaly, AnomalySeverity

DEFAULT_MAX_SINGLE_EVENT_QTY = 100000
DEFAULT_MAX_INVOICE_CENTS = 5000000


def run_audit(
    valid_events: list[dict[str, Any]],
    total_cents: int,
    audit_config: dict[str, Any] | None,
    billing_period: dict[str, Any] | None = None,
    prior_anomalies: list[Anomaly] | None = None,
) -> list[Anomaly]:
    """Run anomaly checks and return the combined ordered list of anomalies."""
    _ = billing_period
    cfg = audit_config or {}
    max_single_qty = int(cfg.get("max_single_event_qty", DEFAULT_MAX_SINGLE_EVENT_QTY))
    max_invoice_cents = int(cfg.get("max_invoice_cents", DEFAULT_MAX_INVOICE_CENTS))

    anomalies: list[Anomaly] = list(prior_anomalies or [])
    for event in valid_events:
        qty = int(event["quantity"])
        if qty > max_single_qty:
            anomalies.append(
                Anomaly(
                    code="SINGLE_EVENT_SPIKE",
                    severity=AnomalySeverity.WARNING,
                    message=(
                        f"Event {event['event_id']} exceeded max single quantity "
                        f"({qty} > {max_single_qty})"
                    ),
                )
            )

    if total_cents > max_invoice_cents:
        anomalies.append(
            Anomaly(
                code="INVOICE_CAP_EXCEEDED",
                severity=AnomalySeverity.CRITICAL,
                message=f"Invoice total {total_cents} exceeded cap {max_invoice_cents}",
            )
        )

    return anomalies
