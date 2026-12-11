## Problems That Fit {#sec-15-3}

Screen your problem against four structural tests before writing search code.

### A Machine-Checkable Objective {#sec-15-3-1}

Automated search requires a protected oracle that the generator stays blocked from reading, probing indirectly, or modifying between iterations. Automating proposal generation while keeping judgment manual trips the validation bound straightaway, turning scarce human review bandwidth into the absolute throttle on throughput. Software testing researchers have studied that test-oracle problem for decades, and Chapter 11 details how protected oracles, tamper-evident receipts, and merge witnesses anchor reliable verification. Benchmarking a unit-verified binary serializer or running a finite-element structural stress check clears this bar because correctness resolves mechanically. Asking the generating model to grade its own output merges doer and judge, violating Principle 7 because shared blind spots consistently applaud themselves. <!-- spine -->

### Cheap Evaluation {#sec-15-3-2}

Each candidate evaluation must run cheaply enough in compute and wall-clock time to fund both your search arm and its equal-budget random control. An accurate check taking two weeks to settle starves total iteration count, letting disciplined manual engineering pull far ahead of serial trial and error. <!-- illustrative --> Compare a millisecond serialization microbenchmark against a multi-week live revenue experiment, or a circuit simulator running locally against fabricating physical silicon. Fast rough surrogates earn a place during early filtering when candidate counts stay high. Treat those fast scores strictly as Tier 1 computational screens until heavier, independent verification runs later in the pipeline. <!-- spine -->

### A Large Space and a Tolerable Cost of Failure {#sec-15-3-3}

Exploration pays off when the space of valid implementations exceeds hand enumeration and rejected draws fail harmlessly off the live path. Most early mutations crash or regress. Principle 6 contains that blast radius inside disposable sandboxes where timeouts and segfaults trigger clean rollbacks instead of paging an operator. <!-- spine --> Scoring route-packing rules on replayed shipping manifests or sweeping airfoil meshes offline consumes bounded compute cycles alone. Mutating live electrical grid relays or production checkout routing turns every exploratory probe into a customer-facing outage. Tight feasibility constraints sharpen automated search instead of starving it, because pruning unsafe corners focuses your fixed evaluation cap strictly on deployable designs. <!-- spine -->

### Problems That Do Not Fit {#sec-15-3-4}

Three traits disqualify a task outright. Skip live search when facing work with no oracle on judgment-heavy tasks (GAP-03), prohibitive scoring cost, or intolerable failure cost. <!-- GAP-03 spine --> Faster proposals add zero verification signal to brand-voice rewrites or product roadmaps. Respect simulator limits too. The author's companion hand-tool design search is computational only, unprinted and untested, with campaign tallies saved for the next chapter [VERIFY]. <!-- R-OT-04 --> Table 15-1 scores six contrasting problems across all four tests. The constructed Lab below opens order W-17 to search and records its six-field output. <!-- spine --> <!-- index: oracle; GAP-03 -->

Table: Table 15-1. Problems that fit an invention loop and problems that do not.

| Problem | Oracle | Eval cost | Failure cost | Fits loop |
| -------- | -------- | -------- | -------- | -------- |
| Offline deadline-scoring rule on held-out nights | Protected replay | Low | Low, off live path | Yes |
| Small matrix-multiplication algorithm search | Exact algebra | Low to moderate | Low, in simulation | Yes |
| Computational geometry stress screen | Proxy simulation | Moderate | Low in screen | Screen only |
| Single-file training loop, fixed wall clock | Held-out metric | Moderate | Low, resettable | Yes |
| Choosing a research question or roadmap | None | High, months | High | No |
| Live billing or routing rule edited in production | Delayed, noisy | High | Intolerable | No |

<!-- illustrative -->

> **The Lab (constructed).** In Station 15, the team opens order W-17's hand-written deadline predictor rule to automated search [DECISION: D-21]. <!-- illustrative --> The constructed contract stays fixed, with the nightly export due at 06:00 Eastern time (10:00 UTC) and the warning decision firing at 09:40 UTC. <!-- illustrative --> To build an honest evaluator, the owner locks fourteen held-out nightly cycles inside a replay harness, fixes the scoring budget beforehand, and reserves an equal share for random search across the same rule grammar. <!-- illustrative --> All counts here are illustrative, drawn strictly to trace the mechanics. <!-- illustrative --> The loop generates 40 candidate predictor rules off the live path. <!-- illustrative --> Early leader candidate 19 posts a suspiciously clean warning rate until human review catches a post-decision leak inside its feature expression. <!-- illustrative --> That expression reads a completion timestamp written strictly after the export job finishes. <!-- illustrative --> The team strips every post-09:40 column from the replay snapshot schema, resets the search archive, discards the entire leaked wave, and reruns both competing arms under the repaired harness. <!-- illustrative --> A surviving candidate clears the same integration gate required of any hand-written W-17 change. <!-- illustrative --> Permissions stay locked, keeping the legacy export queue read-only to both the harness and the deployed rule. <!-- illustrative -->
>
> **Artifact:** A six-field search record listing objective, evaluator, budget, control, discard pile, and winner, with illustrative entries. <!-- illustrative --> <!-- index: The Lab; search record -->
