## Measuring Plan Quality {#sec-8-11}

Never grade a plan by green leaves alone. Judge the assembled parent outcome beside total repair friction. <!-- index: plan quality; E-2; B-04; A-17 -->

### Integrated Outcome, Repair Cost, Blocking Questions {#sec-8-11-1}

Pair integrated parent outcomes against independent checks with repair cost (lint loops, retries, replans, and integration fixes under Principle 12) and early blocking questions. <!-- spine --> Passing nine of ten leaves still fails if integration breaks, while asking one blocking question early can clear six leaves and the parent cleanly. <!-- illustrative -->

### Planner by Worker: The Experiment {#sec-8-11-2}

Figure 8-6 outlines experiment E-2 across frozen unseen parent orders [@admiralty-seeded-manifest; @admiralty-harness]. <!-- R-AD-05 B-04 --> Figure 8-7 reports our December 11, 2026 pilot (`experiments/e02_planner_worker/`, 60 sealed runs across 12 unseen multi-file Python orders, all 12 plans lint-clean per tier). <!-- E-2 -->

![Figure 8-6. Pre-collection design of experiment E-2: two planner tiers crossed with two worker tiers plus a single-agent baseline arm (60-run pilot in Figure 8-7).](../figures/ch08/fig-08-6-planner-by-worker-e2.svg){#fig-8-6 alt="Experimental factorial design for E-2 crossing two planner tiers with two worker tiers beside a single-agent baseline control, scored on integrated parent outcome, repair cost, and blocking questions."}

![Figure 8-7. Pre-registered E-2 Planner by Worker pilot (12 multi-file orders, 60 sealed runs, December 11, 2026), separating strict primary pass rates (bars) from post-hoc .py filename key-normalization diagnostics (diamonds) with 95% intervals.](../figures/ch08/fig-08-7-planner-worker-pilot.svg){#fig-8-7 alt="Two-panel empirical chart for the 60-run E-2 pilot across 12 unseen multi-file Python orders. Panel A separates strict pre-registered pass rates from post-hoc .py suffix-normalized logic pass rates, and Panel B plots paired Newcombe 95 percent intervals for strict contrasts."}

Separate Figure 8-7 into two distinct readings:

- **Strict primary E-2 outcomes.** With zero post-processing, `frontier+mid` passed 10 of 12 orders (83.3%), `single-agent mid` passed 9 of 12 (75.0%), and `small+mid` passed 7 of 12 (58.3%). <!-- E-2 --> Small workers fell sharply: `frontier+small` passed 4 of 12 (33.3%, -41.7 pp vs. `single-agent mid`, interval -64.3 to -6.4) and `small+small` passed 2 of 12 (16.7%, -58.3 pp, interval -78.4 to -18.5). <!-- E-2 --> `frontier+mid` versus `single-agent mid` (+8.3 pp, interval -15.8 to +32.7) crossed zero at n = 12. <!-- E-2 -->
- **Post-hoc `.py` key-normalization diagnostic.** Inspecting failures revealed a sharp harness seam: in 18 of 24 small-worker runs (8 of 12 and 10 of 12), workers wrote working logic yet dropped `.py` from JSON filename keys. <!-- E-2 --> Normalizing that suffix post-hoc lifted `frontier+small` to 10 of 12 and `small+small` to 7 of 12, exposing a +25.0 pp frontier-planner lift on both tiers. <!-- E-2 -->

Inspect traces before upgrading models, because an 18-of-24 schema-key bug masquerades as weak reasoning. <!-- E-2 --> Strongest-planner routing remains conditional until live matched-spend cohorts close under E-2. <!-- E-2 B-04 -->
