## Where Decomposition Fails {#sec-8-10}

Splitting earns parallelism only along real seams. Cutting across seams breaks clarity and spends more attention than keeping work whole. <!-- index: over-decomposition; tightly coupled change; exploratory work -->

### Work That Is One Thought {#sec-8-10-1}

Certain edits hold one indivisible invariant that fractures under parallel ownership. Refactoring operator precedence inside a recursive-descent parser demands steady consistency across every grammar rule. Brooks wrote that sequentially constrained tasks resist partitioning across extra hands, and that conceptual integrity weakens whenever uncoordinated minds divide one core design [@brooks1975, ch. 2, 17; ch. 4, 42]. <!-- L-55a --> Assign a single-thought refactor to one worker inside one leaf, even across a long source file, instead of inventing artificial splits.

### Exploratory Work {#sec-8-10-2}

Workplans need known contracts on both sides of each seam. Probing an undocumented shipping-carrier rate API with a seven-leaf graph upfront freezes speculative interfaces. <!-- illustrative --> Every disproved guess invalidates downstream orders the moment real responses arrive. Run a time-boxed, read-only spike first to gather schemas and fixtures. Then discard scratch notes and plan properly.

### Tightly Coupled Change {#sec-8-10-3}

Whenever one cross-cutting decision touches dozens of call sites together, Parnas's modularity criterion warns against forcing disjoint leaves prematurely [@parnas1972, 1058]. <!-- L-55b --> Converting a synchronous request helper to an asynchronous signature forces callers, mocks, and error handlers to shift in lockstep. Carving that edit by directory spawns brittle adapter shims that inflate your diff temporarily only to disappear later. Still, test coupling claims skeptically, because engineers sometimes invoke coupling to avoid mapping real boundaries. Ask whether one narrow facade can isolate the seam first.

### Over-Decomposition and Its Coordination Cost {#sec-8-10-4}

Here, over-decomposition means cutting too many leaves for the coordination they need, distinct from fine-grained task sizing in high-performance computing. Splitting a thirty-line regex tweak into five leaves, or carving one SQL window-function query into five temporary-table scripts, creates wiring larger than the edit itself. <!-- illustrative --> Linting, queuing, and merging twenty tiny leaves consumes far more attention than handling two coherent ones, echoing Chapter 10 on pairwise coordination cost. <!-- spine illustrative --> Table 8-2 maps each shape to its safer alternative. <!-- spine -->

Table: Table 8-2. Four shapes of work where decomposition fails and the safer alternative.

| Work shape | Diagnostic sign | Failure if split | Alternative |
| -------- | -------- | -------- | -------- |
| One thought | Indivisible invariant | Broken integrity and glue | One worker, one leaf |
| Exploratory | Unknown seam or API | Premature wrong interfaces | Read-only spike first |
| Tightly coupled | Decision spans many files | Merge and contract churn | Wider leaf, stronger tier |
| Over-decomposed | Wiring outweighs edits | Review and merge drag | Merge adjacent leaves |

<!-- spine -->
