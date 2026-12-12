## Statistics for Engineers {#sec-13-5}

Raw pass rates flatter tiny samples until confidence intervals and paired counts expose how fast noise mimics progress.

### Intervals, Paired Tests, and Selection Exposure {#sec-13-5-1}

Compute Wilson's 1927 95% confidence interval instead of bare ratios [@wilson1927]. <!-- L-08 --> For pass fraction `p` across `n` cases (`z = 1.96`), `center = (p + z^2 / 2n) / (1 + z^2 / n)` and `half-width = (z / (1 + z^2 / n)) * sqrt(p(1 − p)/n + z^2 / (4n^2))` [@wilson1927]. <!-- L-08 --> Passing 8 of 10 cases (80.0%) spans 49.0% to 94.3% [@wilson1927]. <!-- L-08 illustrative --> Passing 40 of 50 (80.0%) narrows to 67.0% to 88.8%, and repository clustering widens those bounds further [@wilson1927]. <!-- L-08 illustrative -->

Because stateless workers run identical frozen commits without carryover memory, compare Setup A and Setup B on the exact same tasks. Suppose across 50 shared coding tasks, 36 pass both, 6 fail both, 2 pass only A, and 6 pass only B. <!-- illustrative --> Setup A clears 38 of 50 (76.0%) and Setup B clears 42 of 50 (84.0%), a +8.0 percentage-point gap. <!-- illustrative --> The 42 ties cancel, leaving 8 discordant pairs (6 versus 2) for McNemar's test (`p = 0.289`, Newcombe paired 95% interval −3.8 to +20.0 pp) [@mcnemar1947]. <!-- L-89 illustrative -->

*Selection exposure*{.def} is the upward bias entering any score when data used to pick or tune a setup also reports its performance [@cawley2010]. <!-- L-90 --> Cawley and Talbot showed that reusing selection-touched data leaves test records "no longer statistically pure" [@cawley2010]. <!-- L-90 --> In coding-agent engineering, tuning prompts on a visible 50-task dev suite until pass rates climb and then citing that score to justify rollout commits selection exposure. <!-- illustrative --> Close that loophole with a *sealed split*{.def}: a disjoint held-out partition opened once for a pre-registered promotion check.

### Equivalence Testing for Coding-Agent Promotions {#sec-13-5-2}

Never treat a confidence interval crossing zero as statistical "parity" or equivalence. Daniël Lakens established in 2017 that failing to reject zero difference never establishes that two methods match [@lakens2017]. Establishing noninferiority or equivalence demands declaring an explicit bound beforehand and running two one-sided tests (TOST) so the entire confidence interval sits strictly inside that region [@lakens2017].

Apply this directly to coding-agent swaps. Suppose you compare a cheaper model tier or trimmed harness against your baseline across 100 paired repository tasks, pre-registering a noninferiority bound of −2.0 percentage points (accepting at most 2 fewer passes per 100 tasks). <!-- illustrative --> If the paired 95% interval lands at `[−3.2, +1.8]` percentage points, zero lies inside the interval, yet −3.2 breaches your −2.0 floor. <!-- illustrative --> Under TOST, you report *"no detected difference within the observed interval"* and hold promotion instead of shipping a silent regression [@lakens2017]. Figure 13-3 shows the same zero-crossing hold in DOPE's development splits (+10.8 points, 95% interval −3.5 to +29.5) [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 --> Print five fields on every score line: count before rate, denominator and unit, interval with any TOST margin [@lakens2017], named grader, and split status. I treat an unmargined zero crossing as a hold, matching Admiralty's metric rule that self-reported cohort rates never substitute for independent acceptance [@admiralty-metric-dictionary]. <!-- R-AD-07 --> <!-- index: Wilson interval; confidence interval; paired comparison; McNemar test; discordant pairs; selection exposure; sealed split; TOST; equivalence testing -->

![Figure 13-3. Paired score difference between DOPE v3 and ARF on selection-exposed development splits, with its 95% interval crossing zero (DOPE repository, reviewed December 2026).](../figures/ch13/fig-13-3-interval-includes-zero.svg){#fig-13-3 alt="Horizontal dot-and-interval plot showing DOPE v3 minus ARF at plus 10.8 points with a 95 percent interval from minus 3.5 to plus 29.5 crossing zero on selection-exposed development splits."}

<!-- R-DP-03 R-DP-07 R-DP-08 -->

> **Run the Numbers.** [MODEL] Sample size to detect a 5 percentage-point lift from 0.80 to 0.85 at alpha = 0.05 (`z = 1.960`) and power = 0.80 (`z = 0.842`, sum squared = 7.849): <!-- illustrative -->
>
> - Unpaired variance: `0.80 × 0.20 + 0.85 × 0.15 = 0.2875`, requiring 903 independent cases per arm (1,806 runs). <!-- illustrative -->
> - Paired on identical cases (assuming 0.15 discordant pairs: 0.10 fail-to-pass, 0.05 pass-to-fail): 469 shared cases (938 runs), nearly cutting evaluation spend in half while repo clustering still requires larger samples. <!-- illustrative --> <!-- index: Run the Numbers -->

> **Failure File.** **What happened.** On selection-exposed development splits at 4x sampling, DOPE v3 posted a +10.8 point lead over ARF whose 95% interval crossed zero (−3.5 to +29.5) [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 -->
>
> **What it cost.** The project could not claim superiority over its strongest baseline or promote the release on that score. <!-- R-DP-03 R-DP-08 -->
>
> **What changed.** The README printed the zero-crossing interval beside the point estimate and held scientific status at HOLD pending a sealed panel [@dope-readme; @dope-scoreboard-v4]. <!-- R-DP-03 R-DP-08 spine --> <!-- index: Failure File -->
