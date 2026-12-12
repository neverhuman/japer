import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from fulfill_core import (
    _bind_hold_totals,
    _calc_leg_freight,
    _export_bin_snapshot,
    _fold_ledger_deltas,
    _run_fulfill_batch,
    _scan_low_bins,
    _seed_bin_table,
    _sweep_hold_records,
)


def _run_cli(payload):
    proc = subprocess.run(
        [sys.executable, str(REPO / "cli.py")],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=True,
        cwd=REPO,
    )
    return json.loads(proc.stdout)


def test_ledger_and_low_stock():
    notes = []
    tbl = _seed_bin_table(
        [
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 15, "damaged": 0},
            {"warehouse_id": "wh_east", "sku": "SKU-LOW", "on_hand": 3, "damaged": 0},
        ]
    )
    _fold_ledger_deltas(
        tbl,
        [{"adjustment_id": "a1", "warehouse_id": "wh_east", "sku": "SKU-A", "delta": 5}],
        notes,
    )
    assert notes == []
    _bind_hold_totals(tbl, {("wh_east", "SKU-A"): 2})
    snap = _export_bin_snapshot(tbl)
    assert snap["wh_east"]["SKU-A"]["on_hand"] == 20
    assert snap["wh_east"]["SKU-A"]["available"] == 18

    cat = {
        "SKU-A": {"unit_price_cents": 1000, "weight_grams": 200, "reorder_point": 5},
        "SKU-LOW": {"unit_price_cents": 500, "weight_grams": 100, "reorder_point": 5},
    }
    _scan_low_bins(tbl, cat, notes)
    assert len(notes) == 1
    assert notes[0]["code"] == "LOW_STOCK"
    assert notes[0]["sku"] == "SKU-LOW"


def test_holds_and_freight():
    hinfo = _sweep_hold_records(
        [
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
        1700000200,
    )
    assert hinfo["active"] == ["r_active"]
    assert hinfo["expired"] == ["r_old"]
    assert hinfo["by_bin"] == {("wh_east", "SKU-A"): 4}

    scfg = {
        "free_shipping_threshold_cents": 10000,
        "express_surcharge_cents": 1200,
        "weight_tiers": [
            {"up_to_grams": 1000, "fee_cents": 599},
            {"up_to_grams": 5000, "fee_cents": 1199},
            {"up_to_grams": None, "fee_cents": 2499},
        ],
    }
    cat = {"SKU-A": {"unit_price_cents": 2000, "weight_grams": 500, "hazmat": False}}
    assert _calc_leg_freight([{"sku": "SKU-A", "quantity": 1}], 500, 2000, "standard", scfg, cat) == 599
    assert _calc_leg_freight([{"sku": "SKU-A", "quantity": 1}], 2000, 4000, "express", scfg, cat) == 2399
    assert _calc_leg_freight([{"sku": "SKU-A", "quantity": 5}], 2500, 10000, "standard", scfg, cat) == 0


def test_cli_batch_end_to_end():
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
    assert res["orders"][0]["total_cents"] == 8699
    assert res["inventory_summary"]["wh_east"]["SKU-A"]["available"] == 7
    assert "Total $86.99" in res["manifest_text"]
    assert _run_fulfill_batch(payload) == res
