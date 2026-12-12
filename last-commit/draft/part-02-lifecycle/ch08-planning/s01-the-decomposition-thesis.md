## The Decomposition Thesis {#sec-8-1}

Putting stronger reasoning ahead of cheaper execution is a conditional engineering bet, never universal dogma. <!-- index: tier; decomposition; T-03; conceptual integrity -->

> **Thesis.** I believe the strongest model belongs in the plan. Small models belong in the patch. <!-- T-03 -->
>
> **Evidence today.** A routing rule, a plan linter, and a controlled 12-order E-2 pilot (60 sealed runs) where strict scoring exposed a small-worker filename-key bug and post-hoc normalization recovered a +25.0 pp frontier-planner lift, while frontier planning plus mid execution led single-agent mid by +8.3 pp (spanning zero). <!-- T-03 B-04 E-2 -->
>
> **Test.** E-2, pitting planner tiers against worker tiers beside a single-agent baseline at matched spend on unseen production parent orders. <!-- T-03 E-2 B-04 -->

<!-- index: Thesis -->

### Plan with the Frontier, Build with the Small {#sec-8-1-1}

Each *tier*{.def} spans a capability and cost band across frontier, mid, small, or your own models. <!-- spine --> Under Principle 3, strongest-planner routing pays off conditionally. <!-- spine --> Point the frontier tier at cross-repository invariants, ambiguous contracts, and high-fan-out seams so smaller models can finish bounded leaves behind automated checks. <!-- spine --> Frederick Brooks argued that conceptual integrity governs system quality, urging that architecture stay coherent and separate from implementation [@brooks1975, ch. 4, 42, 44]. <!-- L-55a --> Yet when strict repository canon already pins module seams (Principle 9), or a change touches one local file, a cheaper planner or single focused worker beats paying frontier overhead. <!-- spine --> Let task complexity and receipt data decide the routing split. <!-- T-03 -->

### Why a Plan Error Multiplies {#sec-8-1-2}

Suppose you rename a REST pagination cursor across twelve endpoint handlers. <!-- illustrative --> One worker misreading its leaf fails one check and reruns locally. When the planner writes the wrong cursor field into the shared contract, all twelve workers faithfully ship that defect in parallel, multiplying tokens, CI runs, and triage hours before a replan fixes the root. <!-- illustrative --> Figure 8-2 contrasts flat local rework against shared plan fan-out. <!-- illustrative -->

![Figure 8-2. [MODEL] Rework in leaf-cycles for one worker error versus one shared plan error across four leaf counts.](../figures/ch08/fig-08-2-plan-error-fanout.svg){#fig-8-2 alt="Two-part diagram and grouped bar chart on a zero baseline comparing local worker error with shared plan error at leaf counts 1, 7, 20, and 70. Local worker error stays at 1 leaf-cycle while shared plan error scales to 1, 7, 20, and 70 leaf-cycles."}

<!-- illustrative -->

> **Run the Numbers.** [MODEL] Price one shared plan error against one isolated worker error across three separate currencies. <!-- illustrative -->
>
> - Each rerun leaf spends 12,000 tokens, 4 CI minutes, and 15 minutes of human triage. <!-- illustrative -->
> - One replan pass spends 20,000 tokens and 30 minutes of human review. <!-- illustrative -->
>
> One local worker error costs 12,000 tokens, 4 CI minutes, and 0.25 triage hours. <!-- illustrative --> One shared plan error across 7 leaves burns 104,000 tokens, 28 CI minutes, and 2.25 human hours. <!-- illustrative --> Across 70 leaves, it burns 860,000 tokens, 280 CI minutes, and 18.0 human hours, where human attention caps recovery speed. <!-- illustrative -->

<!-- index: Run the Numbers -->

### What the Thesis Predicts, and What Would Refute It {#sec-8-1-3}

Thesis T-03 predicts that pairing a stronger planner with a cheaper worker matches or beats spend-matched alternatives on integrated parent orders when decomposition complexity is high. <!-- T-03 --> Two empirical outcomes would refute it on a given workload: strong leaf pass rates beside failing integrated parent orders, or a weaker planner or single-agent arm winning parent outcomes at equal spend. <!-- T-03 E-2 B-04 -->
