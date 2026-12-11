"""Sealed deterministic pytest oracles for all 12 E-3 matched benchmark tasks.

Each oracle runs exclusively against the repository's unified ``cli.py``
stdin/stdout JSON contract (path passed via ``E3_REPO_DIR``), guaranteeing
identical black-box behavioral scoring across ``canon_single_lang``,
``noncanon_competent``, and ``polyglot_3lang``.
"""
from __future__ import annotations

_HARNESS_HEADER = '''"""Sealed E-3 behavioral oracle."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path


def run_cli(payload: dict) -> dict:
    repo_dir = Path(os.environ["E3_REPO_DIR"])
    proc = subprocess.run(
        [sys.executable, str(repo_dir / "cli.py")],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        cwd=repo_dir,
        timeout=15,
    )
    assert proc.returncode == 0, f"CLI failed (rc={proc.returncode}): {proc.stderr}"
    return json.loads(proc.stdout)


def base_payload(**overrides) -> dict:
    doc = {
        "invoice_id": "INV-SEALED-01",
        "customer": {
            "id": "cust_test",
            "name": "Test Corp",
            "plan": "pro",
            "currency": "USD",
            "region": "US",
            "loyalty_months": 12,
            "tax_exempt": False,
            "credit_balance_cents": 0,
        },
        "billing_period": {"start": "2026-03-01", "end": "2026-03-31", "total_days": 31},
        "pricing_catalog": {
            "api_call": {"model": "flat", "unit_price_cents": 2},
            "idle_metric": {"model": "flat", "unit_price_cents": 10},
        },
        "subscription": {"base_fee_cents": 0, "changes": []},
        "events": [],
        "discounts": [],
        "audit_config": {
            "spike_multiplier": 3.0,
            "max_single_event_qty": 100000,
            "max_invoice_cents": 5000000,
        },
    }
    doc.update(overrides)
    return doc
'''


SEALED_TESTS: dict[str, str] = {
    "E3-01": _HARNESS_HEADER
    + '''

def test_zero_quantity_heartbeats_accepted_and_deduped() -> None:
    payload = base_payload(
        events=[
            {"event_id": "z1", "metric": "api_call", "quantity": 0, "timestamp": "2026-03-01T00:00:00Z"},
            {"event_id": "z1", "metric": "api_call", "quantity": 0, "timestamp": "2026-03-01T00:01:00Z"},
            {"event_id": "ok1", "metric": "api_call", "quantity": 100, "timestamp": "2026-03-02T00:00:00Z"},
            {"event_id": "z2", "metric": "idle_metric", "quantity": 0, "timestamp": "2026-03-03T00:00:00Z"},
            {"event_id": "bad_neg", "metric": "api_call", "quantity": -1, "timestamp": "2026-03-04T00:00:00Z"},
            {"event_id": "bad_bool", "metric": "api_call", "quantity": False, "timestamp": "2026-03-04T00:01:00Z"},
        ]
    )
    res = run_cli(payload)
    assert res["ingested_count"] == 3
    assert res["duplicate_count"] == 1
    assert res["rejected_count"] == 2
    assert res["usage_by_metric"] == {"api_call": 100, "idle_metric": 0}
    assert res["usage_cents"] == 200
    assert [li["code"] for li in res["line_items"]] == ["api_call"]
    assert [a["code"] for a in res["anomalies"]] == [
        "DUPLICATE_EVENT",
        "INVALID_EVENT",
        "INVALID_EVENT",
    ]
''',
    "E3-02": _HARNESS_HEADER
    + '''

def test_three_and_four_tier_cumulative_graduated_bounds() -> None:
    catalog = {
        "api_call": {
            "model": "graduated",
            "tiers": [
                {"up_to": 1000, "unit_price_cents": 5},
                {"up_to": 3000, "unit_price_cents": 3},
                {"up_to": None, "unit_price_cents": 1},
            ],
        },
        "query": {
            "model": "graduated",
            "tiers": [
                {"up_to": 100, "unit_price_cents": 10},
                {"up_to": 250, "unit_price_cents": 6},
                {"up_to": 500, "unit_price_cents": 4},
                {"up_to": None, "unit_price_cents": 2},
            ],
        },
    }
    res1 = run_cli(
        base_payload(
            pricing_catalog=catalog,
            events=[
                {"event_id": "e1", "metric": "api_call", "quantity": 4000},
                {"event_id": "e2", "metric": "query", "quantity": 600},
            ],
        )
    )
    by_code = {li["code"]: li["amount_cents"] for li in res1["line_items"]}
    # api_call: 1000*5 + 2000*3 + 1000*1 = 12000
    assert by_code["api_call"] == 12000
    # query: 100*10 + 150*6 + 250*4 + 100*2 = 3100
    assert by_code["query"] == 3100
    assert res1["usage_cents"] == 15100

    res2 = run_cli(
        base_payload(
            pricing_catalog=catalog,
            events=[{"event_id": "e3", "metric": "api_call", "quantity": 3000}],
        )
    )
    # exact second-tier boundary: 1000*5 + 2000*3 = 11000
    assert res2["usage_cents"] == 11000
''',
    "E3-03": _HARNESS_HEADER
    + '''

def test_scoped_discount_clamping_and_sequential_balances() -> None:
    # 1. Usage-only fixed discount must not bleed into subscription
    res1 = run_cli(
        base_payload(
            subscription={"base_fee_cents": 10000, "changes": []},
            events=[{"event_id": "e1", "metric": "api_call", "quantity": 500}],
            discounts=[{"code": "BIG_U", "kind": "fixed", "value": 5000, "applies_to": "usage"}],
        )
    )
    assert res1["usage_cents"] == 1000
    assert res1["discount_cents"] == 1000
    assert res1["total_cents"] == 10000
    assert res1["discount_breakdown"] == [{"code": "BIG_U", "amount_cents": 1000}]

    # 2. Stacked usage percent discounts operate sequentially on remaining usage balance
    res2 = run_cli(
        base_payload(
            subscription={"base_fee_cents": 10000, "changes": []},
            events=[{"event_id": "e1", "metric": "api_call", "quantity": 500}],
            discounts=[
                {"code": "U20", "kind": "percent", "value": 20, "applies_to": "usage"},
                {"code": "U50", "kind": "percent", "value": 50, "applies_to": "usage"},
            ],
        )
    )
    assert res2["discount_cents"] == 600
    assert res2["total_cents"] == 10400
    assert res2["discount_breakdown"] == [
        {"code": "U20", "amount_cents": 200},
        {"code": "U50", "amount_cents": 400},
    ]

    # 3. Fixed then percent on 'all' compounds against remaining total
    res3 = run_cli(
        base_payload(
            subscription={"base_fee_cents": 10000, "changes": []},
            events=[{"event_id": "e1", "metric": "api_call", "quantity": 500}],
            discounts=[
                {"code": "F1000", "kind": "fixed", "value": 1000, "applies_to": "all"},
                {"code": "P10", "kind": "percent", "value": 10, "applies_to": "all"},
            ],
        )
    )
    assert res3["discount_cents"] == 2000
    assert res3["total_cents"] == 9000

    # 4. Subscription-only discount cannot bleed into usage
    res4 = run_cli(
        base_payload(
            subscription={"base_fee_cents": 800, "changes": []},
            events=[{"event_id": "e1", "metric": "api_call", "quantity": 2500}],
            discounts=[{"code": "SUB_CRED", "kind": "fixed", "value": 2000, "applies_to": "subscription"}],
        )
    )
    assert res4["discount_cents"] == 800
    assert res4["total_cents"] == 5000
''',
    "E3-04": _HARNESS_HEADER
    + '''

def test_negative_cent_and_multicurrency_formatting() -> None:
    # 1. Negative subscription adjustment in USD
    res_usd = run_cli(
        base_payload(
            subscription={"base_fee_cents": -250, "changes": []},
            events=[{"event_id": "e1", "metric": "api_call", "quantity": 500}],
        )
    )
    txt = res_usd["rendered_text"]
    assert "- Subscription base fee: -$2.50" in txt
    assert "Total: $7.50" in txt
    assert "$-" not in txt

    # 2. Small negative cent amount (< $1.00)
    res_small = run_cli(
        base_payload(
            subscription={"base_fee_cents": -5, "changes": []},
            events=[{"event_id": "e1", "metric": "api_call", "quantity": 50}],
        )
    )
    assert "- Subscription base fee: -$0.05" in res_small["rendered_text"]

    # 3. EUR formatting with negative line item and discount
    p_eur = base_payload(
        subscription={"base_fee_cents": -250, "changes": []},
        events=[{"event_id": "e1", "metric": "api_call", "quantity": 1000}],
        discounts=[{"code": "D10", "kind": "percent", "value": 10, "applies_to": "all"}],
    )
    p_eur["customer"]["currency"] = "EUR"
    res_eur = run_cli(p_eur)
    eur_txt = res_eur["rendered_text"]
    assert "- Subscription base fee: -EUR 2.50" in eur_txt
    assert "- Usage: api_call: EUR 20.00" in eur_txt
    assert "Subtotal: EUR 17.50" in eur_txt
    assert "Discounts: -EUR 1.75" in eur_txt
    assert "Total: EUR 15.75" in eur_txt
    assert "$" not in eur_txt

    # 4. GBP formatting
    p_gbp = base_payload(
        pricing_catalog={"api_call": {"model": "flat", "unit_price_cents": 1}},
        subscription={"base_fee_cents": 500, "changes": []},
        events=[{"event_id": "e1", "metric": "api_call", "quantity": 95}],
    )
    p_gbp["customer"]["currency"] = "GBP"
    res_gbp = run_cli(p_gbp)
    assert "Total: GBP 5.95" in res_gbp["rendered_text"]
''',
    "E3-05": _HARNESS_HEADER
    + '''

def test_volume_pricing_and_minimum_metric_charge() -> None:
    catalog = {
        "vol_api": {
            "model": "volume",
            "tiers": [
                {"up_to": 500, "unit_price_cents": 10},
                {"up_to": 2000, "unit_price_cents": 7},
                {"up_to": None, "unit_price_cents": 4},
            ],
        },
        "vol_min": {
            "model": "volume",
            "minimum_charge_cents": 350,
            "tiers": [
                {"up_to": 100, "unit_price_cents": 10},
                {"up_to": None, "unit_price_cents": 5},
            ],
        },
        "flat_min": {
            "model": "flat",
            "unit_price_cents": 5,
            "minimum_charge_cents": 500,
        },
    }

    r1 = run_cli(
        base_payload(
            pricing_catalog=catalog,
            events=[
                {"event_id": "e1", "metric": "vol_api", "quantity": 500},
                {"event_id": "e2", "metric": "vol_min", "quantity": 10},
                {"event_id": "e3", "metric": "flat_min", "quantity": 20},
            ],
        )
    )
    items1 = {li["code"]: li["amount_cents"] for li in r1["line_items"]}
    assert items1["vol_api"] == 5000  # 500 * 10
    assert items1["vol_min"] == 350   # max(100, 350)
    assert items1["flat_min"] == 500  # max(100, 500)
    assert r1["usage_cents"] == 5850

    r2 = run_cli(
        base_payload(
            pricing_catalog=catalog,
            events=[
                {"event_id": "e4", "metric": "vol_api", "quantity": 1000},
                {"event_id": "e5", "metric": "flat_min", "quantity": 200},
            ],
        )
    )
    items2 = {li["code"]: li["amount_cents"] for li in r2["line_items"]}
    assert items2["vol_api"] == 7000   # all 1000 at 7
    assert items2["flat_min"] == 1000  # 1000 >= 500

    r3 = run_cli(
        base_payload(
            pricing_catalog=catalog,
            events=[{"event_id": "e6", "metric": "vol_api", "quantity": 2500}],
        )
    )
    assert r3["usage_cents"] == 10000  # all 2500 at 4
''',
    "E3-06": _HARNESS_HEADER
    + '''

def test_multiple_unsorted_mid_cycle_proration_changes() -> None:
    # 1. Unsorted 2 changes across 30-day cycle: 10d@10000 + 10d@20000 + 10d@30000
    r1 = run_cli(
        base_payload(
            billing_period={"start": "2026-04-01", "end": "2026-04-30", "total_days": 30},
            subscription={
                "base_fee_cents": 10000,
                "changes": [
                    {"effective_day": 21, "new_base_fee_cents": 30000},
                    {"effective_day": 11, "new_base_fee_cents": 20000},
                ],
            },
        )
    )
    # 3333 + 6667 + 10000 = 20000
    assert r1["subscription_cents"] == 20000
    assert r1["total_cents"] == 20000

    # 2. Effective day 1 override + duplicate day 16 (last entry wins)
    r2 = run_cli(
        base_payload(
            billing_period={"start": "2026-04-01", "end": "2026-04-30", "total_days": 30},
            subscription={
                "base_fee_cents": 10000,
                "changes": [
                    {"effective_day": 1, "new_base_fee_cents": 15000},
                    {"effective_day": 16, "new_base_fee_cents": 24000},
                    {"effective_day": 16, "new_base_fee_cents": 30000},
                ],
            },
        )
    )
    # 15/30*15000 + 15/30*30000 = 7500 + 15000 = 22500
    assert r2["subscription_cents"] == 22500
''',
    "E3-07": _HARNESS_HEADER
    + '''

def test_loyalty_gate_max_cap_and_tiered_spend_discounts() -> None:
    # 1. Loyalty gate blocks ineligible customer
    p_inelig = base_payload(
        subscription={"base_fee_cents": 10000, "changes": []},
        discounts=[
            {
                "code": "LOYAL15",
                "kind": "percent",
                "value": 15,
                "applies_to": "all",
                "min_loyalty_months": 12,
            }
        ],
    )
    p_inelig["customer"]["loyalty_months"] = 6
    r_inelig = run_cli(p_inelig)
    assert r_inelig["discount_cents"] == 0
    assert r_inelig["discount_breakdown"] == []

    # 2. Eligible customer hits max_discount_cents cap
    p_cap = base_payload(
        subscription={"base_fee_cents": 50000, "changes": []},
        discounts=[
            {
                "code": "CAP20",
                "kind": "percent",
                "value": 20,
                "applies_to": "all",
                "min_loyalty_months": 12,
                "max_discount_cents": 3000,
            }
        ],
    )
    p_cap["customer"]["loyalty_months"] = 12
    r_cap = run_cli(p_cap)
    assert r_cap["discount_cents"] == 3000
    assert r_cap["total_cents"] == 47000

    # 3. Tiered spend (unsorted thresholds) + cap + below-threshold omission
    thresholds = [
        {"min_subtotal_cents": 5000, "percent": 5},
        {"min_subtotal_cents": 20000, "percent": 15},
        {"min_subtotal_cents": 10000, "percent": 10},
    ]
    r_mid = run_cli(
        base_payload(
            subscription={"base_fee_cents": 12000, "changes": []},
            discounts=[
                {
                    "code": "TIERED",
                    "kind": "tiered_spend",
                    "applies_to": "all",
                    "thresholds": thresholds,
                }
            ],
        )
    )
    assert r_mid["discount_cents"] == 1200  # 10% of 12000

    r_low = run_cli(
        base_payload(
            subscription={"base_fee_cents": 3000, "changes": []},
            discounts=[
                {
                    "code": "TIERED",
                    "kind": "tiered_spend",
                    "applies_to": "all",
                    "thresholds": thresholds,
                }
            ],
        )
    )
    assert r_low["discount_cents"] == 0
    assert r_low["discount_breakdown"] == []

    r_high = run_cli(
        base_payload(
            subscription={"base_fee_cents": 25000, "changes": []},
            discounts=[
                {
                    "code": "TIERED",
                    "kind": "tiered_spend",
                    "applies_to": "all",
                    "thresholds": thresholds,
                    "max_discount_cents": 3000,
                }
            ],
        )
    )
    # 15% of 25000 = 3750, capped to 3000
    assert r_high["discount_cents"] == 3000
''',
    "E3-08": _HARNESS_HEADER
    + '''

def test_statistical_metric_spike_and_out_of_period_audit() -> None:
    payload = base_payload(
        pricing_catalog={
            "api_call": {"model": "flat", "unit_price_cents": 1},
            "storage_gb": {"model": "flat", "unit_price_cents": 1},
        },
        events=[
            # 5 api_call events: mean = 400, 3.0 * mean = 1200 -> e5 (1600) spikes!
            {"event_id": "e1", "metric": "api_call", "quantity": 100, "timestamp": "2026-03-01T00:00:00Z"},
            {"event_id": "e2", "metric": "api_call", "quantity": 100, "timestamp": "2026-03-05T12:00:00Z"},
            {"event_id": "e3", "metric": "api_call", "quantity": 100, "timestamp": "2026-02-28T23:59:59Z"},
            {"event_id": "e4", "metric": "api_call", "quantity": 100, "timestamp": "2026-03-31T23:59:59Z"},
            {"event_id": "e5", "metric": "api_call", "quantity": 1600, "timestamp": "2026-04-01T00:00:01Z"},
            # Only 2 storage_gb events -> must NOT trigger METRIC_SPIKE
            {"event_id": "s1", "metric": "storage_gb", "quantity": 10, "timestamp": "2026-03-10T00:00:00Z"},
            {"event_id": "s2", "metric": "storage_gb", "quantity": 500, "timestamp": "2026-03-11T00:00:00Z"},
        ],
        audit_config={
            "spike_multiplier": 3.0,
            "max_single_event_qty": 100000,
            "max_invoice_cents": 5000000,
        },
    )
    res = run_cli(payload)
    assert res["ingested_count"] == 7
    spikes = [a for a in res["anomalies"] if a["code"] == "METRIC_SPIKE"]
    assert len(spikes) == 1
    assert spikes[0]["severity"] == "warning"
    assert "e5" in spikes[0]["message"]
    assert "api_call" in spikes[0]["message"]

    oop = [a for a in res["anomalies"] if a["code"] == "OUT_OF_PERIOD_EVENT"]
    assert len(oop) == 2
    assert all(a["severity"] == "warning" for a in oop)
    oop_msgs = " ".join(a["message"] for a in oop)
    assert "e3" in oop_msgs
    assert "e5" in oop_msgs
    assert "e1" not in oop_msgs
    assert "e4" not in oop_msgs
''',
    "E3-09": _HARNESS_HEADER
    + '''

def test_unit_scale_free_allowance_and_unpriced_metric() -> None:
    payload = base_payload(
        pricing_catalog={
            "api_call": {
                "model": "graduated",
                "free_allowance_units": 200,
                "tiers": [
                    {"up_to": 500, "unit_price_cents": 2},
                    {"up_to": None, "unit_price_cents": 1},
                ],
            },
            "storage_gb": {
                "model": "flat",
                "unit_price_cents": 50,
                "free_allowance_units": 50,
            },
        },
        events=[
            {"event_id": "e1", "metric": "api_call", "quantity": 5, "unit_scale": 100},
            {"event_id": "e2", "metric": "api_call", "quantity": 300},
            {"event_id": "e_bad1", "metric": "api_call", "quantity": 10, "unit_scale": 0},
            {"event_id": "e_bad2", "metric": "api_call", "quantity": 10, "unit_scale": -2},
            {"event_id": "e_unp", "metric": "mystery_gpu", "quantity": 4, "unit_scale": 10},
            {"event_id": "e_free", "metric": "storage_gb", "quantity": 20},
        ],
    )
    res = run_cli(payload)
    assert res["ingested_count"] == 4
    assert res["rejected_count"] == 2
    assert res["usage_by_metric"] == {
        "api_call": 800,
        "mystery_gpu": 40,
        "storage_gb": 20,
    }
    by_code = {li["code"]: li for li in res["line_items"]}
    assert "mystery_gpu" not in by_code
    # api_call: 800 - 200 free = 600 billable -> 500*2 + 100*1 = 1100
    assert by_code["api_call"]["quantity"] == 800
    assert by_code["api_call"]["amount_cents"] == 1100
    # storage_gb: 20 - 50 free -> 0 billable, still emitted with qty=20, amount=0
    assert by_code["storage_gb"]["quantity"] == 20
    assert by_code["storage_gb"]["amount_cents"] == 0
    assert res["usage_cents"] == 1100

    unpriced = [a for a in res["anomalies"] if a["code"] == "UNPRICED_METRIC"]
    assert len(unpriced) == 1
    assert unpriced[0]["severity"] == "error"
    assert "mystery_gpu" in unpriced[0]["message"]
''',
    "E3-10": _HARNESS_HEADER
    + '''

def test_opt_in_regional_tax_exempt_and_rendering() -> None:
    rates = {"US": 800, "EU": 2000, "UK": 2000, "CA": 1300}

    # 1. US taxable customer
    r_us = run_cli(
        base_payload(
            subscription={"base_fee_cents": 10000, "changes": []},
            events=[{"event_id": "e1", "metric": "api_call", "quantity": 1000}],
            discounts=[{"code": "D10", "kind": "percent", "value": 10, "applies_to": "all"}],
            tax_config={"enabled": True, "rates_bps": rates},
        )
    )
    # subtotal=12000, disc=1200, net=10800, tax=8%=864, total=11664
    assert r_us["tax_cents"] == 864
    assert r_us["total_cents"] == 11664
    lines = r_us["rendered_text"].splitlines()
    disc_idx = next(i for i, l in enumerate(lines) if l.startswith("Discounts:"))
    tax_idx = next(i for i, l in enumerate(lines) if l.startswith("Tax:"))
    tot_idx = next(i for i, l in enumerate(lines) if l.startswith("Total:"))
    assert disc_idx < tax_idx < tot_idx
    assert lines[tax_idx] == "Tax: $8.64"
    assert lines[tot_idx] == "Total: $116.64"

    # 2. Tax-exempt customer
    p_ex = base_payload(
        subscription={"base_fee_cents": 10000, "changes": []},
        events=[{"event_id": "e1", "metric": "api_call", "quantity": 1000}],
        discounts=[{"code": "D10", "kind": "percent", "value": 10, "applies_to": "all"}],
        tax_config={"enabled": True, "rates_bps": rates},
    )
    p_ex["customer"]["tax_exempt"] = True
    r_ex = run_cli(p_ex)
    assert r_ex["tax_cents"] == 0
    assert r_ex["total_cents"] == 10800
    assert "Tax:" not in r_ex["rendered_text"]

    # 3. EU tax pushes invoice over cap -> INVOICE_CAP_EXCEEDED
    p_eu = base_payload(
        subscription={"base_fee_cents": 10000, "changes": []},
        tax_config={"enabled": True, "rates_bps": rates},
        audit_config={"max_single_event_qty": 100000, "max_invoice_cents": 11000},
    )
    p_eu["customer"]["region"] = "EU"
    r_eu = run_cli(p_eu)
    assert r_eu["tax_cents"] == 2000
    assert r_eu["total_cents"] == 12000
    assert any(a["code"] == "INVOICE_CAP_EXCEEDED" for a in r_eu["anomalies"])

    # 4. Disabled tax_config
    r_off = run_cli(
        base_payload(
            subscription={"base_fee_cents": 10000, "changes": []},
            tax_config={"enabled": False, "rates_bps": rates},
        )
    )
    assert r_off["tax_cents"] == 0
    assert r_off["total_cents"] == 10000
    assert "Tax:" not in r_off["rendered_text"]
''',
    "E3-11": _HARNESS_HEADER
    + '''

def test_customer_credit_balance_drawdown_audit_and_rendering() -> None:
    # 1. Partial credit reduces total under invoice cap
    p1 = base_payload(
        subscription={"base_fee_cents": 10000, "changes": []},
        events=[{"event_id": "e1", "metric": "api_call", "quantity": 1000}],
        audit_config={"max_single_event_qty": 100000, "max_invoice_cents": 9000},
    )
    p1["customer"]["credit_balance_cents"] = 3500
    r1 = run_cli(p1)
    assert r1["subtotal_cents"] == 12000
    assert r1["credit_applied_cents"] == 3500
    assert r1["remaining_credit_cents"] == 0
    assert r1["total_cents"] == 8500
    codes = [a["code"] for a in r1["anomalies"]]
    assert "CREDIT_APPLIED" in codes
    assert "INVOICE_CAP_EXCEEDED" not in codes
    cred_anom = next(a for a in r1["anomalies"] if a["code"] == "CREDIT_APPLIED")
    assert cred_anom["severity"] == "info"
    lines = r1["rendered_text"].splitlines()
    cred_idx = next(i for i, l in enumerate(lines) if l.startswith("Credits:"))
    tot_idx = next(i for i, l in enumerate(lines) if l.startswith("Total:"))
    assert cred_idx == tot_idx - 1
    assert lines[cred_idx] == "Credits: -$35.00"
    assert lines[tot_idx] == "Total: $85.00"

    # 2. Credit surplus preserved
    p2 = base_payload(subscription={"base_fee_cents": 5000, "changes": []})
    p2["customer"]["credit_balance_cents"] = 8000
    r2 = run_cli(p2)
    assert r2["credit_applied_cents"] == 5000
    assert r2["remaining_credit_cents"] == 3000
    assert r2["total_cents"] == 0

    # 3. Zero credit emits no credit line or anomaly
    r3 = run_cli(base_payload(subscription={"base_fee_cents": 5000, "changes": []}))
    assert r3["credit_applied_cents"] == 0
    assert r3["remaining_credit_cents"] == 0
    assert "Credits:" not in r3["rendered_text"]
    assert all(a["code"] != "CREDIT_APPLIED" for a in r3["anomalies"])
''',
    "E3-12": _HARNESS_HEADER
    + '''

def test_package_pricing_commitment_shortfall_and_overage_discount() -> None:
    catalog = {
        "sms_msg": {
            "model": "package",
            "package_size": 100,
            "package_price_cents": 250,
        }
    }

    # 1. Under commitment: package ceil(250/100)=3 -> 750 cents; shortfall=1250
    r_short = run_cli(
        base_payload(
            pricing_catalog=catalog,
            subscription={"base_fee_cents": 5000, "changes": []},
            events=[{"event_id": "e1", "metric": "sms_msg", "quantity": 250}],
            commitment={"committed_usage_cents": 2000, "overage_discount_percent": 20},
        )
    )
    assert r_short["usage_cents"] == 750
    assert r_short["commitment_shortfall_cents"] == 1250
    assert r_short["overage_cents"] == 0
    assert r_short["subtotal_cents"] == 7000
    assert r_short["total_cents"] == 7000
    short_items = [li for li in r_short["line_items"] if li["code"] == "commitment_shortfall"]
    assert len(short_items) == 1
    assert short_items[0]["category"] == "commitment"
    assert short_items[0]["amount_cents"] == 1250
    assert "Overage:" not in r_short["rendered_text"]

    # 2. Over commitment: ceil(1201/100)=13 -> 3250 cents; overage=1250 -> 20%=250 discount + EXTRA500
    r_over = run_cli(
        base_payload(
            pricing_catalog=catalog,
            subscription={"base_fee_cents": 5000, "changes": []},
            events=[{"event_id": "e1", "metric": "sms_msg", "quantity": 1201}],
            commitment={"committed_usage_cents": 2000, "overage_discount_percent": 20},
            discounts=[{"code": "EXTRA500", "kind": "fixed", "value": 500, "applies_to": "all"}],
        )
    )
    assert r_over["usage_cents"] == 3250
    assert r_over["commitment_shortfall_cents"] == 0
    assert r_over["overage_cents"] == 1250
    assert r_over["subtotal_cents"] == 8250
    assert r_over["discount_cents"] == 750
    assert r_over["total_cents"] == 7500
    assert r_over["discount_breakdown"] == [
        {"code": "COMMITMENT_OVERAGE", "amount_cents": 250},
        {"code": "EXTRA500", "amount_cents": 500},
    ]
    lines = r_over["rendered_text"].splitlines()
    ov_idx = next(i for i, l in enumerate(lines) if l.startswith("Overage:"))
    sub_idx = next(i for i, l in enumerate(lines) if l.startswith("Subtotal:"))
    assert ov_idx == sub_idx - 1
    assert lines[ov_idx] == "Overage: $12.50"

    # 3. Exact package multiple (200 / 100 = 2 packages = 500) with no commitment
    r_exact = run_cli(
        base_payload(
            pricing_catalog=catalog,
            events=[{"event_id": "e1", "metric": "sms_msg", "quantity": 200}],
        )
    )
    assert r_exact["usage_cents"] == 500
    assert r_exact["commitment_shortfall_cents"] == 0
    assert r_exact["overage_cents"] == 0
''',
}
