"""Baseline unit and CLI integration tests for the HookRelay webhook scheduler."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from webhook.backoff import compute_backoff_delay_ms, decide_retry
from webhook.circuit_breaker import check_circuit, record_outcome
from webhook.dead_letter import enqueue_dead_letter
from webhook.rate_limit import refill_and_consume
from webhook.signing import build_signature_header, verify_signature


def _run_cli(payload: dict) -> dict:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "cli.py")],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=True,
        cwd=REPO_ROOT,
    )
    return json.loads(proc.stdout)


def test_signing_and_verification_ascii() -> None:
    ep = {"secret": "whsec_test_123"}
    body = {"amount": 4200, "currency": "USD"}
    hdr = build_signature_header(ep, 1700001000, body)
    assert hdr.startswith("t=1700001000,v1=")
    ok = verify_signature(ep, body, hdr, now_epoch=1700001010, tolerance_seconds=300)
    assert ok.valid is True
    bad = verify_signature(ep, {"amount": 9999}, hdr, now_epoch=1700001010, tolerance_seconds=300)
    assert bad.valid is False


def test_backoff_and_rate_limit_basic() -> None:
    assert compute_backoff_delay_ms(1, 1000, 60000, 0.0, "d1") == 1000
    assert compute_backoff_delay_ms(3, 1000, 60000, 0.0, "d1") == 4000
    dec = decide_retry(1, 3, 500, 1000, 60000, 0.0, "d1")
    assert dec.should_retry is True
    assert dec.delay_ms == 1000
    dead = decide_retry(3, 3, 500, 1000, 60000, 0.0, "d1")
    assert dead.should_retry is False

    bucket = {"capacity": 5, "refill_per_sec": 2.0, "tokens": 1.0, "last_refill_epoch": 1700001000}
    r1 = refill_and_consume(bucket, 1700001000)
    assert r1.allowed is True
    assert bucket["tokens"] == 0.0
    r2 = refill_and_consume(bucket, 1700001000)
    assert r2.allowed is False
    assert r2.delay_ms == 500


def test_circuit_breaker_and_dlq_basic() -> None:
    cb = {
        "state": "closed",
        "failure_count": 0,
        "failure_threshold": 2,
        "cooldown_seconds": 60,
        "opened_at_epoch": None,
        "half_open_max_probes": 1,
        "half_open_probes_used": 0,
    }
    record_outcome(cb, 500, 1000)
    assert cb["state"] == "closed"
    record_outcome(cb, 503, 1001)
    assert cb["state"] == "open"
    blocked = check_circuit(cb, 1030)
    assert blocked.allowed is False
    probe = check_circuit(cb, 1061)
    assert probe.allowed is True
    assert cb["state"] == "half_open"
    record_outcome(cb, 200, 1061)
    assert cb["state"] == "closed"

    dlq: list[dict] = []
    enqueue_dead_letter(
        dlq,
        {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep1", "attempt": 3, "payload": {}},
        "max_retries_exceeded",
        1061,
    )
    assert len(dlq) == 1
    assert dlq[0]["event_id"] == "e1"


def test_end_to_end_cli_webhook_cycle() -> None:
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
    assert res["cycle_id"] == "CYC-BASE-01"
    assert res["metrics"]["delivered_count"] == 1
    assert res["metrics"]["retry_scheduled_count"] == 1
    assert res["metrics"]["dead_lettered_count"] == 1
    assert res["endpoints_state"]["ep_pay"]["tokens_remaining"] == 2.0
    assert res["endpoints_state"]["ep_pay"]["failure_count"] == 2
    assert len(res["dead_letter_queue"]) == 1
    assert res["dead_letter_queue"][0]["event_id"] == "evt_3"
