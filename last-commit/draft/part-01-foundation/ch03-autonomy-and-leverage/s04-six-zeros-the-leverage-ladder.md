## Six Zeros: The Leverage Ladder {#sec-3-4}

> **Thesis.** I believe a million-fold peak in leverage is reachable on searchable, machine-checkable work. <!-- T-10 --> <!-- index: Thesis; T-10 -->
>
> **Evidence today.** The ladder models how the bottleneck moves. We have no observed million-fold outcome. <!-- T-10 -->
>
> **Test.** Freeze one search workload, budget, hardware and time window. Compare candidates passing the same independent evaluator per human hour against a human-directed search. Count setup, evaluation and review on both arms. Report deployed changes surviving the observation window separately. A million evaluated candidates can still produce zero validated changes. <!-- T-10 E-1 E-7 -->

Read Figure 3-3 as a **capability map**, not a fleet measurement. <!-- spine --> Each zero marks a tenfold bottleneck ceiling in the model. It also names the object you still inspect: characters at craft, diffs at assistance, task results at delegation, plans and merges at parallelism, and checks at self-verification. <!-- spine --> The top two rungs remain projections: evaluators at self-improvement, and objectives and taste at invention. <!-- spine --> Empirical workload data belongs on separate charts, like the E-1 pilot in Figure 3-5.

![Figure 3-3. Capability map: the Six Zeros leverage ladder (conceptual bottleneck model with evidence status per rung, separate from empirical workload charts).](../figures/ch03/fig-03-3-ladder.svg){#fig-3-3 alt="A seven-step ascending capability map titled The Six Zeros capability map and stamped with a dark banner stating that it is an illustrative model, not measured fleet averages. It runs from 1x Craft at bottom left to 1,000,000x Invention: search or first-artifact at top right, showing what a person inspects at each stage and the bottleneck removed on each riser: 1x Craft inspecting characters (Baseline, Ch. 1), 10x Assistance inspecting diffs (Stage evidenced mixed, Ch. 1 and 4), 100x Delegation inspecting task results (Stage evidenced verifiable, Ch. 7 and 9), 1,000x Parallelism inspecting plans and merges (Partial stage evidence, Ch. 8 and 10), 10,000x Self-verification inspecting checks (Mechanisms exist with thin outcome evidence, Ch. 6, 11, and 12), 100,000x Self-improvement inspecting evaluators (Projection unmeasured, Ch. 13 and 14), and 1,000,000x Invention inspecting objectives and taste (Projection peak only, Ch. 15 to 17). A footer notes that the exponents are conceptual model ceilings rather than measured fleet averages, the million-fold top rung is a peak on machine-checkable search, Voice in Ch. 18 protects the human-attention denominator, and status is as of December 10, 2026."}

### Craft, Assistance, Delegation, Parallelism, Self-Verification, Self-Improvement, and Invention {#sec-3-4-1}

A migration worker can propose a diff you inspect by hand, yet climbing to delegation requires an independent check that verifies row integrity across the migrated table. Parallelism then demands non-overlapping assignments so workers never trample shared state. If a weak check confirms only that the target table exists, spinning up more parallel workers distributes empty tables faster rather than creating leverage. Before claiming a rung, verify what your team can accept safely without reading every underlying line.

### One Bottleneck per Zero {#sec-3-4-2}

The binding bottleneck is always the largest remaining component of *h*. Earning a zero requires cutting *h* to a tenth. Optimizing any smaller term barely moves the needle. On a 10-hour baseline order with a 1-hour human floor, suppose 54 minutes go to manual diff review and 6 minutes to intake and setup. <!-- illustrative --> Removing all 6 setup minutes reduces *h* from 60 ÷ 600 to 54 ÷ 600, nudging the ceiling from 10 to roughly 11. <!-- illustrative --> Replacing the 54-minute manual review with a protected oracle instead drops *h* to 6 ÷ 600 and lifts the ceiling to 100. <!-- illustrative --> Always charge the upkeep of that new check against the attention it frees.

### Why Voice Protects the Denominator and Is Not a Zero {#sec-3-4-3}

Suppose a maintainer walking between meetings receives a worker's blocking question about which interface version to document. Answering aloud removes keyboard friction. The decision still consumes human attention and carries the same contract authority as typed sign-off. Voice protects your attention denominator rather than removing the serial step itself. Log those minutes and keep your rung tied to what you validate.
