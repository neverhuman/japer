# AGENTS.md — MeterFlow Billing Engine

This repository implements the MeterFlow usage-metered SaaS billing engine in
strictly typed, single-responsibility Python modules.

## Control Maps

- Ownership & routing map: `agent/owner-map.json`
- Verification test map: `agent/test-map.json`

## Pipeline Architecture

```text
cli.py (stdin/--input JSON entrypoint)
  └─ billing/pipeline.py (orchestration & response assembly)
       ├─ 1. billing/ingestion.py   (event validation, deduplication, metric aggregation)
       ├─ 2. billing/pricing.py     (flat & graduated tier usage pricing)
       ├─ 3. billing/proration.py   (mid-cycle subscription day-fraction proration)
       ├─ 4. billing/discounts.py   (percent & fixed discount rule evaluation)
       ├─ 5. billing/audit.py       (post-ingestion and post-total anomaly checks)
       └─ 6. billing/renderer.py    (deterministic plain-text invoice rendering)
```

## Module Index

| File | Responsibility | Key Symbols |
| ---- | -------------- | ----------- |
| `cli.py` | JSON stdin/`--input` CLI entrypoint | `main`, `run_billing` |
| `billing/errors.py` | Explicit domain error taxonomy | `BillingError`, `ValidationError`, `PricingConfigError` |
| `billing/models.py` | Frozen dataclasses, enums, exact rounding | `round_half_up`, `LineItem`, `Anomaly`, `DiscountEntry`, `IngestionReport`, `DiscountResult` |
| `billing/ingestion.py` | Event validation, dedup, aggregation | `ingest_events` |
| `billing/pricing.py` | Metric usage pricing models | `price_metric`, `price_usage` |
| `billing/proration.py` | Subscription base fee and proration | `calculate_subscription_cents` |
| `billing/discounts.py` | Discount calculation and breakdown | `apply_discounts` |
| `billing/audit.py` | Anomaly detection rules | `run_audit` |
| `billing/renderer.py` | Plain-text invoice formatting | `format_cents`, `render_invoice_text` |
| `billing/pipeline.py` | Top-level stage orchestration | `process_billing_request` |

## Invariants & Verification

- Represent all monetary values as integer cents (`int`).
- Use `billing.models.round_half_up(numerator, denominator)` for all fractional rounding.
- Keep metric keys and usage line items sorted alphabetically by metric name.
- Run the full verification lane from repository root before submitting edits:

```bash
pytest -q
```
