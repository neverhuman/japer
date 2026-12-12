## The Observation Window {#sec-12-10}

Activation opens observation rather than closing delivery, because latent bugs and customer tickets trail deploy clocks. Size every observation window to span at least one natural operating cycle exercising the changed code: hours for high-traffic APIs, full nightly cycles for batch exports, and complete billing runs for invoicing. <!-- spine --> Watch reverts, unplanned rework, traced incidents, invariant breaches, and telemetry coverage across both medians and tail percentiles such as `p85`, joined strictly by deployed digest. <!-- spine --> <!-- index: observation window -->

A *validated outcome*{.def} is a change that reached production, met its contract, and survived its observation window without revert or rework. <!-- spine --> In Figure 12-6, Track A turns `validated` only once declared duration `t = W` passes and incident attribution settles. If ticket tagging lags 72 hours, Track B stays explicitly `pending` (`unknown`) instead of padding pass rates. <!-- illustrative --> Track C halts early as `not validated`, sending escaped defects back to whichever upstream gate missed them.

To make these states visible every morning, an agent-native forge exposes Flow, Yield, and **Delivery Scorecard** views driven from its pipeline event log [@jeryu-scorecard; @jeryu-github]. Below is an illustrative 14-day Delivery Scorecard showing how lead time, escaped defects, cold-rollback readiness, and cost per validated outcome print beside explicit `unknown` cells that never coerce to zero: <!-- illustrative --> <!-- index: validated outcome; pending state; unknown vs zero; delivery scorecard -->

```yaml
scorecard_window: 2026-08-01..2026-08-14  # illustrative fleet scorecard
cohort_changes_merged: 42
validated_outcomes: 35        # cleared 14-day window + settled attribution
pending_observation: 4        # inside window or awaiting ticket linkage
reverted_or_reworked: 3       # 3 of 38 closed (7.9% escaped defect rate)
lead_time_p50_hours: 3.4
lead_time_p95_hours: 19.2
cold_rollback_rehearsed: 42/42
cost_per_validated_outcome_usd: 14.80
partner_sla_tickets_linked: unknown  # never displayed as 0; holds 4 rows pending
```

![Figure 12-6. Three release tracks across an observation window, showing how elapsed time, attribution completeness, and early stops determine outcome state.](../figures/ch12/fig-12-5-observation-window.svg){#fig-12-6 alt="Three timeline tracks showing validated closure after window W with complete attribution, pending state when attribution lags, and early not-validated halt on incident or revert."}
