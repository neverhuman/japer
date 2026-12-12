"""Exponential retry backoff delay calculation and retry budget decisions."""
from __future__ import annotations

from webhook.models import RetryDecision


def compute_backoff_delay_ms(
    attempt: int,
    base_delay_ms: int,
    max_delay_ms: int,
    jitter_ratio: float,
    delivery_id: str,
) -> int:
    """Compute retry delay in milliseconds for a failed delivery attempt."""
    _ = delivery_id
    exp = max(0, attempt - 1)
    capped = min(max_delay_ms, base_delay_ms * (2 ** exp))
    if jitter_ratio > 0.0:
        return capped + int(capped * jitter_ratio)
    return max(0, capped)


def decide_retry(
    attempt: int,
    max_retries: int,
    status_code: int,
    base_delay_ms: int,
    max_delay_ms: int,
    jitter_ratio: float,
    delivery_id: str,
    retry_after_seconds: float | None = None,
) -> RetryDecision:
    """Decide whether a failed webhook delivery should be retried and after what delay."""
    _ = retry_after_seconds
    if attempt < max_retries:
        delay_ms = compute_backoff_delay_ms(
            attempt=attempt,
            base_delay_ms=base_delay_ms,
            max_delay_ms=max_delay_ms,
            jitter_ratio=jitter_ratio,
            delivery_id=delivery_id,
        )
        return RetryDecision(should_retry=True, delay_ms=delay_ms, reason=f"http_{status_code}")
    return RetryDecision(should_retry=False, delay_ms=0, reason="max_retries_exceeded")
