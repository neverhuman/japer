## Amdahl's Law for Attention {#sec-3-3}

What happens to the rate of validated repairs if a worker can now generate a patch instantly? The answer depends on the attention the order still needs after the typing is gone.

### The Human-Serial Fraction {#sec-3-3-1}

Write *h* for the *human-serial fraction*{.def}, the share of each order's baseline attention that a person cannot hand off at the current rung. Hold the intake cohort and its validation yield fixed: the same fraction of orders passes in each period. At fixed validation yield, the *validation bound*{.def} says that if a fraction *h* of each unit of work needs a person's attention, leverage cannot exceed 1/*h*. <!-- spine --> <!-- index: human-serial fraction; validation bound -->

1. Before agents, divide total cohort attention by validated outcomes to get baseline hours per outcome, *T*. <!-- spine -->
2. With agents, apply the same judge and include failed work so new hours per validated outcome, *A*, covers at least the human floor *h*T. <!-- spine -->
3. Leverage compares validated-outcome rates, giving the dimensionless ratio (1 ÷ *A*) ÷ (1 ÷ *T*) = *T* ÷ *A* (a dimensionless multiple of the baseline rate at fixed validation yield). <!-- spine -->
4. Because *A* cannot fall below *h*T, *T* ÷ *A* cannot exceed *T* ÷ (*h*T) = 1/*h*. <!-- spine -->

Overhead is any human attention spent above that irreducible floor, expressed as a share of baseline attention, *o* = (*A* − *h*T) ÷ *T*, yielding realized leverage 1 ÷ (*h* + *o*). <!-- spine --> Lowering overhead moves you vertically toward the ceiling. Lowering *h* raises the ceiling itself. <!-- spine --> <!-- index: overhead -->

If validation yield changes between periods, separate labor saved from acceptance gains. Two orders taking 10 hours each before automation and 1 hour each afterward yield a tenfold rate gain if one passes in both periods, or a twentyfold gain if both pass afterward, tenfold from attention and twofold from yield. <!-- illustrative -->

Gene Amdahl argued in 1967 that the sequential fraction of a workload bounds what added processors can achieve [@amdahl1967, 483].^[He made the argument in words. The formula carrying his name was written down later.] <!-- L-15 --> Here your sequential resource is human attention. Once a reviewer hits capacity, more workers lengthen the queue without raising validated output.

In Figure 3-2, trace *h* falling left to right from 1 to one millionth against leverage *T* ÷ *A*. <!-- spine --> Each overhead curve (`o = 0.1`, `0.01`, and `0.001`) tracks the ceiling while *h* dominates, bends at *h* = *o* (half its plateau), and flattens at 10, 100, and 1,000 as *h* drops further. <!-- illustrative -->

![Figure 3-2. The validation bound and three illustrative overheads: at fixed validation yield, overhead lowers leverage below the ceiling.](../figures/ch03/fig-03-2-validation-bound.svg){#fig-3-2 alt="A chart with logarithmic axes. The horizontal axis shows h, the share of each order's baseline attention that a person cannot hand off, falling from 1 at the left to one millionth at the right. The vertical axis shows leverage, T divided by A, a dimensionless multiple of the baseline rate at fixed validation yield, ticked at each power of ten from 1x to 1,000,000x and starting at 0.6x slightly below tick 1x so the lowest curve begins inside the frame at 0.91x. A straight solid black line marks the ceiling, 1 divided by h, and the shaded hatched area above it is labeled not reachable. Three curves with distinct colors, dash patterns, and bend markers at h equals o show realized leverage, 1 divided by the sum of h and an overhead share, for overhead shares of one tenth, one hundredth, and one thousandth. Each follows the ceiling while h is large and approaches limits of 10x, 100x, and 1,000x. Two arrows show the two levers: lower h to raise 1 divided by h, and trim overhead o to approach 1 divided by h. A note reads: Illustrative arithmetic, not data, same work and same validation yield."}

When a dependency update passes CI, a reviewer must still confirm which upstream advisory applies, so automating applicability checks frees human attention where a faster test runner would save only machine seconds.

### The Span of Supervision {#sec-3-3-2}

The *span of supervision*{.def} is the share of *h* that grows with the number of concurrent streams a person supervises. <!-- index: span of supervision --> In a paper published in 1933 and reprinted in 1937, V. A. Graicunas tied supervisory limits to what psychologists called "the span of attention" [@graicunas1937, 184]. <!-- L-16 --> Launching another agent takes one command, yet once arrivals outpace validation you accumulate unread queues or rubber-stamped approvals, the comprehension debt addressed in Chapter 11. Require each worker to return a reproducible fixture and its verification evidence so the reviewer inspects fixture fidelity rather than re-running broken commands by hand.

### Coordination as a Tax on Every Rung {#sec-3-3-3}

Suppose two workers update dependencies in the same lockfile and both pass on the old main branch. <!-- illustrative --> After the first merge, the second resolves a conflicting transitive version, forcing manual reconciliation that must be charged to the parent order. Compare that reconciliation tax against assigning both updates to one worker before fanning out blindly. <!-- illustrative -->
