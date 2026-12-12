## The Observation Window {#sec-12-10}

Activation opens observation rather than ending delivery, because latent bugs and customer tickets trail deploy clocks.

### How Long, and Watching What {#sec-12-10-1}

Size each observation window to span at least one natural operating cycle exercising the edited code: hours for high-traffic APIs, nights for batch exports, full cycles for billing. Watch reverts, unplanned rework, traced incidents, invariant breaches, and telemetry coverage across both medians and tail percentiles such as `p85` via the deployed digest. <!-- spine --> <!-- index: observation window -->

### When an Outcome Becomes Validated {#sec-12-10-2}

Count a *validated outcome*{.def} only after the deployed change has met its contract and the observation window has closed without rework or reversal. <!-- spine --> In Figure 12-6, Track A turns `validated` only once declared duration `t = W` passes and complete incident attribution arrives. If ticket tagging lags 72 hours, Track B stays explicitly `pending` (`unknown`) instead of falsely inflating pass counts. <!-- illustrative --> Track C stops early as `not validated`, sending escaped defects back to whichever stage missed them. <!-- index: validated outcome; pending state; unknown vs zero -->

![Figure 12-6. Three release tracks across an observation window, showing how elapsed time, attribution completeness, and early stops determine outcome state.](../figures/ch12/fig-12-5-observation-window.svg){#fig-12-6 alt="Three timeline tracks showing validated closure after window W with complete attribution, pending state when attribution lags, and early not-validated halt on incident or revert."}
