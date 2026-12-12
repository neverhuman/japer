## The Anatomy of an Invention Loop {#sec-15-2}

Every working search wires four parts inside a fixed spending cap.

### Generator, Evaluator, Selector, Archive {#sec-15-2-1}

An *invention loop*{.def} is a four-part closed search loop combining a generator, an evaluator, a selector, and an archive under a fixed budget. <!-- spine --> Drop one part and the loop breaks: proposing without scoring guesses blindly, scoring without selecting stalls, and selecting without archiving replays dead ends. The generator emits a concrete candidate, such as a regex optimizer or a batch-scheduler rule, and the evaluator scores it against a locked check. The selector keeps or drops it by rule, while the archive stores both the diff and its failure trace so later rounds explore fresh regions instead of repeating crashes.

### The Budget {#sec-15-2-2}

A *campaign*{.def} is one bounded run of an invention loop: an objective, an evaluator, a budget, a control, and a result. <!-- spine --> Fix the budget in evaluations, wall-clock hours, or dollars before launch. Under Chapter 3's multiplier rule, you report numerator, denominator, baseline, window, and judge instead of stacking ratios. Cap a compression tuner at 500 replays or a kernel search at two hours, and give the identical cap to your control arm. <!-- illustrative --> Stopping early when a curve spikes creates optional-stopping bias and promotes noise.

### What Is Kept, and the Discard Pile {#sec-15-2-3}

The *discard pile*{.def} holds every evaluated candidate inside the budget that went unkept, logged in the archive as part of the result. <!-- spine --> Losers carry half the evidence. A fitness curve stripped of discards conceals crashes and survivorship bias. <!-- B-13 --> Storage stays cheap when you keep diffs, hashes, and exit codes for 98 dropped query plans beside 2 survivors. <!-- illustrative --> Figure 15-2 attaches one audit question to every loop component, the budget bar, the discard path, and the control lane. <!-- spine -->

![Figure 15-2. The four parts of an invention loop, its pre-declared budget, its discard path, its equal-budget control track, and the audit question attached to each part.](../figures/ch15/fig-15-2-invention-loop.svg){#fig-15-2 alt="Horizontal architectural diagram of an invention loop. A top bar labeled Budget spans four connected boxes running left to right: Generator, Evaluator marked locked with a double border, Selector, and Archive with a striped edge. One short audit question sits beneath each box and beside the budget bar. From Selector, a solid line exits to kept changes entering the integration gate and a dashed line sends the discard pile into Archive, which feeds back to Generator. A dotted bottom lane labeled control runs equal-budget random search through the same evaluator and archive."}

<!-- spine --> <!-- index: invention loop; campaign; discard pile -->
