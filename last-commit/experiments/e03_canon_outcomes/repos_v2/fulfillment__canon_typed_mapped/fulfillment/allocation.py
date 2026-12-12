"""Order allocation across warehouses, shipment creation, and backorder tracking."""
from __future__ import annotations

from typing import Any

from fulfillment.inventory import compute_available
from fulfillment.models import Alert, CatalogError, OrderStatus, Shipment
from fulfillment.shipping import calculate_shipment_shipping


def rank_warehouses(
    warehouses: list[dict[str, Any]],
    destination_region: str,
) -> list[dict[str, Any]]:
    """Order candidate warehouses for fulfilling an order."""
    _ = destination_region
    return sorted(
        warehouses,
        key=lambda wh: (int(wh.get("priority", 100)), str(wh["id"])),
    )


def _aggregate_demand(
    items: list[dict[str, Any]],
    catalog: dict[str, dict[str, Any]],
) -> dict[str, int]:
    demand: dict[str, int] = {}
    for line in items:
        sku = str(line["sku"])
        qty = int(line["quantity"])
        if sku not in catalog:
            raise CatalogError(f"Unknown SKU '{sku}' in order")
        if qty > 0:
            demand[sku] = demand.get(sku, 0) + qty
    return {sku: demand[sku] for sku in sorted(demand)}


def allocate_order(
    order: dict[str, Any],
    warehouses: list[dict[str, Any]],
    ledger: dict[str, dict[str, dict[str, int]]],
    catalog: dict[str, dict[str, Any]],
    shipping_config: dict[str, Any],
) -> tuple[dict[str, Any], list[Alert]]:
    """Allocate a single order greedily across candidate warehouses."""
    order_id = str(order["order_id"])
    destination_region = str(order.get("destination_region", ""))
    service_level = str(order.get("service_level", "standard"))
    demand = _aggregate_demand(order.get("items") or [], catalog)
    candidates = rank_warehouses(warehouses, destination_region)

    remaining = dict(demand)
    shipments: list[Shipment] = []
    alerts: list[Alert] = []

    for wh in candidates:
        wh_id = str(wh["id"])
        wh_bins = ledger.get(wh_id, {})
        ship_items: list[dict[str, Any]] = []
        ship_weight = 0
        ship_subtotal = 0

        for sku in sorted(remaining):
            need = remaining[sku]
            if need <= 0:
                continue
            rec = wh_bins.get(sku)
            if rec is None:
                continue
            avail = compute_available(rec)
            take = min(need, avail)
            if take <= 0:
                continue
            rec["allocated"] += take
            remaining[sku] -= take
            spec = catalog[sku]
            ship_items.append({"sku": sku, "quantity": take})
            ship_weight += take * int(spec.get("weight_grams", 0))
            ship_subtotal += take * int(spec["unit_price_cents"])

        if ship_items:
            ship_fee = calculate_shipment_shipping(
                items=ship_items,
                weight_grams=ship_weight,
                subtotal_cents=ship_subtotal,
                service_level=service_level,
                shipping_config=shipping_config,
                catalog=catalog,
            )
            shipments.append(
                Shipment(
                    warehouse_id=wh_id,
                    items=ship_items,
                    weight_grams=ship_weight,
                    subtotal_cents=ship_subtotal,
                    shipping_cents=ship_fee,
                )
            )

    backorders = [
        {"sku": sku, "quantity": qty}
        for sku, qty in sorted(remaining.items())
        if qty > 0
    ]

    if not backorders and shipments:
        status = OrderStatus.ALLOCATED.value
    elif shipments and backorders:
        status = OrderStatus.PARTIAL.value
    else:
        status = OrderStatus.BACKORDERED.value

    subtotal_cents = sum(s.subtotal_cents for s in shipments)
    shipping_cents = sum(s.shipping_cents for s in shipments)
    total_cents = subtotal_cents + shipping_cents

    order_result: dict[str, Any] = {
        "order_id": order_id,
        "status": status,
        "shipments": [s.to_dict() for s in shipments],
        "backorders": backorders,
        "subtotal_cents": subtotal_cents,
        "shipping_cents": shipping_cents,
        "total_cents": total_cents,
    }
    return order_result, alerts
