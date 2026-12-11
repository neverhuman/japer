"""Top-level orchestration pipeline composing all six billing stages."""
from __future__ import annotations

from typing import Any

from billing.audit import run_audit
from billing.discounts import apply_discounts
from billing.errors import ValidationError
from billing.ingestion import ingest_events
from billing.models import LineItem
from billing.pricing import price_usage
from billing.proration import calculate_subscription_cents
from billing.renderer import render_invoice_text


def _validate_request(payload: dict[str, Any]) -> None:
    if not isinstance(payload, dict):
        raise ValidationError("Billing payload must be a JSON object")
    for required in ("invoice_id", "customer", "billing_period"):
        if required not in payload:
            raise ValidationError(f"Missing required field: {required}")


def process_billing_request(payload: dict[str, Any]) -> dict[str, Any]:
    """Execute the complete billing run for a single invoice request."""
    _validate_request(payload)

    customer = payload["customer"]
    period = payload["billing_period"]
    pricing_catalog = payload.get("pricing_catalog") or {}
    subscription = payload.get("subscription") or {}
    events = payload.get("events") or []
    discounts = payload.get("discounts") or []
    audit_config = payload.get("audit_config") or {}

    ingestion = ingest_events(events)
    usage_items, usage_cents = price_usage(ingestion.usage_by_metric, pricing_catalog)
    subscription_cents = calculate_subscription_cents(
        subscription, int(period["total_days"])
    )

    line_items: list[LineItem] = []
    if subscription_cents != 0:
        line_items.append(
            LineItem(
                category="subscription",
                code="base_subscription",
                description="Subscription base fee",
                quantity=1,
                amount_cents=subscription_cents,
            )
        )
    line_items.extend(usage_items)

    subtotal_cents = subscription_cents + usage_cents
    discount_result = apply_discounts(
        discounts=discounts,
        subscription_cents=subscription_cents,
        usage_cents=usage_cents,
        customer=customer,
    )
    total_cents = subtotal_cents - discount_result.discount_cents

    anomalies = run_audit(
        valid_events=ingestion.valid_events,
        total_cents=total_cents,
        audit_config=audit_config,
        billing_period=period,
        prior_anomalies=ingestion.anomalies,
    )

    response: dict[str, Any] = {
        "invoice_id": str(payload["invoice_id"]),
        "customer_id": str(customer["id"]),
        "currency": str(customer.get("currency", "USD")),
        "period": {"start": str(period["start"]), "end": str(period["end"])},
        "ingested_count": ingestion.ingested_count,
        "duplicate_count": ingestion.duplicate_count,
        "rejected_count": ingestion.rejected_count,
        "usage_by_metric": ingestion.usage_by_metric,
        "line_items": [item.to_dict() for item in line_items],
        "subscription_cents": subscription_cents,
        "usage_cents": usage_cents,
        "subtotal_cents": subtotal_cents,
        "discount_cents": discount_result.discount_cents,
        "discount_breakdown": [entry.to_dict() for entry in discount_result.breakdown],
        "total_cents": total_cents,
        "anomalies": [anom.to_dict() for anom in anomalies],
    }
    customer_name = str(customer.get("name", customer["id"]))
    response["rendered_text"] = render_invoice_text(response, customer_name)
    return response
