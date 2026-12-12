"""Per-endpoint circuit-breaker state machine (closed, open, half-open)."""
from __future__ import annotations

from typing import Any

from webhook.models import CircuitCheck, CircuitState


def check_circuit(cb: dict[str, Any], now_epoch: int) -> CircuitCheck:
    """Check whether the endpoint circuit breaker admits a delivery at ``now_epoch``."""
    state = str(cb.get("state", CircuitState.CLOSED.value))
    cooldown = int(cb.get("cooldown_seconds", 60))
    max_probes = int(cb.get("half_open_max_probes", 1))
    probes_used = int(cb.get("half_open_probes_used", 0))

    if state == CircuitState.OPEN.value:
        opened = cb.get("opened_at_epoch")
        if opened is not None and (now_epoch - int(opened)) >= cooldown:
            cb["state"] = CircuitState.HALF_OPEN.value
            cb["failure_count"] = 0
            cb["half_open_probes_used"] = 0
            return CircuitCheck(allowed=True, reason="half_open_probe", retry_after_epoch=None)
        retry_at = (int(opened) + cooldown) if opened is not None else (now_epoch + cooldown)
        return CircuitCheck(allowed=False, reason="circuit_open", retry_after_epoch=retry_at)

    if state == CircuitState.HALF_OPEN.value:
        if probes_used >= max_probes:
            return CircuitCheck(allowed=False, reason="half_open_limit", retry_after_epoch=None)
        return CircuitCheck(allowed=True, reason="half_open_probe", retry_after_epoch=None)

    return CircuitCheck(allowed=True, reason="closed", retry_after_epoch=None)


def record_outcome(cb: dict[str, Any], status_code: int, now_epoch: int) -> None:
    """Update circuit-breaker state after an attempted webhook delivery."""
    threshold = int(cb.get("failure_threshold", 3))

    if 200 <= status_code < 300:
        cb["state"] = CircuitState.CLOSED.value
        cb["failure_count"] = 0
        cb["opened_at_epoch"] = None
        cb["half_open_probes_used"] = 0
        return

    failures = int(cb.get("failure_count", 0)) + 1
    cb["failure_count"] = failures
    if failures >= threshold:
        cb["state"] = CircuitState.OPEN.value
        cb["opened_at_epoch"] = now_epoch
        cb["half_open_probes_used"] = 0
