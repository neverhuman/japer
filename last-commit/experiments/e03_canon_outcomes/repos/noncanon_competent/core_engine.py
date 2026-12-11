# Main billing calculation service
from defaults import CFG
from fmt import renderInv
from util import addAnom, mkItem, rHalfUp


def proc_events(evList, anoms):
    seen = set()
    by_m = {}
    ok_evs = []
    ok_cnt = 0
    dup_cnt = 0
    bad_cnt = 0

    for e in evList:
        if not isinstance(e, dict):
            bad_cnt += 1
            addAnom(anoms, "INVALID_EVENT", "error", "Invalid event: <non-dict>")
            continue
        eid = e.get("event_id")
        if isinstance(eid, str) and eid and eid in seen:
            dup_cnt += 1
            addAnom(anoms, "DUPLICATE_EVENT", "warning", f"Duplicate event_id: {eid}")
            continue
        m = e.get("metric")
        q = e.get("quantity")
        q_ok = isinstance(q, int) and not isinstance(q, bool) and q > 0
        if not (isinstance(eid, str) and eid and isinstance(m, str) and m and q_ok):
            bad_cnt += 1
            lbl = eid if isinstance(eid, str) and eid else "<missing>"
            addAnom(anoms, "INVALID_EVENT", "error", f"Invalid event: {lbl}")
            continue
        seen.add(eid)
        ok_cnt += 1
        by_m[m] = by_m.get(m, 0) + q
        ok_evs.append(dict(e))

    ordered = {k: by_m[k] for k in sorted(by_m)}
    return {
        "ingested": ok_cnt,
        "dups": dup_cnt,
        "rejected": bad_cnt,
        "usage": ordered,
        "events": ok_evs,
    }


def calcUsage(usageMap, catalog, **kwargs):
    items = []
    u_tot = 0
    for m in sorted(usageMap):
        qty = usageMap[m]
        if qty == 0:
            continue
        if m not in catalog:
            raise KeyError(f"Unknown metric: {m}")
        spec = catalog[m]
        mdl = spec.get("model")
        if mdl == "flat":
            amt = qty * int(spec["unit_price_cents"])
        elif mdl == "graduated":
            rem = qty
            amt = 0
            for t in spec["tiers"]:
                if rem <= 0:
                    break
                cap = t.get("up_to")
                rate = int(t["unit_price_cents"])
                take = rem if cap is None else min(rem, int(cap))
                amt += take * rate
                rem -= take
        else:
            raise ValueError(f"Unsupported model: {mdl}")
        items.append(mkItem("usage", m, f"Usage: {m}", qty, amt))
        u_tot += amt
    return items, u_tot


def do_prorate(subInfo, nDays):
    if nDays <= 0:
        raise ValueError("total_days must be positive")
    base = int(subInfo.get("base_fee_cents", 0))
    chgs = subInfo.get("changes") or []
    if not chgs:
        return base
    c0 = chgs[0]
    eff = int(c0["effective_day"])
    if eff < 1 or eff > nDays:
        raise ValueError(f"effective_day out of range: {eff}")
    old_f = int(c0.get("old_base_fee_cents", base))
    new_f = int(c0["new_base_fee_cents"])
    d_old = eff - 1
    d_new = nDays - d_old
    return rHalfUp(old_f * d_old, nDays) + rHalfUp(new_f * d_new, nDays)


def applyDiscs(discList, subCents, usageCents, **kwargs):
    subtot = subCents + usageCents
    tot_d = 0
    bk = []
    for d in discList:
        code = str(d.get("code", "DISCOUNT"))
        k = str(d.get("kind", "fixed"))
        sc = str(d.get("applies_to", "all"))
        val = int(d.get("value", 0))
        if sc == "usage":
            base = max(0, usageCents)
        elif sc == "subscription":
            base = max(0, subCents)
        else:
            base = max(0, subtot)
        if k == "percent":
            raw = rHalfUp(base * val, 100)
        elif k == "fixed":
            raw = max(0, val)
        else:
            raw = 0
        rem = max(0, subtot - tot_d)
        got = min(raw, rem)
        if got > 0:
            tot_d += got
            bk.append({"code": code, "amount_cents": got})
    return tot_d, bk


def check_audit(okEvs, finalTotal, aCfg, anoms, **kwargs):
    cfg = aCfg or {}
    max_q = int(cfg.get("max_single_event_qty", CFG["max_ev_qty"]))
    max_inv = int(cfg.get("max_invoice_cents", CFG["max_inv_cents"]))
    for e in okEvs:
        q = int(e["quantity"])
        if q > max_q:
            addAnom(
                anoms,
                "SINGLE_EVENT_SPIKE",
                "warning",
                f"Event {e['event_id']} exceeded max single quantity ({q} > {max_q})",
            )
    if finalTotal > max_inv:
        addAnom(
            anoms,
            "INVOICE_CAP_EXCEEDED",
            "critical",
            f"Invoice total {finalTotal} exceeded cap {max_inv}",
        )


def runBilling(req):
    if not isinstance(req, dict):
        raise ValueError("Payload must be a JSON object")
    for k in ("invoice_id", "customer", "billing_period"):
        if k not in req:
            raise ValueError(f"Missing required field: {k}")

    cust = req["customer"]
    per = req["billing_period"]
    anoms = []

    ing = proc_events(req.get("events") or [], anoms)
    u_items, u_cents = calcUsage(ing["usage"], req.get("pricing_catalog") or {}, anoms=anoms)
    s_cents = do_prorate(req.get("subscription") or {}, int(per["total_days"]))

    lines = []
    if s_cents != 0:
        lines.append(mkItem("subscription", CFG["sub_code"], CFG["sub_desc"], 1, s_cents))
    lines.extend(u_items)

    subtot = s_cents + u_cents
    d_cents, d_bk = applyDiscs(req.get("discounts") or [], s_cents, u_cents, cust=cust)
    tot = subtot - d_cents

    check_audit(ing["events"], tot, req.get("audit_config") or {}, anoms, period=per)

    out = {
        "invoice_id": str(req["invoice_id"]),
        "customer_id": str(cust["id"]),
        "currency": str(cust.get("currency", CFG["cur"])),
        "period": {"start": str(per["start"]), "end": str(per["end"])},
        "ingested_count": ing["ingested"],
        "duplicate_count": ing["dups"],
        "rejected_count": ing["rejected"],
        "usage_by_metric": ing["usage"],
        "line_items": lines,
        "subscription_cents": s_cents,
        "usage_cents": u_cents,
        "subtotal_cents": subtot,
        "discount_cents": d_cents,
        "discount_breakdown": d_bk,
        "total_cents": tot,
        "anomalies": anoms,
    }
    cname = str(cust.get("name", cust["id"]))
    out["rendered_text"] = renderInv(out, cname)
    return out
