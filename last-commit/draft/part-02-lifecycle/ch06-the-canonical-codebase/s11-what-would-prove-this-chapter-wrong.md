## What Would Prove This Chapter Wrong {#sec-6-11}

This chapter's central claim rests on a clear causal mechanism, supported today by a controlled 12-task pilot while live production cohorts remain open under E-3. <!-- E-3 -->

> **Thesis.** I believe a canonical, low-entropy codebase with fewer languages makes agents succeed more often and at lower cost. <!-- T-02 -->
>
> **Evidence today.** A clear mechanism, a pre-1.0 standard, stack synthesis rubrics, and a 12-task E-3 pilot whose +25.0 pp confidence intervals cross zero. <!-- R-JK-01 R-JK-11 E-3 -->
>
> **Test.** E-3 runs matched unseen tasks across repository families at different conformance levels while holding model tier, hidden tests, and budget constant. Any family consistently losing under the canon counts against the thesis once live migration cohorts run. <!-- E-3 B-05 --> <!-- index: Thesis; T-02 -->

### The Hypothesis and Its Mechanism {#sec-6-11-1}

Fewer open branches, mapped checks, and fast compiler rejection explain why a canon ought to help, yet mechanism is a reason to test rather than proof of gain. No published production cohort yet links higher canon conformance or lower language count to higher merge rates after map upkeep. <!-- E-3 B-05 --> Fair tests pit canonical code against competent ordinary repositories, never against broken code, because language count alone is not an entropy score. <!-- E-3 -->

### The Experiment {#sec-6-11-2}

Experiment E-3 pits three competent repository arms against identical unseen tasks while holding model tier, hidden tests, and run budget fixed (Figure 6-7). <!-- E-3 B-05 -->

![Figure 6-7. Controlled canon-conformance pilot (E-3, 12 matched tasks across canonical Python, competent non-canonical Python, and 3-language polyglot Python+C11+Node repositories, mid tier, December 11, 2026), showing pass and localization rates (Panel A) and paired Newcombe 95% confidence intervals spanning zero at n = 12 (Panel B) (experiments/e03_canon_outcomes/).](../figures/ch06/fig-06-7-canon-outcomes-pilot.svg){#fig-6-7 alt="Two-panel vector empirical chart titled Canon conformance pilot comparing three competent repository arms on 12 matched unseen tasks at mid tier on December 11, 2026. Panel A compares sealed pass rate and exact localization rate across arms: Canon single-lang passed 12 of 12 (100.0 percent), Non-canon competent passed 9 of 12 (75.0 percent), and Polyglot 3-lang (Python, C11, Node) passed 9 of 12 (75.0 percent). All 6 of 6 failures were localization misses, and baseline tests stayed green in 36 of 36 runs. Panel B plots paired Newcombe 95 percent confidence intervals: Canon minus Non-canon is plus 25.0 percentage points (interval minus 4.1 to plus 53.2, McNemar p equals 0.25), Canon minus Polyglot is plus 25.0 percentage points (interval minus 4.1 to plus 53.2, p equals 0.25), and Non-canon minus Polyglot is 0.0 percentage points (interval minus 32.5 to plus 32.5, p equals 1.00)."}

Our December 11, 2026 pilot (`experiments/e03_canon_outcomes/`, 36 sealed runs at mid tier) surfaced one clean mechanism. <!-- E-3 --> All 6 of 6 failures were localization misses where the worker edited the wrong module or missed a cross-file seam, tracking pass and fail outcomes one-to-one while baseline tests stayed green across all 36 runs. <!-- E-3 --> Canonical Python passed 12 of 12 tasks (100.0%), while competent non-canonical Python and the 3-language polyglot repository (Python, C11, and Node.js) tied at 9 of 12 (75.0%) each. <!-- E-3 --> The mapped arm also differed in typing discipline. The design cannot separate a map effect from a type effect; a paired test would change one while holding the other fixed. <!-- E-3 --> At n = 12 tasks per arm, every paired Newcombe 95% confidence interval in Figure 6-7 spans zero, so this +25.0 pp lead remains directional while live production migration cohorts remain open under E-3. <!-- E-3 B-05 -->

Before-and-after migrations must hold behavior constant, and Chapter 14 revisits the canon as a training curriculum. <!-- index: E-3; B-05 -->
