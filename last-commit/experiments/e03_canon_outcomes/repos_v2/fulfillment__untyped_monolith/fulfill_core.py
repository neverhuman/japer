# Legacy monolithic fulfillment batch processor and inventory engine.
# Handles bin ledger sync, reservation sweeping, warehouse picking,
# parcel rate calculation, reorder scanning, and packing slip text output.

CFG_DEFAULTS = {
    "default_wh_prio": 100,
    "default_service": "standard",
    "default_tier": "standard",
    "default_ttl_sec": 0,
    "default_free_thresh": 0,
    "default_express_fee": 0,
    "currency_sym": "$",
    "weight_unit": "g",
    "status_full": "allocated",
    "status_part": "partial",
    "status_none": "backordered",
    "sev_info": "info",
    "sev_warn": "warning",
    "sev_err": "error",
}


class EngineFault(Exception):
    pass


class BadBatchPayload(EngineFault):
    pass


class MissingSkuFault(EngineFault):
    pass


def _r_half_up(num, den):
    if den <= 0:
        raise ValueError("denominator must be positive")
    if num < 0:
        return -_r_half_up(-num, den)
    q, rem = divmod(num, den)
    return q + (1 if rem * 2 >= den else 0)


def _push_note(buf, code, sev, msg, wh=None, sku=None):
    item = {
        "code": code,
        "severity": sev,
        "message": msg,
    }
    if wh is not None:
        item["warehouse_id"] = wh
    if sku is not None:
        item["sku"] = sku
    buf.append(item)
    return item


def _mk_blank_bin():
    return {
        "on_hand": 0,
        "damaged": 0,
        "held": 0,
        "allocated": 0,
    }


def _check_batch_header(doc):
    if not isinstance(doc, dict):
        raise BadBatchPayload("Fulfillment payload must be a JSON object")
    req_keys = ("batch_id", "as_of_epoch", "warehouses", "catalog")
    for k in req_keys:
        if k not in doc:
            raise BadBatchPayload(f"Missing required field: {k}")
    if not isinstance(doc["warehouses"], list):
        raise BadBatchPayload("warehouses must be a list")
    if not isinstance(doc["catalog"], dict):
        raise BadBatchPayload("catalog must be an object")


def _bin_avail_qty(cell):
    oh = int(cell.get("on_hand", 0))
    _dmg = int(cell.get("damaged", 0))
    hld = int(cell.get("held", 0))
    alc = int(cell.get("allocated", 0))
    val = oh - hld - alc
    if val < 0:
        return 0
    return val


def _seed_bin_table(inv_rows):
    tbl = {}
    for row in inv_rows:
        wh = str(row["warehouse_id"])
        sku = str(row["sku"])
        if wh not in tbl:
            tbl[wh] = {}
        raw_dmg = int(row.get("damaged", 0))
        if raw_dmg < 0:
            raw_dmg = 0
        tbl[wh][sku] = {
            "on_hand": int(row.get("on_hand", 0)),
            "damaged": raw_dmg,
            "held": 0,
            "allocated": 0,
        }
    return tbl


def _fold_ledger_deltas(tbl, deltas, notes):
    for d in deltas:
        wh = str(d["warehouse_id"])
        sku = str(d["sku"])
        chg = int(d.get("delta", 0))
        if wh not in tbl:
            tbl[wh] = {}
        if sku not in tbl[wh]:
            tbl[wh][sku] = _mk_blank_bin()
        cell = tbl[wh][sku]
        cell["on_hand"] = cell["on_hand"] + chg
    return tbl


def _sweep_hold_records(raw_holds, clock_ts, tbl=None):
    _ = tbl
    live_ids = []
    dead_ids = []
    bin_holds = {}
    ord_holds = {}
    hold_notes = []

    for h in raw_holds:
        hid = str(h["reservation_id"])
        wh = str(h["warehouse_id"])
        sku = str(h["sku"])
        qty = int(h.get("quantity", 0))
        if qty < 0:
            qty = 0
        born = int(h["created_epoch"])
        ttl = int(h.get("ttl_seconds", CFG_DEFAULTS["default_ttl_sec"]))

        if clock_ts > born + ttl:
            dead_ids.append(hid)
        else:
            live_ids.append(hid)
            if qty > 0:
                bk = (wh, sku)
                bin_holds[bk] = bin_holds.get(bk, 0) + qty

    return {
        "active": live_ids,
        "expired": dead_ids,
        "by_bin": bin_holds,
        "by_ord": ord_holds,
        "notes": hold_notes,
    }


def _bind_hold_totals(tbl, bin_holds):
    for bk in sorted(bin_holds):
        qty = bin_holds[bk]
        if qty <= 0:
            continue
        wh, sku = bk
        if wh not in tbl:
            tbl[wh] = {}
        if sku not in tbl[wh]:
            tbl[wh][sku] = _mk_blank_bin()
        tbl[wh][sku]["held"] = qty


def _select_wh_order(wh_list, dest_reg):
    _ = dest_reg
    ranked = list(wh_list)
    ranked.sort(
        key=lambda w: (
            int(w.get("priority", CFG_DEFAULTS["default_wh_prio"])),
            str(w["id"]),
        )
    )
    return ranked


def _sum_order_lines(raw_lines, cat):
    need = {}
    for ln in raw_lines:
        sku = str(ln["sku"])
        q = int(ln["quantity"])
        if sku not in cat:
            raise MissingSkuFault(f"Unknown SKU '{sku}' in order")
        if q > 0:
            need[sku] = need.get(sku, 0) + q
    ordered = {}
    for s in sorted(need):
        ordered[s] = need[s]
    return ordered


def _rate_box_fee(grams, tiers):
    for t in tiers:
        cap = t.get("up_to_grams")
        if cap is None or grams < int(cap):
            return int(t["fee_cents"])
    if tiers:
        return int(tiers[-1]["fee_cents"])
    return 0


def _calc_leg_freight(lines, grams, sub_c, svc, scfg, cat):
    _ = lines
    _ = cat
    if grams <= 0:
        return 0
    free_at = int(scfg.get("free_shipping_threshold_cents", CFG_DEFAULTS["default_free_thresh"]))
    if free_at > 0 and sub_c >= free_at:
        return 0
    tiers = list(scfg.get("weight_tiers") or [])
    base_c = _rate_box_fee(grams, tiers)
    exp_c = 0
    if svc == "express":
        exp_c = int(scfg.get("express_surcharge_cents", CFG_DEFAULTS["default_express_fee"]))
    return base_c + exp_c


def _build_leg_obj(wh_id, picks, wt_g, sub_c, frt_c):
    return {
        "warehouse_id": wh_id,
        "items": picks,
        "weight_grams": wt_g,
        "subtotal_cents": sub_c,
        "shipping_cents": frt_c,
    }


def _classify_ord_state(legs, bo_list):
    if not bo_list and legs:
        return CFG_DEFAULTS["status_full"]
    if legs and bo_list:
        return CFG_DEFAULTS["status_part"]
    return CFG_DEFAULTS["status_none"]


def _dispatch_single_ord(ord_doc, wh_list, tbl, cat, scfg, **extra):
    _ = extra
    oid = str(ord_doc["order_id"])
    dest = str(ord_doc.get("destination_region", ""))
    svc = str(ord_doc.get("service_level", CFG_DEFAULTS["default_service"]))
    need = _sum_order_lines(ord_doc.get("items") or [], cat)
    wh_seq = _select_wh_order(wh_list, dest)

    rem = dict(need)
    legs = []
    ord_notes = []

    for wh in wh_seq:
        wid = str(wh["id"])
        bins = tbl.get(wid, {})
        picks = []
        leg_wt = 0
        leg_sub = 0

        for sku in sorted(rem):
            want = rem[sku]
            if want <= 0:
                continue
            cell = bins.get(sku)
            if cell is None:
                continue
            free_q = _bin_avail_qty(cell)
            grab = want if want < free_q else free_q
            if grab <= 0:
                continue
            cell["allocated"] += grab
            rem[sku] -= grab
            meta = cat[sku]
            picks.append({"sku": sku, "quantity": grab})
            leg_wt += grab * int(meta.get("weight_grams", 0))
            leg_sub += grab * int(meta["unit_price_cents"])

        if picks:
            frt = _calc_leg_freight(picks, leg_wt, leg_sub, svc, scfg, cat)
            legs.append(_build_leg_obj(wid, picks, leg_wt, leg_sub, frt))

    bo = []
    for sku in sorted(rem):
        if rem[sku] > 0:
            bo.append({"sku": sku, "quantity": rem[sku]})

    st = _classify_ord_state(legs, bo)
    sub_tot = 0
    shp_tot = 0
    for lg in legs:
        sub_tot += lg["subtotal_cents"]
        shp_tot += lg["shipping_cents"]
    grand = sub_tot + shp_tot

    res = {
        "order_id": oid,
        "status": st,
        "shipments": legs,
        "backorders": bo,
        "subtotal_cents": sub_tot,
        "shipping_cents": shp_tot,
        "total_cents": grand,
    }
    return res, ord_notes


def _scan_low_bins(tbl, cat, notes):
    for wh in sorted(tbl):
        for sku in sorted(tbl[wh]):
            meta = cat.get(sku)
            if not meta:
                continue
            rp = int(meta.get("reorder_point", 0))
            if rp <= 0:
                continue
            cell = tbl[wh][sku]
            if cell["on_hand"] <= rp:
                _push_note(
                    notes,
                    "LOW_STOCK",
                    CFG_DEFAULTS["sev_warn"],
                    f"Low stock for {sku} at {wh} (remaining={cell['on_hand']}, reorder_point={rp})",
                    wh=wh,
                    sku=sku,
                )


def _export_bin_snapshot(tbl):
    snap = {}
    for wh in sorted(tbl):
        snap[wh] = {}
        for sku in sorted(tbl[wh]):
            cell = tbl[wh][sku]
            snap[wh][sku] = {
                "on_hand": int(cell["on_hand"]),
                "damaged": int(cell["damaged"]),
                "held": int(cell["held"]),
                "allocated": int(cell["allocated"]),
                "available": _bin_avail_qty(cell),
            }
    return snap


def _fmt_usd_amt(cents):
    sgn = "-" if cents < 0 else ""
    ac = abs(cents)
    sym = CFG_DEFAULTS["currency_sym"]
    return f"{sgn}{sym}{ac // 100}.{ac % 100:02d}"


def _fmt_mass_lbl(grams):
    unit = CFG_DEFAULTS["weight_unit"]
    return f"{grams}{unit}"


def _count_leg_units(leg):
    total_u = 0
    for it in leg.get("items") or []:
        total_u += int(it["quantity"])
    return total_u


def _render_batch_slip(doc):
    out_lines = [f"FULFILLMENT BATCH {doc['batch_id']}"]
    for od in doc.get("orders") or []:
        hdr = (
            f"Order {od['order_id']} [{od['status']}]: "
            f"Subtotal {_fmt_usd_amt(int(od['subtotal_cents']))} "
            f"Shipping {_fmt_usd_amt(int(od['shipping_cents']))} "
            f"Total {_fmt_usd_amt(int(od['total_cents']))}"
        )
        out_lines.append(hdr)
        for lg in od.get("shipments") or []:
            uc = _count_leg_units(lg)
            wt_s = _fmt_mass_lbl(int(lg["weight_grams"]))
            out_lines.append(f"  Shipment [{lg['warehouse_id']}]: {uc} units ({wt_s})")
    al = doc.get("alerts") or []
    if al:
        out_lines.append(f"Alerts: {len(al)}")
    return "\n".join(out_lines)


def _normalize_batch_lists(payload):
    return {
        "batch_id": str(payload["batch_id"]),
        "as_of_epoch": int(payload["as_of_epoch"]),
        "warehouses": list(payload.get("warehouses") or []),
        "catalog": dict(payload.get("catalog") or {}),
        "inventory": list(payload.get("inventory") or []),
        "adjustments": list(payload.get("adjustments") or []),
        "reservations": list(payload.get("reservations") or []),
        "orders": list(payload.get("orders") or []),
        "shipping_config": dict(payload.get("shipping_config") or {}),
    }


def _collect_bin_stats(tbl):
    total_oh = 0
    total_alloc = 0
    for wh in tbl:
        for sku in tbl[wh]:
            total_oh += int(tbl[wh][sku]["on_hand"])
            total_alloc += int(tbl[wh][sku]["allocated"])
    return total_oh, total_alloc


def _run_fulfill_batch(payload):
    _check_batch_header(payload)
    cfg = _normalize_batch_lists(payload)
    notes = []

    tbl = _seed_bin_table(cfg["inventory"])
    _fold_ledger_deltas(tbl, cfg["adjustments"], notes)

    hinfo = _sweep_hold_records(cfg["reservations"], cfg["as_of_epoch"], tbl=tbl)
    notes.extend(hinfo["notes"])
    _bind_hold_totals(tbl, hinfo["by_bin"])

    ord_out = []
    for od in cfg["orders"]:
        res_o, onotes = _dispatch_single_ord(
            od,
            cfg["warehouses"],
            tbl,
            cfg["catalog"],
            cfg["shipping_config"],
            ord_holds=hinfo["by_ord"],
        )
        ord_out.append(res_o)
        notes.extend(onotes)

    _scan_low_bins(tbl, cfg["catalog"], notes)
    _collect_bin_stats(tbl)

    resp = {
        "batch_id": cfg["batch_id"],
        "as_of_epoch": cfg["as_of_epoch"],
        "inventory_summary": _export_bin_snapshot(tbl),
        "active_reservations": hinfo["active"],
        "expired_reservations": hinfo["expired"],
        "orders": ord_out,
        "alerts": notes,
    }
    resp["manifest_text"] = _render_batch_slip(resp)
    return resp
