"""Unit tests for ingestion, pricing, proration, and discount stages."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from billing.discounts import apply_discounts
from billing.ingestion import ingest_events
from billing.pricing import price_usage
from billing.proration import calculate_subscription_cents


def test_ingestion_dedup_and_invalid_rejection() -> None:
    events = [
        {"event_id": "e1", "metric": "api_call", "quantity": 400, "timestamp": "2026-03-02T01:00:00Z"},
        {"event_id": "e1", "metric": "api_call", "quantity": 400, "timestamp": "2026-03-02T01:05:00Z"},
        {"event_id": "e2", "metric": "api_call", "quantity": -10, "timestamp": "2026-03-02T02:00:00Z"},
        {"event_id": "e3", "metric": "storage_gb", "quantity": 25, "timestamp": "2026-03-03T00:00:00Z"},
    ]
    report = ingest_events(events)
    assert report.ingested_count == 2
    assert report.duplicate_count == 1
    assert report.rejected_count == 1
    assert report.usage_by_metric == {"api_call": 400, "storage_gb": 25}
    codes = [a.code for a in report.anomalies]
    assert codes == ["DUPLICATE_EVENT", "INVALID_EVENT"]


def test_pricing_flat_and_two_tier_graduated() -> None:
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
    items, total = price_usage({"api_call": 1500, "storage_gb": 20}, catalog)
    assert len(items) == 2
    assert items[0].code == "api_call"
    assert items[0].amount_cents == 2500
    assert items[1].code == "storage_gb"
    assert items[1].amount_cents == 1000
    assert total == 3500


def test_proration_unchanged_and_single_change() -> None:
    assert calculate_subscription_cents({"base_fee_cents": 10000, "changes": []}, 31) == 10000
    sub = {
        "base_fee_cents": 10000,
        "changes": [
            {
                "effective_day": 16,
                "old_base_fee_cents": 10000,
                "new_base_fee_cents": 20000,
            }
        ],
    }
    # 15/31 * 10000 = 4838.71 -> 4839; 16/31 * 20000 = 10322.58 -> 10323; sum = 15162
    assert calculate_subscription_cents(sub, 31) == 15162


def test_discounts_percent_and_fixed() -> None:
    res = apply_discounts(
        discounts=[{"code": "SAVE10", "kind": "percent", "value": 10, "applies_to": "all"}],
        subscription_cents=10000,
        usage_cents=2000,
    )
    assert res.discount_cents == 1200
    assert res.breakdown[0].code == "SAVE10"

    res_fixed = apply_discounts(
        discounts=[{"code": "USAGE5", "kind": "fixed", "value": 500, "applies_to": "usage"}],
        subscription_cents=10000,
        usage_cents=2000,
    )
    assert res_fixed.discount_cents == 500
