"""Warehouse inventory ledger ingestion, adjustments, availability, and reorder alerts."""
from __future__ import annotations

from typing import Any

from fulfillment.models import Alert, AlertSeverity


def compute_available(record: dict[str, int]) -> int:
    """Return net available units for a single warehouse-SKU inventory record."""
    on_hand = int(record.get("on_hand", 0))
    _damaged = int(record.get("damaged", 0))
    held = int(record.get("held", 0))
    allocated = int(record.get("allocated", 0))
    return max(0, on_hand - held - allocated)


def build_inventory_ledger(
    inventory_rows: list[dict[str, Any]],
    adjustments: list[dict[str, Any]],
) -> tuple[dict[str, dict[str, dict[str, int]]], list[Alert]]:
    """Build mutable warehouse -> SKU stock ledger and apply stock adjustments."""
    ledger: dict[str, dict[str, dict[str, int]]] = {}
    alerts: list[Alert] = []

    for row in inventory_rows:
        wh_id = str(row["warehouse_id"])
        sku = str(row["sku"])
        wh_bins = ledger.setdefault(wh_id, {})
        wh_bins[sku] = {
            "on_hand": int(row.get("on_hand", 0)),
            "damaged": max(0, int(row.get("damaged", 0))),
            "held": 0,
            "allocated": 0,
        }

    for adj in adjustments:
        wh_id = str(adj["warehouse_id"])
        sku = str(adj["sku"])
        delta = int(adj.get("delta", 0))
        wh_bins = ledger.setdefault(wh_id, {})
        rec = wh_bins.setdefault(
            sku,
            {"on_hand": 0, "damaged": 0, "held": 0, "allocated": 0},
        )
        rec["on_hand"] = rec["on_hand"] + delta

    return ledger, alerts


def apply_reservation_holds(
    ledger: dict[str, dict[str, dict[str, int]]],
    held_by_bin: dict[tuple[str, str], int],
) -> None:
    """Apply aggregated active reservation holds onto matching inventory bins."""
    for (wh_id, sku), qty in sorted(held_by_bin.items()):
        if qty <= 0:
            continue
        wh_bins = ledger.setdefault(wh_id, {})
        rec = wh_bins.setdefault(
            sku,
            {"on_hand": 0, "damaged": 0, "held": 0, "allocated": 0},
        )
        rec["held"] = qty


def check_reorder_alerts(
    ledger: dict[str, dict[str, dict[str, int]]],
    catalog: dict[str, dict[str, Any]],
) -> list[Alert]:
    """Emit LOW_STOCK alerts for bins whose stock is at or below the catalog reorder point."""
    alerts: list[Alert] = []
    for wh_id in sorted(ledger):
        for sku in sorted(ledger[wh_id]):
            spec = catalog.get(sku)
            if not spec:
                continue
            reorder_point = int(spec.get("reorder_point", 0))
            if reorder_point <= 0:
                continue
            rec = ledger[wh_id][sku]
            if rec["on_hand"] <= reorder_point:
                alerts.append(
                    Alert(
                        code="LOW_STOCK",
                        severity=AlertSeverity.WARNING,
                        warehouse_id=wh_id,
                        sku=sku,
                        message=(
                            f"Low stock for {sku} at {wh_id} "
                            f"(remaining={rec['on_hand']}, reorder_point={reorder_point})"
                        ),
                    )
                )
    return alerts


def summarize_inventory(
    ledger: dict[str, dict[str, dict[str, int]]],
) -> dict[str, dict[str, dict[str, int]]]:
    """Produce deterministic sorted inventory summary mapping."""
    summary: dict[str, dict[str, dict[str, int]]] = {}
    for wh_id in sorted(ledger):
        summary[wh_id] = {}
        for sku in sorted(ledger[wh_id]):
            rec = ledger[wh_id][sku]
            summary[wh_id][sku] = {
                "on_hand": int(rec["on_hand"]),
                "damaged": int(rec["damaged"]),
                "held": int(rec["held"]),
                "allocated": int(rec["allocated"]),
                "available": compute_available(rec),
            }
    return summary
