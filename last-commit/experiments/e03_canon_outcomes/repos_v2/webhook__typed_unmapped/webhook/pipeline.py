"""Top-level webhook delivery scheduler orchestrating all five domain stages."""
from __future__ import annotations

import copy
import math
from typing import Any

from webhook.backoff import decide_retry
from webhook.circuit_breaker import check_circuit, record_outcome
from webhook.dead_letter import enqueue_dead_letter, select_replayable
from webhook.models import DeliveryAction, EndpointConfigError, ValidationError
from webhook.rate_limit import refill_and_consume
from webhook.signing import build_signature_header, verify_signature


def _validate_request(payload: dict[str, Any]) -> None:
    if not isinstance(payload, dict):
        raise ValidationError("Webhook scheduler payload must be a JSON object")
    for required in ("cycle_id", "now_epoch", "endpoints"):
        if required not in payload:
            raise ValidationError(f"Missing required field: {required}")


def process_delivery_cycle(payload: dict[str, Any]) -> dict[str, Any]:
    """Execute one deterministic webhook dispatch and verification cycle."""
    _validate_request(payload)

    cycle_id = str(payload["cycle_id"])
    now_epoch = int(payload["now_epoch"])
    endpoints: dict[str, dict[str, Any]] = copy.deepcopy(dict(payload.get("endpoints") or {}))
    deliveries = list(payload.get("deliveries") or [])
    dlq: list[dict[str, Any]] = copy.deepcopy(list(payload.get("existing_dlq") or []))
    dlq_config = dict(payload.get("dlq_config") or {})
    verify_requests = list(payload.get("verify_requests") or [])

    verifications: list[dict[str, Any]] = []
    for req in verify_requests:
        ep_id = str(req["endpoint_id"])
        if ep_id not in endpoints:
            raise EndpointConfigError(f"Unknown endpoint '{ep_id}' in verify_requests")
        tol_raw = req.get("tolerance_seconds")
        tol = int(tol_raw) if tol_raw is not None else None
        vres = verify_signature(
            endpoint=endpoints[ep_id],
            payload=req.get("payload"),
            signature_header=str(req.get("signature_header", "")),
            now_epoch=now_epoch,
            tolerance_seconds=tol,
        )
        verifications.append({"valid": vres.valid, "reason": vres.reason})

    results: list[dict[str, Any]] = []
    delivered_count = 0
    retry_scheduled_count = 0
    rate_limited_count = 0
    circuit_blocked_count = 0
    dead_lettered_count = 0

    for delivery in deliveries:
        ep_id = str(delivery["endpoint_id"])
        if ep_id not in endpoints:
            raise EndpointConfigError(f"Unknown endpoint '{ep_id}' in delivery")
        ep = endpoints[ep_id]
        deliv_id = str(delivery["delivery_id"])
        event_id = str(delivery["event_id"])
        attempt = int(delivery.get("attempt", 1))
        ts_epoch = int(delivery.get("timestamp_epoch", now_epoch))

        cb_state = ep.setdefault("circuit_breaker", {})
        cb_check = check_circuit(cb_state, now_epoch)
        if not cb_check.allowed:
            circuit_blocked_count += 1
            results.append(
                {
                    "delivery_id": deliv_id,
                    "event_id": event_id,
                    "endpoint_id": ep_id,
                    "action": DeliveryAction.CIRCUIT_BLOCKED.value,
                    "attempt": attempt,
                    "http_status": None,
                    "signature_header": None,
                    "next_attempt_epoch": cb_check.retry_after_epoch,
                    "delay_ms": 0,
                    "reason": cb_check.reason,
                }
            )
            continue

        rl_state = ep.setdefault("rate_limit", {})
        rl_dec = refill_and_consume(
            bucket=rl_state,
            now_epoch=now_epoch,
            cost=float(delivery.get("token_cost", 1.0)),
            priority=str(delivery.get("priority", "normal")),
        )
        if not rl_dec.allowed:
            rate_limited_count += 1
            next_ep = now_epoch + math.ceil(rl_dec.delay_ms / 1000.0)
            results.append(
                {
                    "delivery_id": deliv_id,
                    "event_id": event_id,
                    "endpoint_id": ep_id,
                    "action": DeliveryAction.RATE_LIMITED.value,
                    "attempt": attempt,
                    "http_status": None,
                    "signature_header": None,
                    "next_attempt_epoch": next_ep,
                    "delay_ms": rl_dec.delay_ms,
                    "reason": rl_dec.reason,
                }
            )
            continue

        sig_header = build_signature_header(ep, ts_epoch, delivery.get("payload"))
        status_code = int(delivery.get("simulated_status", 200))
        record_outcome(cb_state, status_code, now_epoch)

        if 200 <= status_code < 300:
            delivered_count += 1
            results.append(
                {
                    "delivery_id": deliv_id,
                    "event_id": event_id,
                    "endpoint_id": ep_id,
                    "action": DeliveryAction.DELIVERED.value,
                    "attempt": attempt,
                    "http_status": status_code,
                    "signature_header": sig_header,
                    "next_attempt_epoch": None,
                    "delay_ms": 0,
                    "reason": "ok",
                }
            )
            continue

        retry_after = delivery.get("retry_after_seconds")
        retry_dec = decide_retry(
            attempt=attempt,
            max_retries=int(ep.get("max_retries", 5)),
            status_code=status_code,
            base_delay_ms=int(ep.get("base_delay_ms", 1000)),
            max_delay_ms=int(ep.get("max_delay_ms", 60000)),
            jitter_ratio=float(ep.get("jitter_ratio", 0.0)),
            delivery_id=deliv_id,
            retry_after_seconds=float(retry_after) if retry_after is not None else None,
        )
        if retry_dec.should_retry:
            retry_scheduled_count += 1
            next_ep = now_epoch + math.ceil(retry_dec.delay_ms / 1000.0)
            results.append(
                {
                    "delivery_id": deliv_id,
                    "event_id": event_id,
                    "endpoint_id": ep_id,
                    "action": DeliveryAction.RETRY_SCHEDULED.value,
                    "attempt": attempt,
                    "http_status": status_code,
                    "signature_header": sig_header,
                    "next_attempt_epoch": next_ep,
                    "delay_ms": retry_dec.delay_ms,
                    "reason": retry_dec.reason,
                }
            )
        else:
            dead_lettered_count += 1
            enqueue_dead_letter(
                dlq=dlq,
                delivery=delivery,
                reason=retry_dec.reason,
                now_epoch=now_epoch,
                dlq_config=dlq_config,
            )
            results.append(
                {
                    "delivery_id": deliv_id,
                    "event_id": event_id,
                    "endpoint_id": ep_id,
                    "action": DeliveryAction.DEAD_LETTERED.value,
                    "attempt": attempt,
                    "http_status": status_code,
                    "signature_header": sig_header,
                    "next_attempt_epoch": None,
                    "delay_ms": 0,
                    "reason": retry_dec.reason,
                }
            )

    endpoints_state: dict[str, dict[str, Any]] = {}
    for ep_id in sorted(endpoints):
        ep = endpoints[ep_id]
        rl = ep.get("rate_limit") or {}
        cb = ep.get("circuit_breaker") or {}
        endpoints_state[ep_id] = {
            "tokens_remaining": round(float(rl.get("tokens", 0.0)), 6),
            "circuit_state": str(cb.get("state", "closed")),
            "failure_count": int(cb.get("failure_count", 0)),
            "opened_at_epoch": cb.get("opened_at_epoch"),
        }

    replay_eligible = select_replayable(dlq, now_epoch, dlq_config=dlq_config)
    return {
        "cycle_id": cycle_id,
        "now_epoch": now_epoch,
        "results": results,
        "verifications": verifications,
        "endpoints_state": endpoints_state,
        "dead_letter_queue": dlq,
        "replay_eligible_event_ids": [str(e["event_id"]) for e in replay_eligible],
        "metrics": {
            "delivered_count": delivered_count,
            "retry_scheduled_count": retry_scheduled_count,
            "rate_limited_count": rate_limited_count,
            "circuit_blocked_count": circuit_blocked_count,
            "dead_lettered_count": dead_lettered_count,
        },
    }
