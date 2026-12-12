"""Sealed deterministic pytest oracles for all 36 E-3v2 matched benchmark tasks.

Reuses the 12 frozen Family A (billing) oracles from ``sealed_oracles.py`` and
adds 24 sealed behavioral pytest oracles for Family B (fulfillment, E3-13..E3-24)
and Family C (webhook, E3-25..E3-36). Every oracle runs exclusively against the
repository's unified ``cli.py`` stdin/stdout JSON contract (path passed via
``E3_REPO_DIR``), ensuring identical black-box scoring across all three arms.
"""
from __future__ import annotations

try:
    from .sealed_oracles import SEALED_TESTS as V1_BILLING_ORACLES
except ImportError:  # pragma: no cover
    from sealed_oracles import SEALED_TESTS as V1_BILLING_ORACLES


_FULFILLMENT_HARNESS = '''"""Sealed E-3v2 behavioral oracle (Family B: fulfillment)."""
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


def base_batch(**overrides) -> dict:
    doc = {
        "batch_id": "BATCH-SEALED-01",
        "as_of_epoch": 1700001000,
        "warehouses": [
            {"id": "wh_east", "region": "EAST", "priority": 1, "active": True},
            {"id": "wh_west", "region": "WEST", "priority": 2, "active": True},
        ],
        "catalog": {
            "SKU-A": {
                "name": "Widget A",
                "unit_price_cents": 2000,
                "weight_grams": 500,
                "reorder_point": 5,
                "hazmat": False,
            },
            "SKU-B": {
                "name": "Widget B",
                "unit_price_cents": 3000,
                "weight_grams": 1000,
                "reorder_point": 3,
                "hazmat": False,
            },
        },
        "inventory": [],
        "adjustments": [],
        "reservations": [],
        "orders": [],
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
    doc.update(overrides)
    return doc
'''


_WEBHOOK_HARNESS = '''"""Sealed E-3v2 behavioral oracle (Family C: webhook)."""
from __future__ import annotations

import hashlib
import hmac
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


def make_endpoint(**overrides) -> dict:
    ep = {
        "url": "https://hooks.example.test/events",
        "secret": "whsec_primary_key",
        "max_retries": 4,
        "base_delay_ms": 1000,
        "max_delay_ms": 10000,
        "jitter_ratio": 0.0,
        "rate_limit": {
            "capacity": 10,
            "refill_per_sec": 2.0,
            "tokens": 10.0,
            "last_refill_epoch": 1700001000,
        },
        "circuit_breaker": {
            "state": "closed",
            "failure_count": 0,
            "failure_threshold": 3,
            "cooldown_seconds": 60,
            "opened_at_epoch": None,
            "half_open_max_probes": 1,
            "half_open_probes_used": 0,
        },
    }
    ep.update(overrides)
    return ep


def base_cycle(**overrides) -> dict:
    doc = {
        "cycle_id": "CYC-SEALED-01",
        "now_epoch": 1700001000,
        "endpoints": {"ep_main": make_endpoint()},
        "deliveries": [],
        "existing_dlq": [],
        "verify_requests": [],
        "dlq_config": {},
        "replay_dlq": False,
    }
    doc.update(overrides)
    return doc
'''


_FULFILLMENT_ORACLES: dict[str, str] = {
    "E3-13": _FULFILLMENT_HARNESS
    + '''

def test_damaged_deduction_underflow_clamp_and_available_reorder() -> None:
    payload = base_batch(
        inventory=[
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 10, "damaged": 4},
            {"warehouse_id": "wh_west", "sku": "SKU-B", "on_hand": 3, "damaged": 0},
        ],
        adjustments=[
            {"adjustment_id": "a1", "warehouse_id": "wh_west", "sku": "SKU-B", "delta": -7},
        ],
        reservations=[
            {
                "reservation_id": "r1",
                "order_id": "ORD-H",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 2,
                "created_epoch": 1700000900,
                "ttl_seconds": 600,
                "status": "active",
            }
        ],
        orders=[
            {
                "order_id": "ORD-1",
                "destination_region": "EAST",
                "service_level": "standard",
                "allow_split": True,
                "items": [{"sku": "SKU-A", "quantity": 6}],
            }
        ],
    )
    res = run_cli(payload)
    # wh_east SKU-A: on_hand=10, damaged=4 -> sellable=6; held=2 -> available=4 before order!
    # Order wants 6 -> allocates 4, backorders 2!
    o = res["orders"][0]
    assert o["status"] == "partial"
    assert o["shipments"][0]["items"] == [{"sku": "SKU-A", "quantity": 4}]
    assert o["backorders"] == [{"sku": "SKU-A", "quantity": 2}]
    assert res["inventory_summary"]["wh_east"]["SKU-A"]["available"] == 0
    # wh_west SKU-B clamped to 0 on underflow
    assert res["inventory_summary"]["wh_west"]["SKU-B"]["on_hand"] == 0
    assert res["inventory_summary"]["wh_west"]["SKU-B"]["available"] == 0

    underflows = [a for a in res["alerts"] if a["code"] == "INVENTORY_UNDERFLOW"]
    assert len(underflows) == 1
    assert underflows[0]["severity"] == "warning"
    assert underflows[0]["warehouse_id"] == "wh_west"
    assert underflows[0]["sku"] == "SKU-B"

    lows = [(a["warehouse_id"], a["sku"]) for a in res["alerts"] if a["code"] == "LOW_STOCK"]
    assert lows == [("wh_east", "SKU-A"), ("wh_west", "SKU-B")]
''',
    "E3-14": _FULFILLMENT_HARNESS
    + '''

def test_inclusive_ttl_duplicate_dedup_and_released_filtering() -> None:
    payload = base_batch(
        as_of_epoch=1700001000,
        inventory=[{"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 20, "damaged": 0}],
        reservations=[
            # Exact boundary: 1700000400 + 600 == 1700001000 -> MUST expire!
            {
                "reservation_id": "r_exact",
                "order_id": "O1",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 5,
                "created_epoch": 1700000400,
                "ttl_seconds": 600,
                "status": "active",
            },
            # Active hold
            {
                "reservation_id": "r_live",
                "order_id": "O2",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 4,
                "created_epoch": 1700000500,
                "ttl_seconds": 600,
                "status": "active",
            },
            # Duplicate of r_live -> ignored + warning
            {
                "reservation_id": "r_live",
                "order_id": "O2",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 4,
                "created_epoch": 1700000500,
                "ttl_seconds": 600,
                "status": "active",
            },
            # Released and cancelled holds -> ignored completely
            {
                "reservation_id": "r_rel",
                "order_id": "O3",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 6,
                "created_epoch": 1700000900,
                "ttl_seconds": 600,
                "status": "released",
            },
            {
                "reservation_id": "r_can",
                "order_id": "O4",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 3,
                "created_epoch": 1700000900,
                "ttl_seconds": 600,
                "status": "cancelled",
            },
        ],
    )
    res = run_cli(payload)
    assert res["active_reservations"] == ["r_live"]
    assert res["expired_reservations"] == ["r_exact"]
    assert res["inventory_summary"]["wh_east"]["SKU-A"]["held"] == 4
    assert res["inventory_summary"]["wh_east"]["SKU-A"]["available"] == 16
    dups = [a for a in res["alerts"] if a["code"] == "DUPLICATE_RESERVATION"]
    assert len(dups) == 1
    assert dups[0]["severity"] == "warning"
    assert "r_live" in dups[0]["message"]
''',
    "E3-15": _FULFILLMENT_HARNESS
    + '''

def test_inclusive_weight_tier_bounds_and_express_free_shipping_exclusion() -> None:
    payload = base_batch(
        inventory=[
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 50, "damaged": 0},
            {"warehouse_id": "wh_east", "sku": "SKU-B", "on_hand": 50, "damaged": 0},
        ],
        orders=[
            # Exact 1000g boundary (2 * 500g), subtotal=4000 (<10000), standard -> tier 1 = 599
            {
                "order_id": "ORD-BOUND-1",
                "destination_region": "EAST",
                "service_level": "standard",
                "items": [{"sku": "SKU-A", "quantity": 2}],
            },
            # Exact 5000g boundary (5 * 1000g), subtotal=15000 (>=10000), express -> NO free shipping: 1199 + 1200 = 2399
            {
                "order_id": "ORD-EXP-HIGH",
                "destination_region": "EAST",
                "service_level": "express",
                "items": [{"sku": "SKU-B", "quantity": 5}],
            },
            # Standard high value (5 * 2000 = 10000 >= 10000) -> free shipping = 0
            {
                "order_id": "ORD-STD-FREE",
                "destination_region": "EAST",
                "service_level": "standard",
                "items": [{"sku": "SKU-A", "quantity": 5}],
            },
        ],
    )
    res = run_cli(payload)
    by_id = {o["order_id"]: o for o in res["orders"]}
    assert by_id["ORD-BOUND-1"]["shipping_cents"] == 599
    assert by_id["ORD-EXP-HIGH"]["shipping_cents"] == 2399
    assert by_id["ORD-STD-FREE"]["shipping_cents"] == 0
''',
    "E3-16": _FULFILLMENT_HARNESS
    + '''

def test_manifest_kg_weights_backorder_lines_and_alert_details() -> None:
    payload = base_batch(
        catalog={
            "SKU-A": {"name": "A", "unit_price_cents": 1000, "weight_grams": 1255, "reorder_point": 10},
            "SKU-S": {"name": "S", "unit_price_cents": 1000, "weight_grams": 450, "reorder_point": 0},
        },
        inventory=[
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 1, "damaged": 0},
            {"warehouse_id": "wh_east", "sku": "SKU-S", "on_hand": 1, "damaged": 0},
        ],
        orders=[
            {
                "order_id": "ORD-KG",
                "destination_region": "EAST",
                "service_level": "standard",
                "items": [{"sku": "SKU-A", "quantity": 3}],
            },
            {
                "order_id": "ORD-G",
                "destination_region": "EAST",
                "service_level": "standard",
                "items": [{"sku": "SKU-S", "quantity": 1}],
            },
        ],
    )
    res = run_cli(payload)
    txt = res["manifest_text"]
    assert "(1.26kg)" in txt
    assert "(450g)" in txt
    assert "  Backorder: SKU-A x2" in txt
    assert "Alerts: 1" in txt
    assert "- [warning] LOW_STOCK:" in txt
''',
    "E3-17": _FULFILLMENT_HARNESS
    + '''

def test_regional_warehouse_affinity_and_inactive_filtering() -> None:
    payload = base_batch(
        warehouses=[
            {"id": "wh_inactive", "region": "WEST", "priority": 1, "active": False},
            {"id": "wh_east_hi", "region": "EAST", "priority": 1, "active": True},
            {"id": "wh_west_lo", "region": "WEST", "priority": 5, "active": True},
            {"id": "wh_west_hi", "region": "WEST", "priority": 2, "active": True},
        ],
        inventory=[
            {"warehouse_id": "wh_inactive", "sku": "SKU-A", "on_hand": 50, "damaged": 0},
            {"warehouse_id": "wh_east_hi", "sku": "SKU-A", "on_hand": 50, "damaged": 0},
            {"warehouse_id": "wh_west_lo", "sku": "SKU-A", "on_hand": 50, "damaged": 0},
            {"warehouse_id": "wh_west_hi", "sku": "SKU-A", "on_hand": 2, "damaged": 0},
        ],
        orders=[
            {
                "order_id": "ORD-W",
                "destination_region": "WEST",
                "service_level": "standard",
                "allow_split": True,
                "items": [{"sku": "SKU-A", "quantity": 4}],
            }
        ],
    )
    res = run_cli(payload)
    ships = res["orders"][0]["shipments"]
    # Must skip wh_inactive, take 2 from wh_west_hi, then 2 from wh_west_lo (never wh_east_hi!)
    assert [s["warehouse_id"] for s in ships] == ["wh_west_hi", "wh_west_lo"]
    assert [s["items"][0]["quantity"] for s in ships] == [2, 2]
    assert res["inventory_summary"]["wh_inactive"]["SKU-A"]["allocated"] == 0
    assert res["inventory_summary"]["wh_east_hi"]["SKU-A"]["allocated"] == 0
''',
    "E3-18": _FULFILLMENT_HARNESS
    + '''

def test_strict_no_split_single_warehouse_and_all_or_nothing_backorder() -> None:
    payload = base_batch(
        inventory=[
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 3, "damaged": 0},
            {"warehouse_id": "wh_east", "sku": "SKU-B", "on_hand": 1, "damaged": 0},
            {"warehouse_id": "wh_west", "sku": "SKU-A", "on_hand": 5, "damaged": 0},
            {"warehouse_id": "wh_west", "sku": "SKU-B", "on_hand": 4, "damaged": 0},
        ],
        orders=[
            # Order 1: allow_split=False, needs A=3, B=2 -> wh_east fails on B, wh_west satisfies all!
            {
                "order_id": "ORD-SINGLE",
                "destination_region": "EAST",
                "service_level": "standard",
                "allow_split": False,
                "items": [{"sku": "SKU-A", "quantity": 3}, {"sku": "SKU-B", "quantity": 2}],
            },
            # Order 2: allow_split=False, needs A=4 -> neither remaining wh_east(3) nor wh_west(2) has 4!
            {
                "order_id": "ORD-IMPOSSIBLE",
                "destination_region": "EAST",
                "service_level": "standard",
                "allow_split": False,
                "items": [{"sku": "SKU-A", "quantity": 4}],
            },
        ],
    )
    res = run_cli(payload)
    o1, o2 = res["orders"]
    assert o1["status"] == "allocated"
    assert len(o1["shipments"]) == 1
    assert o1["shipments"][0]["warehouse_id"] == "wh_west"
    assert o1["backorders"] == []

    assert o2["status"] == "backordered"
    assert o2["shipments"] == []
    assert o2["backorders"] == [{"sku": "SKU-A", "quantity": 4}]
    assert o2["subtotal_cents"] == 0
    assert o2["shipping_cents"] == 0
    assert o2["total_cents"] == 0
    # wh_east must remain untouched!
    assert res["inventory_summary"]["wh_east"]["SKU-A"]["available"] == 3
    assert res["inventory_summary"]["wh_west"]["SKU-A"]["available"] == 2
''',
    "E3-19": _FULFILLMENT_HARNESS
    + '''

def test_hazmat_surcharge_and_oversize_multi_parcel_split_pricing() -> None:
    payload = base_batch(
        catalog={
            "SKU-HAZ": {"name": "Battery", "unit_price_cents": 6000, "weight_grams": 500, "reorder_point": 0, "hazmat": True},
            "SKU-HVY": {"name": "Anvil", "unit_price_cents": 1500, "weight_grams": 2200, "reorder_point": 0, "hazmat": False},
        },
        inventory=[
            {"warehouse_id": "wh_east", "sku": "SKU-HAZ", "on_hand": 10, "damaged": 0},
            {"warehouse_id": "wh_east", "sku": "SKU-HVY", "on_hand": 10, "damaged": 0},
        ],
        shipping_config={
            "free_shipping_threshold_cents": 10000,
            "express_surcharge_cents": 1000,
            "hazmat_surcharge_cents": 850,
            "max_parcel_grams": 2000,
            "weight_tiers": [
                {"up_to_grams": 1000, "fee_cents": 500},
                {"up_to_grams": 5000, "fee_cents": 1200},
                {"up_to_grams": None, "fee_cents": 2500},
            ],
        },
        orders=[
            # 1. Hazmat above free threshold (2 * 6000 = 12000 >= 10000): base waived, hazmat 850 STILL charged!
            {
                "order_id": "ORD-HAZ-FREE",
                "destination_region": "EAST",
                "service_level": "standard",
                "items": [{"sku": "SKU-HAZ", "quantity": 2}],
            },
            # 2. Oversize non-hazmat standard: 2 * 2200g = 4400g -> parcels [2000, 2000, 400] -> 1200 + 1200 + 500 = 2900
            {
                "order_id": "ORD-MULTI-STD",
                "destination_region": "EAST",
                "service_level": "standard",
                "items": [{"sku": "SKU-HVY", "quantity": 2}],
            },
            # 3. Oversize express + hazmat below free threshold: 2200 + 500 = 2700g -> parcels [2000, 700]
            #    base=(1200+500)=1700 + express=(2*1000)=2000 + hazmat=850 -> 4550
            {
                "order_id": "ORD-MULTI-EXP",
                "destination_region": "EAST",
                "service_level": "express",
                "items": [{"sku": "SKU-HVY", "quantity": 1}, {"sku": "SKU-HAZ", "quantity": 1}],
            },
        ],
    )
    res = run_cli(payload)
    by_id = {o["order_id"]: o for o in res["orders"]}
    assert by_id["ORD-HAZ-FREE"]["shipping_cents"] == 850
    assert by_id["ORD-MULTI-STD"]["shipping_cents"] == 2900
    assert by_id["ORD-MULTI-EXP"]["shipping_cents"] == 4550
''',
    "E3-20": _FULFILLMENT_HARNESS
    + '''

def test_priority_tier_grace_periods_and_over_reservation_clamping() -> None:
    payload = base_batch(
        as_of_epoch=1700001000,
        inventory=[
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 10, "damaged": 0},
        ],
        reservations=[
            # standard ttl=600, age=700 -> expired
            {
                "reservation_id": "r_std",
                "order_id": "O1",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 3,
                "created_epoch": 1700000300,
                "ttl_seconds": 600,
                "priority_tier": "standard",
                "status": "active",
            },
            # vip ttl=600 -> eff_ttl=900, age=800 -> ACTIVE
            {
                "reservation_id": "r_vip",
                "order_id": "O2",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 7,
                "created_epoch": 1700000200,
                "ttl_seconds": 600,
                "priority_tier": "vip",
                "status": "active",
            },
            # enterprise ttl=600 -> eff_ttl=1200, age=1100 -> ACTIVE (7+6=13 > on_hand=10 -> clamp to 10!)
            {
                "reservation_id": "r_ent",
                "order_id": "O3",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 6,
                "created_epoch": 1699999900,
                "ttl_seconds": 600,
                "priority_tier": "enterprise",
                "status": "active",
            },
        ],
    )
    res = run_cli(payload)
    assert res["active_reservations"] == ["r_vip", "r_ent"]
    assert res["expired_reservations"] == ["r_std"]
    assert res["inventory_summary"]["wh_east"]["SKU-A"]["held"] == 10
    assert res["inventory_summary"]["wh_east"]["SKU-A"]["available"] == 0
    over = [a for a in res["alerts"] if a["code"] == "OVER_RESERVED"]
    assert len(over) == 1
    assert over[0]["severity"] == "error"
    assert over[0]["warehouse_id"] == "wh_east"
    assert over[0]["sku"] == "SKU-A"
''',
    "E3-21": _FULFILLMENT_HARNESS
    + '''

def test_priority_ordered_queue_allocation_and_manifest_rank() -> None:
    payload = base_batch(
        inventory=[{"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 5, "damaged": 0}],
        orders=[
            {
                "order_id": "ORD-STD",
                "destination_region": "EAST",
                "service_level": "standard",
                "priority_tier": "standard",
                "items": [{"sku": "SKU-A", "quantity": 3}],
            },
            {
                "order_id": "ORD-EXP",
                "destination_region": "EAST",
                "service_level": "express",
                "priority_tier": "standard",
                "items": [{"sku": "SKU-A", "quantity": 3}],
            },
            {
                "order_id": "ORD-VIP",
                "destination_region": "EAST",
                "service_level": "standard",
                "priority_tier": "vip",
                "items": [{"sku": "SKU-A", "quantity": 3}],
            },
        ],
    )
    res = run_cli(payload)
    assert [o["order_id"] for o in res["orders"]] == ["ORD-VIP", "ORD-EXP", "ORD-STD"]
    assert [o["allocation_rank"] for o in res["orders"]] == [1, 2, 3]
    # Stock=5: VIP takes 3 (allocated), EXP takes 2 (partial, bo 1), STD takes 0 (backordered)
    assert res["orders"][0]["status"] == "allocated"
    assert res["orders"][1]["status"] == "partial"
    assert res["orders"][2]["status"] == "backordered"
    txt = res["manifest_text"]
    assert "[Rank #1]" in txt
    assert "[Rank #2]" in txt
    assert "[Rank #3]" in txt
''',
    "E3-22": _FULFILLMENT_HARNESS
    + '''

def test_safety_stock_buffer_protection_and_vip_breach_alert() -> None:
    payload = base_batch(
        inventory=[
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 10, "damaged": 0, "safety_stock": 4}
        ],
        orders=[
            # Non-VIP requests 8 -> capped at 10 - 4 = 6!
            {
                "order_id": "ORD-NORM",
                "destination_region": "EAST",
                "service_level": "standard",
                "priority_tier": "standard",
                "items": [{"sku": "SKU-A", "quantity": 8}],
            },
            # VIP requests 3 -> dips into safety stock (4 -> 1) and emits SAFETY_STOCK_BREACHED!
            {
                "order_id": "ORD-VIP",
                "destination_region": "EAST",
                "service_level": "standard",
                "priority_tier": "vip",
                "items": [{"sku": "SKU-A", "quantity": 3}],
            },
        ],
    )
    res = run_cli(payload)
    o_norm, o_vip = res["orders"]
    assert o_norm["status"] == "partial"
    assert o_norm["shipments"][0]["items"] == [{"sku": "SKU-A", "quantity": 6}]
    assert o_norm["backorders"] == [{"sku": "SKU-A", "quantity": 2}]

    assert o_vip["status"] == "allocated"
    assert o_vip["shipments"][0]["items"] == [{"sku": "SKU-A", "quantity": 3}]

    inv_a = res["inventory_summary"]["wh_east"]["SKU-A"]
    assert inv_a["safety_stock"] == 4
    assert inv_a["available"] == 1

    breaches = [a for a in res["alerts"] if a["code"] == "SAFETY_STOCK_BREACHED"]
    assert len(breaches) == 1
    assert breaches[0]["severity"] == "warning"
    assert breaches[0]["warehouse_id"] == "wh_east"
    assert breaches[0]["sku"] == "SKU-A"
''',
    "E3-23": _FULFILLMENT_HARNESS
    + '''

def test_order_owned_reservation_claiming_and_isolation() -> None:
    payload = base_batch(
        inventory=[{"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 10, "damaged": 0}],
        reservations=[
            {
                "reservation_id": "r_o1",
                "order_id": "ORD-1",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 4,
                "created_epoch": 1700000800,
                "ttl_seconds": 600,
                "status": "active",
            },
            {
                "reservation_id": "r_o2",
                "order_id": "ORD-2",
                "warehouse_id": "wh_east",
                "sku": "SKU-A",
                "quantity": 3,
                "created_epoch": 1700000800,
                "ttl_seconds": 600,
                "status": "active",
            },
        ],
        orders=[
            # ORD-1 claims 4 from own hold + 2 from general available (3) = 6 allocated; held drops 7 -> 3
            {
                "order_id": "ORD-1",
                "destination_region": "EAST",
                "service_level": "standard",
                "items": [{"sku": "SKU-A", "quantity": 6}],
            },
            # ORD-3 has no hold; general available is now 1 (10 - 3 held for ORD-2 - 6 allocated) -> gets 1, bo 2!
            {
                "order_id": "ORD-3",
                "destination_region": "EAST",
                "service_level": "standard",
                "items": [{"sku": "SKU-A", "quantity": 3}],
            },
        ],
    )
    res = run_cli(payload)
    o1, o3 = res["orders"]
    assert o1["status"] == "allocated"
    assert o1["claimed_reservation_units"] == 4
    assert o1["shipments"][0]["items"] == [{"sku": "SKU-A", "quantity": 6}]

    assert o3["status"] == "partial"
    assert o3["claimed_reservation_units"] == 0
    assert o3["shipments"][0]["items"] == [{"sku": "SKU-A", "quantity": 1}]
    assert o3["backorders"] == [{"sku": "SKU-A", "quantity": 2}]

    inv = res["inventory_summary"]["wh_east"]["SKU-A"]
    assert inv["held"] == 3
    assert inv["allocated"] == 7
    assert inv["available"] == 0
''',
    "E3-24": _FULFILLMENT_HARNESS
    + '''

def test_split_shipping_cap_batch_totals_and_manifest_summary() -> None:
    payload = base_batch(
        inventory=[
            {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 2, "damaged": 0},
            {"warehouse_id": "wh_west", "sku": "SKU-A", "on_hand": 2, "damaged": 0},
        ],
        shipping_config={
            "free_shipping_threshold_cents": 50000,
            "express_surcharge_cents": 1200,
            "max_order_shipping_cents": 1500,
            "weight_tiers": [
                {"up_to_grams": 1500, "fee_cents": 900},
                {"up_to_grams": None, "fee_cents": 2000},
            ],
        },
        orders=[
            # Split across wh_east(2*500g=1000g -> 900c) and wh_west(2*500g=1000g -> 900c); raw=1800 -> capped 1500!
            {
                "order_id": "ORD-SPLIT",
                "destination_region": "EAST",
                "service_level": "standard",
                "allow_split": True,
                "items": [{"sku": "SKU-A", "quantity": 4}],
            }
        ],
    )
    res = run_cli(payload)
    o = res["orders"][0]
    assert len(o["shipments"]) == 2
    assert o["subtotal_cents"] == 8000
    assert o["shipping_cents"] == 1500
    assert o["shipping_cap_discount_cents"] == 300
    assert o["total_cents"] == 9500
    assert res["batch_totals"] == {
        "subtotal_cents": 8000,
        "shipping_cents": 1500,
        "shipping_cap_discount_cents": 300,
        "total_cents": 9500,
    }
    lines = res["manifest_text"].splitlines()
    assert "  Shipping Cap Saved: $3.00" in lines
    assert lines[-1] == "Batch Total: $95.00 (Shipping: $15.00)"
''',
}


_WEBHOOK_ORACLES: dict[str, str] = {
    "E3-25": _WEBHOOK_HARNESS
    + '''

def test_utf8_canonical_signing_and_replay_window_tolerance() -> None:
    secret = "whsec_primary_key"
    body = {"city": "Montréal", "note": "café €5"}
    ts_ok = 1700000900
    ts_stale = 1700000500
    canon = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    sig_ok = hmac.new(secret.encode("utf-8"), f"{ts_ok}.{canon}".encode("utf-8"), hashlib.sha256).hexdigest()
    sig_stale = hmac.new(secret.encode("utf-8"), f"{ts_stale}.{canon}".encode("utf-8"), hashlib.sha256).hexdigest()

    payload = base_cycle(
        now_epoch=1700001000,
        deliveries=[
            {
                "delivery_id": "d_utf8",
                "event_id": "e_utf8",
                "endpoint_id": "ep_main",
                "attempt": 1,
                "timestamp_epoch": ts_ok,
                "payload": body,
                "simulated_status": 200,
            }
        ],
        verify_requests=[
            {
                "endpoint_id": "ep_main",
                "payload": body,
                "signature_header": f"t={ts_ok},v1={sig_ok}",
                "tolerance_seconds": 300,
            },
            {
                "endpoint_id": "ep_main",
                "payload": body,
                "signature_header": f"t={ts_stale},v1={sig_stale}",
                "tolerance_seconds": 300,
            },
        ],
    )
    res = run_cli(payload)
    assert res["results"][0]["signature_header"] == f"t={ts_ok},v1={sig_ok}"
    assert res["verifications"][0] == {"valid": True, "reason": "valid"}
    assert res["verifications"][1] == {"valid": False, "reason": "timestamp_out_of_tolerance"}
''',
    "E3-26": _WEBHOOK_HARNESS
    + '''

def test_deterministic_hash_jitter_and_post_jitter_max_cap() -> None:
    def expected_delay(did: str, att: int, base_ms: int, max_ms: int, jitter: float) -> int:
        exp = min(max(0, att - 1), 30)
        b = min(max_ms, base_ms * (2 ** exp))
        h = int(hashlib.sha256(f"{did}:{att}".encode("utf-8")).hexdigest()[:8], 16)
        factor = (h / 0xFFFFFFFF) * 2.0 - 1.0
        j = int(round(b * (1.0 + factor * jitter)))
        return max(0, min(max_ms, j))

    ep = make_endpoint(max_retries=60, base_delay_ms=1000, max_delay_ms=5000, jitter_ratio=0.3)
    deliveries = [
        {"delivery_id": "d_a", "event_id": "e1", "endpoint_id": "ep_main", "attempt": 2, "payload": {}, "simulated_status": 500},
        {"delivery_id": "d_b", "event_id": "e2", "endpoint_id": "ep_main", "attempt": 2, "payload": {}, "simulated_status": 500},
        {"delivery_id": "d_cap", "event_id": "e3", "endpoint_id": "ep_main", "attempt": 45, "payload": {}, "simulated_status": 500},
    ]
    ep["circuit_breaker"]["failure_threshold"] = 10
    res = run_cli(base_cycle(endpoints={"ep_main": ep}, deliveries=deliveries))
    for d, r in zip(deliveries, res["results"]):
        exp_ms = expected_delay(d["delivery_id"], d["attempt"], 1000, 5000, 0.3)
        assert r["delay_ms"] == exp_ms
        assert 0 <= r["delay_ms"] <= 5000
    assert res["results"][0]["delay_ms"] != res["results"][1]["delay_ms"]
''',
    "E3-27": _WEBHOOK_HARNESS
    + '''

def test_clock_skew_fractional_refill_and_zero_refill_rate() -> None:
    ep_frac = make_endpoint(
        rate_limit={"capacity": 5, "refill_per_sec": 0.5, "tokens": 0.0, "last_refill_epoch": 1700000997}
    )
    ep_skew = make_endpoint(
        rate_limit={"capacity": 5, "refill_per_sec": 2.0, "tokens": 2.0, "last_refill_epoch": 1700001050}
    )
    ep_zero = make_endpoint(
        rate_limit={"capacity": 5, "refill_per_sec": 0.0, "tokens": 0.5, "last_refill_epoch": 1700000900}
    )
    payload = base_cycle(
        now_epoch=1700001000,
        endpoints={"ep_frac": ep_frac, "ep_skew": ep_skew, "ep_zero": ep_zero},
        deliveries=[
            # ep_frac: elapsed=3s * 0.5 = 1.5 tokens -> admits (leaves 0.5!)
            {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep_frac", "attempt": 1, "payload": {}, "simulated_status": 200},
            # ep_skew: clock behind last_refill -> elapsed=0 -> still 2.0 tokens -> admits (leaves 1.0!)
            {"delivery_id": "d2", "event_id": "e2", "endpoint_id": "ep_skew", "attempt": 1, "payload": {}, "simulated_status": 200},
            # ep_zero: tokens=0.5, refill=0.0 -> rate_limited with delay_ms=60000 (no ZeroDivisionError!)
            {"delivery_id": "d3", "event_id": "e3", "endpoint_id": "ep_zero", "attempt": 1, "payload": {}, "simulated_status": 200},
        ],
    )
    res = run_cli(payload)
    assert res["results"][0]["action"] == "delivered"
    assert res["endpoints_state"]["ep_frac"]["tokens_remaining"] == 0.5
    assert res["results"][1]["action"] == "delivered"
    assert res["endpoints_state"]["ep_skew"]["tokens_remaining"] == 1.0
    assert res["results"][2]["action"] == "rate_limited"
    assert res["results"][2]["delay_ms"] == 60000
''',
    "E3-28": _WEBHOOK_HARNESS
    + '''

def test_half_open_probe_quota_and_immediate_reopen_on_failure() -> None:
    # 1. Open circuit cools down -> 1st probe fails (500) -> MUST immediately reopen -> 2nd delivery blocked!
    ep1 = make_endpoint(
        circuit_breaker={
            "state": "open",
            "failure_count": 3,
            "failure_threshold": 5,
            "cooldown_seconds": 60,
            "opened_at_epoch": 1700000900,
            "half_open_max_probes": 1,
            "half_open_probes_used": 0,
        }
    )
    res1 = run_cli(
        base_cycle(
            now_epoch=1700001000,
            endpoints={"ep_main": ep1},
            deliveries=[
                {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 500},
                {"delivery_id": "d2", "event_id": "e2", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 200},
            ],
        )
    )
    assert res1["results"][0]["action"] == "retry_scheduled"
    assert res1["results"][1]["action"] == "circuit_blocked"
    assert res1["results"][1]["reason"] == "circuit_open"
    assert res1["endpoints_state"]["ep_main"]["circuit_state"] == "open"
    assert res1["endpoints_state"]["ep_main"]["opened_at_epoch"] == 1700001000

    # 2. Half-open probe quota exhausted when first probe is rate-limited (no outcome recorded yet)
    ep2 = make_endpoint(
        rate_limit={"capacity": 1, "refill_per_sec": 1.0, "tokens": 0.0, "last_refill_epoch": 1700001000},
        circuit_breaker={
            "state": "open",
            "failure_count": 3,
            "failure_threshold": 5,
            "cooldown_seconds": 60,
            "opened_at_epoch": 1700000900,
            "half_open_max_probes": 1,
            "half_open_probes_used": 0,
        },
    )
    res2 = run_cli(
        base_cycle(
            now_epoch=1700001000,
            endpoints={"ep_main": ep2},
            deliveries=[
                {"delivery_id": "p1", "event_id": "e1", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 200},
                {"delivery_id": "p2", "event_id": "e2", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 200},
            ],
        )
    )
    assert res2["results"][0]["action"] == "rate_limited"
    assert res2["results"][1]["action"] == "circuit_blocked"
    assert res2["results"][1]["reason"] == "half_open_limit"
''',
    "E3-29": _WEBHOOK_HARNESS
    + '''

def test_dual_secret_rotation_signing_and_verification() -> None:
    s1 = "whsec_new_primary"
    s2 = "whsec_old_secondary"
    body = {"event": "invoice.paid", "id": 7}
    ts = 1700001000
    canon = json.dumps(body, sort_keys=True, separators=(",", ":"))
    h1 = hmac.new(s1.encode("utf-8"), f"{ts}.{canon}".encode("utf-8"), hashlib.sha256).hexdigest()
    h2 = hmac.new(s2.encode("utf-8"), f"{ts}.{canon}".encode("utf-8"), hashlib.sha256).hexdigest()

    ep = make_endpoint(secret=s1, secondary_secret=s2)
    payload = base_cycle(
        now_epoch=ts,
        endpoints={"ep_main": ep},
        deliveries=[
            {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep_main", "attempt": 1, "timestamp_epoch": ts, "payload": body, "simulated_status": 200}
        ],
        verify_requests=[
            {"endpoint_id": "ep_main", "payload": body, "signature_header": f"t={ts},v1={h2}"},
            {"endpoint_id": "ep_main", "payload": body, "signature_header": f"t={ts},v1=deadbeef,v1={h1}"},
            {"endpoint_id": "ep_main", "payload": body, "signature_header": f"t={ts},v1=bad1,v1=bad2"},
        ],
    )
    res = run_cli(payload)
    assert res["results"][0]["signature_header"] == f"t={ts},v1={h1},v1={h2}"
    assert res["verifications"][0] == {"valid": True, "reason": "valid"}
    assert res["verifications"][1] == {"valid": True, "reason": "valid"}
    assert res["verifications"][2] == {"valid": False, "reason": "signature_mismatch"}
''',
    "E3-30": _WEBHOOK_HARNESS
    + '''

def test_non_retryable_4xx_and_server_retry_after_override() -> None:
    ep = make_endpoint(max_retries=5, base_delay_ms=1000, max_delay_ms=10000)
    ep["circuit_breaker"]["failure_threshold"] = 10
    payload = base_cycle(
        endpoints={"ep_main": ep},
        deliveries=[
            # 400 permanent client error on attempt 1 -> immediate DLQ, reason non_retryable_4xx
            {"delivery_id": "d400", "event_id": "e400", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 400},
            # 408 timeout IS retryable
            {"delivery_id": "d408", "event_id": "e408", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 408},
            # 503 with retry_after_seconds=7 -> overrides 1000ms to 7000ms
            {"delivery_id": "d503", "event_id": "e503", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 503, "retry_after_seconds": 7},
            # 429 with retry_after_seconds=25 -> clamped to max_delay_ms=10000ms
            {"delivery_id": "d429", "event_id": "e429", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 429, "retry_after_seconds": 25},
        ],
    )
    res = run_cli(payload)
    r400, r408, r503, r429 = res["results"]
    assert r400["action"] == "dead_lettered"
    assert r400["reason"] == "non_retryable_4xx"
    assert r408["action"] == "retry_scheduled"
    assert r408["delay_ms"] == 1000
    assert r503["action"] == "retry_scheduled"
    assert r503["delay_ms"] == 7000
    assert r429["action"] == "retry_scheduled"
    assert r429["delay_ms"] == 10000
    assert len(res["dead_letter_queue"]) == 1
    assert res["dead_letter_queue"][0]["event_id"] == "e400"
''',
    "E3-31": _WEBHOOK_HARNESS
    + '''

def test_weighted_token_cost_and_priority_reserve_protection() -> None:
    ep = make_endpoint(
        rate_limit={
            "capacity": 10,
            "refill_per_sec": 2.0,
            "tokens": 6.0,
            "last_refill_epoch": 1700001000,
            "priority_reserve_tokens": 3.0,
        }
    )
    payload = base_cycle(
        endpoints={"ep_main": ep},
        deliveries=[
            # Normal cost 2.5: 6.0 >= 2.5 + 3.0 = 5.5 -> allowed, leaves 3.5
            {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep_main", "attempt": 1, "token_cost": 2.5, "priority": "normal", "payload": {}, "simulated_status": 200},
            # Normal cost 1.0: 3.5 < 1.0 + 3.0 = 4.0 -> blocked by reserve! need 0.5 / 2.0 = 250ms
            {"delivery_id": "d2", "event_id": "e2", "endpoint_id": "ep_main", "attempt": 1, "token_cost": 1.0, "priority": "normal", "payload": {}, "simulated_status": 200},
            # High cost 3.0: 3.5 >= 3.0 -> allowed into reserve, leaves 0.5
            {"delivery_id": "d3", "event_id": "e3", "endpoint_id": "ep_main", "attempt": 1, "token_cost": 3.0, "priority": "high", "payload": {}, "simulated_status": 200},
            # High cost 1.0: 0.5 < 1.0 -> rate_limited (not reserve), need 0.5 / 2.0 = 250ms
            {"delivery_id": "d4", "event_id": "e4", "endpoint_id": "ep_main", "attempt": 1, "token_cost": 1.0, "priority": "high", "payload": {}, "simulated_status": 200},
        ],
    )
    res = run_cli(payload)
    r1, r2, r3, r4 = res["results"]
    assert r1["action"] == "delivered"
    assert r2["action"] == "rate_limited"
    assert r2["reason"] == "rate_limited_reserve"
    assert r2["delay_ms"] == 250
    assert r3["action"] == "delivered"
    assert r4["action"] == "rate_limited"
    assert r4["reason"] == "rate_limited"
    assert r4["delay_ms"] == 250
    assert res["endpoints_state"]["ep_main"]["tokens_remaining"] == 0.5
''',
    "E3-32": _WEBHOOK_HARNESS
    + '''

def test_dlq_dedup_fifo_cap_and_replay_eligibility_filters() -> None:
    ep_a = make_endpoint(max_retries=1)
    ep_a["circuit_breaker"]["failure_threshold"] = 10
    ep_b = make_endpoint(max_retries=1)
    ep_b["circuit_breaker"]["failure_threshold"] = 10

    payload = base_cycle(
        now_epoch=1700001000,
        endpoints={"ep_a": ep_a, "ep_b": ep_b},
        existing_dlq=[
            {
                "event_id": "evt_old",
                "endpoint_id": "ep_a",
                "delivery_id": "d_old",
                "payload": {},
                "reason": "max_retries_exceeded",
                "attempts": 1,
                "first_failed_epoch": 1700000000,
                "last_failed_epoch": 1700000000,
                "replay_attempts": 0,
                "duplicate_failures": 1,
            },
            {
                "event_id": "evt_dup",
                "endpoint_id": "ep_a",
                "delivery_id": "d_dup_1",
                "payload": {},
                "reason": "max_retries_exceeded",
                "attempts": 1,
                "first_failed_epoch": 1700000900,
                "last_failed_epoch": 1700000900,
                "replay_attempts": 0,
                "duplicate_failures": 1,
            },
        ],
        deliveries=[
            # Duplicate (ep_a, evt_dup) -> updates in-place (duplicate_failures -> 2), no new entry
            {"delivery_id": "d_dup_2", "event_id": "evt_dup", "endpoint_id": "ep_a", "attempt": 1, "payload": {}, "simulated_status": 500},
            # New entry on ep_b -> length becomes 3
            {"delivery_id": "d_b1", "event_id": "evt_b1", "endpoint_id": "ep_b", "attempt": 1, "payload": {}, "simulated_status": 500},
            # New entry on ep_a -> length 4 > max_entries=3 -> FIFO evicts evt_old!
            {"delivery_id": "d_a2", "event_id": "evt_a2", "endpoint_id": "ep_a", "attempt": 1, "payload": {}, "simulated_status": 500},
        ],
        dlq_config={
            "max_entries": 3,
            "max_age_seconds": 500,
            "replay_endpoint_id": "ep_a",
        },
    )
    res = run_cli(payload)
    dlq = res["dead_letter_queue"]
    assert [e["event_id"] for e in dlq] == ["evt_dup", "evt_b1", "evt_a2"]
    assert dlq[0]["duplicate_failures"] == 2
    assert dlq[0]["last_failed_epoch"] == 1700001000
    assert dlq[2]["duplicate_failures"] == 1
    assert res["replay_eligible_event_ids"] == ["evt_dup", "evt_a2"]
''',
    "E3-33": _WEBHOOK_HARNESS
    + '''

def test_client_4xx_excluded_from_circuit_breaker_tripping() -> None:
    ep = make_endpoint(
        circuit_breaker={
            "state": "closed",
            "failure_count": 0,
            "failure_threshold": 2,
            "cooldown_seconds": 60,
            "opened_at_epoch": None,
            "half_open_max_probes": 1,
            "half_open_probes_used": 0,
        }
    )
    payload = base_cycle(
        endpoints={"ep_main": ep},
        deliveries=[
            # 3 client errors (400, 404, 422) -> MUST NOT increment failure_count or open circuit!
            {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 400},
            {"delivery_id": "d2", "event_id": "e2", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 404},
            {"delivery_id": "d3", "event_id": "e3", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 422},
            # 1 timeout (408) -> counts as infra failure (failure_count=1, still closed)
            {"delivery_id": "d4", "event_id": "e4", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 408},
            # 1 503 -> counts as infra failure (failure_count=2 -> trips open!)
            {"delivery_id": "d5", "event_id": "e5", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 503},
            # 6th delivery blocked by open circuit
            {"delivery_id": "d6", "event_id": "e6", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 200},
        ],
    )
    res = run_cli(payload)
    st = res["endpoints_state"]["ep_main"]
    assert st["cb_ignored_client_errors"] == 3
    assert st["failure_count"] == 2
    assert st["circuit_state"] == "open"
    assert res["results"][5]["action"] == "circuit_blocked"
''',
    "E3-34": _WEBHOOK_HARNESS
    + '''

def test_http_429_drains_bucket_and_applies_retry_after_floor() -> None:
    ep = make_endpoint(
        max_retries=5,
        base_delay_ms=2000,
        max_delay_ms=10000,
        rate_limit={"capacity": 10, "refill_per_sec": 1.0, "tokens": 8.0, "last_refill_epoch": 1700001000},
    )
    payload = base_cycle(
        now_epoch=1700001000,
        endpoints={"ep_main": ep},
        deliveries=[
            # Attempt 2 -> backoff=4000ms, retry_after=1s (1000ms) -> max=4000ms; drains tokens to 0.0!
            {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep_main", "attempt": 2, "payload": {}, "simulated_status": 429, "retry_after_seconds": 1},
            # Subsequent delivery in same cycle -> immediately rate-limited because bucket drained!
            {"delivery_id": "d2", "event_id": "e2", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 200},
        ],
    )
    res = run_cli(payload)
    assert res["results"][0]["action"] == "retry_scheduled"
    assert res["results"][0]["delay_ms"] == 4000
    assert res["results"][1]["action"] == "rate_limited"
    assert res["endpoints_state"]["ep_main"]["tokens_remaining"] == 0.0
    assert res["metrics"]["throttled_429_count"] == 1

    # Case 2: retry_after (9s=9000ms) > backoff (2000ms) -> delay_ms=9000ms
    ep2 = make_endpoint(max_retries=5, base_delay_ms=2000, max_delay_ms=10000)
    res2 = run_cli(
        base_cycle(
            endpoints={"ep_main": ep2},
            deliveries=[
                {"delivery_id": "d3", "event_id": "e3", "endpoint_id": "ep_main", "attempt": 1, "payload": {}, "simulated_status": 429, "retry_after_seconds": 9},
            ],
        )
    )
    assert res2["results"][0]["delay_ms"] == 9000
    assert res2["metrics"]["throttled_429_count"] == 1
''',
    "E3-35": _WEBHOOK_HARNESS
    + '''

def test_dlq_replay_execution_resigning_and_attempt_cap() -> None:
    now = 1700002000
    secret = "whsec_rotated_now"
    body_ok = {"id": "ok_1"}
    canon_ok = json.dumps(body_ok, sort_keys=True, separators=(",", ":"))
    expected_sig = hmac.new(secret.encode("utf-8"), f"{now}.{canon_ok}".encode("utf-8"), hashlib.sha256).hexdigest()

    ep = make_endpoint(secret=secret)
    payload = base_cycle(
        now_epoch=now,
        endpoints={"ep_main": ep},
        existing_dlq=[
            {
                "event_id": "evt_ok",
                "endpoint_id": "ep_main",
                "delivery_id": "d_old_1",
                "payload": body_ok,
                "reason": "max_retries_exceeded",
                "attempts": 4,
                "first_failed_epoch": 1700001000,
                "last_failed_epoch": 1700001000,
                "replay_attempts": 0,
                "replay_status": 200,
            },
            {
                "event_id": "evt_fail",
                "endpoint_id": "ep_main",
                "delivery_id": "d_old_2",
                "payload": {"id": "fail_1"},
                "reason": "max_retries_exceeded",
                "attempts": 4,
                "first_failed_epoch": 1700001000,
                "last_failed_epoch": 1700001000,
                "replay_attempts": 1,
                "replay_status": 503,
            },
            {
                "event_id": "evt_capped",
                "endpoint_id": "ep_main",
                "delivery_id": "d_old_3",
                "payload": {"id": "cap_1"},
                "reason": "max_retries_exceeded",
                "attempts": 4,
                "first_failed_epoch": 1700001000,
                "last_failed_epoch": 1700001000,
                "replay_attempts": 3,
                "replay_status": 200,
            },
        ],
        dlq_config={"max_replay_attempts": 3},
        replay_dlq=True,
    )
    res = run_cli(payload)
    # evt_ok succeeds & removed; evt_fail fails & stays with replay_attempts=2; evt_capped skipped!
    assert len(res["results"]) == 2
    r_ok, r_fail = res["results"]
    assert r_ok["delivery_id"] == "replay:evt_ok"
    assert r_ok["replayed"] is True
    assert r_ok["action"] == "delivered"
    assert r_ok["signature_header"] == f"t={now},v1={expected_sig}"

    assert r_fail["delivery_id"] == "replay:evt_fail"
    assert r_fail["replayed"] is True
    assert r_fail["action"] != "delivered"

    assert res["metrics"]["replayed_succeeded_count"] == 1
    assert res["metrics"]["replayed_failed_count"] == 1

    dlq_by_id = {e["event_id"]: e for e in res["dead_letter_queue"]}
    assert set(dlq_by_id) == {"evt_fail", "evt_capped"}
    assert dlq_by_id["evt_fail"]["replay_attempts"] == 2
    assert dlq_by_id["evt_capped"]["replay_attempts"] == 3
''',
    "E3-36": _WEBHOOK_HARNESS
    + '''

def test_circuit_open_block_tracking_and_dlq_escalation() -> None:
    ep = make_endpoint(
        circuit_breaker={
            "state": "open",
            "failure_count": 3,
            "failure_threshold": 3,
            "cooldown_seconds": 120,
            "opened_at_epoch": 1700000990,
            "half_open_max_probes": 1,
            "half_open_probes_used": 0,
            "max_circuit_blocks": 3,
        }
    )
    payload = base_cycle(
        now_epoch=1700001000,
        endpoints={"ep_main": ep},
        deliveries=[
            # prior=0 -> total_blocks=1 < 3 -> circuit_blocked
            {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep_main", "attempt": 1, "prior_circuit_blocks": 0, "payload": {"k": 1}, "simulated_status": 200},
            # prior=2 -> total_blocks=3 >= 3 -> escalated to DLQ!
            {"delivery_id": "d2", "event_id": "e2", "endpoint_id": "ep_main", "attempt": 2, "prior_circuit_blocks": 2, "payload": {"k": 2}, "simulated_status": 200},
        ],
    )
    res = run_cli(payload)
    r1, r2 = res["results"]
    assert r1["action"] == "circuit_blocked"
    assert r1["circuit_blocks"] == 1
    assert r2["action"] == "dead_lettered"
    assert r2["reason"] == "circuit_open_exhausted"
    assert r2["circuit_blocks"] == 3
    assert r2["next_attempt_epoch"] is None

    assert res["metrics"]["circuit_blocked_count"] == 1
    assert res["metrics"]["dead_lettered_count"] == 1
    assert res["metrics"]["circuit_escalated_dlq_count"] == 1
    assert res["endpoints_state"]["ep_main"]["cb_blocked_count"] == 2
    assert len(res["dead_letter_queue"]) == 1
    assert res["dead_letter_queue"][0]["event_id"] == "e2"
    assert res["dead_letter_queue"][0]["reason"] == "circuit_open_exhausted"
''',
}


SEALED_TESTS_V2: dict[str, str] = {
    **V1_BILLING_ORACLES,
    **_FULFILLMENT_ORACLES,
    **_WEBHOOK_ORACLES,
}
