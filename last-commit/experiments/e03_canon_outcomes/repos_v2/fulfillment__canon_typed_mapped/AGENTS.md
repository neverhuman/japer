# AGENTS.md — OrderFlow Fulfillment & Inventory Service

This repository implements the OrderFlow order fulfillment, inventory ledger,
reservation TTL, shipping rate, and manifest rendering pipeline in strictly
typed, single-responsibility Python modules.

## Control Maps

- Ownership & routing map: `agent/owner-map.json`
- Verification test map: `agent/test-map.json`

## Pipeline Architecture

```text
cli.py (stdin/--input JSON entrypoint)
  └─ fulfillment/pipeline.py (batch orchestration & response assembly)
       ├─ 1. fulfillment/inventory.py     (warehouse stock ledger, adjustments, availability, reorder checks)
       ├─ 2. fulfillment/reservations.py  (reservation TTL evaluation & held-stock aggregation)
       ├─ 3. fulfillment/allocation.py    (warehouse ranking, shipment allocation & backorders)
       ├─ 4. fulfillment/shipping.py      (weight-tier rates, free shipping & service surcharges)
       └─ 5. fulfillment/formatter.py     (deterministic plain-text packing manifest rendering)
```

## Module Index

| File | Responsibility | Key Symbols |
| ---- | -------------- | ----------- |
| `cli.py` | JSON stdin/`--input` CLI entrypoint | `main`, `run_fulfillment` |
| `fulfillment/models.py` | Frozen dataclasses, enums, errors, exact rounding | `FulfillmentError`, `ValidationError`, `CatalogError`, `OrderStatus`, `AlertSeverity`, `Alert`, `ReservationSummary`, `Shipment`, `round_half_up` |
| `fulfillment/inventory.py` | Warehouse stock ledger, adjustments, availability, reorder alerts | `compute_available`, `build_inventory_ledger`, `apply_reservation_holds`, `check_reorder_alerts`, `summarize_inventory` |
| `fulfillment/reservations.py` | Reservation hold TTL evaluation and bin hold totals | `evaluate_reservations` |
| `fulfillment/allocation.py` | Warehouse selection, order allocation, and backorder splits | `rank_warehouses`, `allocate_order` |
| `fulfillment/shipping.py` | Weight-tier shipping rates and surcharges | `calculate_shipment_shipping` |
| `fulfillment/formatter.py` | Plain-text fulfillment manifest rendering | `format_cents`, `format_weight`, `render_manifest` |
| `fulfillment/pipeline.py` | Top-level batch orchestration | `process_fulfillment_batch` |

## Invariants & Verification

- Represent all monetary values as integer cents (`int`) and weights as integer grams (`int`).
- Keep warehouse IDs, SKU keys, and backorder entries sorted deterministically.
- Use `fulfillment.models.round_half_up(numerator, denominator)` for exact fractional rounding.
- Run the full verification lane from repository root before submitting edits:

```bash
pytest -q
```
