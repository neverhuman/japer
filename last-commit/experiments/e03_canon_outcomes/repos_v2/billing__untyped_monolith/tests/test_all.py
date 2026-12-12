import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from core_engine import applyDiscs, calcUsage, do_prorate, proc_events, runBilling


def test_events_and_usage():
    anoms = []
    ing = proc_events(
        [
            {"event_id": "a1", "metric": "api_call", "quantity": 400},
            {"event_id": "a1", "metric": "api_call", "quantity": 400},
            {"event_id": "a2", "metric": "api_call", "quantity": -5},
            {"event_id": "a3", "metric": "storage_gb", "quantity": 25},
        ],
        anoms,
    )
    assert ing["ingested"] == 2
    assert ing["dups"] == 1
    assert ing["rejected"] == 1
    assert ing["usage"] == {"api_call": 400, "storage_gb": 25}
    assert [a["code"] for a in anoms] == ["DUPLICATE_EVENT", "INVALID_EVENT"]

    cat = {
        "api_call": {
            "model": "graduated",
            "tiers": [
                {"up_to": 1000, "unit_price_cents": 2},
                {"up_to": None, "unit_price_cents": 1},
            ],
        },
        "storage_gb": {"model": "flat", "unit_price_cents": 50},
    }
    items, tot = calcUsage({"api_call": 1500, "storage_gb": 20}, cat)
    assert tot == 3500
    assert len(items) == 2


def test_prorate_and_discs():
    assert do_prorate({"base_fee_cents": 10000, "changes": []}, 31) == 10000
    sub = {
        "base_fee_cents": 10000,
        "changes": [{"effective_day": 16, "old_base_fee_cents": 10000, "new_base_fee_cents": 20000}],
    }
    assert do_prorate(sub, 31) == 15162

    dc, bk = applyDiscs(
        [{"code": "SAVE10", "kind": "percent", "value": 10, "applies_to": "all"}],
        10000,
        2000,
    )
    assert dc == 1200
    assert bk[0]["code"] == "SAVE10"


def test_cli_flow_and_anomalies():
    payload = {
        "invoice_id": "INV-BASE-01",
        "customer": {
            "id": "cust_acme",
            "name": "Acme Corp",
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
            "changes": [{"effective_day": 16, "old_base_fee_cents": 10000, "new_base_fee_cents": 20000}],
        },
        "events": [
            {"event_id": "e1", "metric": "api_call", "quantity": 1200, "timestamp": "2026-03-10T09:00:00Z"},
            {"event_id": "e2", "metric": "storage_gb", "quantity": 10, "timestamp": "2026-03-12T10:00:00Z"},
        ],
        "discounts": [{"code": "PROMO10", "kind": "percent", "value": 10, "applies_to": "all"}],
        "audit_config": {"max_single_event_qty": 50000, "max_invoice_cents": 500000},
    }
    proc = subprocess.run(
        [sys.executable, str(REPO / "cli.py")],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=True,
        cwd=REPO,
    )
    res = json.loads(proc.stdout)
    assert res["total_cents"] == 16076
    assert "Total: $160.76" in res["rendered_text"]

    # Anomaly check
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
    res2 = runBilling(p2)
    codes = [a["code"] for a in res2["anomalies"]]
    assert "SINGLE_EVENT_SPIKE" in codes
    assert "INVOICE_CAP_EXCEEDED" in codes
