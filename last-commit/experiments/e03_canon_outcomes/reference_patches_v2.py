"""Frozen reference patches for all 108 (36 tasks x 3 arms) E-3v2 benchmark cells.

Reuses the 12 verified Family A (billing) reference patches from
``reference_patches.py`` for ``canon_typed_mapped``, ``typed_unmapped``, and
``untyped_monolith``, and defines exact verified reference patches for all 24
new tasks across Family B (fulfillment, E3-13..E3-24) and Family C (webhook,
E3-25..E3-36).
"""
from __future__ import annotations

try:
    from .reference_patches import REFERENCE_PATCHES as V1_BILLING_PATCHES
    from .tasks_v2 import ARMS_V2, TASKS_V2_BY_ID, load_repo_files_v2
except ImportError:  # pragma: no cover
    from reference_patches import REFERENCE_PATCHES as V1_BILLING_PATCHES
    from tasks_v2 import ARMS_V2, TASKS_V2_BY_ID, load_repo_files_v2

FileEdits = dict[str, list[tuple[str, str]]]


def _pair_arms(typed_edits: FileEdits, monolith_edits: FileEdits) -> dict[str, FileEdits]:
    return {
        "canon_typed_mapped": typed_edits,
        "typed_unmapped": typed_edits,
        "untyped_monolith": monolith_edits,
    }


def _build_billing_v2_patches() -> dict[str, dict[str, FileEdits]]:
    out: dict[str, dict[str, FileEdits]] = {}
    for task_id, arm_map in V1_BILLING_PATCHES.items():
        out[task_id] = _pair_arms(
            typed_edits=arm_map["canon_single_lang"],
            monolith_edits=arm_map["noncanon_competent"],
        )
    return out


_FULFILLMENT_PATCHES: dict[str, dict[str, FileEdits]] = {
    # ==================================================================
    # E3-13: Damaged stock deduction, underflow clamping, available reorder
    # ==================================================================
    "E3-13": _pair_arms(
        typed_edits={
            "fulfillment/inventory.py": [
                (
                    "    on_hand = int(record.get(\"on_hand\", 0))\n"
                    "    _damaged = int(record.get(\"damaged\", 0))\n"
                    "    held = int(record.get(\"held\", 0))\n"
                    "    allocated = int(record.get(\"allocated\", 0))\n"
                    "    return max(0, on_hand - held - allocated)",
                    "    on_hand = int(record.get(\"on_hand\", 0))\n"
                    "    damaged = max(0, int(record.get(\"damaged\", 0)))\n"
                    "    held = int(record.get(\"held\", 0))\n"
                    "    allocated = int(record.get(\"allocated\", 0))\n"
                    "    sellable = max(0, on_hand - damaged)\n"
                    "    return max(0, sellable - held - allocated)",
                ),
                (
                    "        rec[\"on_hand\"] = rec[\"on_hand\"] + delta",
                    "        updated = rec[\"on_hand\"] + delta\n"
                    "        if updated < 0:\n"
                    "            rec[\"on_hand\"] = 0\n"
                    "            alerts.append(\n"
                    "                Alert(\n"
                    "                    code=\"INVENTORY_UNDERFLOW\",\n"
                    "                    severity=AlertSeverity.WARNING,\n"
                    "                    warehouse_id=wh_id,\n"
                    "                    sku=sku,\n"
                    "                    message=f\"Adjustment underflow for {sku} at {wh_id} (clamped to 0)\",\n"
                    "                )\n"
                    "            )\n"
                    "        else:\n"
                    "            rec[\"on_hand\"] = updated",
                ),
                (
                    "            rec = ledger[wh_id][sku]\n"
                    "            if rec[\"on_hand\"] <= reorder_point:\n"
                    "                alerts.append(\n"
                    "                    Alert(\n"
                    "                        code=\"LOW_STOCK\",\n"
                    "                        severity=AlertSeverity.WARNING,\n"
                    "                        warehouse_id=wh_id,\n"
                    "                        sku=sku,\n"
                    "                        message=(\n"
                    "                            f\"Low stock for {sku} at {wh_id} \"\n"
                    "                            f\"(remaining={rec['on_hand']}, reorder_point={reorder_point})\"\n"
                    "                        ),\n"
                    "                    )\n"
                    "                )",
                    "            rec = ledger[wh_id][sku]\n"
                    "            avail = compute_available(rec)\n"
                    "            if avail <= reorder_point:\n"
                    "                alerts.append(\n"
                    "                    Alert(\n"
                    "                        code=\"LOW_STOCK\",\n"
                    "                        severity=AlertSeverity.WARNING,\n"
                    "                        warehouse_id=wh_id,\n"
                    "                        sku=sku,\n"
                    "                        message=(\n"
                    "                            f\"Low stock for {sku} at {wh_id} \"\n"
                    "                            f\"(remaining={avail}, reorder_point={reorder_point})\"\n"
                    "                        ),\n"
                    "                    )\n"
                    "                )",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "def _bin_avail_qty(cell):\n"
                    "    oh = int(cell.get(\"on_hand\", 0))\n"
                    "    _dmg = int(cell.get(\"damaged\", 0))\n"
                    "    hld = int(cell.get(\"held\", 0))\n"
                    "    alc = int(cell.get(\"allocated\", 0))\n"
                    "    val = oh - hld - alc\n"
                    "    if val < 0:\n"
                    "        return 0\n"
                    "    return val",
                    "def _bin_avail_qty(cell):\n"
                    "    oh = int(cell.get(\"on_hand\", 0))\n"
                    "    dmg = max(0, int(cell.get(\"damaged\", 0)))\n"
                    "    hld = int(cell.get(\"held\", 0))\n"
                    "    alc = int(cell.get(\"allocated\", 0))\n"
                    "    sell = max(0, oh - dmg)\n"
                    "    val = sell - hld - alc\n"
                    "    if val < 0:\n"
                    "        return 0\n"
                    "    return val",
                ),
                (
                    "        cell[\"on_hand\"] = cell[\"on_hand\"] + chg",
                    "        nxt_oh = cell[\"on_hand\"] + chg\n"
                    "        if nxt_oh < 0:\n"
                    "            cell[\"on_hand\"] = 0\n"
                    "            _push_note(\n"
                    "                notes,\n"
                    "                \"INVENTORY_UNDERFLOW\",\n"
                    "                CFG_DEFAULTS[\"sev_warn\"],\n"
                    "                f\"Adjustment underflow for {sku} at {wh} (clamped to 0)\",\n"
                    "                wh=wh,\n"
                    "                sku=sku,\n"
                    "            )\n"
                    "        else:\n"
                    "            cell[\"on_hand\"] = nxt_oh",
                ),
                (
                    "            cell = tbl[wh][sku]\n"
                    "            if cell[\"on_hand\"] <= rp:\n"
                    "                _push_note(\n"
                    "                    notes,\n"
                    "                    \"LOW_STOCK\",\n"
                    "                    CFG_DEFAULTS[\"sev_warn\"],\n"
                    "                    f\"Low stock for {sku} at {wh} (remaining={cell['on_hand']}, reorder_point={rp})\",\n"
                    "                    wh=wh,\n"
                    "                    sku=sku,\n"
                    "                )",
                    "            cell = tbl[wh][sku]\n"
                    "            av = _bin_avail_qty(cell)\n"
                    "            if av <= rp:\n"
                    "                _push_note(\n"
                    "                    notes,\n"
                    "                    \"LOW_STOCK\",\n"
                    "                    CFG_DEFAULTS[\"sev_warn\"],\n"
                    "                    f\"Low stock for {sku} at {wh} (remaining={av}, reorder_point={rp})\",\n"
                    "                    wh=wh,\n"
                    "                    sku=sku,\n"
                    "                )",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-14: Inclusive TTL boundary, duplicate dedup, released filtering
    # ==================================================================
    "E3-14": _pair_arms(
        typed_edits={
            "fulfillment/reservations.py": [
                (
                    "from fulfillment.models import Alert, ReservationSummary",
                    "from fulfillment.models import Alert, AlertSeverity, ReservationSummary",
                ),
                (
                    "    alerts: list[Alert] = []\n"
                    "\n"
                    "    for res in reservations:\n"
                    "        res_id = str(res[\"reservation_id\"])\n"
                    "        wh_id = str(res[\"warehouse_id\"])\n"
                    "        sku = str(res[\"sku\"])\n"
                    "        qty = max(0, int(res.get(\"quantity\", 0)))\n"
                    "        created = int(res[\"created_epoch\"])\n"
                    "        ttl = int(res.get(\"ttl_seconds\", 0))\n"
                    "\n"
                    "        if as_of_epoch > created + ttl:\n"
                    "            expired_ids.append(res_id)\n"
                    "        else:\n"
                    "            active_ids.append(res_id)\n"
                    "            if qty > 0:\n"
                    "                bin_key = (wh_id, sku)\n"
                    "                held_by_bin[bin_key] = held_by_bin.get(bin_key, 0) + qty",
                    "    alerts: list[Alert] = []\n"
                    "    seen_ids: set[str] = set()\n"
                    "\n"
                    "    for res in reservations:\n"
                    "        res_id = str(res[\"reservation_id\"])\n"
                    "        if res_id in seen_ids:\n"
                    "            alerts.append(\n"
                    "                Alert(\n"
                    "                    code=\"DUPLICATE_RESERVATION\",\n"
                    "                    severity=AlertSeverity.WARNING,\n"
                    "                    message=f\"Duplicate reservation_id: {res_id}\",\n"
                    "                )\n"
                    "            )\n"
                    "            continue\n"
                    "        seen_ids.add(res_id)\n"
                    "\n"
                    "        status = str(res.get(\"status\", \"active\"))\n"
                    "        if status in (\"released\", \"cancelled\"):\n"
                    "            continue\n"
                    "\n"
                    "        wh_id = str(res[\"warehouse_id\"])\n"
                    "        sku = str(res[\"sku\"])\n"
                    "        qty = max(0, int(res.get(\"quantity\", 0)))\n"
                    "        created = int(res[\"created_epoch\"])\n"
                    "        ttl = int(res.get(\"ttl_seconds\", 0))\n"
                    "\n"
                    "        if as_of_epoch >= created + ttl:\n"
                    "            expired_ids.append(res_id)\n"
                    "        else:\n"
                    "            active_ids.append(res_id)\n"
                    "            if qty > 0:\n"
                    "                bin_key = (wh_id, sku)\n"
                    "                held_by_bin[bin_key] = held_by_bin.get(bin_key, 0) + qty",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "    hold_notes = []\n"
                    "\n"
                    "    for h in raw_holds:\n"
                    "        hid = str(h[\"reservation_id\"])\n"
                    "        wh = str(h[\"warehouse_id\"])\n"
                    "        sku = str(h[\"sku\"])\n"
                    "        qty = int(h.get(\"quantity\", 0))\n"
                    "        if qty < 0:\n"
                    "            qty = 0\n"
                    "        born = int(h[\"created_epoch\"])\n"
                    "        ttl = int(h.get(\"ttl_seconds\", CFG_DEFAULTS[\"default_ttl_sec\"]))\n"
                    "\n"
                    "        if clock_ts > born + ttl:\n"
                    "            dead_ids.append(hid)\n"
                    "        else:\n"
                    "            live_ids.append(hid)\n"
                    "            if qty > 0:\n"
                    "                bk = (wh, sku)\n"
                    "                bin_holds[bk] = bin_holds.get(bk, 0) + qty",
                    "    hold_notes = []\n"
                    "    seen_h = set()\n"
                    "\n"
                    "    for h in raw_holds:\n"
                    "        hid = str(h[\"reservation_id\"])\n"
                    "        if hid in seen_h:\n"
                    "            _push_note(\n"
                    "                hold_notes,\n"
                    "                \"DUPLICATE_RESERVATION\",\n"
                    "                CFG_DEFAULTS[\"sev_warn\"],\n"
                    "                f\"Duplicate reservation_id: {hid}\",\n"
                    "            )\n"
                    "            continue\n"
                    "        seen_h.add(hid)\n"
                    "        hst = str(h.get(\"status\", \"active\"))\n"
                    "        if hst in (\"released\", \"cancelled\"):\n"
                    "            continue\n"
                    "        wh = str(h[\"warehouse_id\"])\n"
                    "        sku = str(h[\"sku\"])\n"
                    "        qty = int(h.get(\"quantity\", 0))\n"
                    "        if qty < 0:\n"
                    "            qty = 0\n"
                    "        born = int(h[\"created_epoch\"])\n"
                    "        ttl = int(h.get(\"ttl_seconds\", CFG_DEFAULTS[\"default_ttl_sec\"]))\n"
                    "\n"
                    "        if clock_ts >= born + ttl:\n"
                    "            dead_ids.append(hid)\n"
                    "        else:\n"
                    "            live_ids.append(hid)\n"
                    "            if qty > 0:\n"
                    "                bk = (wh, sku)\n"
                    "                bin_holds[bk] = bin_holds.get(bk, 0) + qty",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-15: Inclusive weight tier bounds + express free shipping exclusion
    # ==================================================================
    "E3-15": _pair_arms(
        typed_edits={
            "fulfillment/shipping.py": [
                (
                    "        if up_to is None or weight_grams < int(up_to):",
                    "        if up_to is None or weight_grams <= int(up_to):",
                ),
                (
                    "    free_threshold = int(shipping_config.get(\"free_shipping_threshold_cents\", 0))\n"
                    "    if free_threshold > 0 and subtotal_cents >= free_threshold:\n"
                    "        return 0",
                    "    free_threshold = int(shipping_config.get(\"free_shipping_threshold_cents\", 0))\n"
                    "    if service_level == \"standard\" and free_threshold > 0 and subtotal_cents >= free_threshold:\n"
                    "        return 0",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "        if cap is None or grams < int(cap):",
                    "        if cap is None or grams <= int(cap):",
                ),
                (
                    "    free_at = int(scfg.get(\"free_shipping_threshold_cents\", CFG_DEFAULTS[\"default_free_thresh\"]))\n"
                    "    if free_at > 0 and sub_c >= free_at:\n"
                    "        return 0",
                    "    free_at = int(scfg.get(\"free_shipping_threshold_cents\", CFG_DEFAULTS[\"default_free_thresh\"]))\n"
                    "    if svc == \"standard\" and free_at > 0 and sub_c >= free_at:\n"
                    "        return 0",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-16: Format kg weights, backorder lines, alert detail lines
    # ==================================================================
    "E3-16": _pair_arms(
        typed_edits={
            "fulfillment/formatter.py": [
                (
                    "from typing import Any",
                    "from typing import Any\n\nfrom fulfillment.models import round_half_up",
                ),
                (
                    "def format_weight(weight_grams: int) -> str:\n"
                    "    \"\"\"Format a shipment weight in grams.\"\"\"\n"
                    "    return f\"{weight_grams}g\"",
                    "def format_weight(weight_grams: int) -> str:\n"
                    "    \"\"\"Format a shipment weight in grams or rounded kilograms.\"\"\"\n"
                    "    if weight_grams >= 1000:\n"
                    "        hundredths = round_half_up(weight_grams, 10)\n"
                    "        return f\"{hundredths // 100}.{hundredths % 100:02d}kg\"\n"
                    "    return f\"{weight_grams}g\"",
                ),
                (
                    "        for ship in order.get(\"shipments\") or []:\n"
                    "            unit_count = sum(int(it[\"quantity\"]) for it in ship[\"items\"])\n"
                    "            lines.append(\n"
                    "                f\"  Shipment [{ship['warehouse_id']}]: \"\n"
                    "                f\"{unit_count} units ({format_weight(int(ship['weight_grams']))})\"\n"
                    "            )\n"
                    "\n"
                    "    alerts = result.get(\"alerts\") or []\n"
                    "    if alerts:\n"
                    "        lines.append(f\"Alerts: {len(alerts)}\")",
                    "        for ship in order.get(\"shipments\") or []:\n"
                    "            unit_count = sum(int(it[\"quantity\"]) for it in ship[\"items\"])\n"
                    "            lines.append(\n"
                    "                f\"  Shipment [{ship['warehouse_id']}]: \"\n"
                    "                f\"{unit_count} units ({format_weight(int(ship['weight_grams']))})\"\n"
                    "            )\n"
                    "        for bo in sorted(order.get(\"backorders\") or [], key=lambda x: str(x[\"sku\"])):\n"
                    "            lines.append(f\"  Backorder: {bo['sku']} x{bo['quantity']}\")\n"
                    "\n"
                    "    alerts = result.get(\"alerts\") or []\n"
                    "    if alerts:\n"
                    "        lines.append(f\"Alerts: {len(alerts)}\")\n"
                    "        for alert in alerts:\n"
                    "            lines.append(\n"
                    "                f\"- [{alert['severity']}] {alert['code']}: {alert['message']}\"\n"
                    "            )",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "def _fmt_mass_lbl(grams):\n"
                    "    unit = CFG_DEFAULTS[\"weight_unit\"]\n"
                    "    return f\"{grams}{unit}\"",
                    "def _fmt_mass_lbl(grams):\n"
                    "    if grams >= 1000:\n"
                    "        hd = _r_half_up(grams, 10)\n"
                    "        return f\"{hd // 100}.{hd % 100:02d}kg\"\n"
                    "    unit = CFG_DEFAULTS[\"weight_unit\"]\n"
                    "    return f\"{grams}{unit}\"",
                ),
                (
                    "        for lg in od.get(\"shipments\") or []:\n"
                    "            uc = _count_leg_units(lg)\n"
                    "            wt_s = _fmt_mass_lbl(int(lg[\"weight_grams\"]))\n"
                    "            out_lines.append(f\"  Shipment [{lg['warehouse_id']}]: {uc} units ({wt_s})\")\n"
                    "    al = doc.get(\"alerts\") or []\n"
                    "    if al:\n"
                    "        out_lines.append(f\"Alerts: {len(al)}\")",
                    "        for lg in od.get(\"shipments\") or []:\n"
                    "            uc = _count_leg_units(lg)\n"
                    "            wt_s = _fmt_mass_lbl(int(lg[\"weight_grams\"]))\n"
                    "            out_lines.append(f\"  Shipment [{lg['warehouse_id']}]: {uc} units ({wt_s})\")\n"
                    "        for bo in sorted(od.get(\"backorders\") or [], key=lambda x: str(x[\"sku\"])):\n"
                    "            out_lines.append(f\"  Backorder: {bo['sku']} x{bo['quantity']}\")\n"
                    "    al = doc.get(\"alerts\") or []\n"
                    "    if al:\n"
                    "        out_lines.append(f\"Alerts: {len(al)}\")\n"
                    "        for note in al:\n"
                    "            out_lines.append(f\"- [{note['severity']}] {note['code']}: {note['message']}\")",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-17: Regional warehouse affinity & inactive warehouse filtering
    # ==================================================================
    "E3-17": _pair_arms(
        typed_edits={
            "fulfillment/allocation.py": [
                (
                    "    _ = destination_region\n"
                    "    return sorted(\n"
                    "        warehouses,\n"
                    "        key=lambda wh: (int(wh.get(\"priority\", 100)), str(wh[\"id\"])),\n"
                    "    )",
                    "    active = [wh for wh in warehouses if wh.get(\"active\", True)]\n"
                    "    return sorted(\n"
                    "        active,\n"
                    "        key=lambda wh: (\n"
                    "            0 if str(wh.get(\"region\", \"\")) == destination_region else 1,\n"
                    "            int(wh.get(\"priority\", 100)),\n"
                    "            str(wh[\"id\"]),\n"
                    "        ),\n"
                    "    )",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "def _select_wh_order(wh_list, dest_reg):\n"
                    "    _ = dest_reg\n"
                    "    ranked = list(wh_list)\n"
                    "    ranked.sort(\n"
                    "        key=lambda w: (\n"
                    "            int(w.get(\"priority\", CFG_DEFAULTS[\"default_wh_prio\"])),\n"
                    "            str(w[\"id\"]),\n"
                    "        )\n"
                    "    )\n"
                    "    return ranked",
                    "def _select_wh_order(wh_list, dest_reg):\n"
                    "    ranked = [w for w in wh_list if w.get(\"active\", True)]\n"
                    "    ranked.sort(\n"
                    "        key=lambda w: (\n"
                    "            0 if str(w.get(\"region\", \"\")) == dest_reg else 1,\n"
                    "            int(w.get(\"priority\", CFG_DEFAULTS[\"default_wh_prio\"])),\n"
                    "            str(w[\"id\"]),\n"
                    "        )\n"
                    "    )\n"
                    "    return ranked",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-18: Strict allow_split == False single-warehouse all-or-nothing
    # ==================================================================
    "E3-18": _pair_arms(
        typed_edits={
            "fulfillment/allocation.py": [
                (
                    "    remaining = dict(demand)\n"
                    "    shipments: list[Shipment] = []\n"
                    "    alerts: list[Alert] = []\n"
                    "\n"
                    "    for wh in candidates:",
                    "    remaining = dict(demand)\n"
                    "    shipments: list[Shipment] = []\n"
                    "    alerts: list[Alert] = []\n"
                    "    allow_split = bool(order.get(\"allow_split\", True))\n"
                    "\n"
                    "    if not allow_split:\n"
                    "        chosen_wh: str | None = None\n"
                    "        for wh in candidates:\n"
                    "            wh_id = str(wh[\"id\"])\n"
                    "            wh_bins = ledger.get(wh_id, {})\n"
                    "            if all(\n"
                    "                sku in wh_bins and compute_available(wh_bins[sku]) >= need\n"
                    "                for sku, need in remaining.items()\n"
                    "            ):\n"
                    "                chosen_wh = wh_id\n"
                    "                break\n"
                    "        if chosen_wh is not None:\n"
                    "            wh_bins = ledger[chosen_wh]\n"
                    "            ship_items = []\n"
                    "            ship_weight = 0\n"
                    "            ship_subtotal = 0\n"
                    "            for sku, need in sorted(remaining.items()):\n"
                    "                wh_bins[sku][\"allocated\"] += need\n"
                    "                remaining[sku] = 0\n"
                    "                spec = catalog[sku]\n"
                    "                ship_items.append({\"sku\": sku, \"quantity\": need})\n"
                    "                ship_weight += need * int(spec.get(\"weight_grams\", 0))\n"
                    "                ship_subtotal += need * int(spec[\"unit_price_cents\"])\n"
                    "            ship_fee = calculate_shipment_shipping(\n"
                    "                items=ship_items,\n"
                    "                weight_grams=ship_weight,\n"
                    "                subtotal_cents=ship_subtotal,\n"
                    "                service_level=service_level,\n"
                    "                shipping_config=shipping_config,\n"
                    "                catalog=catalog,\n"
                    "            )\n"
                    "            shipments.append(\n"
                    "                Shipment(\n"
                    "                    warehouse_id=chosen_wh,\n"
                    "                    items=ship_items,\n"
                    "                    weight_grams=ship_weight,\n"
                    "                    subtotal_cents=ship_subtotal,\n"
                    "                    shipping_cents=ship_fee,\n"
                    "                )\n"
                    "            )\n"
                    "        candidates = []\n"
                    "\n"
                    "    for wh in candidates:",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "    rem = dict(need)\n"
                    "    legs = []\n"
                    "    ord_notes = []\n"
                    "\n"
                    "    for wh in wh_seq:",
                    "    rem = dict(need)\n"
                    "    legs = []\n"
                    "    ord_notes = []\n"
                    "    can_split = bool(ord_doc.get(\"allow_split\", True))\n"
                    "\n"
                    "    if not can_split:\n"
                    "        pick_wh = None\n"
                    "        for wh in wh_seq:\n"
                    "            wid = str(wh[\"id\"])\n"
                    "            bins = tbl.get(wid, {})\n"
                    "            ok_all = True\n"
                    "            for sku, want in rem.items():\n"
                    "                if sku not in bins or _bin_avail_qty(bins[sku]) < want:\n"
                    "                    ok_all = False\n"
                    "                    break\n"
                    "            if ok_all:\n"
                    "                pick_wh = wid\n"
                    "                break\n"
                    "        if pick_wh is not None:\n"
                    "            bins = tbl[pick_wh]\n"
                    "            picks = []\n"
                    "            leg_wt = 0\n"
                    "            leg_sub = 0\n"
                    "            for sku in sorted(rem):\n"
                    "                want = rem[sku]\n"
                    "                bins[sku][\"allocated\"] += want\n"
                    "                rem[sku] = 0\n"
                    "                meta = cat[sku]\n"
                    "                picks.append({\"sku\": sku, \"quantity\": want})\n"
                    "                leg_wt += want * int(meta.get(\"weight_grams\", 0))\n"
                    "                leg_sub += want * int(meta[\"unit_price_cents\"])\n"
                    "            frt = _calc_leg_freight(picks, leg_wt, leg_sub, svc, scfg, cat)\n"
                    "            legs.append(_build_leg_obj(pick_wh, picks, leg_wt, leg_sub, frt))\n"
                    "        wh_seq = []\n"
                    "\n"
                    "    for wh in wh_seq:",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-19: Hazmat surcharge & oversize multi-parcel split pricing
    # ==================================================================
    "E3-19": _pair_arms(
        typed_edits={
            "fulfillment/shipping.py": [
                (
                    "    _ = items\n"
                    "    _ = catalog\n"
                    "    if weight_grams <= 0:\n"
                    "        return 0\n"
                    "\n"
                    "    free_threshold = int(shipping_config.get(\"free_shipping_threshold_cents\", 0))\n"
                    "    if free_threshold > 0 and subtotal_cents >= free_threshold:\n"
                    "        return 0\n"
                    "\n"
                    "    tiers = list(shipping_config.get(\"weight_tiers\") or [])\n"
                    "    base_fee = _lookup_weight_tier_fee(weight_grams, tiers)\n"
                    "    express_surcharge = (\n"
                    "        int(shipping_config.get(\"express_surcharge_cents\", 0))\n"
                    "        if service_level == \"express\"\n"
                    "        else 0\n"
                    "    )\n"
                    "    return base_fee + express_surcharge",
                    "    if weight_grams <= 0:\n"
                    "        return 0\n"
                    "\n"
                    "    has_hazmat = any(\n"
                    "        bool(catalog.get(str(it[\"sku\"]), {}).get(\"hazmat\", False)) for it in items\n"
                    "    )\n"
                    "    hazmat_fee = (\n"
                    "        int(shipping_config.get(\"hazmat_surcharge_cents\", 0)) if has_hazmat else 0\n"
                    "    )\n"
                    "\n"
                    "    free_threshold = int(shipping_config.get(\"free_shipping_threshold_cents\", 0))\n"
                    "    if free_threshold > 0 and subtotal_cents >= free_threshold:\n"
                    "        return hazmat_fee\n"
                    "\n"
                    "    tiers = list(shipping_config.get(\"weight_tiers\") or [])\n"
                    "    max_parcel = shipping_config.get(\"max_parcel_grams\")\n"
                    "    if max_parcel is not None and int(max_parcel) > 0 and weight_grams > int(max_parcel):\n"
                    "        cap_g = int(max_parcel)\n"
                    "        n_parcels = (weight_grams + cap_g - 1) // cap_g\n"
                    "        parcel_weights = [cap_g] * (n_parcels - 1) + [weight_grams - (n_parcels - 1) * cap_g]\n"
                    "    else:\n"
                    "        parcel_weights = [weight_grams]\n"
                    "\n"
                    "    base_fee = sum(_lookup_weight_tier_fee(pw, tiers) for pw in parcel_weights)\n"
                    "    express_surcharge = (\n"
                    "        int(shipping_config.get(\"express_surcharge_cents\", 0)) * len(parcel_weights)\n"
                    "        if service_level == \"express\"\n"
                    "        else 0\n"
                    "    )\n"
                    "    return base_fee + express_surcharge + hazmat_fee",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "def _calc_leg_freight(lines, grams, sub_c, svc, scfg, cat):\n"
                    "    _ = lines\n"
                    "    _ = cat\n"
                    "    if grams <= 0:\n"
                    "        return 0\n"
                    "    free_at = int(scfg.get(\"free_shipping_threshold_cents\", CFG_DEFAULTS[\"default_free_thresh\"]))\n"
                    "    if free_at > 0 and sub_c >= free_at:\n"
                    "        return 0\n"
                    "    tiers = list(scfg.get(\"weight_tiers\") or [])\n"
                    "    base_c = _rate_box_fee(grams, tiers)\n"
                    "    exp_c = 0\n"
                    "    if svc == \"express\":\n"
                    "        exp_c = int(scfg.get(\"express_surcharge_cents\", CFG_DEFAULTS[\"default_express_fee\"]))\n"
                    "    return base_c + exp_c",
                    "def _calc_leg_freight(lines, grams, sub_c, svc, scfg, cat):\n"
                    "    if grams <= 0:\n"
                    "        return 0\n"
                    "    haz = False\n"
                    "    for ln in lines:\n"
                    "        if cat.get(str(ln[\"sku\"]), {}).get(\"hazmat\", False):\n"
                    "            haz = True\n"
                    "            break\n"
                    "    haz_c = int(scfg.get(\"hazmat_surcharge_cents\", 0)) if haz else 0\n"
                    "    free_at = int(scfg.get(\"free_shipping_threshold_cents\", CFG_DEFAULTS[\"default_free_thresh\"]))\n"
                    "    if free_at > 0 and sub_c >= free_at:\n"
                    "        return haz_c\n"
                    "    tiers = list(scfg.get(\"weight_tiers\") or [])\n"
                    "    max_p = scfg.get(\"max_parcel_grams\")\n"
                    "    if max_p is not None and int(max_p) > 0 and grams > int(max_p):\n"
                    "        cap_g = int(max_p)\n"
                    "        n_p = (grams + cap_g - 1) // cap_g\n"
                    "        p_wts = [cap_g] * (n_p - 1) + [grams - (n_p - 1) * cap_g]\n"
                    "    else:\n"
                    "        p_wts = [grams]\n"
                    "    base_c = sum(_rate_box_fee(w, tiers) for w in p_wts)\n"
                    "    exp_c = 0\n"
                    "    if svc == \"express\":\n"
                    "        exp_c = int(scfg.get(\"express_surcharge_cents\", CFG_DEFAULTS[\"default_express_fee\"])) * len(p_wts)\n"
                    "    return base_c + exp_c + haz_c",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-20: Priority-tier TTL grace periods & over-reservation clamping
    # ==================================================================
    "E3-20": _pair_arms(
        typed_edits={
            "fulfillment/reservations.py": [
                (
                    "from fulfillment.models import Alert, ReservationSummary",
                    "from fulfillment.models import Alert, AlertSeverity, ReservationSummary",
                ),
                (
                    "    _ = ledger\n"
                    "    active_ids: list[str] = []",
                    "    active_ids: list[str] = []",
                ),
                (
                    "        ttl = int(res.get(\"ttl_seconds\", 0))\n"
                    "\n"
                    "        if as_of_epoch > created + ttl:\n"
                    "            expired_ids.append(res_id)\n"
                    "        else:\n"
                    "            active_ids.append(res_id)\n"
                    "            if qty > 0:\n"
                    "                bin_key = (wh_id, sku)\n"
                    "                held_by_bin[bin_key] = held_by_bin.get(bin_key, 0) + qty",
                    "        ttl = int(res.get(\"ttl_seconds\", 0))\n"
                    "        tier = str(res.get(\"priority_tier\", \"standard\"))\n"
                    "        if tier == \"vip\":\n"
                    "            eff_ttl = ttl + ttl // 2\n"
                    "        elif tier == \"enterprise\":\n"
                    "            eff_ttl = ttl * 2\n"
                    "        else:\n"
                    "            eff_ttl = ttl\n"
                    "\n"
                    "        if as_of_epoch > created + eff_ttl:\n"
                    "            expired_ids.append(res_id)\n"
                    "        else:\n"
                    "            active_ids.append(res_id)\n"
                    "            if qty > 0:\n"
                    "                bin_key = (wh_id, sku)\n"
                    "                held_by_bin[bin_key] = held_by_bin.get(bin_key, 0) + qty\n"
                    "\n"
                    "    if ledger is not None:\n"
                    "        for wh_id, sku in sorted(held_by_bin):\n"
                    "            if wh_id in ledger and sku in ledger[wh_id]:\n"
                    "                cap = max(0, int(ledger[wh_id][sku][\"on_hand\"]))\n"
                    "                if held_by_bin[(wh_id, sku)] > cap:\n"
                    "                    held_by_bin[(wh_id, sku)] = cap\n"
                    "                    alerts.append(\n"
                    "                        Alert(\n"
                    "                            code=\"OVER_RESERVED\",\n"
                    "                            severity=AlertSeverity.ERROR,\n"
                    "                            warehouse_id=wh_id,\n"
                    "                            sku=sku,\n"
                    "                            message=f\"Active reservations exceeded on_hand for {sku} at {wh_id} (clamped to {cap})\",\n"
                    "                        )\n"
                    "                    )",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "def _sweep_hold_records(raw_holds, clock_ts, tbl=None):\n"
                    "    _ = tbl\n"
                    "    live_ids = []",
                    "def _sweep_hold_records(raw_holds, clock_ts, tbl=None):\n"
                    "    live_ids = []",
                ),
                (
                    "        ttl = int(h.get(\"ttl_seconds\", CFG_DEFAULTS[\"default_ttl_sec\"]))\n"
                    "\n"
                    "        if clock_ts > born + ttl:\n"
                    "            dead_ids.append(hid)\n"
                    "        else:\n"
                    "            live_ids.append(hid)\n"
                    "            if qty > 0:\n"
                    "                bk = (wh, sku)\n"
                    "                bin_holds[bk] = bin_holds.get(bk, 0) + qty",
                    "        ttl = int(h.get(\"ttl_seconds\", CFG_DEFAULTS[\"default_ttl_sec\"]))\n"
                    "        pt = str(h.get(\"priority_tier\", CFG_DEFAULTS[\"default_tier\"]))\n"
                    "        if pt == \"vip\":\n"
                    "            eff_ttl = ttl + ttl // 2\n"
                    "        elif pt == \"enterprise\":\n"
                    "            eff_ttl = ttl * 2\n"
                    "        else:\n"
                    "            eff_ttl = ttl\n"
                    "\n"
                    "        if clock_ts > born + eff_ttl:\n"
                    "            dead_ids.append(hid)\n"
                    "        else:\n"
                    "            live_ids.append(hid)\n"
                    "            if qty > 0:\n"
                    "                bk = (wh, sku)\n"
                    "                bin_holds[bk] = bin_holds.get(bk, 0) + qty\n"
                    "\n"
                    "    if tbl is not None:\n"
                    "        for bk in sorted(bin_holds):\n"
                    "            wh, sku = bk\n"
                    "            if wh in tbl and sku in tbl[wh]:\n"
                    "                cap = max(0, int(tbl[wh][sku][\"on_hand\"]))\n"
                    "                if bin_holds[bk] > cap:\n"
                    "                    bin_holds[bk] = cap\n"
                    "                    _push_note(\n"
                    "                        hold_notes,\n"
                    "                        \"OVER_RESERVED\",\n"
                    "                        CFG_DEFAULTS[\"sev_err\"],\n"
                    "                        f\"Active reservations exceeded on_hand for {sku} at {wh} (clamped to {cap})\",\n"
                    "                        wh=wh,\n"
                    "                        sku=sku,\n"
                    "                    )",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-21: Priority-ordered order queue + manifest allocation rank
    # ==================================================================
    "E3-21": _pair_arms(
        typed_edits={
            "fulfillment/pipeline.py": [
                (
                    "    order_results: list[dict[str, Any]] = []\n"
                    "    for order in orders:\n"
                    "        order_out, alloc_alerts = allocate_order(\n"
                    "            order=order,\n"
                    "            warehouses=warehouses,\n"
                    "            ledger=ledger,\n"
                    "            catalog=catalog,\n"
                    "            shipping_config=shipping_config,\n"
                    "        )\n"
                    "        order_results.append(order_out)\n"
                    "        alerts.extend(alloc_alerts)",
                    "    def _prio_key(idx_order: tuple[int, dict[str, Any]]) -> tuple[int, int]:\n"
                    "        idx, ord_item = idx_order\n"
                    "        if str(ord_item.get(\"priority_tier\", \"standard\")) == \"vip\":\n"
                    "            rank = 0\n"
                    "        elif str(ord_item.get(\"service_level\", \"standard\")) == \"express\":\n"
                    "            rank = 1\n"
                    "        else:\n"
                    "            rank = 2\n"
                    "        return (rank, idx)\n"
                    "\n"
                    "    ranked_orders = [o for _, o in sorted(enumerate(orders), key=_prio_key)]\n"
                    "    order_results: list[dict[str, Any]] = []\n"
                    "    for alloc_rank, order in enumerate(ranked_orders, start=1):\n"
                    "        order_out, alloc_alerts = allocate_order(\n"
                    "            order=order,\n"
                    "            warehouses=warehouses,\n"
                    "            ledger=ledger,\n"
                    "            catalog=catalog,\n"
                    "            shipping_config=shipping_config,\n"
                    "        )\n"
                    "        order_out[\"allocation_rank\"] = alloc_rank\n"
                    "        order_results.append(order_out)\n"
                    "        alerts.extend(alloc_alerts)",
                ),
            ],
            "fulfillment/formatter.py": [
                (
                    "        lines.append(\n"
                    "            f\"Order {order['order_id']} [{order['status']}]: \"\n"
                    "            f\"Subtotal {format_cents(int(order['subtotal_cents']))} \"\n"
                    "            f\"Shipping {format_cents(int(order['shipping_cents']))} \"\n"
                    "            f\"Total {format_cents(int(order['total_cents']))}\"\n"
                    "        )",
                    "        rank_suffix = (\n"
                    "            f\" [Rank #{order['allocation_rank']}]\"\n"
                    "            if order.get(\"allocation_rank\") is not None\n"
                    "            else \"\"\n"
                    "        )\n"
                    "        lines.append(\n"
                    "            f\"Order {order['order_id']} [{order['status']}]: \"\n"
                    "            f\"Subtotal {format_cents(int(order['subtotal_cents']))} \"\n"
                    "            f\"Shipping {format_cents(int(order['shipping_cents']))} \"\n"
                    "            f\"Total {format_cents(int(order['total_cents']))}{rank_suffix}\"\n"
                    "        )",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "        hdr = (\n"
                    "            f\"Order {od['order_id']} [{od['status']}]: \"\n"
                    "            f\"Subtotal {_fmt_usd_amt(int(od['subtotal_cents']))} \"\n"
                    "            f\"Shipping {_fmt_usd_amt(int(od['shipping_cents']))} \"\n"
                    "            f\"Total {_fmt_usd_amt(int(od['total_cents']))}\"\n"
                    "        )",
                    "        rk_s = (\n"
                    "            f\" [Rank #{od['allocation_rank']}]\"\n"
                    "            if od.get(\"allocation_rank\") is not None\n"
                    "            else \"\"\n"
                    "        )\n"
                    "        hdr = (\n"
                    "            f\"Order {od['order_id']} [{od['status']}]: \"\n"
                    "            f\"Subtotal {_fmt_usd_amt(int(od['subtotal_cents']))} \"\n"
                    "            f\"Shipping {_fmt_usd_amt(int(od['shipping_cents']))} \"\n"
                    "            f\"Total {_fmt_usd_amt(int(od['total_cents']))}{rk_s}\"\n"
                    "        )",
                ),
                (
                    "    ord_out = []\n"
                    "    for od in cfg[\"orders\"]:\n"
                    "        res_o, onotes = _dispatch_single_ord(\n"
                    "            od,\n"
                    "            cfg[\"warehouses\"],\n"
                    "            tbl,\n"
                    "            cfg[\"catalog\"],\n"
                    "            cfg[\"shipping_config\"],\n"
                    "            ord_holds=hinfo[\"by_ord\"],\n"
                    "        )\n"
                    "        ord_out.append(res_o)\n"
                    "        notes.extend(onotes)",
                    "    def _ord_rank(pair):\n"
                    "        idx, o = pair\n"
                    "        if str(o.get(\"priority_tier\", \"standard\")) == \"vip\":\n"
                    "            return (0, idx)\n"
                    "        if str(o.get(\"service_level\", \"standard\")) == \"express\":\n"
                    "            return (1, idx)\n"
                    "        return (2, idx)\n"
                    "\n"
                    "    seq_orders = [o for _, o in sorted(enumerate(cfg[\"orders\"]), key=_ord_rank)]\n"
                    "    ord_out = []\n"
                    "    for rk, od in enumerate(seq_orders, start=1):\n"
                    "        res_o, onotes = _dispatch_single_ord(\n"
                    "            od,\n"
                    "            cfg[\"warehouses\"],\n"
                    "            tbl,\n"
                    "            cfg[\"catalog\"],\n"
                    "            cfg[\"shipping_config\"],\n"
                    "            ord_holds=hinfo[\"by_ord\"],\n"
                    "        )\n"
                    "        res_o[\"allocation_rank\"] = rk\n"
                    "        ord_out.append(res_o)\n"
                    "        notes.extend(onotes)",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-22: Safety stock buffer protection + VIP breach alerts
    # ==================================================================
    "E3-22": _pair_arms(
        typed_edits={
            "fulfillment/inventory.py": [
                (
                    "        wh_bins[sku] = {\n"
                    "            \"on_hand\": int(row.get(\"on_hand\", 0)),\n"
                    "            \"damaged\": max(0, int(row.get(\"damaged\", 0))),\n"
                    "            \"held\": 0,\n"
                    "            \"allocated\": 0,\n"
                    "        }",
                    "        wh_bins[sku] = {\n"
                    "            \"on_hand\": int(row.get(\"on_hand\", 0)),\n"
                    "            \"damaged\": max(0, int(row.get(\"damaged\", 0))),\n"
                    "            \"held\": 0,\n"
                    "            \"allocated\": 0,\n"
                    "            \"safety_stock\": max(0, int(row.get(\"safety_stock\", 0))),\n"
                    "        }",
                ),
                (
                    "                \"allocated\": int(rec[\"allocated\"]),\n"
                    "                \"available\": compute_available(rec),\n"
                    "            }",
                    "                \"allocated\": int(rec[\"allocated\"]),\n"
                    "                \"safety_stock\": int(rec.get(\"safety_stock\", 0)),\n"
                    "                \"available\": compute_available(rec),\n"
                    "            }",
                ),
            ],
            "fulfillment/allocation.py": [
                (
                    "from fulfillment.models import Alert, CatalogError, OrderStatus, Shipment",
                    "from fulfillment.models import Alert, AlertSeverity, CatalogError, OrderStatus, Shipment",
                ),
                (
                    "            avail = compute_available(rec)\n"
                    "            take = min(need, avail)\n"
                    "            if take <= 0:\n"
                    "                continue\n"
                    "            rec[\"allocated\"] += take",
                    "            avail = compute_available(rec)\n"
                    "            safety = max(0, int(rec.get(\"safety_stock\", 0)))\n"
                    "            is_vip = str(order.get(\"priority_tier\", \"standard\")) == \"vip\"\n"
                    "            allocatable = avail if is_vip else max(0, avail - safety)\n"
                    "            take = min(need, allocatable)\n"
                    "            if take <= 0:\n"
                    "                continue\n"
                    "            rec[\"allocated\"] += take\n"
                    "            if is_vip and safety > 0 and compute_available(rec) < safety:\n"
                    "                alerts.append(\n"
                    "                    Alert(\n"
                    "                        code=\"SAFETY_STOCK_BREACHED\",\n"
                    "                        severity=AlertSeverity.WARNING,\n"
                    "                        warehouse_id=wh_id,\n"
                    "                        sku=sku,\n"
                    "                        message=f\"VIP order {order_id} breached safety stock for {sku} at {wh_id}\",\n"
                    "                    )\n"
                    "                )",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "        tbl[wh][sku] = {\n"
                    "            \"on_hand\": int(row.get(\"on_hand\", 0)),\n"
                    "            \"damaged\": raw_dmg,\n"
                    "            \"held\": 0,\n"
                    "            \"allocated\": 0,\n"
                    "        }",
                    "        tbl[wh][sku] = {\n"
                    "            \"on_hand\": int(row.get(\"on_hand\", 0)),\n"
                    "            \"damaged\": raw_dmg,\n"
                    "            \"held\": 0,\n"
                    "            \"allocated\": 0,\n"
                    "            \"safety_stock\": max(0, int(row.get(\"safety_stock\", 0))),\n"
                    "        }",
                ),
                (
                    "            free_q = _bin_avail_qty(cell)\n"
                    "            grab = want if want < free_q else free_q\n"
                    "            if grab <= 0:\n"
                    "                continue\n"
                    "            cell[\"allocated\"] += grab",
                    "            free_q = _bin_avail_qty(cell)\n"
                    "            s_buf = max(0, int(cell.get(\"safety_stock\", 0)))\n"
                    "            is_vip = str(ord_doc.get(\"priority_tier\", CFG_DEFAULTS[\"default_tier\"])) == \"vip\"\n"
                    "            usable = free_q if is_vip else max(0, free_q - s_buf)\n"
                    "            grab = want if want < usable else usable\n"
                    "            if grab <= 0:\n"
                    "                continue\n"
                    "            cell[\"allocated\"] += grab\n"
                    "            if is_vip and s_buf > 0 and _bin_avail_qty(cell) < s_buf:\n"
                    "                _push_note(\n"
                    "                    ord_notes,\n"
                    "                    \"SAFETY_STOCK_BREACHED\",\n"
                    "                    CFG_DEFAULTS[\"sev_warn\"],\n"
                    "                    f\"VIP order {oid} breached safety stock for {sku} at {wid}\",\n"
                    "                    wh=wid,\n"
                    "                    sku=sku,\n"
                    "                )",
                ),
                (
                    "                \"allocated\": int(cell[\"allocated\"]),\n"
                    "                \"available\": _bin_avail_qty(cell),\n"
                    "            }",
                    "                \"allocated\": int(cell[\"allocated\"]),\n"
                    "                \"safety_stock\": int(cell.get(\"safety_stock\", 0)),\n"
                    "                \"available\": _bin_avail_qty(cell),\n"
                    "            }",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-23: Order-owned reservation claiming
    # ==================================================================
    "E3-23": _pair_arms(
        typed_edits={
            "fulfillment/reservations.py": [
                (
                    "            if qty > 0:\n"
                    "                bin_key = (wh_id, sku)\n"
                    "                held_by_bin[bin_key] = held_by_bin.get(bin_key, 0) + qty",
                    "            if qty > 0:\n"
                    "                bin_key = (wh_id, sku)\n"
                    "                held_by_bin[bin_key] = held_by_bin.get(bin_key, 0) + qty\n"
                    "                ord_id = res.get(\"order_id\")\n"
                    "                if isinstance(ord_id, str) and ord_id:\n"
                    "                    ok = (ord_id, wh_id, sku)\n"
                    "                    held_by_order[ok] = held_by_order.get(ok, 0) + qty",
                ),
            ],
            "fulfillment/allocation.py": [
                (
                    "def allocate_order(\n"
                    "    order: dict[str, Any],\n"
                    "    warehouses: list[dict[str, Any]],\n"
                    "    ledger: dict[str, dict[str, dict[str, int]]],\n"
                    "    catalog: dict[str, dict[str, Any]],\n"
                    "    shipping_config: dict[str, Any],\n"
                    ") -> tuple[dict[str, Any], list[Alert]]:",
                    "def allocate_order(\n"
                    "    order: dict[str, Any],\n"
                    "    warehouses: list[dict[str, Any]],\n"
                    "    ledger: dict[str, dict[str, dict[str, int]]],\n"
                    "    catalog: dict[str, dict[str, Any]],\n"
                    "    shipping_config: dict[str, Any],\n"
                    "    held_by_order: dict[tuple[str, str, str], int] | None = None,\n"
                    ") -> tuple[dict[str, Any], list[Alert]]:",
                ),
                (
                    "    remaining = dict(demand)\n"
                    "    shipments: list[Shipment] = []\n"
                    "    alerts: list[Alert] = []",
                    "    remaining = dict(demand)\n"
                    "    shipments: list[Shipment] = []\n"
                    "    alerts: list[Alert] = []\n"
                    "    claimed_total = 0\n"
                    "    order_holds = held_by_order if held_by_order is not None else {}",
                ),
                (
                    "            avail = compute_available(rec)\n"
                    "            take = min(need, avail)\n"
                    "            if take <= 0:\n"
                    "                continue\n"
                    "            rec[\"allocated\"] += take",
                    "            avail = compute_available(rec)\n"
                    "            hk = (order_id, wh_id, sku)\n"
                    "            own_hold = min(order_holds.get(hk, 0), int(rec.get(\"held\", 0)))\n"
                    "            take = min(need, avail + own_hold)\n"
                    "            if take <= 0:\n"
                    "                continue\n"
                    "            claimed = min(take, own_hold)\n"
                    "            if claimed > 0:\n"
                    "                rec[\"held\"] -= claimed\n"
                    "                order_holds[hk] = max(0, order_holds.get(hk, 0) - claimed)\n"
                    "                claimed_total += claimed\n"
                    "            rec[\"allocated\"] += take",
                ),
                (
                    "        \"shipping_cents\": shipping_cents,\n"
                    "        \"total_cents\": total_cents,\n"
                    "    }",
                    "        \"shipping_cents\": shipping_cents,\n"
                    "        \"total_cents\": total_cents,\n"
                    "        \"claimed_reservation_units\": claimed_total,\n"
                    "    }",
                ),
            ],
            "fulfillment/pipeline.py": [
                (
                    "        order_out, alloc_alerts = allocate_order(\n"
                    "            order=order,\n"
                    "            warehouses=warehouses,\n"
                    "            ledger=ledger,\n"
                    "            catalog=catalog,\n"
                    "            shipping_config=shipping_config,\n"
                    "        )",
                    "        order_out, alloc_alerts = allocate_order(\n"
                    "            order=order,\n"
                    "            warehouses=warehouses,\n"
                    "            ledger=ledger,\n"
                    "            catalog=catalog,\n"
                    "            shipping_config=shipping_config,\n"
                    "            held_by_order=res_summary.held_by_order,\n"
                    "        )",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "            if qty > 0:\n"
                    "                bk = (wh, sku)\n"
                    "                bin_holds[bk] = bin_holds.get(bk, 0) + qty",
                    "            if qty > 0:\n"
                    "                bk = (wh, sku)\n"
                    "                bin_holds[bk] = bin_holds.get(bk, 0) + qty\n"
                    "                roid = h.get(\"order_id\")\n"
                    "                if isinstance(roid, str) and roid:\n"
                    "                    ok = (roid, wh, sku)\n"
                    "                    ord_holds[ok] = ord_holds.get(ok, 0) + qty",
                ),
                (
                    "def _dispatch_single_ord(ord_doc, wh_list, tbl, cat, scfg, **extra):\n"
                    "    _ = extra\n"
                    "    oid = str(ord_doc[\"order_id\"])",
                    "def _dispatch_single_ord(ord_doc, wh_list, tbl, cat, scfg, **extra):\n"
                    "    ord_holds = extra.get(\"ord_holds\") or {}\n"
                    "    claimed_u = 0\n"
                    "    oid = str(ord_doc[\"order_id\"])",
                ),
                (
                    "            free_q = _bin_avail_qty(cell)\n"
                    "            grab = want if want < free_q else free_q\n"
                    "            if grab <= 0:\n"
                    "                continue\n"
                    "            cell[\"allocated\"] += grab",
                    "            free_q = _bin_avail_qty(cell)\n"
                    "            hk = (oid, wid, sku)\n"
                    "            own_h = min(ord_holds.get(hk, 0), int(cell.get(\"held\", 0)))\n"
                    "            usable = free_q + own_h\n"
                    "            grab = want if want < usable else usable\n"
                    "            if grab <= 0:\n"
                    "                continue\n"
                    "            clm = grab if grab < own_h else own_h\n"
                    "            if clm > 0:\n"
                    "                cell[\"held\"] -= clm\n"
                    "                ord_holds[hk] = max(0, ord_holds.get(hk, 0) - clm)\n"
                    "                claimed_u += clm\n"
                    "            cell[\"allocated\"] += grab",
                ),
                (
                    "        \"shipping_cents\": shp_tot,\n"
                    "        \"total_cents\": grand,\n"
                    "    }",
                    "        \"shipping_cents\": shp_tot,\n"
                    "        \"total_cents\": grand,\n"
                    "        \"claimed_reservation_units\": claimed_u,\n"
                    "    }",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-24: Split-shipment shipping cap, batch totals, manifest summary
    # ==================================================================
    "E3-24": _pair_arms(
        typed_edits={
            "fulfillment/pipeline.py": [
                (
                    "    order_results: list[dict[str, Any]] = []\n"
                    "    for order in orders:\n"
                    "        order_out, alloc_alerts = allocate_order(\n"
                    "            order=order,\n"
                    "            warehouses=warehouses,\n"
                    "            ledger=ledger,\n"
                    "            catalog=catalog,\n"
                    "            shipping_config=shipping_config,\n"
                    "        )\n"
                    "        order_results.append(order_out)\n"
                    "        alerts.extend(alloc_alerts)",
                    "    max_ord_ship_raw = shipping_config.get(\"max_order_shipping_cents\")\n"
                    "    max_ord_ship = int(max_ord_ship_raw) if max_ord_ship_raw is not None else None\n"
                    "    order_results: list[dict[str, Any]] = []\n"
                    "    for order in orders:\n"
                    "        order_out, alloc_alerts = allocate_order(\n"
                    "            order=order,\n"
                    "            warehouses=warehouses,\n"
                    "            ledger=ledger,\n"
                    "            catalog=catalog,\n"
                    "            shipping_config=shipping_config,\n"
                    "        )\n"
                    "        raw_ship = int(order_out[\"shipping_cents\"])\n"
                    "        cap_disc = 0\n"
                    "        if (\n"
                    "            max_ord_ship is not None\n"
                    "            and max_ord_ship > 0\n"
                    "            and len(order_out[\"shipments\"]) >= 2\n"
                    "            and raw_ship > max_ord_ship\n"
                    "        ):\n"
                    "            cap_disc = raw_ship - max_ord_ship\n"
                    "            order_out[\"shipping_cents\"] = max_ord_ship\n"
                    "            order_out[\"total_cents\"] = int(order_out[\"subtotal_cents\"]) + max_ord_ship\n"
                    "        order_out[\"shipping_cap_discount_cents\"] = cap_disc\n"
                    "        order_results.append(order_out)\n"
                    "        alerts.extend(alloc_alerts)",
                ),
                (
                    "        \"orders\": order_results,\n"
                    "        \"alerts\": [a.to_dict() for a in alerts],",
                    "        \"orders\": order_results,\n"
                    "        \"batch_totals\": {\n"
                    "            \"subtotal_cents\": sum(int(o[\"subtotal_cents\"]) for o in order_results),\n"
                    "            \"shipping_cents\": sum(int(o[\"shipping_cents\"]) for o in order_results),\n"
                    "            \"shipping_cap_discount_cents\": sum(\n"
                    "                int(o.get(\"shipping_cap_discount_cents\", 0)) for o in order_results\n"
                    "            ),\n"
                    "            \"total_cents\": sum(int(o[\"total_cents\"]) for o in order_results),\n"
                    "        },\n"
                    "        \"alerts\": [a.to_dict() for a in alerts],",
                ),
            ],
            "fulfillment/formatter.py": [
                (
                    "        for ship in order.get(\"shipments\") or []:\n"
                    "            unit_count = sum(int(it[\"quantity\"]) for it in ship[\"items\"])\n"
                    "            lines.append(\n"
                    "                f\"  Shipment [{ship['warehouse_id']}]: \"\n"
                    "                f\"{unit_count} units ({format_weight(int(ship['weight_grams']))})\"\n"
                    "            )\n"
                    "\n"
                    "    alerts = result.get(\"alerts\") or []\n"
                    "    if alerts:\n"
                    "        lines.append(f\"Alerts: {len(alerts)}\")\n"
                    "\n"
                    "    return \"\\n\".join(lines)",
                    "        for ship in order.get(\"shipments\") or []:\n"
                    "            unit_count = sum(int(it[\"quantity\"]) for it in ship[\"items\"])\n"
                    "            lines.append(\n"
                    "                f\"  Shipment [{ship['warehouse_id']}]: \"\n"
                    "                f\"{unit_count} units ({format_weight(int(ship['weight_grams']))})\"\n"
                    "            )\n"
                    "        saved = int(order.get(\"shipping_cap_discount_cents\", 0))\n"
                    "        if saved > 0:\n"
                    "            lines.append(f\"  Shipping Cap Saved: {format_cents(saved)}\")\n"
                    "\n"
                    "    alerts = result.get(\"alerts\") or []\n"
                    "    if alerts:\n"
                    "        lines.append(f\"Alerts: {len(alerts)}\")\n"
                    "\n"
                    "    bt = result.get(\"batch_totals\")\n"
                    "    if isinstance(bt, dict):\n"
                    "        lines.append(\n"
                    "            f\"Batch Total: {format_cents(int(bt['total_cents']))} \"\n"
                    "            f\"(Shipping: {format_cents(int(bt['shipping_cents']))})\"\n"
                    "        )\n"
                    "\n"
                    "    return \"\\n\".join(lines)",
                ),
            ],
        },
        monolith_edits={
            "fulfill_core.py": [
                (
                    "        for lg in od.get(\"shipments\") or []:\n"
                    "            uc = _count_leg_units(lg)\n"
                    "            wt_s = _fmt_mass_lbl(int(lg[\"weight_grams\"]))\n"
                    "            out_lines.append(f\"  Shipment [{lg['warehouse_id']}]: {uc} units ({wt_s})\")\n"
                    "    al = doc.get(\"alerts\") or []\n"
                    "    if al:\n"
                    "        out_lines.append(f\"Alerts: {len(al)}\")\n"
                    "    return \"\\n\".join(out_lines)",
                    "        for lg in od.get(\"shipments\") or []:\n"
                    "            uc = _count_leg_units(lg)\n"
                    "            wt_s = _fmt_mass_lbl(int(lg[\"weight_grams\"]))\n"
                    "            out_lines.append(f\"  Shipment [{lg['warehouse_id']}]: {uc} units ({wt_s})\")\n"
                    "        saved = int(od.get(\"shipping_cap_discount_cents\", 0))\n"
                    "        if saved > 0:\n"
                    "            out_lines.append(f\"  Shipping Cap Saved: {_fmt_usd_amt(saved)}\")\n"
                    "    al = doc.get(\"alerts\") or []\n"
                    "    if al:\n"
                    "        out_lines.append(f\"Alerts: {len(al)}\")\n"
                    "    bt = doc.get(\"batch_totals\")\n"
                    "    if isinstance(bt, dict):\n"
                    "        out_lines.append(\n"
                    "            f\"Batch Total: {_fmt_usd_amt(int(bt['total_cents']))} \"\n"
                    "            f\"(Shipping: {_fmt_usd_amt(int(bt['shipping_cents']))})\"\n"
                    "        )\n"
                    "    return \"\\n\".join(out_lines)",
                ),
                (
                    "    ord_out = []\n"
                    "    for od in cfg[\"orders\"]:\n"
                    "        res_o, onotes = _dispatch_single_ord(\n"
                    "            od,\n"
                    "            cfg[\"warehouses\"],\n"
                    "            tbl,\n"
                    "            cfg[\"catalog\"],\n"
                    "            cfg[\"shipping_config\"],\n"
                    "            ord_holds=hinfo[\"by_ord\"],\n"
                    "        )\n"
                    "        ord_out.append(res_o)\n"
                    "        notes.extend(onotes)",
                    "    max_s_raw = cfg[\"shipping_config\"].get(\"max_order_shipping_cents\")\n"
                    "    max_s = int(max_s_raw) if max_s_raw is not None else None\n"
                    "    ord_out = []\n"
                    "    for od in cfg[\"orders\"]:\n"
                    "        res_o, onotes = _dispatch_single_ord(\n"
                    "            od,\n"
                    "            cfg[\"warehouses\"],\n"
                    "            tbl,\n"
                    "            cfg[\"catalog\"],\n"
                    "            cfg[\"shipping_config\"],\n"
                    "            ord_holds=hinfo[\"by_ord\"],\n"
                    "        )\n"
                    "        raw_s = int(res_o[\"shipping_cents\"])\n"
                    "        cap_d = 0\n"
                    "        if max_s is not None and max_s > 0 and len(res_o[\"shipments\"]) >= 2 and raw_s > max_s:\n"
                    "            cap_d = raw_s - max_s\n"
                    "            res_o[\"shipping_cents\"] = max_s\n"
                    "            res_o[\"total_cents\"] = int(res_o[\"subtotal_cents\"]) + max_s\n"
                    "        res_o[\"shipping_cap_discount_cents\"] = cap_d\n"
                    "        ord_out.append(res_o)\n"
                    "        notes.extend(onotes)",
                ),
                (
                    "        \"orders\": ord_out,\n"
                    "        \"alerts\": notes,",
                    "        \"orders\": ord_out,\n"
                    "        \"batch_totals\": {\n"
                    "            \"subtotal_cents\": sum(int(o[\"subtotal_cents\"]) for o in ord_out),\n"
                    "            \"shipping_cents\": sum(int(o[\"shipping_cents\"]) for o in ord_out),\n"
                    "            \"shipping_cap_discount_cents\": sum(int(o.get(\"shipping_cap_discount_cents\", 0)) for o in ord_out),\n"
                    "            \"total_cents\": sum(int(o[\"total_cents\"]) for o in ord_out),\n"
                    "        },\n"
                    "        \"alerts\": notes,",
                ),
            ],
        },
    ),
}


_WEBHOOK_PATCHES: dict[str, dict[str, FileEdits]] = {
    # ==================================================================
    # E3-25: UTF-8 canonical signing & replay window tolerance
    # ==================================================================
    "E3-25": _pair_arms(
        typed_edits={
            "webhook/signing.py": [
                (
                    "    return json.dumps(payload, sort_keys=True, separators=(\",\", \":\"))",
                    "    return json.dumps(payload, sort_keys=True, separators=(\",\", \":\"), ensure_ascii=False)",
                ),
                (
                    "    _ = now_epoch\n"
                    "    _ = tolerance_seconds\n"
                    "    ts_str: str | None = None",
                    "    ts_str: str | None = None",
                ),
                (
                    "    try:\n"
                    "        header_ts = int(ts_str)\n"
                    "    except ValueError:\n"
                    "        return VerificationResult(valid=False, reason=\"malformed_header\")\n"
                    "\n"
                    "    expected = compute_hmac_hex(str(endpoint[\"secret\"]), header_ts, payload)",
                    "    try:\n"
                    "        header_ts = int(ts_str)\n"
                    "    except ValueError:\n"
                    "        return VerificationResult(valid=False, reason=\"malformed_header\")\n"
                    "\n"
                    "    if tolerance_seconds is not None and abs(now_epoch - header_ts) > tolerance_seconds:\n"
                    "        return VerificationResult(valid=False, reason=\"timestamp_out_of_tolerance\")\n"
                    "\n"
                    "    expected = compute_hmac_hex(str(endpoint[\"secret\"]), header_ts, payload)",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "def _dump_wire_body(obj):\n"
                    "    return json.dumps(obj, sort_keys=True, separators=(\",\", \":\"))",
                    "def _dump_wire_body(obj):\n"
                    "    return json.dumps(obj, sort_keys=True, separators=(\",\", \":\"), ensure_ascii=False)",
                ),
                (
                    "def _chk_inbound_sig(ep_cfg, obj, raw_hdr, clk_ts, tol_sec=None):\n"
                    "    _ = clk_ts\n"
                    "    _ = tol_sec\n"
                    "    t_str, sig_v1 = _parse_sig_parts(raw_hdr)\n"
                    "    if t_str is None or sig_v1 is None:\n"
                    "        return {\"valid\": False, \"reason\": \"malformed_header\"}\n"
                    "    try:\n"
                    "        hdr_ts = int(t_str)\n"
                    "    except ValueError:\n"
                    "        return {\"valid\": False, \"reason\": \"malformed_header\"}\n"
                    "    want = _digest_hmac_v1(str(ep_cfg[\"secret\"]), hdr_ts, obj)",
                    "def _chk_inbound_sig(ep_cfg, obj, raw_hdr, clk_ts, tol_sec=None):\n"
                    "    t_str, sig_v1 = _parse_sig_parts(raw_hdr)\n"
                    "    if t_str is None or sig_v1 is None:\n"
                    "        return {\"valid\": False, \"reason\": \"malformed_header\"}\n"
                    "    try:\n"
                    "        hdr_ts = int(t_str)\n"
                    "    except ValueError:\n"
                    "        return {\"valid\": False, \"reason\": \"malformed_header\"}\n"
                    "    if tol_sec is not None and abs(clk_ts - hdr_ts) > tol_sec:\n"
                    "        return {\"valid\": False, \"reason\": \"timestamp_out_of_tolerance\"}\n"
                    "    want = _digest_hmac_v1(str(ep_cfg[\"secret\"]), hdr_ts, obj)",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-26: Deterministic hash jitter & post-jitter max backoff cap
    # ==================================================================
    "E3-26": _pair_arms(
        typed_edits={
            "webhook/backoff.py": [
                (
                    "from webhook.models import RetryDecision",
                    "import hashlib\n\nfrom webhook.models import RetryDecision",
                ),
                (
                    "    _ = delivery_id\n"
                    "    exp = max(0, attempt - 1)\n"
                    "    capped = min(max_delay_ms, base_delay_ms * (2 ** exp))\n"
                    "    if jitter_ratio > 0.0:\n"
                    "        return capped + int(capped * jitter_ratio)\n"
                    "    return max(0, capped)",
                    "    exp = min(max(0, attempt - 1), 30)\n"
                    "    base_ms = min(max_delay_ms, base_delay_ms * (2 ** exp))\n"
                    "    if jitter_ratio > 0.0:\n"
                    "        digest = hashlib.sha256(f\"{delivery_id}:{attempt}\".encode(\"utf-8\")).hexdigest()\n"
                    "        h = int(digest[:8], 16)\n"
                    "        factor = (h / 0xFFFFFFFF) * 2.0 - 1.0\n"
                    "        jittered = int(round(base_ms * (1.0 + factor * jitter_ratio)))\n"
                    "        return max(0, min(max_delay_ms, jittered))\n"
                    "    return max(0, base_ms)",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "def _calc_wait_ms(att, base_ms, cap_ms, jit, did):\n"
                    "    _ = did\n"
                    "    pw = att - 1\n"
                    "    if pw < 0:\n"
                    "        pw = 0\n"
                    "    raw = base_ms * (2 ** pw)\n"
                    "    capped = raw if raw < cap_ms else cap_ms\n"
                    "    if jit > 0.0:\n"
                    "        return capped + int(capped * jit)\n"
                    "    if capped < 0:\n"
                    "        return 0\n"
                    "    return capped",
                    "def _calc_wait_ms(att, base_ms, cap_ms, jit, did):\n"
                    "    pw = min(max(0, att - 1), 30)\n"
                    "    b_ms = min(cap_ms, base_ms * (2 ** pw))\n"
                    "    if jit > 0.0:\n"
                    "        hx = hashlib.sha256(f\"{did}:{att}\".encode(\"utf-8\")).hexdigest()\n"
                    "        hv = int(hx[:8], 16)\n"
                    "        fac = (hv / 0xFFFFFFFF) * 2.0 - 1.0\n"
                    "        j_ms = int(round(b_ms * (1.0 + fac * jit)))\n"
                    "        return max(0, min(cap_ms, j_ms))\n"
                    "    return max(0, b_ms)",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-27: Clock skew guard, fractional refill, zero refill rate guard
    # ==================================================================
    "E3-27": _pair_arms(
        typed_edits={
            "webhook/rate_limit.py": [
                (
                    "    elapsed = now_epoch - last_refill\n"
                    "    added = int(elapsed * refill_per_sec)\n"
                    "    tokens = min(capacity, current_tokens + added)\n"
                    "    bucket[\"last_refill_epoch\"] = now_epoch\n"
                    "\n"
                    "    if tokens >= 1.0:\n"
                    "        bucket[\"tokens\"] = round(tokens - 1.0, 6)\n"
                    "        return RateLimitDecision(allowed=True, delay_ms=0, reason=\"ok\")\n"
                    "\n"
                    "    bucket[\"tokens\"] = round(tokens, 6)\n"
                    "    delay_ms = math.ceil(((1.0 - tokens) / refill_per_sec) * 1000.0)\n"
                    "    return RateLimitDecision(allowed=False, delay_ms=delay_ms, reason=\"rate_limited\")",
                    "    if now_epoch < last_refill:\n"
                    "        elapsed = 0\n"
                    "    else:\n"
                    "        elapsed = now_epoch - last_refill\n"
                    "        bucket[\"last_refill_epoch\"] = now_epoch\n"
                    "    tokens = min(capacity, current_tokens + elapsed * refill_per_sec)\n"
                    "\n"
                    "    if tokens >= 1.0:\n"
                    "        bucket[\"tokens\"] = round(tokens - 1.0, 6)\n"
                    "        return RateLimitDecision(allowed=True, delay_ms=0, reason=\"ok\")\n"
                    "\n"
                    "    bucket[\"tokens\"] = round(tokens, 6)\n"
                    "    if refill_per_sec <= 0.0:\n"
                    "        delay_ms = 60000\n"
                    "    else:\n"
                    "        delay_ms = math.ceil(((1.0 - tokens) / refill_per_sec) * 1000.0)\n"
                    "    return RateLimitDecision(allowed=False, delay_ms=delay_ms, reason=\"rate_limited\")",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "    dt = clk_ts - prev_ts\n"
                    "    gain = int(dt * rate)\n"
                    "    lvl = cur + gain\n"
                    "    if lvl > cap:\n"
                    "        lvl = cap\n"
                    "    bkt[\"last_refill_epoch\"] = clk_ts\n"
                    "\n"
                    "    if lvl >= 1.0:\n"
                    "        bkt[\"tokens\"] = round(lvl - 1.0, 6)\n"
                    "        return {\"ok\": True, \"delay_ms\": 0, \"reason\": \"ok\"}\n"
                    "\n"
                    "    bkt[\"tokens\"] = round(lvl, 6)\n"
                    "    wait_ms = math.ceil(((1.0 - lvl) / rate) * 1000.0)\n"
                    "    return {\"ok\": False, \"delay_ms\": wait_ms, \"reason\": \"rate_limited\"}",
                    "    if clk_ts < prev_ts:\n"
                    "        dt = 0\n"
                    "    else:\n"
                    "        dt = clk_ts - prev_ts\n"
                    "        bkt[\"last_refill_epoch\"] = clk_ts\n"
                    "    lvl = min(cap, cur + dt * rate)\n"
                    "\n"
                    "    if lvl >= 1.0:\n"
                    "        bkt[\"tokens\"] = round(lvl - 1.0, 6)\n"
                    "        return {\"ok\": True, \"delay_ms\": 0, \"reason\": \"ok\"}\n"
                    "\n"
                    "    bkt[\"tokens\"] = round(lvl, 6)\n"
                    "    if rate <= 0.0:\n"
                    "        wait_ms = 60000\n"
                    "    else:\n"
                    "        wait_ms = math.ceil(((1.0 - lvl) / rate) * 1000.0)\n"
                    "    return {\"ok\": False, \"delay_ms\": wait_ms, \"reason\": \"rate_limited\"}",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-28: Half-open probe quota & immediate re-open on failure
    # ==================================================================
    "E3-28": _pair_arms(
        typed_edits={
            "webhook/circuit_breaker.py": [
                (
                    "        if opened is not None and (now_epoch - int(opened)) >= cooldown:\n"
                    "            cb[\"state\"] = CircuitState.HALF_OPEN.value\n"
                    "            cb[\"failure_count\"] = 0\n"
                    "            cb[\"half_open_probes_used\"] = 0\n"
                    "            return CircuitCheck(allowed=True, reason=\"half_open_probe\", retry_after_epoch=None)",
                    "        if opened is not None and (now_epoch - int(opened)) >= cooldown:\n"
                    "            cb[\"state\"] = CircuitState.HALF_OPEN.value\n"
                    "            cb[\"failure_count\"] = 0\n"
                    "            cb[\"half_open_probes_used\"] = 1\n"
                    "            return CircuitCheck(allowed=True, reason=\"half_open_probe\", retry_after_epoch=None)",
                ),
                (
                    "    if state == CircuitState.HALF_OPEN.value:\n"
                    "        if probes_used >= max_probes:\n"
                    "            return CircuitCheck(allowed=False, reason=\"half_open_limit\", retry_after_epoch=None)\n"
                    "        return CircuitCheck(allowed=True, reason=\"half_open_probe\", retry_after_epoch=None)",
                    "    if state == CircuitState.HALF_OPEN.value:\n"
                    "        if probes_used >= max_probes:\n"
                    "            return CircuitCheck(allowed=False, reason=\"half_open_limit\", retry_after_epoch=None)\n"
                    "        cb[\"half_open_probes_used\"] = probes_used + 1\n"
                    "        return CircuitCheck(allowed=True, reason=\"half_open_probe\", retry_after_epoch=None)",
                ),
                (
                    "    failures = int(cb.get(\"failure_count\", 0)) + 1\n"
                    "    cb[\"failure_count\"] = failures\n"
                    "    if failures >= threshold:\n"
                    "        cb[\"state\"] = CircuitState.OPEN.value\n"
                    "        cb[\"opened_at_epoch\"] = now_epoch\n"
                    "        cb[\"half_open_probes_used\"] = 0",
                    "    failures = int(cb.get(\"failure_count\", 0)) + 1\n"
                    "    cb[\"failure_count\"] = failures\n"
                    "    if str(cb.get(\"state\", CircuitState.CLOSED.value)) == CircuitState.HALF_OPEN.value or failures >= threshold:\n"
                    "        cb[\"state\"] = CircuitState.OPEN.value\n"
                    "        cb[\"opened_at_epoch\"] = now_epoch\n"
                    "        cb[\"half_open_probes_used\"] = 0",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "        if opened is not None and (clk_ts - int(opened)) >= cool:\n"
                    "            cb[\"state\"] = DAEMON_CFG[\"st_half\"]\n"
                    "            cb[\"failure_count\"] = 0\n"
                    "            cb[\"half_open_probes_used\"] = 0\n"
                    "            return {\"ok\": True, \"reason\": \"half_open_probe\", \"retry_at\": None}",
                    "        if opened is not None and (clk_ts - int(opened)) >= cool:\n"
                    "            cb[\"state\"] = DAEMON_CFG[\"st_half\"]\n"
                    "            cb[\"failure_count\"] = 0\n"
                    "            cb[\"half_open_probes_used\"] = 1\n"
                    "            return {\"ok\": True, \"reason\": \"half_open_probe\", \"retry_at\": None}",
                ),
                (
                    "    if st == DAEMON_CFG[\"st_half\"]:\n"
                    "        if used >= lim:\n"
                    "            return {\"ok\": False, \"reason\": \"half_open_limit\", \"retry_at\": None}\n"
                    "        return {\"ok\": True, \"reason\": \"half_open_probe\", \"retry_at\": None}",
                    "    if st == DAEMON_CFG[\"st_half\"]:\n"
                    "        if used >= lim:\n"
                    "            return {\"ok\": False, \"reason\": \"half_open_limit\", \"retry_at\": None}\n"
                    "        cb[\"half_open_probes_used\"] = used + 1\n"
                    "        return {\"ok\": True, \"reason\": \"half_open_probe\", \"retry_at\": None}",
                ),
                (
                    "    fails = int(cb.get(\"failure_count\", 0)) + 1\n"
                    "    cb[\"failure_count\"] = fails\n"
                    "    if fails >= thr:\n"
                    "        cb[\"state\"] = DAEMON_CFG[\"st_open\"]\n"
                    "        cb[\"opened_at_epoch\"] = clk_ts\n"
                    "        cb[\"half_open_probes_used\"] = 0",
                    "    fails = int(cb.get(\"failure_count\", 0)) + 1\n"
                    "    cb[\"failure_count\"] = fails\n"
                    "    if str(cb.get(\"state\", DAEMON_CFG[\"st_closed\"])) == DAEMON_CFG[\"st_half\"] or fails >= thr:\n"
                    "        cb[\"state\"] = DAEMON_CFG[\"st_open\"]\n"
                    "        cb[\"opened_at_epoch\"] = clk_ts\n"
                    "        cb[\"half_open_probes_used\"] = 0",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-29: Dual-secret rotation signing & verification
    # ==================================================================
    "E3-29": _pair_arms(
        typed_edits={
            "webhook/signing.py": [
                (
                    "    secret = str(endpoint[\"secret\"])\n"
                    "    digest = compute_hmac_hex(secret, timestamp_epoch, payload)\n"
                    "    return f\"t={timestamp_epoch},v1={digest}\"",
                    "    secret = str(endpoint[\"secret\"])\n"
                    "    digest = compute_hmac_hex(secret, timestamp_epoch, payload)\n"
                    "    secondary = endpoint.get(\"secondary_secret\")\n"
                    "    if isinstance(secondary, str) and secondary:\n"
                    "        sec_digest = compute_hmac_hex(secondary, timestamp_epoch, payload)\n"
                    "        return f\"t={timestamp_epoch},v1={digest},v1={sec_digest}\"\n"
                    "    return f\"t={timestamp_epoch},v1={digest}\"",
                ),
                (
                    "    ts_str: str | None = None\n"
                    "    sig_hex: str | None = None\n"
                    "\n"
                    "    for part in signature_header.split(\",\"):\n"
                    "        key, sep, val = part.strip().partition(\"=\")\n"
                    "        if not sep:\n"
                    "            continue\n"
                    "        if key == \"t\" and ts_str is None:\n"
                    "            ts_str = val\n"
                    "        elif key == \"v1\" and sig_hex is None:\n"
                    "            sig_hex = val\n"
                    "\n"
                    "    if ts_str is None or sig_hex is None:\n"
                    "        return VerificationResult(valid=False, reason=\"malformed_header\")\n"
                    "\n"
                    "    try:\n"
                    "        header_ts = int(ts_str)\n"
                    "    except ValueError:\n"
                    "        return VerificationResult(valid=False, reason=\"malformed_header\")\n"
                    "\n"
                    "    expected = compute_hmac_hex(str(endpoint[\"secret\"]), header_ts, payload)\n"
                    "    if hmac.compare_digest(expected, sig_hex):\n"
                    "        return VerificationResult(valid=True, reason=\"valid\")\n"
                    "    return VerificationResult(valid=False, reason=\"signature_mismatch\")",
                    "    ts_str: str | None = None\n"
                    "    sigs: list[str] = []\n"
                    "\n"
                    "    for part in signature_header.split(\",\"):\n"
                    "        key, sep, val = part.strip().partition(\"=\")\n"
                    "        if not sep:\n"
                    "            continue\n"
                    "        if key == \"t\" and ts_str is None:\n"
                    "            ts_str = val\n"
                    "        elif key == \"v1\" and val:\n"
                    "            sigs.append(val)\n"
                    "\n"
                    "    if ts_str is None or not sigs:\n"
                    "        return VerificationResult(valid=False, reason=\"malformed_header\")\n"
                    "\n"
                    "    try:\n"
                    "        header_ts = int(ts_str)\n"
                    "    except ValueError:\n"
                    "        return VerificationResult(valid=False, reason=\"malformed_header\")\n"
                    "\n"
                    "    secrets = [str(endpoint[\"secret\"])]\n"
                    "    secondary = endpoint.get(\"secondary_secret\")\n"
                    "    if isinstance(secondary, str) and secondary:\n"
                    "        secrets.append(secondary)\n"
                    "    for sec in secrets:\n"
                    "        expected = compute_hmac_hex(sec, header_ts, payload)\n"
                    "        for cand in sigs:\n"
                    "            if hmac.compare_digest(expected, cand):\n"
                    "                return VerificationResult(valid=True, reason=\"valid\")\n"
                    "    return VerificationResult(valid=False, reason=\"signature_mismatch\")",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "def _mk_sig_hdr(ep_cfg, ts_val, obj):\n"
                    "    sec = str(ep_cfg[\"secret\"])\n"
                    "    hx = _digest_hmac_v1(sec, ts_val, obj)\n"
                    "    return f\"t={ts_val},v1={hx}\"",
                    "def _mk_sig_hdr(ep_cfg, ts_val, obj):\n"
                    "    sec = str(ep_cfg[\"secret\"])\n"
                    "    hx = _digest_hmac_v1(sec, ts_val, obj)\n"
                    "    sec2 = ep_cfg.get(\"secondary_secret\")\n"
                    "    if isinstance(sec2, str) and sec2:\n"
                    "        hx2 = _digest_hmac_v1(sec2, ts_val, obj)\n"
                    "        return f\"t={ts_val},v1={hx},v1={hx2}\"\n"
                    "    return f\"t={ts_val},v1={hx}\"",
                ),
                (
                    "def _parse_sig_parts(raw_hdr):\n"
                    "    t_part = None\n"
                    "    v1_first = None\n"
                    "    for tok in raw_hdr.split(\",\"):\n"
                    "        k, sep, v = tok.strip().partition(\"=\")\n"
                    "        if not sep:\n"
                    "            continue\n"
                    "        if k == \"t\" and t_part is None:\n"
                    "            t_part = v\n"
                    "        elif k == \"v1\" and v1_first is None:\n"
                    "            v1_first = v\n"
                    "    return t_part, v1_first\n"
                    "\n"
                    "\n"
                    "def _chk_inbound_sig(ep_cfg, obj, raw_hdr, clk_ts, tol_sec=None):\n"
                    "    _ = clk_ts\n"
                    "    _ = tol_sec\n"
                    "    t_str, sig_v1 = _parse_sig_parts(raw_hdr)\n"
                    "    if t_str is None or sig_v1 is None:\n"
                    "        return {\"valid\": False, \"reason\": \"malformed_header\"}\n"
                    "    try:\n"
                    "        hdr_ts = int(t_str)\n"
                    "    except ValueError:\n"
                    "        return {\"valid\": False, \"reason\": \"malformed_header\"}\n"
                    "    want = _digest_hmac_v1(str(ep_cfg[\"secret\"]), hdr_ts, obj)\n"
                    "    if hmac.compare_digest(want, sig_v1):\n"
                    "        return {\"valid\": True, \"reason\": \"valid\"}\n"
                    "    return {\"valid\": False, \"reason\": \"signature_mismatch\"}",
                    "def _parse_sig_parts(raw_hdr):\n"
                    "    t_part = None\n"
                    "    v1_all = []\n"
                    "    for tok in raw_hdr.split(\",\"):\n"
                    "        k, sep, v = tok.strip().partition(\"=\")\n"
                    "        if not sep:\n"
                    "            continue\n"
                    "        if k == \"t\" and t_part is None:\n"
                    "            t_part = v\n"
                    "        elif k == \"v1\" and v:\n"
                    "            v1_all.append(v)\n"
                    "    return t_part, v1_all\n"
                    "\n"
                    "\n"
                    "def _chk_inbound_sig(ep_cfg, obj, raw_hdr, clk_ts, tol_sec=None):\n"
                    "    _ = clk_ts\n"
                    "    _ = tol_sec\n"
                    "    t_str, sigs = _parse_sig_parts(raw_hdr)\n"
                    "    if t_str is None or not sigs:\n"
                    "        return {\"valid\": False, \"reason\": \"malformed_header\"}\n"
                    "    try:\n"
                    "        hdr_ts = int(t_str)\n"
                    "    except ValueError:\n"
                    "        return {\"valid\": False, \"reason\": \"malformed_header\"}\n"
                    "    secs = [str(ep_cfg[\"secret\"])]\n"
                    "    sec2 = ep_cfg.get(\"secondary_secret\")\n"
                    "    if isinstance(sec2, str) and sec2:\n"
                    "        secs.append(sec2)\n"
                    "    for sc in secs:\n"
                    "        want = _digest_hmac_v1(sc, hdr_ts, obj)\n"
                    "        for cand in sigs:\n"
                    "            if hmac.compare_digest(want, cand):\n"
                    "                return {\"valid\": True, \"reason\": \"valid\"}\n"
                    "    return {\"valid\": False, \"reason\": \"signature_mismatch\"}",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-30: Non-retryable 4xx classification & Retry-After override
    # ==================================================================
    "E3-30": _pair_arms(
        typed_edits={
            "webhook/backoff.py": [
                (
                    "    _ = retry_after_seconds\n"
                    "    if attempt < max_retries:\n"
                    "        delay_ms = compute_backoff_delay_ms(\n"
                    "            attempt=attempt,\n"
                    "            base_delay_ms=base_delay_ms,\n"
                    "            max_delay_ms=max_delay_ms,\n"
                    "            jitter_ratio=jitter_ratio,\n"
                    "            delivery_id=delivery_id,\n"
                    "        )\n"
                    "        return RetryDecision(should_retry=True, delay_ms=delay_ms, reason=f\"http_{status_code}\")\n"
                    "    return RetryDecision(should_retry=False, delay_ms=0, reason=\"max_retries_exceeded\")",
                    "    if 400 <= status_code < 500 and status_code not in (408, 429):\n"
                    "        return RetryDecision(should_retry=False, delay_ms=0, reason=\"non_retryable_4xx\")\n"
                    "    if attempt < max_retries:\n"
                    "        delay_ms = compute_backoff_delay_ms(\n"
                    "            attempt=attempt,\n"
                    "            base_delay_ms=base_delay_ms,\n"
                    "            max_delay_ms=max_delay_ms,\n"
                    "            jitter_ratio=jitter_ratio,\n"
                    "            delivery_id=delivery_id,\n"
                    "        )\n"
                    "        if retry_after_seconds is not None and retry_after_seconds > 0:\n"
                    "            delay_ms = max(0, min(max_delay_ms, int(round(retry_after_seconds * 1000))))\n"
                    "        return RetryDecision(should_retry=True, delay_ms=delay_ms, reason=f\"http_{status_code}\")\n"
                    "    return RetryDecision(should_retry=False, delay_ms=0, reason=\"max_retries_exceeded\")",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "def _eval_retry_plan(att, max_att, http_code, base_ms, cap_ms, jit, did, retry_after=None):\n"
                    "    _ = retry_after\n"
                    "    if att < max_att:\n"
                    "        ms = _calc_wait_ms(att, base_ms, cap_ms, jit, did)\n"
                    "        return {\"retry\": True, \"delay_ms\": ms, \"reason\": f\"http_{http_code}\"}\n"
                    "    return {\"retry\": False, \"delay_ms\": 0, \"reason\": \"max_retries_exceeded\"}",
                    "def _eval_retry_plan(att, max_att, http_code, base_ms, cap_ms, jit, did, retry_after=None):\n"
                    "    if 400 <= http_code < 500 and http_code not in (408, 429):\n"
                    "        return {\"retry\": False, \"delay_ms\": 0, \"reason\": \"non_retryable_4xx\"}\n"
                    "    if att < max_att:\n"
                    "        ms = _calc_wait_ms(att, base_ms, cap_ms, jit, did)\n"
                    "        if retry_after is not None and retry_after > 0:\n"
                    "            ms = max(0, min(cap_ms, int(round(retry_after * 1000))))\n"
                    "        return {\"retry\": True, \"delay_ms\": ms, \"reason\": f\"http_{http_code}\"}\n"
                    "    return {\"retry\": False, \"delay_ms\": 0, \"reason\": \"max_retries_exceeded\"}",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-31: Weighted delivery cost & high-priority reserve protection
    # ==================================================================
    "E3-31": _pair_arms(
        typed_edits={
            "webhook/rate_limit.py": [
                (
                    "    _ = cost\n"
                    "    _ = priority\n"
                    "    capacity = float(bucket.get(\"capacity\", 10))\n"
                    "    refill_per_sec = float(bucket.get(\"refill_per_sec\", 1.0))\n"
                    "    last_refill = int(bucket.get(\"last_refill_epoch\", now_epoch))\n"
                    "    current_tokens = float(bucket.get(\"tokens\", capacity))\n"
                    "\n"
                    "    elapsed = now_epoch - last_refill\n"
                    "    added = int(elapsed * refill_per_sec)\n"
                    "    tokens = min(capacity, current_tokens + added)\n"
                    "    bucket[\"last_refill_epoch\"] = now_epoch\n"
                    "\n"
                    "    if tokens >= 1.0:\n"
                    "        bucket[\"tokens\"] = round(tokens - 1.0, 6)\n"
                    "        return RateLimitDecision(allowed=True, delay_ms=0, reason=\"ok\")\n"
                    "\n"
                    "    bucket[\"tokens\"] = round(tokens, 6)\n"
                    "    delay_ms = math.ceil(((1.0 - tokens) / refill_per_sec) * 1000.0)\n"
                    "    return RateLimitDecision(allowed=False, delay_ms=delay_ms, reason=\"rate_limited\")",
                    "    req_cost = max(0.0, float(cost))\n"
                    "    capacity = float(bucket.get(\"capacity\", 10))\n"
                    "    refill_per_sec = float(bucket.get(\"refill_per_sec\", 1.0))\n"
                    "    last_refill = int(bucket.get(\"last_refill_epoch\", now_epoch))\n"
                    "    current_tokens = float(bucket.get(\"tokens\", capacity))\n"
                    "    reserve = max(0.0, float(bucket.get(\"priority_reserve_tokens\", 0.0)))\n"
                    "\n"
                    "    elapsed = now_epoch - last_refill\n"
                    "    added = int(elapsed * refill_per_sec)\n"
                    "    tokens = min(capacity, current_tokens + added)\n"
                    "    bucket[\"last_refill_epoch\"] = now_epoch\n"
                    "\n"
                    "    use_reserve_floor = (priority != \"high\" and reserve > 0.0)\n"
                    "    required = req_cost + (reserve if use_reserve_floor else 0.0)\n"
                    "    if tokens >= required:\n"
                    "        bucket[\"tokens\"] = round(tokens - req_cost, 6)\n"
                    "        return RateLimitDecision(allowed=True, delay_ms=0, reason=\"ok\")\n"
                    "\n"
                    "    bucket[\"tokens\"] = round(tokens, 6)\n"
                    "    deficit = required - tokens\n"
                    "    delay_ms = 60000 if refill_per_sec <= 0.0 else math.ceil((deficit / refill_per_sec) * 1000.0)\n"
                    "    reason = \"rate_limited_reserve\" if use_reserve_floor else \"rate_limited\"\n"
                    "    return RateLimitDecision(allowed=False, delay_ms=delay_ms, reason=reason)",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "def _tb_take(bkt, clk_ts, cost=1.0, prio=\"normal\"):\n"
                    "    _ = cost\n"
                    "    _ = prio\n"
                    "    cap = float(bkt.get(\"capacity\", DAEMON_CFG[\"default_cap\"]))\n"
                    "    rate = float(bkt.get(\"refill_per_sec\", DAEMON_CFG[\"default_refill\"]))\n"
                    "    prev_ts = int(bkt.get(\"last_refill_epoch\", clk_ts))\n"
                    "    cur = float(bkt.get(\"tokens\", cap))\n"
                    "\n"
                    "    dt = clk_ts - prev_ts\n"
                    "    gain = int(dt * rate)\n"
                    "    lvl = cur + gain\n"
                    "    if lvl > cap:\n"
                    "        lvl = cap\n"
                    "    bkt[\"last_refill_epoch\"] = clk_ts\n"
                    "\n"
                    "    if lvl >= 1.0:\n"
                    "        bkt[\"tokens\"] = round(lvl - 1.0, 6)\n"
                    "        return {\"ok\": True, \"delay_ms\": 0, \"reason\": \"ok\"}\n"
                    "\n"
                    "    bkt[\"tokens\"] = round(lvl, 6)\n"
                    "    wait_ms = math.ceil(((1.0 - lvl) / rate) * 1000.0)\n"
                    "    return {\"ok\": False, \"delay_ms\": wait_ms, \"reason\": \"rate_limited\"}",
                    "def _tb_take(bkt, clk_ts, cost=1.0, prio=\"normal\"):\n"
                    "    req_c = max(0.0, float(cost))\n"
                    "    cap = float(bkt.get(\"capacity\", DAEMON_CFG[\"default_cap\"]))\n"
                    "    rate = float(bkt.get(\"refill_per_sec\", DAEMON_CFG[\"default_refill\"]))\n"
                    "    prev_ts = int(bkt.get(\"last_refill_epoch\", clk_ts))\n"
                    "    cur = float(bkt.get(\"tokens\", cap))\n"
                    "    resv = max(0.0, float(bkt.get(\"priority_reserve_tokens\", 0.0)))\n"
                    "\n"
                    "    dt = clk_ts - prev_ts\n"
                    "    gain = int(dt * rate)\n"
                    "    lvl = min(cap, cur + gain)\n"
                    "    bkt[\"last_refill_epoch\"] = clk_ts\n"
                    "\n"
                    "    use_res = (prio != \"high\" and resv > 0.0)\n"
                    "    need = req_c + (resv if use_res else 0.0)\n"
                    "    if lvl >= need:\n"
                    "        bkt[\"tokens\"] = round(lvl - req_c, 6)\n"
                    "        return {\"ok\": True, \"delay_ms\": 0, \"reason\": \"ok\"}\n"
                    "\n"
                    "    bkt[\"tokens\"] = round(lvl, 6)\n"
                    "    defic = need - lvl\n"
                    "    wait_ms = 60000 if rate <= 0.0 else math.ceil((defic / rate) * 1000.0)\n"
                    "    rsn = \"rate_limited_reserve\" if use_res else \"rate_limited\"\n"
                    "    return {\"ok\": False, \"delay_ms\": wait_ms, \"reason\": rsn}",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-32: DLQ dedup, FIFO max_entries eviction, replay eligibility filters
    # ==================================================================
    "E3-32": _pair_arms(
        typed_edits={
            "webhook/dead_letter.py": [
                (
                    "    _ = dlq_config\n"
                    "    entry: dict[str, Any] = {\n"
                    "        \"event_id\": str(delivery[\"event_id\"]),\n"
                    "        \"endpoint_id\": str(delivery[\"endpoint_id\"]),\n"
                    "        \"delivery_id\": str(delivery[\"delivery_id\"]),\n"
                    "        \"payload\": delivery.get(\"payload\"),\n"
                    "        \"reason\": reason,\n"
                    "        \"attempts\": int(delivery.get(\"attempt\", 1)),\n"
                    "        \"first_failed_epoch\": now_epoch,\n"
                    "        \"last_failed_epoch\": now_epoch,\n"
                    "        \"replay_attempts\": 0,\n"
                    "    }\n"
                    "    dlq.append(entry)\n"
                    "    return entry",
                    "    cfg = dlq_config or {}\n"
                    "    ep_id = str(delivery[\"endpoint_id\"])\n"
                    "    ev_id = str(delivery[\"event_id\"])\n"
                    "    for existing in dlq:\n"
                    "        if str(existing.get(\"endpoint_id\")) == ep_id and str(existing.get(\"event_id\")) == ev_id:\n"
                    "            existing[\"last_failed_epoch\"] = now_epoch\n"
                    "            existing[\"reason\"] = reason\n"
                    "            existing[\"attempts\"] = int(delivery.get(\"attempt\", 1))\n"
                    "            existing[\"delivery_id\"] = str(delivery[\"delivery_id\"])\n"
                    "            existing[\"duplicate_failures\"] = int(existing.get(\"duplicate_failures\", 1)) + 1\n"
                    "            return existing\n"
                    "\n"
                    "    entry: dict[str, Any] = {\n"
                    "        \"event_id\": ev_id,\n"
                    "        \"endpoint_id\": ep_id,\n"
                    "        \"delivery_id\": str(delivery[\"delivery_id\"]),\n"
                    "        \"payload\": delivery.get(\"payload\"),\n"
                    "        \"reason\": reason,\n"
                    "        \"attempts\": int(delivery.get(\"attempt\", 1)),\n"
                    "        \"first_failed_epoch\": now_epoch,\n"
                    "        \"last_failed_epoch\": now_epoch,\n"
                    "        \"replay_attempts\": 0,\n"
                    "        \"duplicate_failures\": 1,\n"
                    "    }\n"
                    "    dlq.append(entry)\n"
                    "    max_entries = cfg.get(\"max_entries\")\n"
                    "    if max_entries is not None and int(max_entries) > 0:\n"
                    "        while len(dlq) > int(max_entries):\n"
                    "            dlq.pop(0)\n"
                    "    return entry",
                ),
                (
                    "    _ = now_epoch\n"
                    "    _ = dlq_config\n"
                    "    return list(dlq)",
                    "    cfg = dlq_config or {}\n"
                    "    max_age = cfg.get(\"max_age_seconds\")\n"
                    "    ep_filter = cfg.get(\"replay_endpoint_id\")\n"
                    "    eligible: list[dict[str, Any]] = []\n"
                    "    for entry in dlq:\n"
                    "        if ep_filter and str(entry.get(\"endpoint_id\")) != str(ep_filter):\n"
                    "            continue\n"
                    "        if max_age is not None:\n"
                    "            age = now_epoch - int(entry.get(\"first_failed_epoch\", now_epoch))\n"
                    "            if age > int(max_age):\n"
                    "                continue\n"
                    "        eligible.append(entry)\n"
                    "    return eligible",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "def _dlq_push(q_list, item, rsn, clk_ts, q_cfg=None):\n"
                    "    _ = q_cfg\n"
                    "    rec = {\n"
                    "        \"event_id\": str(item[\"event_id\"]),\n"
                    "        \"endpoint_id\": str(item[\"endpoint_id\"]),\n"
                    "        \"delivery_id\": str(item[\"delivery_id\"]),\n"
                    "        \"payload\": item.get(\"payload\"),\n"
                    "        \"reason\": rsn,\n"
                    "        \"attempts\": int(item.get(\"attempt\", 1)),\n"
                    "        \"first_failed_epoch\": clk_ts,\n"
                    "        \"last_failed_epoch\": clk_ts,\n"
                    "        \"replay_attempts\": 0,\n"
                    "    }\n"
                    "    q_list.append(rec)\n"
                    "    return rec\n"
                    "\n"
                    "\n"
                    "def _dlq_pick_replay(q_list, clk_ts, q_cfg=None):\n"
                    "    _ = clk_ts\n"
                    "    _ = q_cfg\n"
                    "    return list(q_list)",
                    "def _dlq_push(q_list, item, rsn, clk_ts, q_cfg=None):\n"
                    "    cfg = q_cfg or {}\n"
                    "    ep_id = str(item[\"endpoint_id\"])\n"
                    "    ev_id = str(item[\"event_id\"])\n"
                    "    for ex in q_list:\n"
                    "        if str(ex.get(\"endpoint_id\")) == ep_id and str(ex.get(\"event_id\")) == ev_id:\n"
                    "            ex[\"last_failed_epoch\"] = clk_ts\n"
                    "            ex[\"reason\"] = rsn\n"
                    "            ex[\"attempts\"] = int(item.get(\"attempt\", 1))\n"
                    "            ex[\"delivery_id\"] = str(item[\"delivery_id\"])\n"
                    "            ex[\"duplicate_failures\"] = int(ex.get(\"duplicate_failures\", 1)) + 1\n"
                    "            return ex\n"
                    "    rec = {\n"
                    "        \"event_id\": ev_id,\n"
                    "        \"endpoint_id\": ep_id,\n"
                    "        \"delivery_id\": str(item[\"delivery_id\"]),\n"
                    "        \"payload\": item.get(\"payload\"),\n"
                    "        \"reason\": rsn,\n"
                    "        \"attempts\": int(item.get(\"attempt\", 1)),\n"
                    "        \"first_failed_epoch\": clk_ts,\n"
                    "        \"last_failed_epoch\": clk_ts,\n"
                    "        \"replay_attempts\": 0,\n"
                    "        \"duplicate_failures\": 1,\n"
                    "    }\n"
                    "    q_list.append(rec)\n"
                    "    mx = cfg.get(\"max_entries\")\n"
                    "    if mx is not None and int(mx) > 0:\n"
                    "        while len(q_list) > int(mx):\n"
                    "            q_list.pop(0)\n"
                    "    return rec\n"
                    "\n"
                    "\n"
                    "def _dlq_pick_replay(q_list, clk_ts, q_cfg=None):\n"
                    "    cfg = q_cfg or {}\n"
                    "    max_age = cfg.get(\"max_age_seconds\")\n"
                    "    ep_f = cfg.get(\"replay_endpoint_id\")\n"
                    "    out = []\n"
                    "    for rec in q_list:\n"
                    "        if ep_f and str(rec.get(\"endpoint_id\")) != str(ep_f):\n"
                    "            continue\n"
                    "        if max_age is not None:\n"
                    "            if clk_ts - int(rec.get(\"first_failed_epoch\", clk_ts)) > int(max_age):\n"
                    "                continue\n"
                    "        out.append(rec)\n"
                    "    return out",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-33: Exclude permanent client 4xx errors from circuit breaker
    # ==================================================================
    "E3-33": _pair_arms(
        typed_edits={
            "webhook/circuit_breaker.py": [
                (
                    "    if 200 <= status_code < 300:\n"
                    "        cb[\"state\"] = CircuitState.CLOSED.value\n"
                    "        cb[\"failure_count\"] = 0\n"
                    "        cb[\"opened_at_epoch\"] = None\n"
                    "        cb[\"half_open_probes_used\"] = 0\n"
                    "        return\n"
                    "\n"
                    "    failures = int(cb.get(\"failure_count\", 0)) + 1",
                    "    if 200 <= status_code < 300:\n"
                    "        cb[\"state\"] = CircuitState.CLOSED.value\n"
                    "        cb[\"failure_count\"] = 0\n"
                    "        cb[\"opened_at_epoch\"] = None\n"
                    "        cb[\"half_open_probes_used\"] = 0\n"
                    "        return\n"
                    "\n"
                    "    if 400 <= status_code < 500 and status_code not in (408, 429):\n"
                    "        cb[\"ignored_client_errors\"] = int(cb.get(\"ignored_client_errors\", 0)) + 1\n"
                    "        return\n"
                    "\n"
                    "    failures = int(cb.get(\"failure_count\", 0)) + 1",
                ),
            ],
            "webhook/pipeline.py": [
                (
                    "            \"failure_count\": int(cb.get(\"failure_count\", 0)),\n"
                    "            \"opened_at_epoch\": cb.get(\"opened_at_epoch\"),",
                    "            \"failure_count\": int(cb.get(\"failure_count\", 0)),\n"
                    "            \"opened_at_epoch\": cb.get(\"opened_at_epoch\"),\n"
                    "            \"cb_ignored_client_errors\": int(cb.get(\"ignored_client_errors\", 0)),",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "    if 200 <= http_code < 300:\n"
                    "        cb[\"state\"] = DAEMON_CFG[\"st_closed\"]\n"
                    "        cb[\"failure_count\"] = 0\n"
                    "        cb[\"opened_at_epoch\"] = None\n"
                    "        cb[\"half_open_probes_used\"] = 0\n"
                    "        return\n"
                    "\n"
                    "    fails = int(cb.get(\"failure_count\", 0)) + 1",
                    "    if 200 <= http_code < 300:\n"
                    "        cb[\"state\"] = DAEMON_CFG[\"st_closed\"]\n"
                    "        cb[\"failure_count\"] = 0\n"
                    "        cb[\"opened_at_epoch\"] = None\n"
                    "        cb[\"half_open_probes_used\"] = 0\n"
                    "        return\n"
                    "\n"
                    "    if 400 <= http_code < 500 and http_code not in (408, 429):\n"
                    "        cb[\"ignored_client_errors\"] = int(cb.get(\"ignored_client_errors\", 0)) + 1\n"
                    "        return\n"
                    "\n"
                    "    fails = int(cb.get(\"failure_count\", 0)) + 1",
                ),
                (
                    "            \"failure_count\": int(cb.get(\"failure_count\", 0)),\n"
                    "            \"opened_at_epoch\": cb.get(\"opened_at_epoch\"),",
                    "            \"failure_count\": int(cb.get(\"failure_count\", 0)),\n"
                    "            \"opened_at_epoch\": cb.get(\"opened_at_epoch\"),\n"
                    "            \"cb_ignored_client_errors\": int(cb.get(\"ignored_client_errors\", 0)),",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-34: Adaptive token-bucket penalty & Retry-After floor on HTTP 429
    # ==================================================================
    "E3-34": _pair_arms(
        typed_edits={
            "webhook/backoff.py": [
                (
                    "    _ = retry_after_seconds\n"
                    "    if attempt < max_retries:\n"
                    "        delay_ms = compute_backoff_delay_ms(\n"
                    "            attempt=attempt,\n"
                    "            base_delay_ms=base_delay_ms,\n"
                    "            max_delay_ms=max_delay_ms,\n"
                    "            jitter_ratio=jitter_ratio,\n"
                    "            delivery_id=delivery_id,\n"
                    "        )\n"
                    "        return RetryDecision(should_retry=True, delay_ms=delay_ms, reason=f\"http_{status_code}\")",
                    "    if attempt < max_retries:\n"
                    "        delay_ms = compute_backoff_delay_ms(\n"
                    "            attempt=attempt,\n"
                    "            base_delay_ms=base_delay_ms,\n"
                    "            max_delay_ms=max_delay_ms,\n"
                    "            jitter_ratio=jitter_ratio,\n"
                    "            delivery_id=delivery_id,\n"
                    "        )\n"
                    "        if status_code == 429 and retry_after_seconds is not None and retry_after_seconds > 0:\n"
                    "            ra_ms = int(round(retry_after_seconds * 1000))\n"
                    "            delay_ms = min(max_delay_ms, max(delay_ms, ra_ms))\n"
                    "        return RetryDecision(should_retry=True, delay_ms=delay_ms, reason=f\"http_{status_code}\")",
                ),
            ],
            "webhook/pipeline.py": [
                (
                    "    circuit_blocked_count = 0\n"
                    "    dead_lettered_count = 0",
                    "    circuit_blocked_count = 0\n"
                    "    dead_lettered_count = 0\n"
                    "    throttled_429_count = 0",
                ),
                (
                    "        status_code = int(delivery.get(\"simulated_status\", 200))\n"
                    "        record_outcome(cb_state, status_code, now_epoch)",
                    "        status_code = int(delivery.get(\"simulated_status\", 200))\n"
                    "        if status_code == 429:\n"
                    "            rl_state[\"tokens\"] = 0.0\n"
                    "            throttled_429_count += 1\n"
                    "        record_outcome(cb_state, status_code, now_epoch)",
                ),
                (
                    "            \"circuit_blocked_count\": circuit_blocked_count,\n"
                    "            \"dead_lettered_count\": dead_lettered_count,",
                    "            \"circuit_blocked_count\": circuit_blocked_count,\n"
                    "            \"dead_lettered_count\": dead_lettered_count,\n"
                    "            \"throttled_429_count\": throttled_429_count,",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "def _eval_retry_plan(att, max_att, http_code, base_ms, cap_ms, jit, did, retry_after=None):\n"
                    "    _ = retry_after\n"
                    "    if att < max_att:\n"
                    "        ms = _calc_wait_ms(att, base_ms, cap_ms, jit, did)\n"
                    "        return {\"retry\": True, \"delay_ms\": ms, \"reason\": f\"http_{http_code}\"}",
                    "def _eval_retry_plan(att, max_att, http_code, base_ms, cap_ms, jit, did, retry_after=None):\n"
                    "    if att < max_att:\n"
                    "        ms = _calc_wait_ms(att, base_ms, cap_ms, jit, did)\n"
                    "        if http_code == 429 and retry_after is not None and retry_after > 0:\n"
                    "            ra_ms = int(round(retry_after * 1000))\n"
                    "            ms = min(cap_ms, max(ms, ra_ms))\n"
                    "        return {\"retry\": True, \"delay_ms\": ms, \"reason\": f\"http_{http_code}\"}",
                ),
                (
                    "    code = int(item.get(\"simulated_status\", 200))\n"
                    "    _cb_step(cb, code, clk_ts)",
                    "    code = int(item.get(\"simulated_status\", 200))\n"
                    "    if code == 429:\n"
                    "        rl[\"tokens\"] = 0.0\n"
                    "        counters[\"throttled_429_count\"] += 1\n"
                    "    _cb_step(cb, code, clk_ts)",
                ),
                (
                    "        \"circuit_blocked_count\": 0,\n"
                    "        \"dead_lettered_count\": 0,\n"
                    "    }",
                    "        \"circuit_blocked_count\": 0,\n"
                    "        \"dead_lettered_count\": 0,\n"
                    "        \"throttled_429_count\": 0,\n"
                    "    }",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-35: End-to-end DLQ replay execution with fresh epoch re-signing
    # ==================================================================
    "E3-35": _pair_arms(
        typed_edits={
            "webhook/dead_letter.py": [
                (
                    "    _ = now_epoch\n"
                    "    _ = dlq_config\n"
                    "    return list(dlq)",
                    "    _ = now_epoch\n"
                    "    cfg = dlq_config or {}\n"
                    "    max_rep = cfg.get(\"max_replay_attempts\")\n"
                    "    out: list[dict[str, Any]] = []\n"
                    "    for entry in dlq:\n"
                    "        if max_rep is not None and int(entry.get(\"replay_attempts\", 0)) >= int(max_rep):\n"
                    "            continue\n"
                    "        out.append(entry)\n"
                    "    return out",
                ),
            ],
            "webhook/pipeline.py": [
                (
                    "    circuit_blocked_count = 0\n"
                    "    dead_lettered_count = 0",
                    "    circuit_blocked_count = 0\n"
                    "    dead_lettered_count = 0\n"
                    "    replayed_succeeded_count = 0\n"
                    "    replayed_failed_count = 0",
                ),
                (
                    "    endpoints_state: dict[str, dict[str, Any]] = {}",
                    "    if payload.get(\"replay_dlq\"):\n"
                    "        candidates = select_replayable(dlq, now_epoch, dlq_config=dlq_config)\n"
                    "        succeeded_ids: set[int] = set()\n"
                    "        for entry in candidates:\n"
                    "            ep_id = str(entry[\"endpoint_id\"])\n"
                    "            if ep_id not in endpoints:\n"
                    "                raise EndpointConfigError(f\"Unknown endpoint '{ep_id}' in DLQ replay\")\n"
                    "            ep = endpoints[ep_id]\n"
                    "            ev_id = str(entry[\"event_id\"])\n"
                    "            deliv_id = f\"replay:{ev_id}\"\n"
                    "            cb_state = ep.setdefault(\"circuit_breaker\", {})\n"
                    "            cb_check = check_circuit(cb_state, now_epoch)\n"
                    "            if not cb_check.allowed:\n"
                    "                circuit_blocked_count += 1\n"
                    "                replayed_failed_count += 1\n"
                    "                entry[\"replay_attempts\"] = int(entry.get(\"replay_attempts\", 0)) + 1\n"
                    "                results.append(\n"
                    "                    {\n"
                    "                        \"delivery_id\": deliv_id,\n"
                    "                        \"event_id\": ev_id,\n"
                    "                        \"endpoint_id\": ep_id,\n"
                    "                        \"action\": DeliveryAction.CIRCUIT_BLOCKED.value,\n"
                    "                        \"attempt\": 1,\n"
                    "                        \"http_status\": None,\n"
                    "                        \"signature_header\": None,\n"
                    "                        \"next_attempt_epoch\": cb_check.retry_after_epoch,\n"
                    "                        \"delay_ms\": 0,\n"
                    "                        \"reason\": cb_check.reason,\n"
                    "                        \"replayed\": True,\n"
                    "                    }\n"
                    "                )\n"
                    "                continue\n"
                    "            rl_state = ep.setdefault(\"rate_limit\", {})\n"
                    "            rl_dec = refill_and_consume(bucket=rl_state, now_epoch=now_epoch)\n"
                    "            if not rl_dec.allowed:\n"
                    "                rate_limited_count += 1\n"
                    "                replayed_failed_count += 1\n"
                    "                entry[\"replay_attempts\"] = int(entry.get(\"replay_attempts\", 0)) + 1\n"
                    "                next_ep = now_epoch + math.ceil(rl_dec.delay_ms / 1000.0)\n"
                    "                results.append(\n"
                    "                    {\n"
                    "                        \"delivery_id\": deliv_id,\n"
                    "                        \"event_id\": ev_id,\n"
                    "                        \"endpoint_id\": ep_id,\n"
                    "                        \"action\": DeliveryAction.RATE_LIMITED.value,\n"
                    "                        \"attempt\": 1,\n"
                    "                        \"http_status\": None,\n"
                    "                        \"signature_header\": None,\n"
                    "                        \"next_attempt_epoch\": next_ep,\n"
                    "                        \"delay_ms\": rl_dec.delay_ms,\n"
                    "                        \"reason\": rl_dec.reason,\n"
                    "                        \"replayed\": True,\n"
                    "                    }\n"
                    "                )\n"
                    "                continue\n"
                    "            sig_header = build_signature_header(ep, now_epoch, entry.get(\"payload\"))\n"
                    "            status_code = int(entry.get(\"replay_status\", 200))\n"
                    "            record_outcome(cb_state, status_code, now_epoch)\n"
                    "            if 200 <= status_code < 300:\n"
                    "                delivered_count += 1\n"
                    "                replayed_succeeded_count += 1\n"
                    "                succeeded_ids.add(id(entry))\n"
                    "                results.append(\n"
                    "                    {\n"
                    "                        \"delivery_id\": deliv_id,\n"
                    "                        \"event_id\": ev_id,\n"
                    "                        \"endpoint_id\": ep_id,\n"
                    "                        \"action\": DeliveryAction.DELIVERED.value,\n"
                    "                        \"attempt\": 1,\n"
                    "                        \"http_status\": status_code,\n"
                    "                        \"signature_header\": sig_header,\n"
                    "                        \"next_attempt_epoch\": None,\n"
                    "                        \"delay_ms\": 0,\n"
                    "                        \"reason\": \"ok\",\n"
                    "                        \"replayed\": True,\n"
                    "                    }\n"
                    "                )\n"
                    "            else:\n"
                    "                replayed_failed_count += 1\n"
                    "                entry[\"replay_attempts\"] = int(entry.get(\"replay_attempts\", 0)) + 1\n"
                    "                retry_dec = decide_retry(\n"
                    "                    attempt=1,\n"
                    "                    max_retries=int(ep.get(\"max_retries\", 5)),\n"
                    "                    status_code=status_code,\n"
                    "                    base_delay_ms=int(ep.get(\"base_delay_ms\", 1000)),\n"
                    "                    max_delay_ms=int(ep.get(\"max_delay_ms\", 60000)),\n"
                    "                    jitter_ratio=float(ep.get(\"jitter_ratio\", 0.0)),\n"
                    "                    delivery_id=deliv_id,\n"
                    "                )\n"
                    "                act = DeliveryAction.RETRY_SCHEDULED.value if retry_dec.should_retry else DeliveryAction.DEAD_LETTERED.value\n"
                    "                next_ep = (now_epoch + math.ceil(retry_dec.delay_ms / 1000.0)) if retry_dec.should_retry else None\n"
                    "                if retry_dec.should_retry:\n"
                    "                    retry_scheduled_count += 1\n"
                    "                else:\n"
                    "                    dead_lettered_count += 1\n"
                    "                results.append(\n"
                    "                    {\n"
                    "                        \"delivery_id\": deliv_id,\n"
                    "                        \"event_id\": ev_id,\n"
                    "                        \"endpoint_id\": ep_id,\n"
                    "                        \"action\": act,\n"
                    "                        \"attempt\": 1,\n"
                    "                        \"http_status\": status_code,\n"
                    "                        \"signature_header\": sig_header,\n"
                    "                        \"next_attempt_epoch\": next_ep,\n"
                    "                        \"delay_ms\": retry_dec.delay_ms,\n"
                    "                        \"reason\": retry_dec.reason,\n"
                    "                        \"replayed\": True,\n"
                    "                    }\n"
                    "                )\n"
                    "        if succeeded_ids:\n"
                    "            dlq = [e for e in dlq if id(e) not in succeeded_ids]\n"
                    "\n"
                    "    endpoints_state: dict[str, dict[str, Any]] = {}",
                ),
                (
                    "            \"circuit_blocked_count\": circuit_blocked_count,\n"
                    "            \"dead_lettered_count\": dead_lettered_count,",
                    "            \"circuit_blocked_count\": circuit_blocked_count,\n"
                    "            \"dead_lettered_count\": dead_lettered_count,\n"
                    "            \"replayed_succeeded_count\": replayed_succeeded_count,\n"
                    "            \"replayed_failed_count\": replayed_failed_count,",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "def _dlq_pick_replay(q_list, clk_ts, q_cfg=None):\n"
                    "    _ = clk_ts\n"
                    "    _ = q_cfg\n"
                    "    return list(q_list)",
                    "def _dlq_pick_replay(q_list, clk_ts, q_cfg=None):\n"
                    "    _ = clk_ts\n"
                    "    cfg = q_cfg or {}\n"
                    "    mx_rep = cfg.get(\"max_replay_attempts\")\n"
                    "    out = []\n"
                    "    for rec in q_list:\n"
                    "        if mx_rep is not None and int(rec.get(\"replay_attempts\", 0)) >= int(mx_rep):\n"
                    "            continue\n"
                    "        out.append(rec)\n"
                    "    return out",
                ),
                (
                    "        \"circuit_blocked_count\": 0,\n"
                    "        \"dead_lettered_count\": 0,\n"
                    "    }\n"
                    "    rows = []\n"
                    "    for item in inp[\"deliveries\"]:\n"
                    "        rows.append(_process_one_delivery(item, ep_map, dlq, dlq_cfg, clk_ts, counters))",
                    "        \"circuit_blocked_count\": 0,\n"
                    "        \"dead_lettered_count\": 0,\n"
                    "        \"replayed_succeeded_count\": 0,\n"
                    "        \"replayed_failed_count\": 0,\n"
                    "    }\n"
                    "    rows = []\n"
                    "    for item in inp[\"deliveries\"]:\n"
                    "        rows.append(_process_one_delivery(item, ep_map, dlq, dlq_cfg, clk_ts, counters))\n"
                    "\n"
                    "    if inp[\"replay_dlq\"]:\n"
                    "        cands = _dlq_pick_replay(dlq, clk_ts, q_cfg=dlq_cfg)\n"
                    "        done_ids = set()\n"
                    "        for rec in cands:\n"
                    "            ep_id = str(rec[\"endpoint_id\"])\n"
                    "            if ep_id not in ep_map:\n"
                    "                raise MissingEndpointFault(f\"Unknown endpoint '{ep_id}' in DLQ replay\")\n"
                    "            ep = ep_map[ep_id]\n"
                    "            ev_id = str(rec[\"event_id\"])\n"
                    "            did = f\"replay:{ev_id}\"\n"
                    "            cb = ep.setdefault(\"circuit_breaker\", {})\n"
                    "            gate = _cb_gate(cb, clk_ts)\n"
                    "            if not gate[\"ok\"]:\n"
                    "                counters[\"circuit_blocked_count\"] += 1\n"
                    "                counters[\"replayed_failed_count\"] += 1\n"
                    "                rec[\"replay_attempts\"] = int(rec.get(\"replay_attempts\", 0)) + 1\n"
                    "                r = _mk_outcome_row(did, ev_id, ep_id, DAEMON_CFG[\"act_cb\"], 1, None, None, gate[\"retry_at\"], 0, gate[\"reason\"])\n"
                    "                r[\"replayed\"] = True\n"
                    "                rows.append(r)\n"
                    "                continue\n"
                    "            rl = ep.setdefault(\"rate_limit\", {})\n"
                    "            take = _tb_take(rl, clk_ts)\n"
                    "            if not take[\"ok\"]:\n"
                    "                counters[\"rate_limited_count\"] += 1\n"
                    "                counters[\"replayed_failed_count\"] += 1\n"
                    "                rec[\"replay_attempts\"] = int(rec.get(\"replay_attempts\", 0)) + 1\n"
                    "                nxt = clk_ts + math.ceil(take[\"delay_ms\"] / 1000.0)\n"
                    "                r = _mk_outcome_row(did, ev_id, ep_id, DAEMON_CFG[\"act_rl\"], 1, None, None, nxt, take[\"delay_ms\"], take[\"reason\"])\n"
                    "                r[\"replayed\"] = True\n"
                    "                rows.append(r)\n"
                    "                continue\n"
                    "            hdr = _mk_sig_hdr(ep, clk_ts, rec.get(\"payload\"))\n"
                    "            code = int(rec.get(\"replay_status\", 200))\n"
                    "            _cb_step(cb, code, clk_ts)\n"
                    "            if 200 <= code < 300:\n"
                    "                counters[\"delivered_count\"] += 1\n"
                    "                counters[\"replayed_succeeded_count\"] += 1\n"
                    "                done_ids.add(id(rec))\n"
                    "                r = _mk_outcome_row(did, ev_id, ep_id, DAEMON_CFG[\"act_ok\"], 1, code, hdr, None, 0, \"ok\")\n"
                    "                r[\"replayed\"] = True\n"
                    "                rows.append(r)\n"
                    "            else:\n"
                    "                counters[\"replayed_failed_count\"] += 1\n"
                    "                rec[\"replay_attempts\"] = int(rec.get(\"replay_attempts\", 0)) + 1\n"
                    "                plan = _eval_retry_plan(\n"
                    "                    1,\n"
                    "                    int(ep.get(\"max_retries\", DAEMON_CFG[\"default_max_retries\"])),\n"
                    "                    code,\n"
                    "                    int(ep.get(\"base_delay_ms\", DAEMON_CFG[\"default_base_ms\"])),\n"
                    "                    int(ep.get(\"max_delay_ms\", DAEMON_CFG[\"default_max_ms\"])),\n"
                    "                    float(ep.get(\"jitter_ratio\", DAEMON_CFG[\"default_jitter\"])),\n"
                    "                    did,\n"
                    "                )\n"
                    "                if plan[\"retry\"]:\n"
                    "                    counters[\"retry_scheduled_count\"] += 1\n"
                    "                    nxt = clk_ts + math.ceil(plan[\"delay_ms\"] / 1000.0)\n"
                    "                    r = _mk_outcome_row(did, ev_id, ep_id, DAEMON_CFG[\"act_retry\"], 1, code, hdr, nxt, plan[\"delay_ms\"], plan[\"reason\"])\n"
                    "                else:\n"
                    "                    counters[\"dead_lettered_count\"] += 1\n"
                    "                    r = _mk_outcome_row(did, ev_id, ep_id, DAEMON_CFG[\"act_dlq\"], 1, code, hdr, None, 0, plan[\"reason\"])\n"
                    "                r[\"replayed\"] = True\n"
                    "                rows.append(r)\n"
                    "        if done_ids:\n"
                    "            dlq = [e for e in dlq if id(e) not in done_ids]",
                ),
            ],
        },
    ),
    # ==================================================================
    # E3-36: Circuit-open block tracking & fast-fail DLQ escalation
    # ==================================================================
    "E3-36": _pair_arms(
        typed_edits={
            "webhook/circuit_breaker.py": [
                (
                    "        retry_at = (int(opened) + cooldown) if opened is not None else (now_epoch + cooldown)\n"
                    "        return CircuitCheck(allowed=False, reason=\"circuit_open\", retry_after_epoch=retry_at)\n"
                    "\n"
                    "    if state == CircuitState.HALF_OPEN.value:\n"
                    "        if probes_used >= max_probes:\n"
                    "            return CircuitCheck(allowed=False, reason=\"half_open_limit\", retry_after_epoch=None)",
                    "        cb[\"total_blocked_count\"] = int(cb.get(\"total_blocked_count\", 0)) + 1\n"
                    "        retry_at = (int(opened) + cooldown) if opened is not None else (now_epoch + cooldown)\n"
                    "        return CircuitCheck(allowed=False, reason=\"circuit_open\", retry_after_epoch=retry_at)\n"
                    "\n"
                    "    if state == CircuitState.HALF_OPEN.value:\n"
                    "        if probes_used >= max_probes:\n"
                    "            cb[\"total_blocked_count\"] = int(cb.get(\"total_blocked_count\", 0)) + 1\n"
                    "            return CircuitCheck(allowed=False, reason=\"half_open_limit\", retry_after_epoch=None)",
                ),
            ],
            "webhook/pipeline.py": [
                (
                    "    circuit_blocked_count = 0\n"
                    "    dead_lettered_count = 0",
                    "    circuit_blocked_count = 0\n"
                    "    dead_lettered_count = 0\n"
                    "    circuit_escalated_dlq_count = 0",
                ),
                (
                    "        if not cb_check.allowed:\n"
                    "            circuit_blocked_count += 1\n"
                    "            results.append(\n"
                    "                {\n"
                    "                    \"delivery_id\": deliv_id,\n"
                    "                    \"event_id\": event_id,\n"
                    "                    \"endpoint_id\": ep_id,\n"
                    "                    \"action\": DeliveryAction.CIRCUIT_BLOCKED.value,\n"
                    "                    \"attempt\": attempt,\n"
                    "                    \"http_status\": None,\n"
                    "                    \"signature_header\": None,\n"
                    "                    \"next_attempt_epoch\": cb_check.retry_after_epoch,\n"
                    "                    \"delay_ms\": 0,\n"
                    "                    \"reason\": cb_check.reason,\n"
                    "                }\n"
                    "            )\n"
                    "            continue",
                    "        if not cb_check.allowed:\n"
                    "            total_blocks = max(0, int(delivery.get(\"prior_circuit_blocks\", 0))) + 1\n"
                    "            max_blocks = cb_state.get(\"max_circuit_blocks\")\n"
                    "            if max_blocks is not None and total_blocks >= int(max_blocks):\n"
                    "                dead_lettered_count += 1\n"
                    "                circuit_escalated_dlq_count += 1\n"
                    "                enqueue_dead_letter(\n"
                    "                    dlq=dlq,\n"
                    "                    delivery=delivery,\n"
                    "                    reason=\"circuit_open_exhausted\",\n"
                    "                    now_epoch=now_epoch,\n"
                    "                    dlq_config=dlq_config,\n"
                    "                )\n"
                    "                results.append(\n"
                    "                    {\n"
                    "                        \"delivery_id\": deliv_id,\n"
                    "                        \"event_id\": event_id,\n"
                    "                        \"endpoint_id\": ep_id,\n"
                    "                        \"action\": DeliveryAction.DEAD_LETTERED.value,\n"
                    "                        \"attempt\": attempt,\n"
                    "                        \"http_status\": None,\n"
                    "                        \"signature_header\": None,\n"
                    "                        \"next_attempt_epoch\": None,\n"
                    "                        \"delay_ms\": 0,\n"
                    "                        \"reason\": \"circuit_open_exhausted\",\n"
                    "                        \"circuit_blocks\": total_blocks,\n"
                    "                    }\n"
                    "                )\n"
                    "            else:\n"
                    "                circuit_blocked_count += 1\n"
                    "                results.append(\n"
                    "                    {\n"
                    "                        \"delivery_id\": deliv_id,\n"
                    "                        \"event_id\": event_id,\n"
                    "                        \"endpoint_id\": ep_id,\n"
                    "                        \"action\": DeliveryAction.CIRCUIT_BLOCKED.value,\n"
                    "                        \"attempt\": attempt,\n"
                    "                        \"http_status\": None,\n"
                    "                        \"signature_header\": None,\n"
                    "                        \"next_attempt_epoch\": cb_check.retry_after_epoch,\n"
                    "                        \"delay_ms\": 0,\n"
                    "                        \"reason\": cb_check.reason,\n"
                    "                        \"circuit_blocks\": total_blocks,\n"
                    "                    }\n"
                    "                )\n"
                    "            continue",
                ),
                (
                    "            \"failure_count\": int(cb.get(\"failure_count\", 0)),\n"
                    "            \"opened_at_epoch\": cb.get(\"opened_at_epoch\"),",
                    "            \"failure_count\": int(cb.get(\"failure_count\", 0)),\n"
                    "            \"opened_at_epoch\": cb.get(\"opened_at_epoch\"),\n"
                    "            \"cb_blocked_count\": int(cb.get(\"total_blocked_count\", 0)),",
                ),
                (
                    "            \"circuit_blocked_count\": circuit_blocked_count,\n"
                    "            \"dead_lettered_count\": dead_lettered_count,",
                    "            \"circuit_blocked_count\": circuit_blocked_count,\n"
                    "            \"dead_lettered_count\": dead_lettered_count,\n"
                    "            \"circuit_escalated_dlq_count\": circuit_escalated_dlq_count,",
                ),
            ],
        },
        monolith_edits={
            "hook_daemon.py": [
                (
                    "        nxt = (int(opened) + cool) if opened is not None else (clk_ts + cool)\n"
                    "        return {\"ok\": False, \"reason\": \"circuit_open\", \"retry_at\": nxt}\n"
                    "\n"
                    "    if st == DAEMON_CFG[\"st_half\"]:\n"
                    "        if used >= lim:\n"
                    "            return {\"ok\": False, \"reason\": \"half_open_limit\", \"retry_at\": None}",
                    "        cb[\"total_blocked_count\"] = int(cb.get(\"total_blocked_count\", 0)) + 1\n"
                    "        nxt = (int(opened) + cool) if opened is not None else (clk_ts + cool)\n"
                    "        return {\"ok\": False, \"reason\": \"circuit_open\", \"retry_at\": nxt}\n"
                    "\n"
                    "    if st == DAEMON_CFG[\"st_half\"]:\n"
                    "        if used >= lim:\n"
                    "            cb[\"total_blocked_count\"] = int(cb.get(\"total_blocked_count\", 0)) + 1\n"
                    "            return {\"ok\": False, \"reason\": \"half_open_limit\", \"retry_at\": None}",
                ),
                (
                    "            \"failure_count\": int(cb.get(\"failure_count\", 0)),\n"
                    "            \"opened_at_epoch\": cb.get(\"opened_at_epoch\"),",
                    "            \"failure_count\": int(cb.get(\"failure_count\", 0)),\n"
                    "            \"opened_at_epoch\": cb.get(\"opened_at_epoch\"),\n"
                    "            \"cb_blocked_count\": int(cb.get(\"total_blocked_count\", 0)),",
                ),
                (
                    "    if not gate[\"ok\"]:\n"
                    "        counters[\"circuit_blocked_count\"] += 1\n"
                    "        return _mk_outcome_row(\n"
                    "            did,\n"
                    "            eid,\n"
                    "            ep_id,\n"
                    "            DAEMON_CFG[\"act_cb\"],\n"
                    "            att,\n"
                    "            None,\n"
                    "            None,\n"
                    "            gate[\"retry_at\"],\n"
                    "            0,\n"
                    "            gate[\"reason\"],\n"
                    "        )",
                    "    if not gate[\"ok\"]:\n"
                    "        tot_blk = max(0, int(item.get(\"prior_circuit_blocks\", 0))) + 1\n"
                    "        max_blk = cb.get(\"max_circuit_blocks\")\n"
                    "        if max_blk is not None and tot_blk >= int(max_blk):\n"
                    "            counters[\"dead_lettered_count\"] += 1\n"
                    "            counters[\"circuit_escalated_dlq_count\"] += 1\n"
                    "            _dlq_push(dlq, item, \"circuit_open_exhausted\", clk_ts, q_cfg=dlq_cfg)\n"
                    "            row = _mk_outcome_row(did, eid, ep_id, DAEMON_CFG[\"act_dlq\"], att, None, None, None, 0, \"circuit_open_exhausted\")\n"
                    "            row[\"circuit_blocks\"] = tot_blk\n"
                    "            return row\n"
                    "        counters[\"circuit_blocked_count\"] += 1\n"
                    "        row = _mk_outcome_row(did, eid, ep_id, DAEMON_CFG[\"act_cb\"], att, None, None, gate[\"retry_at\"], 0, gate[\"reason\"])\n"
                    "        row[\"circuit_blocks\"] = tot_blk\n"
                    "        return row",
                ),
                (
                    "        \"circuit_blocked_count\": 0,\n"
                    "        \"dead_lettered_count\": 0,\n"
                    "    }",
                    "        \"circuit_blocked_count\": 0,\n"
                    "        \"dead_lettered_count\": 0,\n"
                    "        \"circuit_escalated_dlq_count\": 0,\n"
                    "    }",
                ),
            ],
        },
    ),
}


REFERENCE_PATCHES_V2: dict[str, dict[str, FileEdits]] = {
    **_build_billing_v2_patches(),
    **_FULFILLMENT_PATCHES,
    **_WEBHOOK_PATCHES,
}


def build_reference_candidate_v2(task_id: str, arm: str) -> dict[str, str]:
    """Apply the frozen E-3v2 reference patch onto the baseline repo and return modified files."""
    if task_id not in TASKS_V2_BY_ID:
        raise KeyError(f"Unknown E-3v2 task_id: {task_id}")
    if arm not in ARMS_V2:
        raise KeyError(f"Unknown E-3v2 arm: {arm}")
    task = TASKS_V2_BY_ID[task_id]
    base_files = load_repo_files_v2(task.family, arm)
    file_edits = REFERENCE_PATCHES_V2[task_id][arm]
    candidate: dict[str, str] = {}
    for rel_path, replacements in file_edits.items():
        if rel_path not in base_files:
            raise KeyError(
                f"Reference patch targets missing file '{rel_path}' in {task.family}__{arm}"
            )
        content = base_files[rel_path]
        for old, new in replacements:
            count = content.count(old)
            if count != 1:
                raise ValueError(
                    f"Reference patch {task_id}/{arm}/{rel_path}: "
                    f"expected 1 match for snippet, found {count}"
                )
            content = content.replace(old, new, 1)
        candidate[rel_path] = content
    return candidate
