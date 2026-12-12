## From Contract to Workplan {#sec-8-5}

Isolated leaves rarely deliver a full customer promise alone. Planning ties them into an ordered graph anchored back to every clause in the signed contract. <!-- index: workplan; dependency graph; integration order; parent-order rule -->

### The Parent Contract and Its Leaves {#sec-8-5-1}

A *workplan*{.def} is a dependency graph of work orders derived from one contract. <!-- spine --> Chapter 7 hands Planning its fixed input: the signed contract, its independent checks, and its four-axis authority grant. <!-- spine --> Every contract clause must map to at least one leaf, leaving zero orphaned obligations. Enforce the parent-order rule strictly: splitting a parent order into leaves can lift leaf pass rates without lifting parent pass rates, because the parent earns one final disposition only after integrated checks pass. <!-- spine --> Figure 8-4 maps W-17 into seven linted leaves with disjoint write paths, checks, and starting tiers. <!-- spine illustrative -->

![Figure 8-4. [LAB] Constructed contract W-17 mapped side by side to its seven-leaf workplan, showing owned paths, checks, starting tiers, and lint pass.](../figures/ch08/fig-08-4-contract-to-workplan.svg){#fig-8-4 alt="Side-by-side diagram for constructed order W-17 mapping five contract groups to seven dependency-linked leaves with disjoint write paths, declared checks, six small-tier leaves, and one mid-tier integration order, closing on a draft-three lint pass."}

<!-- spine illustrative -->

### The Dependency Graph {#sec-8-5-2}

Arrange leaves into a directed acyclic graph executed in topological waves. Root leaves launch concurrently in wave one, while downstream consumers wait until prerequisites clear green. Whenever two edits touch a shared seam, link them with a dependency edge so the scheduler serializes them cleanly instead of faking concurrency. <!-- spine -->

### Integration Orders {#sec-8-5-3}

An *integration order*{.def} is a leaf whose sole job is wiring completed upstream leaves and running the cross-leaf contract check. <!-- spine --> Producer leaves stay compact and cheap because each builds against pinned fixture seams. Adding an integration wave lengthens the critical path by one hop, a deliberate trade that isolates internal module bugs from broken cross-leaf seams immediately.

### What Stays Out of the Plan {#sec-8-5-4}

Stop elaborating the plan once cross-leaf interfaces, write paths, dependency edges, and checks are pinned. Following Parnas's boundary, freeze public data shapes, error semantics, and side-effect limits while leaving local helpers and control flow to the assigned worker [@parnas1972, 1054]. <!-- L-55b --> Dictating code line by line turns a frontier planner into a slow typist with no compiler.

> **Asset Note.** A linted workplan is a reusable blueprint capturing module boundaries, write ownership, and check bindings for one contract class. Stored beside its contract and checks, it lets teams regenerate a capability without rediscovering repository seams, feeding Chapter 20's generator inventory. <!-- spine -->

<!-- index: Asset Note -->
