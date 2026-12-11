# MeterFlow Billing Engine — Test Map

Run all tests with a single command from the repository root:

```bash
pytest -q
```

## Source-to-Test Mapping

| Source Module | Test File | Covered Behavior |
| ------------- | --------- | ---------------- |
| `billing/ingestion.py` | `tests/test_core_stages.py` | Valid ingestion, deduplication, invalid event rejection |
| `billing/pricing.py` | `tests/test_core_stages.py` | Flat and 2-tier graduated pricing |
| `billing/proration.py` | `tests/test_core_stages.py` | Unchanged subscription and single mid-cycle plan change |
| `billing/discounts.py` | `tests/test_core_stages.py` | Percent and fixed discounts, total floor |
| `billing/audit.py` | `tests/test_pipeline_render.py` | Single-event spike and invoice cap anomaly alerts |
| `billing/renderer.py` | `tests/test_pipeline_render.py` | Deterministic USD invoice text formatting |
| `billing/pipeline.py`, `cli.py` | `tests/test_pipeline_render.py` | Full JSON stdin/stdout CLI contract |
