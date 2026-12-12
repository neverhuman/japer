## The Observation Window {#sec-12-10}

Activation opens observation rather than closing delivery, because latent bugs and customer tickets trail deploy clocks. Size every observation window to span at least one natural operating cycle exercising the changed code: hours for high-traffic APIs, full nightly cycles for batch exports, and complete billing runs for invoicing. <!-- spine --> Watch reverts, unplanned rework, traced incidents, invariant breaches, and telemetry coverage across both medians and tail percentiles such as `p85`, joined strictly by deployed digest. <!-- spine --> <!-- index: observation window -->

A *validated outcome*{.def} is a change that reached production, met its contract, and survived its observation window without revert or rework. <!-- spine --> In Figure 12-6, Track A turns `validated` only once declared duration `t = W` passes and incident attribution settles. If ticket tagging lags 72 hours, Track B stays explicitly `pending` (`unknown`) instead of padding pass rates. <!-- illustrative --> Track C halts early as `not validated`, sending escaped defects back to whichever upstream gate missed them.

To make these states visible every morning, an agent-native forge exposes Flow, Yield, and **Delivery Scorecard** views driven from its pipeline event log, displaying `unknown` whenever an attribution source drops instead of coercing missing fields to zero [@jeryu-scorecard; @jeryu-github]. <!-- R-JY-07 --> Listing 12-1 prints the complete, real 14-Day Delivery Scorecard JSON emitted verbatim by our runnable lab `(cd companion/w17-lab && make forge-lab)` (`integration/forge_lab.py`). <!-- illustrative --> Across 20 agent PRs (15 `PL003`-disjoint valid modules, 1 shared-config update, 2 deliberate conflicts, and 2 failing checks), speculative `K = 4` gating cuts `wasted_gate_ratio` from `68.42%` (`39 of 57` runs) to `14.29%` (`3 of 21` runs). <!-- illustrative --> It reduces `p50_wait_s` from `220.0` to `0.0` seconds, trims `p95_wait_s` from `330.0` to `110.0` seconds, and cuts `human_minutes_per_outcome` from `2.34` to `1.125` while holding `pl003_disjoint_conflict_rate` at `0.0` (`0 of 15`). <!-- illustrative --> Negative policy controls block non-approving agent approval, self-approval, and stale-head receipts (`1 of 1` each). <!-- illustrative --> <!-- index: validated outcome; pending state; unknown vs zero; delivery scorecard -->

```{.json #lst-12-1 caption="Listing 12-1. Complete 14-Day Delivery Scorecard JSON Emitted by make forge-lab."}
{
  "arms": {
    "naive_rebase_loop": {
      "arm": "naive_rebase_loop",
      "human_minutes_per_outcome": 2.3438,
      "outcomes_shipped": 16,
      "outcomes_survived_14d": 16,
      "p50_wait_s": 220.0,
      "p95_wait_s": 330.0,
      "pl003_disjoint_conflict_rate": 0.0,
      "rebases_or_rebuilds": 59,
      "rejected_check_failures": 2,
      "rejected_conflicts": 2,
      "reverts": 0,
      "submitted_prs": 20,
      "total_gate_runs": 57,
      "wasted_gate_ratio": 0.6842,
      "wasted_gate_runs": 39
    },
    "speculative_merge_queue_k4": {
      "arm": "speculative_merge_queue_k4",
      "human_minutes_per_outcome": 1.125,
      "outcomes_shipped": 16,
      "outcomes_survived_14d": 16,
      "p50_wait_s": 0.0,
      "p95_wait_s": 110.0,
      "pl003_disjoint_conflict_rate": 0.0,
      "rebases_or_rebuilds": 23,
      "rejected_check_failures": 2,
      "rejected_conflicts": 2,
      "reverts": 0,
      "submitted_prs": 20,
      "total_gate_runs": 21,
      "wasted_gate_ratio": 0.1429,
      "wasted_gate_runs": 3
    }
  },
  "deltas_speculative_minus_naive": {
    "human_minutes_per_outcome": -1.2188,
    "p50_wait_s": -220.0,
    "p95_wait_s": -220.0,
    "wasted_gate_ratio": -0.5413,
    "wasted_gate_runs": -36
  },
  "lab_id": "ch12-agent-native-forge-lab-v1",
  "policy_controls_verified": {
    "non_approving_agent_blocks": 1,
    "self_approval_blocks": 1,
    "stale_head_receipt_blocks": 1
  },
  "scorecard_14d": {
    "human_minutes_per_outcome": 1.125,
    "outcomes_shipped": 16,
    "outcomes_survived_14d": 16,
    "p50_wait_s": 0.0,
    "p95_wait_s": 110.0,
    "pl003_disjoint_conflict_rate": 0.0,
    "reverts": 0,
    "wasted_gate_ratio": 0.1429,
    "wasted_gate_runs": 3
  },
  "speculative_depth_k": 4,
  "submitted_prs": 20,
  "window_minutes": 30
}
```

![Figure 12-6. Three release tracks across an observation window, showing how elapsed time, attribution completeness, and early stops determine outcome state.](../figures/ch12/fig-12-5-observation-window.svg){#fig-12-6 alt="Three timeline tracks showing validated closure after window W with complete attribution, pending state when attribution lags, and early not-validated halt on incident or revert."}
