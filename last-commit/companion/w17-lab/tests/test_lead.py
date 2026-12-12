import pytest
from service.lead import actionable
from service.models import ExportJob, parse_utc
from service.predictor import DeliveryPredictor


@pytest.mark.parametrize("year,minute,receipt,expected", [
    (2026, 40, "10:07", False), (2027, 20, "09:52", True)
])
def test_station(year, minute, receipt, expected):
    date = f"{year}-07-15"
    snapshot = f"{date}T09:{minute}:00Z"
    job = ExportJob("W-17", "A", "operator", date, "06:00", "America/New_York",
                    1, snapshot, f"{date}T09:58:00Z", 540)
    pred = DeliveryPredictor().predict(job)
    assert pred.lateness_seconds == 420
    assert actionable(pred, snapshot, snapshot) is expected
    # The independent delivery receipt is observed only after the decision.
    assert (parse_utc(f"{date}T{receipt}:00Z") <= pred.deadline_utc) is expected
    with pytest.raises(ValueError):
        actionable(pred, snapshot, f"{date}T09:19:00Z")
    if expected:
        assert actionable(pred, snapshot, f"{date}T09:30:00Z")
        assert not actionable(pred, snapshot, f"{date}T09:30:01Z")
