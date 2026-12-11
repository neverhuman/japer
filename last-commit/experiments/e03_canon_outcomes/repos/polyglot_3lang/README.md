# MeterFlow Polyglot Billing Engine (Python + C + Node.js)

Implements the MeterFlow metered billing domain across three languages:

1. **Python (`cli.py`, `py_orch/`)** — CLI JSON contract, event ingestion/dedup (`ingest.py`),
   anomaly audit (`audit.py`), subprocess bridges (`bridges.py`), and pipeline orchestration (`pipeline.py`).
2. **C11 (`c_core/tier_calc.c`)** — Compiled deterministic 64-bit integer tier pricing and
   subscription proration engine (built via `gcc -O2 -Wall -Wextra -std=c11`).
3. **Node.js (`js_rules/`)** — Discount rule engine (`discounts.js`) and plain-text invoice
   renderer (`renderer.js`), communicating over JSON stdin/stdout.

## Build & Test

```bash
make build
pytest -q
```

## C Line Protocol (`c_core/tier_calc`)

Stdin:
```text
PRORATE <total_days> <base_fee_cents> <num_changes>
CHANGE <effective_day> <old_base_fee_cents> <new_base_fee_cents>
METRIC <name> <model> <quantity> <num_tiers> [key=value ...]
TIER <up_to_or_-1> <unit_price_cents>
END
```

Stdout:
```text
SUBSCRIPTION <subscription_cents>
LINE <name> <quantity> <amount_cents>
USAGE_TOTAL <usage_cents>
```
