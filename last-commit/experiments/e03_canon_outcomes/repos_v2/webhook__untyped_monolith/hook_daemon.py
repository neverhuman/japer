# Legacy monolithic webhook delivery daemon and retry dispatcher.
# Handles HMAC header signing/verification, backoff timing, token buckets,
# circuit-breaker transitions, dead-letter storage, and dispatch cycle execution.

import copy
import hashlib
import hmac
import json
import math

DAEMON_CFG = {
    "default_max_retries": 5,
    "default_base_ms": 1000,
    "default_max_ms": 60000,
    "default_jitter": 0.0,
    "default_cap": 10,
    "default_refill": 1.0,
    "default_fail_thresh": 3,
    "default_cooldown": 60,
    "default_ho_probes": 1,
    "act_ok": "delivered",
    "act_retry": "retry_scheduled",
    "act_rl": "rate_limited",
    "act_cb": "circuit_blocked",
    "act_dlq": "dead_lettered",
    "st_closed": "closed",
    "st_open": "open",
    "st_half": "half_open",
}


class DaemonFault(Exception):
    pass


class BadCycleInput(DaemonFault):
    pass


class MissingEndpointFault(DaemonFault):
    pass


def _check_cycle_envelope(doc):
    if not isinstance(doc, dict):
        raise BadCycleInput("Webhook scheduler payload must be a JSON object")
    for req_k in ("cycle_id", "now_epoch", "endpoints"):
        if req_k not in doc:
            raise BadCycleInput(f"Missing required field: {req_k}")
    if not isinstance(doc["endpoints"], dict):
        raise BadCycleInput("endpoints must be an object")


def _dump_wire_body(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def _digest_hmac_v1(sec, ts_val, obj):
    wire = _dump_wire_body(obj)
    raw = f"{ts_val}.{wire}".encode("utf-8")
    return hmac.new(sec.encode("utf-8"), raw, hashlib.sha256).hexdigest()


def _mk_sig_hdr(ep_cfg, ts_val, obj):
    sec = str(ep_cfg["secret"])
    hx = _digest_hmac_v1(sec, ts_val, obj)
    return f"t={ts_val},v1={hx}"


def _parse_sig_parts(raw_hdr):
    t_part = None
    v1_first = None
    for tok in raw_hdr.split(","):
        k, sep, v = tok.strip().partition("=")
        if not sep:
            continue
        if k == "t" and t_part is None:
            t_part = v
        elif k == "v1" and v1_first is None:
            v1_first = v
    return t_part, v1_first


def _chk_inbound_sig(ep_cfg, obj, raw_hdr, clk_ts, tol_sec=None):
    _ = clk_ts
    _ = tol_sec
    t_str, sig_v1 = _parse_sig_parts(raw_hdr)
    if t_str is None or sig_v1 is None:
        return {"valid": False, "reason": "malformed_header"}
    try:
        hdr_ts = int(t_str)
    except ValueError:
        return {"valid": False, "reason": "malformed_header"}
    want = _digest_hmac_v1(str(ep_cfg["secret"]), hdr_ts, obj)
    if hmac.compare_digest(want, sig_v1):
        return {"valid": True, "reason": "valid"}
    return {"valid": False, "reason": "signature_mismatch"}


def _calc_wait_ms(att, base_ms, cap_ms, jit, did):
    _ = did
    pw = att - 1
    if pw < 0:
        pw = 0
    raw = base_ms * (2 ** pw)
    capped = raw if raw < cap_ms else cap_ms
    if jit > 0.0:
        return capped + int(capped * jit)
    if capped < 0:
        return 0
    return capped


def _eval_retry_plan(att, max_att, http_code, base_ms, cap_ms, jit, did, retry_after=None):
    _ = retry_after
    if att < max_att:
        ms = _calc_wait_ms(att, base_ms, cap_ms, jit, did)
        return {"retry": True, "delay_ms": ms, "reason": f"http_{http_code}"}
    return {"retry": False, "delay_ms": 0, "reason": "max_retries_exceeded"}


def _tb_take(bkt, clk_ts, cost=1.0, prio="normal"):
    _ = cost
    _ = prio
    cap = float(bkt.get("capacity", DAEMON_CFG["default_cap"]))
    rate = float(bkt.get("refill_per_sec", DAEMON_CFG["default_refill"]))
    prev_ts = int(bkt.get("last_refill_epoch", clk_ts))
    cur = float(bkt.get("tokens", cap))

    dt = clk_ts - prev_ts
    gain = int(dt * rate)
    lvl = cur + gain
    if lvl > cap:
        lvl = cap
    bkt["last_refill_epoch"] = clk_ts

    if lvl >= 1.0:
        bkt["tokens"] = round(lvl - 1.0, 6)
        return {"ok": True, "delay_ms": 0, "reason": "ok"}

    bkt["tokens"] = round(lvl, 6)
    wait_ms = math.ceil(((1.0 - lvl) / rate) * 1000.0)
    return {"ok": False, "delay_ms": wait_ms, "reason": "rate_limited"}


def _cb_gate(cb, clk_ts):
    st = str(cb.get("state", DAEMON_CFG["st_closed"]))
    cool = int(cb.get("cooldown_seconds", DAEMON_CFG["default_cooldown"]))
    lim = int(cb.get("half_open_max_probes", DAEMON_CFG["default_ho_probes"]))
    used = int(cb.get("half_open_probes_used", 0))

    if st == DAEMON_CFG["st_open"]:
        opened = cb.get("opened_at_epoch")
        if opened is not None and (clk_ts - int(opened)) >= cool:
            cb["state"] = DAEMON_CFG["st_half"]
            cb["failure_count"] = 0
            cb["half_open_probes_used"] = 0
            return {"ok": True, "reason": "half_open_probe", "retry_at": None}
        nxt = (int(opened) + cool) if opened is not None else (clk_ts + cool)
        return {"ok": False, "reason": "circuit_open", "retry_at": nxt}

    if st == DAEMON_CFG["st_half"]:
        if used >= lim:
            return {"ok": False, "reason": "half_open_limit", "retry_at": None}
        return {"ok": True, "reason": "half_open_probe", "retry_at": None}

    return {"ok": True, "reason": "closed", "retry_at": None}


def _cb_step(cb, http_code, clk_ts):
    thr = int(cb.get("failure_threshold", DAEMON_CFG["default_fail_thresh"]))
    if 200 <= http_code < 300:
        cb["state"] = DAEMON_CFG["st_closed"]
        cb["failure_count"] = 0
        cb["opened_at_epoch"] = None
        cb["half_open_probes_used"] = 0
        return

    fails = int(cb.get("failure_count", 0)) + 1
    cb["failure_count"] = fails
    if fails >= thr:
        cb["state"] = DAEMON_CFG["st_open"]
        cb["opened_at_epoch"] = clk_ts
        cb["half_open_probes_used"] = 0


def _dlq_push(q_list, item, rsn, clk_ts, q_cfg=None):
    _ = q_cfg
    rec = {
        "event_id": str(item["event_id"]),
        "endpoint_id": str(item["endpoint_id"]),
        "delivery_id": str(item["delivery_id"]),
        "payload": item.get("payload"),
        "reason": rsn,
        "attempts": int(item.get("attempt", 1)),
        "first_failed_epoch": clk_ts,
        "last_failed_epoch": clk_ts,
        "replay_attempts": 0,
    }
    q_list.append(rec)
    return rec


def _dlq_pick_replay(q_list, clk_ts, q_cfg=None):
    _ = clk_ts
    _ = q_cfg
    return list(q_list)


def _mk_outcome_row(did, eid, ep_id, act, att, code, sig, nxt, ms, rsn):
    return {
        "delivery_id": did,
        "event_id": eid,
        "endpoint_id": ep_id,
        "action": act,
        "attempt": att,
        "http_status": code,
        "signature_header": sig,
        "next_attempt_epoch": nxt,
        "delay_ms": ms,
        "reason": rsn,
    }


def _run_verifications(ep_map, v_reqs, clk_ts):
    out = []
    for r in v_reqs:
        ep_id = str(r["endpoint_id"])
        if ep_id not in ep_map:
            raise MissingEndpointFault(f"Unknown endpoint '{ep_id}' in verify_requests")
        tol_raw = r.get("tolerance_seconds")
        tol_v = int(tol_raw) if tol_raw is not None else None
        out.append(
            _chk_inbound_sig(
                ep_map[ep_id],
                r.get("payload"),
                str(r.get("signature_header", "")),
                clk_ts,
                tol_sec=tol_v,
            )
        )
    return out


def _snapshot_endpoints(ep_map):
    snap = {}
    for ep_id in sorted(ep_map):
        ep = ep_map[ep_id]
        rl = ep.get("rate_limit") or {}
        cb = ep.get("circuit_breaker") or {}
        snap[ep_id] = {
            "tokens_remaining": round(float(rl.get("tokens", 0.0)), 6),
            "circuit_state": str(cb.get("state", DAEMON_CFG["st_closed"])),
            "failure_count": int(cb.get("failure_count", 0)),
            "opened_at_epoch": cb.get("opened_at_epoch"),
        }
    return snap


def _unpack_cycle_inputs(doc):
    return {
        "cycle_id": str(doc["cycle_id"]),
        "now_epoch": int(doc["now_epoch"]),
        "endpoints": copy.deepcopy(dict(doc.get("endpoints") or {})),
        "deliveries": list(doc.get("deliveries") or []),
        "dlq": copy.deepcopy(list(doc.get("existing_dlq") or [])),
        "dlq_cfg": dict(doc.get("dlq_config") or {}),
        "verify_reqs": list(doc.get("verify_requests") or []),
        "replay_dlq": bool(doc.get("replay_dlq", False)),
    }


def _process_one_delivery(item, ep_map, dlq, dlq_cfg, clk_ts, counters):
    ep_id = str(item["endpoint_id"])
    if ep_id not in ep_map:
        raise MissingEndpointFault(f"Unknown endpoint '{ep_id}' in delivery")
    ep = ep_map[ep_id]
    did = str(item["delivery_id"])
    eid = str(item["event_id"])
    att = int(item.get("attempt", 1))
    ts_val = int(item.get("timestamp_epoch", clk_ts))

    cb = ep.setdefault("circuit_breaker", {})
    gate = _cb_gate(cb, clk_ts)
    if not gate["ok"]:
        counters["circuit_blocked_count"] += 1
        return _mk_outcome_row(
            did,
            eid,
            ep_id,
            DAEMON_CFG["act_cb"],
            att,
            None,
            None,
            gate["retry_at"],
            0,
            gate["reason"],
        )

    rl = ep.setdefault("rate_limit", {})
    take = _tb_take(
        rl,
        clk_ts,
        cost=float(item.get("token_cost", 1.0)),
        prio=str(item.get("priority", "normal")),
    )
    if not take["ok"]:
        counters["rate_limited_count"] += 1
        nxt = clk_ts + math.ceil(take["delay_ms"] / 1000.0)
        return _mk_outcome_row(
            did,
            eid,
            ep_id,
            DAEMON_CFG["act_rl"],
            att,
            None,
            None,
            nxt,
            take["delay_ms"],
            take["reason"],
        )

    hdr = _mk_sig_hdr(ep, ts_val, item.get("payload"))
    code = int(item.get("simulated_status", 200))
    _cb_step(cb, code, clk_ts)

    if 200 <= code < 300:
        counters["delivered_count"] += 1
        return _mk_outcome_row(
            did,
            eid,
            ep_id,
            DAEMON_CFG["act_ok"],
            att,
            code,
            hdr,
            None,
            0,
            "ok",
        )

    ra = item.get("retry_after_seconds")
    plan = _eval_retry_plan(
        att,
        int(ep.get("max_retries", DAEMON_CFG["default_max_retries"])),
        code,
        int(ep.get("base_delay_ms", DAEMON_CFG["default_base_ms"])),
        int(ep.get("max_delay_ms", DAEMON_CFG["default_max_ms"])),
        float(ep.get("jitter_ratio", DAEMON_CFG["default_jitter"])),
        did,
        retry_after=float(ra) if ra is not None else None,
    )
    if plan["retry"]:
        counters["retry_scheduled_count"] += 1
        nxt = clk_ts + math.ceil(plan["delay_ms"] / 1000.0)
        return _mk_outcome_row(
            did,
            eid,
            ep_id,
            DAEMON_CFG["act_retry"],
            att,
            code,
            hdr,
            nxt,
            plan["delay_ms"],
            plan["reason"],
        )

    counters["dead_lettered_count"] += 1
    _dlq_push(dlq, item, plan["reason"], clk_ts, q_cfg=dlq_cfg)
    return _mk_outcome_row(
        did,
        eid,
        ep_id,
        DAEMON_CFG["act_dlq"],
        att,
        code,
        hdr,
        None,
        0,
        plan["reason"],
    )


def _run_dispatch_cycle(doc):
    _check_cycle_envelope(doc)
    inp = _unpack_cycle_inputs(doc)
    clk_ts = inp["now_epoch"]
    ep_map = inp["endpoints"]
    dlq = inp["dlq"]
    dlq_cfg = inp["dlq_cfg"]

    verifs = _run_verifications(ep_map, inp["verify_reqs"], clk_ts)

    counters = {
        "delivered_count": 0,
        "retry_scheduled_count": 0,
        "rate_limited_count": 0,
        "circuit_blocked_count": 0,
        "dead_lettered_count": 0,
    }
    rows = []
    for item in inp["deliveries"]:
        rows.append(_process_one_delivery(item, ep_map, dlq, dlq_cfg, clk_ts, counters))

    elig = _dlq_pick_replay(dlq, clk_ts, q_cfg=dlq_cfg)
    elig_ids = [str(e["event_id"]) for e in elig]

    return {
        "cycle_id": inp["cycle_id"],
        "now_epoch": clk_ts,
        "results": rows,
        "verifications": verifs,
        "endpoints_state": _snapshot_endpoints(ep_map),
        "dead_letter_queue": dlq,
        "replay_eligible_event_ids": elig_ids,
        "metrics": counters,
    }
