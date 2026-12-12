## Research Taste and the Judgment Gap {#sec-15-8}

Even an airtight mechanical evaluator leaves your hardest upstream research judgment standing outside the loop.

### Choosing the Question {#sec-15-8-1}

People keep ownership of three choices: the objective, the evaluator, and *research taste*. Framed operationally, taste decides which problem earns compute and which high-scoring candidate still gets rejected because the scorer missed an operational side effect. An optimizer ranks points inside the frame handed to it beforehand. Before provisioning overnight compute, an engineering lead decides whether to optimize tail latency, peak memory, or deployment simplicity. Language models brainstorm dozens of plausible hypotheses cheaply, yet drafting ideas differs from staking capital, uptime, and safety risk on an answerable bet. I keep objective, evaluator, and taste firmly in human hands. <!-- spine -->

### What Cannot Be Scored {#sec-15-8-2}

Work lacking an oracle stays outside honest search, especially on judgment-heavy tasks (GAP-03), because multiplying proposals produces noise without verification signal. <!-- GAP-03 spine --> Long-term API ergonomics and policy trade-offs resist compression into one frozen numeric score. In its November 20, 2026 evaluation report, METR examined tasks with weak empirical feedback or generalization demands, reporting a gap in performance level rather than claiming a settled slower growth rate, alongside an underelicitation caveat [@metr2026-q4]. <!-- X-06 GAP-03 --> Against an expert human scorer on one task, METR also warned that model judges overestimated output quality when grading similarly strong or stronger models [@metr2026-q4]. <!-- X-06 --> Principle 7 draws the clean boundary here, keeping doer separate from judge. <!-- spine --> <!-- index: research taste; oracle; GAP-03 -->

> **My Advice.** Dated December 2026. <!-- spine --> Start with one hand-tuned decision rule that already runs offline, scores cheaply, and resets without touching live traffic. Lock a sealed holdout split, run equal-budget random search first, and archive every discard before promoting a winner. If random search matches your hand-tuned baseline, you saved yourself months of ceremony. <!-- spine --> <!-- index: My Advice -->
