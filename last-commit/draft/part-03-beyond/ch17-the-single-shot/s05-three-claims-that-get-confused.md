## Three Claims That Get Confused {#sec-17-5}

Someone tells you a model answered a hard engineering task straight away. I watch technical reviews merge speed with invention in routine product demos, so I split that remark into three separate checks before trusting a result [AUTHOR: approve]. Any two of those claims can hold while the third collapses. <!-- spine -->

### It Arrives in One Pass {#sec-17-5-1}

Fast delivery checks emission mechanics alone. Did your solver emit syntactically valid, buildable code ahead of any diagnostic, score, or retry prompt? Measuring wall-clock latency from specification arrival to hash-committed bytes settles speed cleanly. Pause before cheering that timer, because a generator returning a blank stub finishes in microseconds while producing empty output.

### It Is New {#sec-17-5-2}

Originality separates genuine construction from picking off an existing shelf. In 1976, John Rice formalized *algorithm selection* across four spaces `(P, F, A, Y)`, using problem features `F` to select an algorithm from set `A` while performance map `p: A x P -> Y` sends each algorithm-instance pair to performance measures in `Y` [@rice1976]. <!-- L-63c --> Selection over closed `A` generalizes thoughtfully instead of caching blindly, the way a cache-eviction selector picking LRU over LFU on unseen workloads extracts strong efficiency from known code. Catalog choice often meets operational targets, yet constructive novelty requires an artifact outside closed `A`, gauged by syntax-tree or edit distance. <!-- index: algorithm selection -->

### It Is Useful on Problems It Has Not Seen {#sec-17-5-3}

Held-out utility checks whether those exact committed bytes beat baselines on task families absent from training. Figure 17-3 maps all three claims beside their tests, measures, and December 10, 2026 baseline tracks, with the right bracket demanding all three on one artifact. <!-- B-10 E-7 --> Checking delivery in one pilot and utility in another leaves the joint claim wide open until one protocol tests all three on the same bytes. <!-- B-10 -->

![Figure 17-3. Three single-shot claims, tests, measures, and tracks as of December 10, 2026, showing separate unpublished tracks (†) and an unrun joint test.](../figures/ch17/fig-17-3-three-claims-matrix.svg){#fig-17-3 alt="A three-row grid with four columns titled Claim, Question and test, Measure, and Status Dec 2026. Row 1, marked with a square icon and solid border, pairs One-pass delivery with Emitted executable before feedback, Latency and build pass, and Pilot track A symbol. Row 2, marked with a hollow circle and dashed border, pairs Constructive novelty with Outside closed recipe inventory, Edit or AST distance, and Open not tested. Row 3, marked with a triangle icon and dotted border, pairs Held-out utility with Beats baselines on unseen family, Margin vs. control, and Separate pilot B symbol. A bold vertical bracket ties all three rows to a dashed bottom banner reading Joint claim on the same committed bytes: E-7 not run and no independent replay, with a note marking unpublished author manuscripts."}
