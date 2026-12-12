## The Decomposition Thesis {#sec-8-1}

Putting stronger reasoning ahead of cheaper execution is a conditional engineering bet, never universal dogma. <!-- index: tier; decomposition; T-03; conceptual integrity -->

> **Thesis.** I believe the strongest model belongs in the plan. Small models belong in the patch. <!-- T-03 -->
>
> **Evidence today.** Pre-registered strict benchmark across 12 multi-file orders (`60` initial runs plus `24` fixed-seam live reruns): `frontier+mid` passed `10/12` (`83.3%`), `single-agent mid` passed `9/12` (`75.0%`), `small+mid` passed `7/12` (`58.3%`), and `frontier+small` passed `4/12` (`33.3%`) initially and `5/12` (`41.7%`) after fixing the deterministic `.py` filename seam, triggering the pre-registered disconfirming rule against post-hoc `10/12` rescoring. <!-- T-03 B-04 E-2 --> Fixing that seam lifted `small+small` from `2/12` to `6/12` (`+33.3 pp`, 95% interval `+0.35` to `+58.19`), leaving `frontier+mid` (`10/12`) as the verified winner on multi-file integration without retry loops. <!-- T-03 B-04 E-2 -->
>
> **Test.** Matched-spend planner-by-worker cohorts on unseen production parent orders beside a single-agent baseline (Appendix C). <!-- T-03 E-2 B-04 -->

<!-- index: Thesis -->

Each *tier*{.def} spans a capability and cost band across frontier, mid, small, or specialist local models. <!-- spine --> Under Principle 3, strongest-planner routing pays off conditionally. <!-- spine --> Point a frontier tier at cross-repository invariants, ambiguous contracts, and high-fan-out seams so cheaper workers finish bounded leaves behind automated checks. <!-- spine --> Frederick Brooks argued that conceptual integrity governs system quality, urging that architecture stay coherent and separate from implementation [@brooks1975, ch. 4, 42, 44]. <!-- L-55a --> Yet when strict repository canon already locks module seams (Principle 9), or a change touches one local file, a cheaper planner or single worker beats paying frontier overhead. <!-- spine --> I learned the harder half of that lesson in the 84-run controlled benchmark analyzed later in Measuring Plan Quality. <!-- E-2 --> Raw traces showed that 18 of 24 initial small-worker misses dropped `.py` from JSON filename keys, yet wiring a deterministic filename seam into the live harness lifted `small+small` to 6 of 12 while leaving `frontier+small` at 5 of 12. <!-- E-2 --> Inspecting traces comes first, and fresh live reruns settle whether tiny workers can carry multi-file integration without test-retry loops. <!-- E-2 -->

Plan errors hurt because they multiply across parallel leaves. Rename a REST pagination cursor across twelve endpoint handlers. <!-- illustrative --> One worker misreading its leaf fails one check and reruns locally. When the planner writes the wrong cursor field into the shared contract, all twelve workers ship that defect in parallel, multiplying tokens, CI runs, and triage hours before a replan fixes the root. <!-- illustrative --> Figure 8-2 contrasts flat local rework against shared plan fan-out. <!-- illustrative -->

![Figure 8-2. [MODEL] Rework in leaf-cycles for one worker error versus one shared plan error across four leaf counts.](../figures/ch08/fig-08-2-plan-error-fanout.svg){#fig-8-2 alt="Two-part diagram and grouped bar chart on a zero baseline comparing local worker error with shared plan error at leaf counts 1, 7, 20, and 70. Local worker error stays at 1 leaf-cycle while shared plan error scales to 1, 7, 20, and 70 leaf-cycles."}

<!-- illustrative -->

> **Run the Numbers.** [MODEL] Price one shared plan error against one isolated worker error across three separate currencies. <!-- illustrative -->
>
> - Each rerun leaf spends 12,000 tokens, 4 CI minutes, and 15 minutes of human triage. <!-- illustrative -->
> - One replan pass spends 20,000 tokens and 30 minutes of human review. <!-- illustrative -->
>
> One local worker error costs 12,000 tokens, 4 CI minutes, and 0.25 triage hours. <!-- illustrative --> One shared plan error across 7 leaves burns 104,000 tokens, 28 CI minutes, and 2.25 human hours. <!-- illustrative --> Across 70 leaves, it burns 860,000 tokens, 280 CI minutes, and 18.0 human hours, where human attention caps recovery speed. <!-- illustrative -->

<!-- index: Run the Numbers -->

This thesis makes a falsifiable prediction: pairing a stronger planner with a cheaper worker matches or beats spend-matched alternatives on integrated parent orders when decomposition complexity is high. <!-- T-03 --> Two outcomes refute it on any given workload: strong leaf pass rates beside failing integrated parent orders, or a weaker planner or single-agent arm winning parent outcomes at equal spend. <!-- T-03 E-2 B-04 -->
