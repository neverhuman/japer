## Problems That Fit {#sec-15-3}

Screen a candidate problem against four structural tests before writing search code.

### A Machine-Checkable Objective {#sec-15-3-1}

Automated search demands a protected oracle the generator cannot read, probe, or modify. Automating proposals while keeping judgment manual trips the validation bound straightaway, turning human review bandwidth into the throttle on throughput. Chapter 11 covers how protected oracles, receipts, and merge witnesses anchor verification. Benchmarking a binary serializer or verifying a scheduling invariant clears this bar because correctness resolves mechanically. Asking the generating model to grade its own candidate merges doer and judge, breaking Principle 7 because shared blind spots applaud themselves. <!-- spine -->

### Cheap Evaluation {#sec-15-3-2}

Each check must run cheaply enough to fund both the search arm and an equal-budget random control. A check taking two weeks to settle starves iteration count, letting disciplined hand engineering pull ahead of serial trial and error. <!-- illustrative --> Contrast a millisecond serialization microbenchmark against a multi-week live revenue test. Fast surrogates earn a place during early filtering when candidate counts stay high, provided you label those scores as computational screens until heavier verification runs downstream. <!-- spine -->

### A Large Space and a Tolerable Cost of Failure {#sec-15-3-3}

Exploration pays off when viable implementations exceed manual enumeration and bad draws fail safely off the production path. Most early mutations crash or regress. Principle 6 contains that blast radius inside disposable sandboxes where timeouts and segfaults trigger clean resets instead of paging an on-call engineer. <!-- spine --> Scoring route-packing rules on replayed manifests consumes bounded compute alone. Mutating live checkout routing turns every exploratory probe into an outage. Tight feasibility constraints sharpen search by keeping your budget on deployable candidates. <!-- spine -->

### Problems That Do Not Fit {#sec-15-3-4}

Skip automated search when judgment-heavy work lacks an oracle (GAP-03), when scoring one candidate costs too much to repeat, or when a failed mutant breaks live operations. <!-- GAP-03 spine --> Higher proposal volume adds zero signal to product roadmaps or brand rewrites. Respect simulator ceilings as well: computational screens stay screens until tested in the target environment. <!-- R-OT-04 --> Table 15-1 scores six contrasting problems across all four tests. The Lab below opens order W-17's predictor rule to bounded search and records its six-field output. <!-- spine --> <!-- index: oracle; GAP-03 -->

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

> **The Lab (constructed).** In Station 15, the team opens order W-17's hand-written deadline predictor rule to automated search. <!-- illustrative --> With the 06:00 Eastern deadline (10:00 UTC) and 09:40 UTC warning decision fixed, the owner locks fourteen held-out nightly cycles inside a replay harness, caps total evaluations, and reserves an equal share for random search over the same rule grammar. <!-- illustrative --> The loop emits 40 candidate predictor rules off the live path. <!-- illustrative --> Candidate 19 posts a near-perfect warning rate until inspection catches a post-decision leak inside its feature expression: it reads a completion timestamp written after the export job finishes. <!-- illustrative --> The team strips every post-09:40 column from the replay schema, resets the archive, discards the leaked wave, and reruns both arms under the repaired harness. <!-- illustrative --> A surviving rule clears the standard integration gate while the legacy export queue stays read-only. <!-- illustrative -->
>
> **Artifact:** A six-field search record listing objective, evaluator, budget, control, discard pile, and winner. <!-- illustrative --> <!-- index: The Lab; search record -->
