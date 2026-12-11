"""W-17-3: Customer-delivery miss predictor.

Judges deadline misses by predicted customer arrival time (job completion plus
transfer lag) compared against the UTC-resolved customer-local deadline.
"""

from __future__ import annotations

from datetime import timedelta

from .models import ExportJob, PredictionResult, parse_utc
from .zone_resolver import ZoneResolver


class DeliveryPredictor:
    """Predicts which exports will miss their contractual customer-local deadline."""

    def __init__(self, zone_resolver: ZoneResolver | None = None) -> None:
        self._zone_resolver = zone_resolver or ZoneResolver()

    def predict(self, job: ExportJob) -> PredictionResult:
        if job.estimated_transfer_seconds < 0:
            raise ValueError("estimated_transfer_seconds must be non-negative.")

        deadline_utc = self._zone_resolver.resolve_deadline_utc(
            service_date=job.service_date,
            deadline_local=job.deadline_local,
            customer_tz=job.customer_tz,
        )
        predicted_job_green_utc = parse_utc(job.estimated_job_green_utc)
        predicted_arrival_utc = predicted_job_green_utc + timedelta(seconds=job.estimated_transfer_seconds)

        delta_seconds = int((predicted_arrival_utc - deadline_utc).total_seconds())
        # Contract W-17 ruling: arrival squarely on the deadline (delta == 0) is on time.
        will_miss = delta_seconds > 0
        lateness_seconds = max(0, delta_seconds)

        return PredictionResult(
            export_attempt_id=job.export_attempt_id,
            deadline_revision=job.deadline_revision,
            subscribed_recipient=job.subscribed_recipient,
            deadline_utc=deadline_utc,
            predicted_job_green_utc=predicted_job_green_utc,
            predicted_arrival_utc=predicted_arrival_utc,
            will_miss=will_miss,
            lateness_seconds=lateness_seconds,
        )
