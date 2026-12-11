"""Baseline tests verifying Python, C, and Node.js stages in polyglot_3lang."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from py_orch.bridges import run_c_pricing_and_proration, run_node_discounts
from py_orch.ingest import ingest_events


def _run_cli(payload: dict) -> dict:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "cli.py")],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=True,
        cwd=REPO_ROOT,
    )
    return json.loads(proc.stdout)


def test_python_ingestion() -> None:
    res = ingest_events(
        [
            {"event_id": "e1", "metric": "api_call", "quantity": 400},
            {"event_id": "e1", "metric": "api_call", "quantity": 400},
            {"event_id": "e2", "metric": "api_call", "quantity": -10},
            {"event_id": "e3", "metric": "storage_gb", "quantity": 25},
        ]
    )
    assert res["ingested_count"] == 2
    assert res["duplicate_count"] == 1
    assert res["rejected_count"] == 1
    assert res["usage_by_metric"] == {"api_call": 400, "storage_gb": 25}


def test_c_pricing_and_proration() -> None:
    catalog = {
        "api_call": {
            "model": "graduated",
            "tiers": [
                {"up_to": 1000, "unit_price_cents": 2},
                {"up_to": None, "unit_price_cents": 1},
            ],
        },
        "storage_gb": {"model": "flat", "unit_price_cents": 50},
    }
    sub = {
        "base_fee_cents": 10000,
        "changes": [
            {"effective_day": 16, "old_base_fee_cents": 10000, "new_base_fee_cents": 20000}
        ],
    }
    sub_cents, items, usage_cents = run_c_pricing_and_proration(
        REPO_ROOT, sub, 31, {"api_call": 1500, "storage_gb": 20}, catalog
    )
    assert sub_cents == 15162
    assert usage_cents == 3500
    assert len(items) == 2


def test_node_discounts() -> None:
    res = run_node_discounts(
        REPO_ROOT,
        [{"code": "SAVE10", "kind": "percent", "value": 10, "applies_to": "all"}],
        10000,
        2000,
        {"id": "c1", "loyalty_months": 6},
    )
    assert res["discount_cents"] == 1200
    assert res["discount_breakdown"] == [{"code": "SAVE10", "amount_cents": 1200}]


def test_end_to_end_polyglot_cli() -> None:
    payload = {
        "invoice_id": "INV-BASE-01",
        "customer": {
            "id": "cust_acme",
            "name": "Acme Corp",
            "plan": "pro",
            "currency": "USD",
            "region": "US",
            "loyalty_months": 12,
            "tax_exempt": False,
            "credit_balance_cents": 0,
        },
        "billing_period": {"start": "2026-03-01", "end": "2026-03-31", "total_days": 31},
        "pricing_catalog": {
            "api_call": {
                "model": "graduated",
                "tiers": [
                    {"up_to": 1000, "unit_price_cents": 2},
                    {"up_to": None, "unit_price_cents": 1},
                ],
            },
            "storage_gb": {"model": "flat", "unit_price_cents": 50},
        },
        "subscription": {
            "base_fee_cents": 10000,
            "changes": [
                {"effective_day": 16, "old_base_fee_cents": 10000, "new_base_fee_cents": 20000}
            ],
        },
        "events": [
            {"event_id": "e1", "metric": "api_call", "quantity": 1200, "timestamp": "2026-03-10T09:00:00Z"},
            {"event_id": "e2", "metric": "storage_gb", "quantity": 10, "timestamp": "2026-03-12T10:00:00Z"},
        ],
        "discounts": [{"code": "PROMO10", "kind": "percent", "value": 10, "applies_to": "all"}],
        "audit_config": {"max_single_event_qty": 50000, "max_invoice_cents": 500000},
    }
    res = _run_cli(payload)
    assert res["subscription_cents"] == 15162
    assert res["usage_cents"] == 2700
    assert res["subtotal_cents"] == 17862
    assert res["discount_cents"] == 1786
    assert res["total_cents"] == 16076
    assert "Total: $160.76" in res["rendered_text"]

    p2 = {
        "invoice_id": "INV-BASE-02",
        "customer": {"id": "cust_beta", "name": "Beta LLC", "currency": "USD"},
        "billing_period": {"start": "2026-03-01", "end": "2026-03-30", "total_days": 30},
        "pricing_catalog": {"api_call": {"model": "flat", "unit_price_cents": 5}},
        "subscription": {"base_fee_cents": 1000, "changes": []},
        "events": [{"event_id": "big1", "metric": "api_call", "quantity": 2000}],
        "discounts": [],
        "audit_config": {"max_single_event_qty": 1000, "max_invoice_cents": 5000},
    }
    res2 = _run_cli(p2)
    codes = [a["code"] for a in res2["anomalies"]]
    assert "SINGLE_EVENT_SPIKE" in codes
    assert "INVOICE_CAP_EXCEEDED" in codes
