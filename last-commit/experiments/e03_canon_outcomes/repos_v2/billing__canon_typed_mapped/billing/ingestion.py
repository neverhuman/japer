"""Event ingestion: validation, deduplication, and metric aggregation."""
from __future__ import annotations

from typing import Any

from billing.models import Anomaly, AnomalySeverity, IngestionReport


def ingest_events(events: list[dict[str, Any]]) -> IngestionReport:
    """Validate, deduplicate, and aggregate raw metered usage events."""
    seen_ids: set[str] = set()
    usage: dict[str, int] = {}
    valid_events: list[dict[str, Any]] = []
    anomalies: list[Anomaly] = []
    ingested_count = 0
    duplicate_count = 0
    rejected_count = 0

    for event in events:
        if not isinstance(event, dict):
            rejected_count += 1
            anomalies.append(
                Anomaly(
                    code="INVALID_EVENT",
                    severity=AnomalySeverity.ERROR,
                    message="Invalid event: <non-dict>",
                )
            )
            continue

        event_id = event.get("event_id")
        if isinstance(event_id, str) and event_id and event_id in seen_ids:
            duplicate_count += 1
            anomalies.append(
                Anomaly(
                    code="DUPLICATE_EVENT",
                    severity=AnomalySeverity.WARNING,
                    message=f"Duplicate event_id: {event_id}",
                )
            )
            continue

        metric = event.get("metric")
        quantity = event.get("quantity")
        valid_id = isinstance(event_id, str) and bool(event_id)
        valid_metric = isinstance(metric, str) and bool(metric)
        valid_qty = (
            isinstance(quantity, int)
            and not isinstance(quantity, bool)
            and quantity > 0
        )

        if not (valid_id and valid_metric and valid_qty):
            rejected_count += 1
            label = event_id if isinstance(event_id, str) and event_id else "<missing>"
            anomalies.append(
                Anomaly(
                    code="INVALID_EVENT",
                    severity=AnomalySeverity.ERROR,
                    message=f"Invalid event: {label}",
                )
            )
            continue

        seen_ids.add(event_id)
        ingested_count += 1
        usage[metric] = usage.get(metric, 0) + quantity
        valid_events.append(dict(event))

    ordered_usage = {k: usage[k] for k in sorted(usage)}
    return IngestionReport(
        ingested_count=ingested_count,
        duplicate_count=duplicate_count,
        rejected_count=rejected_count,
        usage_by_metric=ordered_usage,
        valid_events=valid_events,
        anomalies=anomalies,
    )
