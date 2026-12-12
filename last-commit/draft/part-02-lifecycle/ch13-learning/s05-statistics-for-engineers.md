## Statistics for Engineers {#sec-13-5}

Raw pass rates flatter tiny samples until intervals and paired counts expose how fast noise mimics progress.

### Rates and Intervals {#sec-13-5-1}

Compute Wilson's 1927 95% confidence interval instead of bare ratios [@wilson1927]. <!-- L-08 --> For pass fraction `p` across `n` cases (`z = 1.96`), `center = (p + z^2 / 2n) / (1 + z^2 / n)` and `half-width = (z / (1 + z^2 / n)) * sqrt(p(1 − p)/n + z^2 / (4n^2))` [@wilson1927]. <!-- L-08 --> Passing 8 of 10 cases (80.0%) spans 49.0% to 94.3%, while 40 of 50 (80.0%) narrows to 67.0% to 88.8%, and repository clustering widens those bounds further [@wilson1927]. <!-- L-08 illustrative -->

### Paired Comparisons {#sec-13-5-2}

Because stateless workers run identical frozen commits without carryover memory, compare Setup A and Setup B on the exact same cases. Across 50 shared cases where 36 pass both, 6 fail both, 2 pass only A, and 6 pass only B, A sits at 38 of 50 (76.0%) and B at 42 of 50 (84.0%), a +8.0 percentage-point gap. <!-- illustrative --> The 42 ties cancel, leaving 8 discordant pairs (6 versus 2) for McNemar's test (`p = 0.289`, Newcombe paired 95% interval −3.8 to +20.0 pp) [@mcnemar1947]. <!-- L-89 illustrative -->

### Selection Exposure and Sealed Splits {#sec-13-5-3}

*Selection exposure*{.def} is the upward bias entering any score when data used to pick or tune a setup is reused to report its performance [@cawley2010]. <!-- L-90 --> Cawley and Talbot showed that reusing selection-touched data leaves test records "no longer statistically pure" [@cawley2010]. <!-- L-90 --> That mechanism explains DOPE's `selection_exposed_validation` tag [@dope-status]. <!-- R-DP-07 --> Close it with a *sealed split*{.def}, a disjoint held-out partition opened once for a pre-registered promotion check.

### When the Interval Includes Zero {#sec-13-5-4}

Never treat a confidence interval crossing zero as statistical "parity" or equivalence. As Daniël Lakens established in 2017, failing to reject a null difference of zero does not establish equivalence between two methods [@lakens2017]. Establishing equivalence or noninferiority requires declaring a meaningful equivalence bound beforehand (such as `delta = ±0.01` ROC-AUC) and testing both bounds via two one-sided tests (TOST) so the entire confidence interval falls inside that pre-registered region [@lakens2017]. Without a pre-registered margin clearing TOST, report *"no detected difference within the observed interval"* and hold promotion.

Figure 13-3 illustrates a zero-crossing interval from DOPE v3 versus Adversarial Random Forests (ARF) on selection-exposed development splits: the point lead sits at +10.8 points, yet its 95% interval runs −3.5 to +29.5 points across zero [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 --> <!-- index: Wilson interval; confidence interval; paired comparison; McNemar test; discordant pairs; selection exposure; sealed split; TOST; equivalence testing -->

![Figure 13-3. Paired score difference between DOPE v3 and ARF on selection-exposed development splits, with its 95% interval crossing zero (DOPE repository, reviewed December 2026).](../figures/ch13/fig-13-3-interval-includes-zero.svg){#fig-13-3 alt="Horizontal dot-and-interval plot showing DOPE v3 minus ARF at plus 10.8 points with a 95 percent interval from minus 3.5 to plus 29.5 crossing zero on selection-exposed development splits."}

<!-- R-DP-03 R-DP-07 R-DP-08 -->

> **Run the Numbers.** [MODEL] Sample size to detect a 5 percentage-point lift from 0.80 to 0.85 at alpha = 0.05 (`z = 1.960`) and power = 0.80 (`z = 0.842`, sum squared = 7.849): <!-- illustrative -->
>
> - Unpaired variance: `0.80 × 0.20 + 0.85 × 0.15 = 0.2875`, requiring 903 independent cases per arm (1,806 runs). <!-- illustrative -->
> - Paired on identical cases (assuming 0.15 discordant pairs: 0.10 fail-to-pass, 0.05 pass-to-fail): 469 shared cases (938 runs), nearly cutting evaluation spend in half while clustering by repo still requires larger samples. <!-- illustrative --> <!-- index: Run the Numbers -->

> **Failure File.** **What happened.** On selection-exposed development splits at 4x sampling, DOPE v3 posted a +10.8 point lead over ARF whose 95% interval crossed zero (−3.5 to +29.5) [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 -->
>
> **What it cost.** The project could not claim superiority over its strongest baseline or promote the release on that score. <!-- R-DP-03 R-DP-08 -->
>
> **What changed.** The README printed the zero-crossing interval beside the point estimate and held scientific status at HOLD pending a sealed panel [@dope-readme; @dope-scoreboard-v4]. <!-- R-DP-03 R-DP-08 spine --> <!-- index: Failure File -->

### Reporting Like You Mean It {#sec-13-5-5}

Print five items on every score line: count before rate, denominator and unit, uncertainty interval (stating zero crossings or pre-registered TOST margins [@lakens2017]), named grader, and split status. I treat an unmargined zero-crossing interval as a hold, never a quiet win. Admiralty's legacy metric dictionary reinforces the same honesty, warning leads that self-reported cohort pass rates cannot be framed as independent acceptance [@admiralty-metric-dictionary]. <!-- R-AD-07 -->
