## Where Decomposition Fails {#sec-8-10}

Splitting earns parallelism only along real seams. Cutting across them spends more human attention on wiring than keeping the job whole. <!-- index: over-decomposition; tightly coupled change; exploratory work -->

Some edits hold one indivisible invariant that fractures under parallel ownership, such as refactoring operator precedence inside a recursive-descent parser. Brooks noted that sequentially constrained tasks resist partitioning and lose conceptual integrity when split across uncoordinated actors [@brooks1975, ch. 2, 17; ch. 4, 42]. <!-- L-55a --> Assign a single-thought refactor to one worker in one leaf.

Workplans also require known seams on both sides. Splitting an undocumented external API probe into seven leaves freezes speculative interfaces that collapse the instant live responses arrive. <!-- illustrative --> Run a time-boxed, read-only spike first to capture schemas and fixtures, discard scratch notes, and plan afterward. Similarly, when one cross-cutting shift touches dozens of call sites together (converting a synchronous helper to async), Parnas's modularity criterion warns against premature cuts [@parnas1972, 1058]. <!-- L-55b --> Still, test coupling claims skeptically by asking whether one narrow facade can isolate the seam first.

Over-decomposition occurs when slicing produces more coordination overhead than value. Splitting a thirty-line regex edit into five leaves creates wiring larger than the diff itself, echoing Chapter 10's coordination math. <!-- spine illustrative --> Table 8-2 matches each shape to its safer alternative. <!-- spine -->

Table: Table 8-2. Four shapes of work where decomposition fails and the safer alternative.

| Work shape | Diagnostic sign | Failure if split | Alternative |
|----------------|------------------------|--------------------------|-------------------------|
| One thought | Indivisible invariant | Broken integrity and glue | One worker, one leaf |
| Exploratory | Unknown seam or API | Premature wrong interfaces | Read-only spike first |
| Tightly coupled | Decision spans many files | Merge and contract churn | Wider leaf, stronger tier |
| Over-decomposed | Wiring outweighs edits | Review and merge drag | Merge adjacent leaves |

<!-- spine -->
