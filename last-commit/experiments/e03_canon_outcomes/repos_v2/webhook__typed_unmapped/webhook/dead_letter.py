"""Dead-letter queue storage, enqueueing, and replay candidate selection."""
from __future__ import annotations

from typing import Any


def enqueue_dead_letter(
    dlq: list[dict[str, Any]],
    delivery: dict[str, Any],
    reason: str,
    now_epoch: int,
    dlq_config: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Append a permanently failed delivery into the dead-letter queue."""
    _ = dlq_config
    entry: dict[str, Any] = {
        "event_id": str(delivery["event_id"]),
        "endpoint_id": str(delivery["endpoint_id"]),
        "delivery_id": str(delivery["delivery_id"]),
        "payload": delivery.get("payload"),
        "reason": reason,
        "attempts": int(delivery.get("attempt", 1)),
        "first_failed_epoch": now_epoch,
        "last_failed_epoch": now_epoch,
        "replay_attempts": 0,
    }
    dlq.append(entry)
    return entry


def select_replayable(
    dlq: list[dict[str, Any]],
    now_epoch: int,
    dlq_config: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Return dead-letter entries eligible for replay."""
    _ = now_epoch
    _ = dlq_config
    return list(dlq)
