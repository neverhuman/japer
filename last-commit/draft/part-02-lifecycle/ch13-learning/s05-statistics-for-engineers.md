## Statistics for Engineers {#sec-13-5}

Raw pass rates flatter small runs until intervals and paired counts show how quickly noise mimics progress.

### Rates and Intervals {#sec-13-5-1}

Compute Wilson's 1927 95% interval instead of shipping bare ratios [@wilson1927]. <!-- L-08 --> For fraction `p` on `n` cases (`z = 1.96`), `center = (p + z^2 / 2n) / (1 + z^2 / n)` and `half-width = (z / (1 + z^2 / n)) * sqrt(p(1 − p)/n + z^2 / (4n^2))` [@wilson1927]. <!-- L-08 --> On an illustrative flake check, 8 of 10 passing (80.0%) yields `z^2/n = 0.384`, center `0.717`, half-width `0.227`, or 49.0% to 94.3%. <!-- illustrative --> At 40 of 50 (80.0%), center hits `0.779` and half-width `0.109`, yielding 67.0% to 88.8%. <!-- illustrative --> It captures sampling error under independent trials, so repo clustering widens it [@wilson1927]. <!-- L-08 -->

### Paired Comparisons {#sec-13-5-2}

Unlike a contractor who recalls ticket one, your two agent setups share a frozen commit with zero carryover memory. <!-- illustrative --> Compare Setup A and B on 50 shared cases, where 36 pass both, 6 fail both, 2 pass only A, and 6 pass only B. <!-- illustrative --> That puts A at 38 of 50 (76.0%) and B at 42 of 50 (84.0%), up +8.0 percentage points. <!-- illustrative --> Those 42 ties cancel, leaving 8 discordant pairs (6 versus 2), the setting behind McNemar's test [@mcnemar1947]. <!-- L-89 illustrative --> Exact two-sided binomial probability is 74 of 256 (`p = 0.289`), and the Newcombe method-10 paired 95% interval runs −3.8 to +20.0 percentage points. <!-- illustrative -->

### Selection Exposure and Sealed Splits {#sec-13-5-3}

*Selection exposure*{.def} is the upward bias that enters a reported score when the same evaluation data used to choose or tune a setup is reused to estimate how well that setup performs [@cawley2010]. <!-- L-90 --> Building on established cross-validation practice, Cawley and Talbot showed that reusing selection-touched data leaves test records "no longer statistically pure" [@cawley2010]. <!-- L-90 --> Applying that caution to agent suites explains the `selection_exposed_validation` tag from the opening status file [@dope-status]. <!-- R-DP-07 --> The cure is a *sealed split*{.def}, a held-out partition disjoint from every development family that stays unopened until a single pre-registered decision check runs.

### When the Interval Includes Zero {#sec-13-5-4}

Crossing zero shows the observations stay compatible with zero gain or a loss, never that two setups are equivalent. Deterministic regressions still block merges on a single reproducible bug, while large paired counts govern noisy stochastic lifts, and rerunning identical cases lowers run noise without expanding task families.

Consider a concrete comparison from DOPE (examined in full in Section 13.10), which fits a compact generative program to a private table so outside teams can train on synthetic rows without viewing raw records [@dope-readme]. <!-- R-DP-01 R-DP-04 --> Its strongest open tabular baseline is Adversarial Random Forests (ARF), a tree-based density generator that models tabular distributions without a byte-size cap [@dope-readme]. <!-- R-DP-02 R-DP-03 --> Figure 13-3 plots DOPE v3 minus ARF on selection-exposed development splits: the point estimate lands at +10.8 points, yet its 95% interval spans −3.5 to +29.5 points and crosses zero [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 --> <!-- index: Wilson interval; confidence interval; paired comparison; McNemar test; discordant pairs; selection exposure; sealed split -->

![Figure 13-3. Paired score difference between DOPE v3 and ARF on selection-exposed development splits, with its 95% interval crossing zero (DOPE repository, read December 10, 2026).](../figures/ch13/fig-13-3-interval-includes-zero.svg){#fig-13-3 alt="A horizontal point-and-interval dot plot spanning minus 10 to plus 35 points, labeled Paired score difference, DOPE v3 minus ARF, in points. A shaded region left of zero is labeled ARF ahead, a white region right of zero is labeled DOPE v3 ahead, and a thick dashed vertical line marks zero, labeled No difference. A single horizontal 95 percent interval bar with vertical end caps runs from minus 3.5 to plus 29.5, with a filled diamond at plus 10.8. A callout notes that the interval crosses zero and the lead is not established. A bordered note box below states that results come from selection-exposed development splits across 29 of 33 status rows at 4x sampling, dataset count not stated in README, sealed private panel not run, and status HOLD under the v4 bar."}

<!-- R-DP-03 R-DP-07 R-DP-08 -->

> **Run the Numbers.** Suppose you want to detect a 5 percentage-point pass-rate lift from 0.80 to 0.85 with an independent-case eval suite. <!-- illustrative -->
>
> - Two-sided significance level: alpha = 0.05 (z = 1.960). <!-- illustrative -->
> - Power: 0.80 (z = 0.842), where (1.960 + 0.842) squared equals 7.849 using unrounded z. <!-- illustrative -->
> - Unpaired variance term: 0.80 × 0.20 + 0.85 × 0.15 = 0.2875. <!-- illustrative -->
> - Unpaired count (unpooled normal approximation): 7.849 × 0.2875 / 0.05 squared = 902.6, or 903 cases per arm (1,806 runs, while pooled-null yields 906). <!-- illustrative -->
> - Paired on identical cases, assuming 0.15 disagree (0.10 fail-to-pass, 0.05 pass-to-fail, Connor approximation): unrounded 468.57, or 469 shared cases (938 runs, while Wald yields 464). <!-- illustrative -->
>
> Assumes independent, single-run binary trials. Clustering by repository or task family demands more cases. <!-- index: Run the Numbers -->

> **Failure File.** **What happened.** On its development report splits at 4x sampling, DOPE v3 posted a positive point estimate over ARF whose paired 95% confidence interval still crossed zero, while its status ledger flagged those development entries as selection-exposed validation [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 -->
>
> **What it cost.** The project couldn't claim a lead over its strongest tabular baseline or promote the release on that score. <!-- R-DP-03 R-DP-08 -->
>
> **What changed.** The README printed the zero-crossing interval in the exact same sentence as the point estimate, and scientific status stayed at HOLD pending a sealed panel [@dope-readme; @dope-scoreboard-v4]. <!-- R-DP-03 R-DP-08 spine --> <!-- index: Failure File -->

### Reporting Like You Mean It {#sec-13-5-5}

Include five items on every score line, covering count before rate, denominator and unit, uncertainty interval (noting zero crossings), named grader, and split status. I treat an interval that crosses zero as a hold, never as a slight win [AUTHOR: approve]. In Admiralty, the reference harness, the legacy metric dictionary warns fleet leads that its task first-pass metric comes from a self-reported, selected ledger cohort with non-comparable pre-unification rows and must not be framed as independently verified acceptance [@admiralty-metric-dictionary] [DECISION: D-13]. <!-- R-AD-07 -->
