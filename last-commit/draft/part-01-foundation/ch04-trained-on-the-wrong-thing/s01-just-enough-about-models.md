## What a Coding Model Learns {#sec-4-1}

Because an agent pairs a model with its surrounding harness, diagnosing a failed run starts by separating what the model had to infer from what the harness could have supplied directly. <!-- spine --> Hold the request and the judge fixed before changing anything else. <!-- index: agent -->

### What a Coding Model Is Rewarded for During Training {#sec-4-1-1}

Public records describe coding models pretraining on massive corpora of human-written code and text to predict the next token from preceding context, followed by post-training stages whose exact recipes stay largely unpublished. Inspect a single saved source file and a reader can see function names, error handling, and return paths. Those bytes never show which customer requested the feature, which alternate draft a reviewer rejected, or whether the release later rolled back. Identical code bytes can sit in a healthy production service or an abandoned branch.

Engineering exists to ship validated outcomes, not plausible diffs. <!-- spine --> In order W-17, a patch can display clean notification logic while revealing nothing about whether the right subscriber received one warning before the deadline. <!-- spine --> Figure 4-1 maps that gap directly onto the two timelines from Figure 2-4, contrasting the narrow slice visible in saved source files against the full span from contract to running release observation. <!-- spine -->

![Figure 4-1. The two timelines of one change, the short stretch of them a saved file of code shows, and the long one a validated outcome requires.](../figures/ch04/fig-04-1-training-signal.svg){#fig-4-1 alt="Two horizontal timelines, one above the other, as in Figure 2-4. The upper line, building the service, has marks for a contract, a workplan, a change, a receipt labeled judges a revision, a merge, and a release. The lower line, using the service, has marks for the release starting to run, requests served, an observation record labeled judges a release in use, an incident, and an operator's action, and one vertical connector labeled digest of the running release joins the release to the point where it starts running. A short bracket over the change mark is labeled what a saved file of code shows. Above it, a long bracket spanning from the contract on the upper line to the observation record on the lower line is labeled what a validated outcome requires. Below both lines, two full-width gray bands appear with no arrows to any mark: one reads pretraining: very large corpora of human-written code and text, and the second reads post-training: details mostly unpublished."}

<!-- spine -->

### Capability Is a Distribution: Horizons, Reliability, Jagged Frontiers {#sec-4-1-2}

A capability claim needs a population of tasks and some account of variation across tries. A model might refactor a module cleanly and still choose the wrong one of a pair of configuration files when asked which an entry point reads. Dell'Acqua and colleagues used the phrase “jagged technological frontier” in a study of consultants doing consulting tasks [@dellacqua2023]. <!-- L-23 --> A *jagged frontier*{.def} is the uneven edge of capability across tasks. Applying the idea to code is this book's extension. <!-- index: jagged frontier --> A second attempt on the same checkout may take another path. To use the result, keep the stopping condition and the available tools with the score. A worker given another attempt after feedback faced a different question from a worker required to get it right on its first attempt. <!-- index: tier -->

Kwa and colleagues proposed and named the 50% time horizon, the length of task in human working time at which the agent succeeds half the time [@kwa2025]. <!-- L-24 --> That describes a point on a fitted relationship over the evaluator's tasks. It gives no promise about how long you can safely leave a worker alone on your repository.

> **Run the Numbers.** Assume a task of 20 steps, every one of which has to succeed. <!-- illustrative -->
>
> Assume each step succeeds in 95 of 100 tries, independently of the others. <!-- illustrative -->
>
> Then the task succeeds in about 36 of 100 tries, because 0.95 to the 20th power is about 0.36. <!-- illustrative --> At 99 of 100 per step, it succeeds in about 82 of 100. <!-- illustrative -->
>
> Now assume a check after each step catches every failed step, and a failed step gets one retry with the same success probability, independent of the first attempt. <!-- illustrative -->
>
> Then a step fails only when both tries fail, 1 time in 400, and the task built from 95-in-100 steps succeeds in about 95 of 100 tries. <!-- illustrative -->
>
> Real steps share causes and real checks miss failures, so these numbers show the shape of the effect and are no forecast for your work. <!-- illustrative -->

### Tiers: Frontier, Mid, Small, Your Own {#sec-4-1-3}

A *tier*{.def} is a class of model by capability and cost: frontier, mid, small, your own. <!-- spine --> Grouping models by tier keeps architectural routing decisions durable long after specific product names rotate out. Always test the cheaper tier against your protected check first, record what failures justify escalating upward, and put any in-house model through the exact same qualification bar.

Figure 4-2 sets these conceptual tiers beside three hosted rungs from the reference harness's routing playbook [@admiralty-playbook]. <!-- R-AD-06 R-AD-19 --> Because the provider publishes no exact per-model plan ratios, the playbook proxies relative cost using published Standard-speed credit rates, alongside an unplotted example entry for an in-house model [@admiralty-models]. <!-- R-AD-19 R-AD-08 -->

![Figure 4-2. The four tiers and what this book uses each for, beside the output-column credit rates of three hosted rungs relative to the cheapest (per 1M tokens, Standard speed; equal output tokens; credits, not dollars) in the reference harness's routing playbook of October 17, 2026 (21:45 MDT / 03:45 UTC on October 18, 2026), alongside an unplotted example-registry row (R-AD-19, R-AD-06, R-AD-08).](../figures/ch04/fig-04-2-tier-map.svg){#fig-4-2 alt="Two side-by-side panels with no lines connecting them. The left panel, headed Tiers: classes by capability and cost, lists four conceptual tiers from top to bottom with what this book uses each for: frontier, planning and judgment-heavy review; mid, work the cheapest tier fails; small, narrow, checked work; and your own, work your accepted changes describe, once trained, outlined with a dashed border. The right panel, headed One playbook's hosted rungs, begins above a light horizontal divider with a separate dashed unbarred row reading own model, in an example registry, marked no bar plotted and tagged example data, with no tier number shown. Below the divider is a horizontal bar chart starting at zero with gridlines every 20 units from 0 to 100 and axis title Output-column credit rate relative to cheapest rung (per 1M tokens, Standard speed; equal output tokens). Three bars show output-column credit rates relative to the cheapest hosted rung as the reference harness's routing playbook of October 17, 2026 (21:45 MDT / Oct 18 UTC) listed them in credits per million tokens at Standard speed (equal output tokens): cheapest hosted rung 1 (thin solid dark sliver at the zero baseline), mid rung 20 (light diagonally hatched bar), and top rung 100 (solid dark accent bar, also labeled 100 times the cheapest rung in white text inside the bar). Only relative ratios print, never raw credit rates. A footer caveat box states that the playbook says the provider publishes no exact per-model ratios for its plan's quota and uses published credit rates as a proxy for routing (credits, not dollars), and quotes the example registry: Tier order expresses policy, not a measured price or a claim about provider quality. A date line records the routing playbook of October 17, 2026 (21:45 MDT / Oct 18 UTC) and notes that the example registry was read on December 10, 2026."}

<!-- R-AD-19 R-AD-06 R-AD-08 -->

### What a Model Cannot Supply: Intent, Context, Memory, Accountability {#sec-4-1-4}

Recall the operator's three lines on order W-17: "Tell me which exports will miss their deadline," "Warn me once," and "Leave the queue alone." <!-- spine --> No amount of pretraining can deduce a customer's cutoff contract, locate a live queue endpoint, remember how the product owner settled "once" last month, or answer to operations when a bad grant breaks production. Longer prompts can pass prior decisions into a session, yet they never confer authority to invent a missing product rule.
