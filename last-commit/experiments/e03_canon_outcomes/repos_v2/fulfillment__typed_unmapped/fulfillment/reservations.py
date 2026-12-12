"""Inventory reservation TTL evaluation and active hold aggregation."""
from __future__ import annotations

from typing import Any

from fulfillment.models import Alert, ReservationSummary


def evaluate_reservations(
    reservations: list[dict[str, Any]],
    as_of_epoch: int,
    ledger: dict[str, dict[str, dict[str, int]]] | None = None,
) -> ReservationSummary:
    """Partition reservations into active vs expired holds at ``as_of_epoch``."""
    _ = ledger
    active_ids: list[str] = []
    expired_ids: list[str] = []
    held_by_bin: dict[tuple[str, str], int] = {}
    held_by_order: dict[tuple[str, str, str], int] = {}
    alerts: list[Alert] = []

    for res in reservations:
        res_id = str(res["reservation_id"])
        wh_id = str(res["warehouse_id"])
        sku = str(res["sku"])
        qty = max(0, int(res.get("quantity", 0)))
        created = int(res["created_epoch"])
        ttl = int(res.get("ttl_seconds", 0))

        if as_of_epoch > created + ttl:
            expired_ids.append(res_id)
        else:
            active_ids.append(res_id)
            if qty > 0:
                bin_key = (wh_id, sku)
                held_by_bin[bin_key] = held_by_bin.get(bin_key, 0) + qty

    return ReservationSummary(
        active_ids=active_ids,
        expired_ids=expired_ids,
        held_by_bin=held_by_bin,
        held_by_order=held_by_order,
        alerts=alerts,
    )
