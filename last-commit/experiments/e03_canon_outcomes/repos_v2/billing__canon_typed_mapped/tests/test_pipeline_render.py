"""Integration tests for audit, rendering, and the CLI JSON contract."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent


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


def test_end_to_end_cli_invoice_and_rendering() -> None:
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
                {
                    "effective_day": 16,
                    "old_base_fee_cents": 10000,
                    "new_base_fee_cents": 20000,
                }
            ],
        },
        "events": [
            {"event_id": "e1", "metric": "api_call", "quantity": 1200, "timestamp": "2026-03-10T09:00:00Z"},
            {"event_id": "e2", "metric": "storage_gb", "quantity": 10, "timestamp": "2026-03-12T10:00:00Z"},
        ],
        "discounts": [
            {"code": "PROMO10", "kind": "percent", "value": 10, "applies_to": "all"}
        ],
        "audit_config": {
            "spike_multiplier": 3.0,
            "max_single_event_qty": 50000,
            "max_invoice_cents": 500000,
        },
    }
    res = _run_cli(payload)
    assert res["subscription_cents"] == 15162
    assert res["usage_cents"] == 2700  # api_call: 2200, storage_gb: 500
    assert res["subtotal_cents"] == 17862
    assert res["discount_cents"] == 1786
    assert res["total_cents"] == 16076
    assert res["anomalies"] == []
    assert "INVOICE INV-BASE-01" in res["rendered_text"]
    assert "Customer: Acme Corp (cust_acme)" in res["rendered_text"]
    assert "Total: $160.76" in res["rendered_text"]


def test_audit_spike_and_invoice_cap_anomalies() -> None:
    payload = {
        "invoice_id": "INV-BASE-02",
        "customer": {"id": "cust_beta", "name": "Beta LLC", "currency": "USD"},
        "billing_period": {"start": "2026-03-01", "end": "2026-03-30", "total_days": 30},
        "pricing_catalog": {"api_call": {"model": "flat", "unit_price_cents": 5}},
        "subscription": {"base_fee_cents": 1000, "changes": []},
        "events": [
            {"event_id": "big1", "metric": "api_call", "quantity": 2000, "timestamp": "2026-03-05T12:00:00Z"}
        ],
        "discounts": [],
        "audit_config": {"max_single_event_qty": 1000, "max_invoice_cents": 5000},
    }
    res = _run_cli(payload)
    codes = [a["code"] for a in res["anomalies"]]
    assert "SINGLE_EVENT_SPIKE" in codes
    assert "INVOICE_CAP_EXCEEDED" in codes
    assert "Anomalies: 2" in res["rendered_text"]
