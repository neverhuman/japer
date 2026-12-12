"""Per-endpoint token-bucket rate limiter."""
from __future__ import annotations

import math
from typing import Any

from webhook.models import RateLimitDecision


def refill_and_consume(
    bucket: dict[str, Any],
    now_epoch: int,
    cost: float = 1.0,
    priority: str = "normal",
) -> RateLimitDecision:
    """Refill a token bucket up to ``now_epoch`` and attempt to consume tokens."""
    _ = cost
    _ = priority
    capacity = float(bucket.get("capacity", 10))
    refill_per_sec = float(bucket.get("refill_per_sec", 1.0))
    last_refill = int(bucket.get("last_refill_epoch", now_epoch))
    current_tokens = float(bucket.get("tokens", capacity))

    elapsed = now_epoch - last_refill
    added = int(elapsed * refill_per_sec)
    tokens = min(capacity, current_tokens + added)
    bucket["last_refill_epoch"] = now_epoch

    if tokens >= 1.0:
        bucket["tokens"] = round(tokens - 1.0, 6)
        return RateLimitDecision(allowed=True, delay_ms=0, reason="ok")

    bucket["tokens"] = round(tokens, 6)
    delay_ms = math.ceil(((1.0 - tokens) / refill_per_sec) * 1000.0)
    return RateLimitDecision(allowed=False, delay_ms=delay_ms, reason="rate_limited")
