## The Anatomy of an Invention Loop {#sec-15-2}

Every working search wires four parts inside a fixed spending cap.

### Generator, Evaluator, Selector, Archive {#sec-15-2-1}

An *invention loop*{.def} is a four-part closed search loop combining a generator, an evaluator, a selector, and an archive under a fixed budget. <!-- spine --> Omit one part and the loop loses justification, because proposing without scoring guesses blindly, scoring without selecting stalls, and selecting without archiving replays dead ends. The generator emits a concrete edit, such as a regex reduction or warehouse slotting rule, and the evaluator scores it against a locked check. Next, the selector keeps or drops it by rule, while the archive logs both the candidate diff and its failure mode so future rounds explore fresh geometry. Keeping only the champion saves trivial disk space while destroying provenance and diversity.

### The Budget {#sec-15-2-2}

A *campaign*{.def} is one bounded run of an invention loop: an objective, an evaluator, a budget, a control, and a result. <!-- spine --> Declare that budget in evaluations, clock hours, or dollars beforehand. Under Part I's multiplier rule, you state the numerator, denominator, baseline, window, and judge instead of compounding ratios. Cap a dictionary tuner at 500 replays or a toolpath search at two hours, then hand the identical cap to your control. <!-- illustrative --> Stopping once a curve looks flattering creates optional-stopping bias and rewards noise.

### What Is Kept, and the Discard Pile {#sec-15-2-3}

The *discard pile*{.def} holds every evaluated candidate inside the budget that went unkept, stored in the archive as part of the result. <!-- spine --> Losers supply half the truth. A fitness curve stripped of discards hides crashes and survivorship bias. <!-- B-13 --> Any discovery claim requires evaluator, budget, control, and discards on one page. This chapter carries zero certified production results meeting all four gates [A-09]. <!-- R-OT-02 B-13 --> Storage stays cheap when you save hashes, diffs, and error codes for 98 dropped query plans beside 2 survivors, or for culled antenna meshes. <!-- illustrative --> Figure 15-2 attaches one audit question to every loop part, budget bar, discard track, and control lane. <!-- spine -->

![Figure 15-2. The four parts of an invention loop, its pre-declared budget, its discard path, its equal-budget control track, and the audit question attached to each part.](../figures/ch15/fig-15-2-invention-loop.svg){#fig-15-2 alt="Horizontal architectural diagram of an invention loop. A top bar labeled Budget spans four connected boxes running left to right: Generator, Evaluator marked locked with a double border, Selector, and Archive with a striped edge. One short audit question sits beneath each box and beside the budget bar. From Selector, a solid line exits to kept changes entering the integration gate and a dashed line sends the discard pile into Archive, which feeds back to Generator. A dotted bottom lane labeled control runs equal-budget random search through the same evaluator and archive."}

<!-- spine --> <!-- index: invention loop; campaign; discard pile -->
