"""Baseline unit and CLI integration tests for OrderFlow fulfillment service."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from fulfillment.inventory import (
    apply_reservation_holds,
    build_inventory_ledger,
    check_reorder_alerts,
    summarize_inventory,
)
from fulfillment.reservations import evaluate_reservations
from fulfillment.shipping import calculate_shipment_shipping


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


def test_inventory_ledger_and_reorder() -> None:
    ledger, alerts = build_inventory_ledger(
        inventory_rows=[
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 15, "damaged": 0},
            {"warehouse_id": "wh_east", "sku": "SKU-LOW", "on_hand": 3, "damaged": 0},
        ],
        adjustments=[
            {"adjustment_id": "a1", "warehouse_id": "wh_east", "sku": "SKU-A", "delta": 5},
        ],
    )
    assert alerts == []
    apply_reservation_holds(ledger, {("wh_east", "SKU-A"): 2})
    summary = summarize_inventory(ledger)
    assert summary["wh_east"]["SKU-A"]["on_hand"] == 20
    assert summary["wh_east"]["SKU-A"]["available"] == 18

    catalog = {
        "SKU-A": {"unit_price_cents": 1000, "weight_grams": 200, "reorder_point": 5},
        "SKU-LOW": {"unit_price_cents": 500, "weight_grams": 100, "reorder_point": 5},
    }
    reorder = check_reorder_alerts(ledger, catalog)
    assert len(reorder) == 1
    assert reorder[0].code == "LOW_STOCK"
    assert reorder[0].sku == "SKU-LOW"


def test_reservations_active_and_expired() -> None:
    res = evaluate_reservations(
        reservations=[
            {
                "reservation_id": "r_active",
                "order_id": "ORD-X",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 4,
                "created_epoch": 1700000000,
                "ttl_seconds": 600,
                "status": "active",
            },
            {
                "reservation_id": "r_old",
                "order_id": "ORD-Y",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 2,
                "created_epoch": 1699990000,
                "ttl_seconds": 600,
                "status": "active",
            },
        ],
        as_of_epoch=1700000200,
    )
    assert res.active_ids == ["r_active"]
    assert res.expired_ids == ["r_old"]
    assert res.held_by_bin == {("wh_east", "SKU-A"): 4}


def test_shipping_tiers_express_and_free_threshold() -> None:
    cfg = {
        "free_shipping_threshold_cents": 10000,
        "express_surcharge_cents": 1200,
        "weight_tiers": [
            {"up_to_grams": 1000, "fee_cents": 599},
            {"up_to_grams": 5000, "fee_cents": 1199},
            {"up_to_grams": None, "fee_cents": 2499},
        ],
    }
    cat = {"SKU-A": {"unit_price_cents": 2000, "weight_grams": 500, "hazmat": False}}
    assert calculate_shipment_shipping([{"sku": "SKU-A", "quantity": 1}], 500, 2000, "standard", cfg, cat) == 599
    assert calculate_shipment_shipping([{"sku": "SKU-A", "quantity": 1}], 2000, 4000, "express", cfg, cat) == 2399
    assert calculate_shipment_shipping([{"sku": "SKU-A", "quantity": 5}], 2500, 10000, "standard", cfg, cat) == 0


def test_end_to_end_cli_fulfillment_flow() -> None:
    payload = {
        "batch_id": "BATCH-BASE-01",
        "as_of_epoch": 1700000500,
        "warehouses": [
            {"id": "wh_east", "region": "EAST", "priority": 1, "active": True},
            {"id": "wh_west", "region": "WEST", "priority": 2, "active": True},
        ],
        "catalog": {
            "SKU-A": {
                "name": "Widget A",
                "unit_price_cents": 2500,
                "weight_grams": 400,
                "reorder_point": 2,
                "hazmat": False,
            }
        },
        "inventory": [
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 10, "damaged": 0},
            {"warehouse_id": "wh_west", "sku": "SKU-A", "on_hand": 10, "damaged": 0},
        ],
        "adjustments": [
            {"adjustment_id": "adj_1", "warehouse_id": "wh_east", "sku": "SKU-A", "delta": 2}
        ],
        "reservations": [
            {
                "reservation_id": "res_1",
                "order_id": "ORD-OTHER",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 2,
                "created_epoch": 1700000000,
                "ttl_seconds": 1800,
                "status": "active",
            }
        ],
        "orders": [
            {
                "order_id": "ORD-100",
                "customer_id": "cust_1",
                "destination_region": "EAST",
                "service_level": "standard",
                "priority_tier": "standard",
                "allow_split": True,
                "items": [{"sku": "SKU-A", "quantity": 3}],
            }
        ],
        "shipping_config": {
            "free_shipping_threshold_cents": 10000,
            "express_surcharge_cents": 1200,
            "weight_tiers": [
                {"up_to_grams": 1000, "fee_cents": 599},
                {"up_to_grams": 5000, "fee_cents": 1199},
                {"up_to_grams": None, "fee_cents": 2499},
            ],
        },
    }
    res = _run_cli(payload)
    assert res["batch_id"] == "BATCH-BASE-01"
    assert res["active_reservations"] == ["res_1"]
    assert res["expired_reservations"] == []
    assert len(res["orders"]) == 1
    o = res["orders"][0]
    assert o["status"] == "allocated"
    assert o["subtotal_cents"] == 7500
    assert o["shipping_cents"] == 1199
    assert o["total_cents"] == 8699
    assert res["inventory_summary"]["wh_east"]["SKU-A"]["available"] == 7
    assert "FULFILLMENT BATCH BATCH-BASE-01" in res["manifest_text"]
    assert "Order ORD-100 [allocated]" in res["manifest_text"]
    assert "Total $86.99" in res["manifest_text"]
