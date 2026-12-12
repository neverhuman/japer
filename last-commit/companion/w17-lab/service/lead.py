"""Judge warning utility separately from forecast correctness and final delivery."""
from datetime import timedelta
from .models import PredictionResult, parse_utc


def actionable(prediction: PredictionResult, observed: str, warned: str) -> bool:
    start, sent = parse_utc(observed), parse_utc(warned)
    if sent < start:
        raise ValueError("warning predates the available snapshot")
    return prediction.will_miss and sent <= prediction.deadline_utc - timedelta(minutes=30)
