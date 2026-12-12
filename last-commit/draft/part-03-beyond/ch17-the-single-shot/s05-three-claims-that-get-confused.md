## Three Claims That Get Confused {#sec-17-5}

Someone tells you a model answered a hard engineering problem on its first reply. I watch technical reviews blur speed with invention in routine demos, so I split that remark into three independent checks before trusting a score. Any two can pass while the third fails. <!-- spine -->

### It Arrives in One Pass {#sec-17-5-1}

First-artifact delivery measures emission mechanics alone: did the solver emit buildable code ahead of any external score, diagnostic, or retry? Measuring wall-clock latency from specification arrival to hash-committed bytes settles delivery cleanly. Pause before celebrating that timer, because a generator returning an empty stub finishes fast while delivering empty output.

### It Is New {#sec-17-5-2}

Constructive novelty separates synthesis from pulling a routine off a shelf. John Rice formalized *algorithm selection* across four spaces `(P, F, A, Y)`, using problem features `F` to pick from catalog `A` under performance map `p: A x P -> Y` [@rice1976]. Picking LRU over LFU on unseen workloads generalizes well and can deliver high operational utility from existing code, yet constructive novelty asks whether the emitted artifact sits outside closed catalog `A`, measured by AST or edit distance. <!-- index: algorithm selection -->

### It Is Useful on Problems It Has Not Seen {#sec-17-5-3}

Held-out utility checks whether those exact committed bytes beat baselines on task families absent from training. Figure 17-3 maps all three claims beside their tests, measures, and recorded tracks, with the right bracket demanding all three on one artifact (piloted across four automated arms in Figure 17-5). <!-- B-10 E-7 --> Checking delivery in one pilot and utility in another leaves the joint claim open until one protocol scores all three on identical bytes. <!-- B-10 -->

![Figure 17-3. Three single-shot claims, tests, measures, and recorded baseline tracks as of December 10, 2026, pointing to the four-arm E-7 pilot in Figure 17-5 while keeping the human-expert arm and independent replay open.](../figures/ch17/fig-17-3-three-claims-matrix.svg){#fig-17-3 alt="A three-row grid with four columns titled Claim, Question and test, Measure, and Status Dec 2026, carrying a top-right dashed badge reading Pilot: Fig. 17-5. Row 1, marked with a square icon and solid border, pairs One-pass delivery with Emitted executable before feedback, Latency and build pass, and Pilot track A dagger. Row 2, marked with a hollow circle and dashed border, pairs Constructive novelty with Outside closed recipe inventory, Edit or AST distance, and Open not tested. Row 3, marked with a triangle icon and dotted border, pairs Held-out utility with Beats baselines on unseen family, Margin vs. control, and Separate pilot B dagger. A bold vertical bracket ties all three rows to a dashed bottom banner reading Joint test on one committed artifact (4-arm pilot: Fig. 17-5), noting that the human arm and replay stay open and separate tracks never test the same bytes, above a pairwise counterexample table and footnote marking unpublished author manuscripts."}
