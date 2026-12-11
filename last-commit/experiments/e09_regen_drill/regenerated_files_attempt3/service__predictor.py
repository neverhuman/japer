"""W-17-3: Deterministic export deadline miss predictor judged by customer arrival."""

from __future__ import annotations

from datetime import timedelta

from .models import ExportJob, PredictionResult, parse_utc
from .zone_resolver import ZoneResolver


class DeliveryPredictor:
    """Predicts contractual deadline misses from UTC-resolved deadlines and arrival times."""

    def __init__(self, zone_resolver: ZoneResolver | None = None) -> None:
        self.zone_resolver = zone_resolver if zone_resolver is not None else ZoneResolver()

    def predict(self, job: ExportJob) -> PredictionResult:
        deadline_utc = self.zone_resolver.resolve_deadline_utc(
            job.service_date,
            job.deadline_local,
            job.customer_tz,
        )
        predicted_job_green_utc = parse_utc(job.estimated_job_green_utc)
        predicted_arrival_utc = predicted_job_green_utc + timedelta(
            seconds=job.estimated_transfer_seconds
        )
        lateness_seconds = int((predicted_arrival_utc - deadline_utc).total_seconds())
        will_miss = predicted_arrival_utc > deadline_utc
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
