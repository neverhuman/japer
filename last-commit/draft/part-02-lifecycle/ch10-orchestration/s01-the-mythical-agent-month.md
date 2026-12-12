## The Mythical Agent-Month {#sec-10-1}

Adding concurrent workers multiplies coordination drag faster than finished code unless file boundaries stay strictly disjoint.

### Why Many Agents {#sec-10-1-1}

Parallel workers cut calendar time across an already decomposed workplan, letting isolated parser fixes and test suites advance together instead of waiting in one queue. In a semiconductor fab, parallel chambers lift wafer output only when lot recipes stay independent and metrology matches arrival rates. Software fleets obey that same rule, turning idle provider quota into shorter lead times. <!-- index: fleet; parallelism -->

### Coordination Cost Does Not Go Away {#sec-10-1-2}

Fast code emission never repeals coordination math. In *The Mythical Man-Month*, Frederick Brooks introduced his law as an outrageous oversimplification: "Adding manpower to a late software project makes it later" [@brooks1975, 25]. <!-- L-06 --> When every part of a job must align with every other part, Brooks noted that pairwise intercommunication effort grows quadratically as *n*(*n* − 1)/2 [@brooks1975, 18]. <!-- L-06 --> Merge conflicts, stale context, rebase storms, and human triage still charge that quadratic tax across coding agents. I have seen parallel workers touch one shared module and spend a shift undoing each other's patches. <!-- index: coordination cost; Brooks's law -->

### What Parallelizes and What Does Not {#sec-10-1-3}

Your workplan from Chapter 8 decides what scales horizontally. Disjoint leaves owning separate files and local checks run cleanly side by side, while shared contracts, locking schema migrations, cross-cutting rewrites, and final integration gates stay serial. Parallelism belongs to your task graph, never to a concurrency slider turned up over a blurry plan.
