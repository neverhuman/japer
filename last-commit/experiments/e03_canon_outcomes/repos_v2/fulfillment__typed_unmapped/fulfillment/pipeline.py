"""Top-level orchestration pipeline composing all five fulfillment stages."""
from __future__ import annotations

from typing import Any

from fulfillment.allocation import allocate_order
from fulfillment.formatter import render_manifest
from fulfillment.inventory import (
    apply_reservation_holds,
    build_inventory_ledger,
    check_reorder_alerts,
    summarize_inventory,
)
from fulfillment.models import Alert, ValidationError
from fulfillment.reservations import evaluate_reservations


def _validate_request(payload: dict[str, Any]) -> None:
    if not isinstance(payload, dict):
        raise ValidationError("Fulfillment payload must be a JSON object")
    for required in ("batch_id", "as_of_epoch", "warehouses", "catalog"):
        if required not in payload:
            raise ValidationError(f"Missing required field: {required}")


def process_fulfillment_batch(payload: dict[str, Any]) -> dict[str, Any]:
    """Execute the complete fulfillment run for a single batch payload."""
    _validate_request(payload)

    batch_id = str(payload["batch_id"])
    as_of_epoch = int(payload["as_of_epoch"])
    warehouses = list(payload.get("warehouses") or [])
    catalog = dict(payload.get("catalog") or {})
    inventory_rows = list(payload.get("inventory") or [])
    adjustments = list(payload.get("adjustments") or [])
    reservations = list(payload.get("reservations") or [])
    orders = list(payload.get("orders") or [])
    shipping_config = dict(payload.get("shipping_config") or {})

    alerts: list[Alert] = []
    ledger, inv_alerts = build_inventory_ledger(inventory_rows, adjustments)
    alerts.extend(inv_alerts)

    res_summary = evaluate_reservations(reservations, as_of_epoch, ledger=ledger)
    alerts.extend(res_summary.alerts)
    apply_reservation_holds(ledger, res_summary.held_by_bin)

    order_results: list[dict[str, Any]] = []
    for order in orders:
        order_out, alloc_alerts = allocate_order(
            order=order,
            warehouses=warehouses,
            ledger=ledger,
            catalog=catalog,
            shipping_config=shipping_config,
        )
        order_results.append(order_out)
        alerts.extend(alloc_alerts)

    alerts.extend(check_reorder_alerts(ledger, catalog))

    response: dict[str, Any] = {
        "batch_id": batch_id,
        "as_of_epoch": as_of_epoch,
        "inventory_summary": summarize_inventory(ledger),
        "active_reservations": res_summary.active_ids,
        "expired_reservations": res_summary.expired_ids,
        "orders": order_results,
        "alerts": [a.to_dict() for a in alerts],
    }
    response["manifest_text"] = render_manifest(response)
    return response
