# MeterFlow Billing Engine — Module Map (Canonical Single-Language Profile)

This repository implements the MeterFlow metered SaaS billing pipeline in typed,
single-responsibility Python modules.

## Pipeline Architecture

```text
cli.py
  └─ billing/pipeline.py (orchestrator)
       ├─ 1. billing/ingestion.py   (event validation, deduplication, metric aggregation)
       ├─ 2. billing/pricing.py     (flat & graduated tier usage pricing)
       ├─ 3. billing/proration.py   (mid-cycle subscription day-fraction proration)
       ├─ 4. billing/discounts.py   (percent & fixed discount rules)
       ├─ 5. billing/audit.py       (anomaly detection: spikes, duplicates, caps)
       └─ 6. billing/renderer.py    (deterministic invoice text formatting)
```

## Module Responsibilities

| File | Responsibility | Key Symbols |
| ---- | -------------- | ----------- |
| `cli.py` | JSON stdin/`--input` CLI entrypoint | `main`, `run_billing` |
| `billing/errors.py` | Domain exception taxonomy | `BillingError`, `ValidationError`, `PricingConfigError` |
| `billing/models.py` | Frozen typed dataclasses, enums, exact rounding | `round_half_up`, `LineItem`, `Anomaly`, `BillingResult` |
| `billing/ingestion.py` | Event validation, deduplication, aggregation | `ingest_events`, `IngestionReport` |
| `billing/pricing.py` | Metric usage pricing (flat, graduated) | `price_metric`, `price_usage` |
| `billing/proration.py` | Subscription base fee and mid-cycle proration | `calculate_subscription_cents` |
| `billing/discounts.py` | Discount calculation and breakdown | `apply_discounts`, `DiscountResult` |
| `billing/audit.py` | Post-pricing and post-total anomaly checks | `run_audit` |
| `billing/renderer.py` | Plain-text invoice rendering | `format_cents`, `render_invoice_text` |
| `billing/pipeline.py` | Top-level orchestration & response assembly | `process_billing_request` |

## Numerical & Determinism Invariants

- All monetary values are integer cents (`int`).
- All fractional calculations use `billing.models.round_half_up(numerator, denominator)`.
- Metric keys and usage line items are ordered alphabetically by metric name.
- Subscription line items appear before usage line items when non-zero.
