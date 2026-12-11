## The Decomposition Thesis {#sec-8-1}

Putting stronger reasoning ahead of cheaper execution frames the core claim here [DECISION: D-34]. <!-- index: tier; decomposition; T-03; conceptual integrity -->

> **Thesis.** I believe the strongest model belongs in the plan. Small models belong in the patch. <!-- T-03 -->
>
> **Evidence today.** A routing rule, a plan linter, and a benchmark design. No live comparison. <!-- T-03 B-04 -->
>
> **Test.** E-2, crossing two planner tiers against two worker tiers at matched spend beside a single-agent arm. <!-- T-03 E-2 -->

<!-- index: Thesis -->

### Plan with the Frontier, Build with the Small {#sec-8-1-1}

A *tier*{.def} means a class of model by capability and cost: frontier, mid, small, or your own. <!-- spine --> Under Principle 3, your team points the frontier tier at cross-repository invariants and seam cuts, freeing small models to finish bounded patches behind automated checks. <!-- spine --> Frederick Brooks argued that conceptual integrity governs system quality, urging that architecture flow from one coherent mind and stay separated from implementation work [@brooks1975, ch. 4, 42, 44]. <!-- L-55a --> Mapping Brooks's architect onto a frontier-tier planner extends his human-team idea to agent fleets. A weaker planner could suffice whenever strict repository canon under Principle 9 already pins down every module boundary in advance. <!-- spine --> I treat T-03 as a testable thesis, never settled dogma [AUTHOR: approve]. <!-- T-03 -->

### Why a Plan Error Multiplies {#sec-8-1-2}

Suppose you rename a REST pagination cursor across twelve endpoint handlers, or divide a tax-filing schema across twelve state calculators. <!-- illustrative --> One worker misreading its leaf fails one check and reruns locally. When the planner writes the wrong cursor field name into the shared schema, all twelve workers faithfully propagate that exact defect in parallel. <!-- illustrative --> Each leaf consumes generation tokens, verification runs, and triage time before a replan fixes the source mistake. Figure 8-2 contrasts flat local rework against shared plan rework. <!-- illustrative -->

![Figure 8-2. Illustrative rework in leaf-cycles for one worker error versus one shared plan error across four leaf counts.](../figures/ch08/fig-08-2-plan-error-fanout.svg){#fig-8-2 alt="Two-part illustrative diagram and grouped bar chart on a zero baseline comparing local worker error with shared plan error at leaf counts 1, 7, 20, and 70. Above the chart, a left tree marks one leaf hatched for retry while a right tree marks the plan root filled with dashed arrows to every leaf. In the bar chart, light-gray solid bars for one worker error stay at 1 leaf-cycle across all four leaf counts, while hatched accent bars for one shared plan error rise to 1, 7, 20, and 70 leaf-cycles, excluding one replan pass."}

<!-- illustrative -->

> **Run the Numbers.** Assume every leaf execution pass and every replan pass costs 1 equal illustrative unit, serving strictly as a placeholder instead of a measured billing rate or real token tariff. <!-- illustrative --> One faulty worker edit stays pinned to a single leaf and costs 1 unit to rerun after fixing. <!-- illustrative --> One shared plan error spanning 7 leaves burns 7 leaf units plus 1 replan pass, totaling 8 units. <!-- illustrative --> At 70 leaves, that single mistake burns 70 leaf units plus 1 replan pass, totaling 71 units, while review hours climb alongside it. <!-- illustrative -->

<!-- index: Run the Numbers -->

### What the Thesis Predicts, and What Would Refute It {#sec-8-1-3}

Thesis T-03 predicts that pairing a stronger planner with a weaker worker matches or outperforms spend-matched alternatives on integrated parent orders. <!-- T-03 --> That claim rests strictly on fan-out mechanism while B-04 and E-2 stay open. <!-- B-04 E-2 --> Two outcomes would refute it cleanly. Strong leaf pass rates beside failing integrated parent orders would expose flawed boundaries, while winning parent outcomes from a weaker planner or a single-agent arm at equal spend would overturn T-03. <!-- T-03 E-2 -->
