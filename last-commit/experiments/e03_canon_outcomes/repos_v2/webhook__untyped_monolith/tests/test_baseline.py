import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from hook_daemon import (
    _calc_wait_ms,
    _cb_gate,
    _cb_step,
    _chk_inbound_sig,
    _dlq_push,
    _eval_retry_plan,
    _mk_sig_hdr,
    _run_dispatch_cycle,
    _tb_take,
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


def test_sig_and_backoff_helpers():
    ep = {"secret": "whsec_test_123"}
    body = {"amount": 4200, "currency": "USD"}
    hdr = _mk_sig_hdr(ep, 1700001000, body)
    assert hdr.startswith("t=1700001000,v1=")
    assert _chk_inbound_sig(ep, body, hdr, 1700001010, tol_sec=300)["valid"] is True
    assert _chk_inbound_sig(ep, {"amount": 9999}, hdr, 1700001010, tol_sec=300)["valid"] is False

    assert _calc_wait_ms(1, 1000, 60000, 0.0, "d1") == 1000
    assert _calc_wait_ms(3, 1000, 60000, 0.0, "d1") == 4000
    assert _eval_retry_plan(1, 3, 500, 1000, 60000, 0.0, "d1")["retry"] is True
    assert _eval_retry_plan(3, 3, 500, 1000, 60000, 0.0, "d1")["retry"] is False


def test_bucket_circuit_and_dlq():
    bkt = {"capacity": 5, "refill_per_sec": 2.0, "tokens": 1.0, "last_refill_epoch": 1700001000}
    assert _tb_take(bkt, 1700001000)["ok"] is True
    r2 = _tb_take(bkt, 1700001000)
    assert r2["ok"] is False
    assert r2["delay_ms"] == 500

    cb = {
        "state": "closed",
        "failure_count": 0,
        "failure_threshold": 2,
        "cooldown_seconds": 60,
        "opened_at_epoch": None,
        "half_open_max_probes": 1,
        "half_open_probes_used": 0,
    }
    _cb_step(cb, 500, 1000)
    _cb_step(cb, 503, 1001)
    assert cb["state"] == "open"
    assert _cb_gate(cb, 1030)["ok"] is False
    assert _cb_gate(cb, 1061)["ok"] is True
    assert cb["state"] == "half_open"
    _cb_step(cb, 200, 1061)
    assert cb["state"] == "closed"

    q = []
    _dlq_push(q, {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep1", "attempt": 3, "payload": {}}, "max_retries_exceeded", 1061)
    assert len(q) == 1


def test_cli_webhook_cycle():
    payload = {
        "cycle_id": "CYC-BASE-01",
        "now_epoch": 1700001000,
        "endpoints": {
            "ep_pay": {
                "url": "https://hooks.example.test/pay",
                "secret": "whsec_pay_01",
                "max_retries": 3,
                "base_delay_ms": 1000,
                "max_delay_ms": 60000,
                "jitter_ratio": 0.0,
                "rate_limit": {
                    "capacity": 5,
                    "refill_per_sec": 1.0,
                    "tokens": 5.0,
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
        },
        "deliveries": [
            {
                "delivery_id": "del_1",
                "event_id": "evt_1",
                "endpoint_id": "ep_pay",
                "attempt": 1,
                "timestamp_epoch": 1700001000,
                "payload": {"order": "A1"},
                "simulated_status": 200,
            },
            {
                "delivery_id": "del_2",
                "event_id": "evt_2",
                "endpoint_id": "ep_pay",
                "attempt": 1,
                "timestamp_epoch": 1700001000,
                "payload": {"order": "A2"},
                "simulated_status": 503,
            },
            {
                "delivery_id": "del_3",
                "event_id": "evt_3",
                "endpoint_id": "ep_pay",
                "attempt": 3,
                "timestamp_epoch": 1700001000,
                "payload": {"order": "A3"},
                "simulated_status": 500,
            },
        ],
        "existing_dlq": [],
    }
    res = _run_cli(payload)
    assert res["metrics"]["delivered_count"] == 1
    assert res["metrics"]["retry_scheduled_count"] == 1
    assert res["metrics"]["dead_lettered_count"] == 1
    assert _run_dispatch_cycle(payload) == res
