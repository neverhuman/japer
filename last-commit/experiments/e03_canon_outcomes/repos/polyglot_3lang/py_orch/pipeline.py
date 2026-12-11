"""Polyglot pipeline coordinator across Python, C, and Node.js components."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from py_orch.audit import run_audit
from py_orch.bridges import (
    run_c_pricing_and_proration,
    run_node_discounts,
    run_node_renderer,
)
from py_orch.ingest import ingest_events

REPO_ROOT = Path(__file__).resolve().parent.parent


def process_billing_request(payload: dict[str, Any]) -> dict[str, Any]:
    """Execute the full polyglot billing pipeline."""
    if not isinstance(payload, dict):
        raise ValueError("Billing payload must be a JSON object")
    for required in ("invoice_id", "customer", "billing_period"):
        if required not in payload:
            raise ValueError(f"Missing required field: {required}")

    customer = payload["customer"]
    period = payload["billing_period"]
    pricing_catalog = payload.get("pricing_catalog") or {}
    subscription = payload.get("subscription") or {}
    events = payload.get("events") or []
    discounts = payload.get("discounts") or []
    audit_config = payload.get("audit_config") or {}

    ingestion = ingest_events(events)
    subscription_cents, usage_items, usage_cents = run_c_pricing_and_proration(
        repo_root=REPO_ROOT,
        subscription=subscription,
        total_days=int(period["total_days"]),
        usage_by_metric=ingestion["usage_by_metric"],
        pricing_catalog=pricing_catalog,
    )

    line_items: list[dict[str, Any]] = []
    if subscription_cents != 0:
        line_items.append(
            {
                "category": "subscription",
                "code": "base_subscription",
                "description": "Subscription base fee",
                "quantity": 1,
                "amount_cents": subscription_cents,
            }
        )
    line_items.extend(usage_items)

    subtotal_cents = subscription_cents + usage_cents
    disc_res = run_node_discounts(
        repo_root=REPO_ROOT,
        discounts=discounts,
        subscription_cents=subscription_cents,
        usage_cents=usage_cents,
        customer=customer,
    )
    discount_cents = int(disc_res["discount_cents"])
    discount_breakdown = list(disc_res["discount_breakdown"])
    total_cents = subtotal_cents - discount_cents

    anomalies = run_audit(
        valid_events=ingestion["valid_events"],
        total_cents=total_cents,
        audit_config=audit_config,
        billing_period=period,
        prior_anomalies=ingestion["anomalies"],
    )

    response: dict[str, Any] = {
        "invoice_id": str(payload["invoice_id"]),
        "customer_id": str(customer["id"]),
        "currency": str(customer.get("currency", "USD")),
        "period": {"start": str(period["start"]), "end": str(period["end"])},
        "ingested_count": ingestion["ingested_count"],
        "duplicate_count": ingestion["duplicate_count"],
        "rejected_count": ingestion["rejected_count"],
        "usage_by_metric": ingestion["usage_by_metric"],
        "line_items": line_items,
        "subscription_cents": subscription_cents,
        "usage_cents": usage_cents,
        "subtotal_cents": subtotal_cents,
        "discount_cents": discount_cents,
        "discount_breakdown": discount_breakdown,
        "total_cents": total_cents,
        "anomalies": anomalies,
    }
    customer_name = str(customer.get("name", customer["id"]))
    response["rendered_text"] = run_node_renderer(REPO_ROOT, response, customer_name)
    return response
