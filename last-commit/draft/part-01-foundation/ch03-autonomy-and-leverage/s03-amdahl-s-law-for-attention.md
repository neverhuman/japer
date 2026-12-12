## Amdahl's Law for Attention {#sec-3-3}

What happens to the rate of validated repairs if a worker can now generate a patch instantly? The answer depends on the attention the order still needs after the typing is gone.

### The Human-Serial Fraction {#sec-3-3-1}

Write *h* for the *human-serial fraction*{.def}, the share of each order's baseline attention that a person cannot hand off at the current rung. Hold the intake cohort and its validation yield fixed: the same fraction of orders passes in each period. At fixed validation yield, the *validation bound*{.def} says that if a fraction *h* of each unit of work needs a person's attention, leverage cannot exceed 1/*h*. <!-- spine --> <!-- index: human-serial fraction; validation bound -->

1. Before agents, divide all attention spent on the cohort by its validated outcomes. Call that T hours per outcome. <!-- spine -->
2. With agents, apply the same judgment and count failed work too. The new hours per validated outcome, A, must cover the human floor *h*T. <!-- spine -->
3. Leverage compares validated outcomes per attention-hour, so it is (1 ÷ A) ÷ (1 ÷ T) = T ÷ A. <!-- spine -->
4. Because A is at least *h*T, T ÷ A is at most T ÷ (*h*T), which is 1/*h*. <!-- spine -->

Overhead is the attention above that floor. Express it as a share of baseline attention, *o* = (A − *h*T) ÷ T. Reducing overhead moves leverage toward its ceiling. Lowering the floor raises the ceiling. <!-- spine --> <!-- index: overhead -->

If yield changes, separate the gain per order from the change in acceptances.

Two orders take 10 hours each before automation and 1 hour each afterward. <!-- illustrative --> If one order passes in both periods, validated outcomes per hour rise tenfold. If both pass afterward, the rate rises twentyfold: tenfold from labor and twofold from yield. <!-- illustrative -->

Gene Amdahl argued in 1967 that the sequential part of a computation limits what added processors can gain [@amdahl1967, 483].^[He made the argument in words. The formula carrying his name was written down later.] <!-- L-15 --> Here the limiting resource is a person's attention. Once the reviewer is working at capacity, adding workers cannot raise the rate at which that reviewer decides. Count the changes waiting for review at the reporting cutoff.

In Figure 3-2, trace each curve rightward. Even as the human floor falls, the overhead you keep limits the gain.

![Figure 3-2. The validation bound and three illustrative overheads: at fixed validation yield, overhead lowers leverage below the ceiling.](../figures/ch03/fig-03-2-validation-bound.svg){#fig-3-2 alt="A chart with logarithmic axes. The horizontal axis shows h, the share of each order's baseline attention that a person cannot hand off, falling from 1 at the left to one millionth at the right. The vertical axis shows attention gain at fixed validation yield, T divided by A, a dimensionless multiple of the baseline rate. It is ticked at each power of ten from 1 to 1,000,000 and starting at 0.6 slightly below tick 1 so the lowest curve begins inside the frame at 0.91. A straight solid black line marks the ceiling, 1 divided by h, and the shaded hatched area above it is labeled not reachable. Three curves with distinct colors, dash patterns, and bend markers at h equals o show realized leverage, 1 divided by the sum of h and an overhead share, for overhead shares of one tenth, one hundredth, and one thousandth. Each follows the ceiling while h is large and approaches limits of 10, 100, and 1,000. Two arrows show the two levers: lower h to raise 1 divided by h, and trim overhead o to approach 1 divided by h. A note reads: Illustrative arithmetic, not data; compares the same work at the same validation yield."}

When a dependency update passes CI, its reviewer must still decide which upstream advisory applies. A faster test runner saves machine time, but checking applicability could save attention if the check catches an update you previously refused.

### The Span of Supervision {#sec-3-3-2}

The *span of supervision*{.def} is the part of *h* that grows with the number of streams a person keeps open. <!-- index: span of supervision --> In a paper published in 1933 and reprinted in 1937, V. A. Graicunas tied the number of people a supervisor can direct to what psychologists called "the span of attention" [@graicunas1937, 184]. <!-- L-16 --> You can start another agent with a command, but when arrivals outpace validation that worker adds to the queue without adding outcomes. When the span is exceeded, a person approves what they no longer understand, and Chapter 11 calls that cost comprehension debt.

If workers finish faster than a reviewer can reproduce faulty commands, measure how long reproduction takes. Let each worker return a fixture and its evidence. The reviewer now judges whether the fixture represents the user's environment, and its upkeep still counts.

### Coordination as a Tax on Every Rung {#sec-3-3-3}

Suppose two workers update dependencies in the same lockfile. <!-- illustrative --> Both patches pass on the old main branch. After the first merge, the second resolves a different transitive version. Charge the time spent reproducing and checking that combination to the parent order. On the next update, compare that cost with the attention it takes to assign one worker both changes. <!-- illustrative -->
