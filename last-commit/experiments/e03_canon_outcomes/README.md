# E-3 Benchmark Suite: Does Canon Conformance Predict Outcomes Beyond Language Count?

Frozen, pre-registered **12-task × 3-repository-profile** (`36`-cell) matched benchmark suite
for Experiment **E-3** (testing Theses `T-01`, `T-02` under Fieldbook Rule `EX01`).

## Repository Profiles (`repos/`)

All three repositories implement the exact same MeterFlow metered SaaS billing domain
(ingestion, tier pricing, proration, discount rules, anomaly audit, invoice rendering) behind
an identical unified `cli.py` JSON stdin/stdout contract, pass 100% of their own baseline tests,
and produce byte-identical outputs on shared baseline workloads:

1. **`repos/canon_single_lang/`** — Canonical single-language Python: typed frozen dataclasses
   and enums, explicit error taxonomy, small single-responsibility modules, explicit
   `MODULE_MAP.md` and `TEST_MAP.md`.
2. **`repos/noncanon_competent/`** — Competent real-world non-canonical Python (**NOT a wreck**
   per `EX01`): passes all baseline tests cleanly, mixes camelCase/snake_case naming, uses untyped
   dicts/`**kwargs`, shared mutable defaults, monolithic `core_engine.py`, and no module/test map.
3. **`repos/polyglot_3lang/`** — Competent 3-language repository isolating language count:
   Python orchestration (`py_orch/`), C11 pricing/proration core (`c_core/tier_calc.c`, compiled
   via `gcc` in ~40 ms), and Node.js discount/renderer scripts (`js_rules/`).

## 12 Matched Unseen Tasks (`tasks.py`)

- **Localization + Bugfix (4):** `E3-01` (zero-qty heartbeat ingestion), `E3-02` (cumulative
  graduated tiers), `E3-03` (scoped discount clamping & sequential balances), `E3-04` (negative
  cent & multi-currency formatting).
- **Pricing / Rule Features (4):** `E3-05` (volume pricing & minimum charge), `E3-06` (multiple
  unsorted mid-cycle proration changes), `E3-07` (loyalty gate, max cap & tiered-spend discounts),
  `E3-08` (statistical metric spikes & out-of-period timestamps).
- **Cross-Boundary Edge Cases (4):** `E3-09` (event `unit_scale`, `free_allowance_units`,
  `UNPRICED_METRIC`), `E3-10` (opt-in regional tax & invoice line), `E3-11` (customer credit
  drawdown, `CREDIT_APPLIED` & post-credit cap), `E3-12` (`package` pricing, prepaid commitment
  shortfall & overage discount).

## Integrity Verification

```bash
pytest -v test_suite_integrity.py
```
