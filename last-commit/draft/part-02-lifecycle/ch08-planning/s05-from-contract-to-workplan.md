## From Contract to Workplan {#sec-8-5}

Isolated work orders seldom satisfy a complete customer commitment on their own. Planning binds them into an ordered graph anchored directly back to every obligation inside the parent agreement. <!-- index: workplan; dependency graph; integration order; parent-order rule -->

### The Parent Contract and Its Leaves {#sec-8-5-1}

A *workplan*{.def} means a dependency graph of work orders derived from one contract. <!-- spine --> Chapter 7 hands Planning its fixed input, combining the signed contract, its protected oracle, and its delegated authority grant. <!-- spine --> Every obligation and constraint in that agreement must trace to at least one leaf, leaving zero unowned lines floating between tasks. Keep the parent-order rule front and center whenever you split work. Carving a parent order into leaves can raise apparent leaf pass rates without raising the parent pass rate, because the parent receives one final disposition only after integration succeeds. <!-- spine --> Figure 8-4 presents the signature exhibit, mapping constructed order W-17 directly into seven linted leaves carrying exclusive write paths, declared checks, and starting tiers [DECISION: D-21]. <!-- spine illustrative -->

![Figure 8-4. Constructed contract W-17 mapped side by side to its seven-leaf workplan, showing owned paths, checks, starting tiers, and lint pass.](../figures/ch08/fig-08-4-contract-to-workplan.svg){#fig-8-4 alt="Framed side-by-side diagram labeled The Lab constructed for order W-17, marked constructed and not evidence. A top bar notes a read-only frontier-tier planner and human reviewer. The left panel summarizes five contract groups: miss detection with customer time zone, warn once by the three-field tuple, read-only queue, sink record and reconcile, and unchanged CSV bytes with no deploy. Arrows map those lines to seven dependency-linked leaf cards on the right, each showing an exclusive owned write path, a declared check, and a starting tier pill: W-17-1 queue reader, W-17-2 zone resolver, W-17-3 delivery predictor depending on 1 and 2, W-17-4 warning ledger, W-17-5 sink notifier, and W-17-6 CSV parity guard all carry open pills for small tier, while W-17-7 integration order depending on 3 through 6 carries a double-bordered accent pill for mid tier with a written rationale note. A bottom status bar reads draft 3 pass, acyclic DAG, seven disjoint write paths, seven declared checks, two earlier drafts rejected, and one UTC assumption caught in review."}

<!-- spine illustrative -->

### The Dependency Graph {#sec-8-5-2}

Organize those leaves into a directed acyclic graph executed in topological waves. Independent root orders launch concurrently during wave one, while downstream consumers wait until every listed prerequisite settles green. Whenever two edits must adjust a shared contract seam, join them with an explicit dependency edge so the scheduler serializes them cleanly instead of faking concurrency. <!-- spine --> Consider a search-index migration altering both tokenization and ranking logic. Once you pin the token-stream schema, the tokenizer leaf and the index-writer leaf run side by side while downstream scoring waits for both. Payroll pipelines separate earnings calculation and tax withholding ahead of reconciliation the same way.

### Integration Orders {#sec-8-5-3}

An *integration order*{.def} is a leaf whose sole job is wiring completed upstream leaves and running the cross-leaf contract check. <!-- spine --> Producer leaves remain compact and affordable because each one builds solely against pinned fixture contracts. After the search-index tokenizer and writer pass their isolated suites, a dedicated query-parity integration order wires both modules together and validates full ranking output against golden queries. Inserting an integration wave lengthens your critical path by one sequential step, which adds real wall-clock delay. You accept that extra hop willingly because it separates internal component bugs from broken seams immediately.

### What Stays Out of the Plan {#sec-8-5-4}

Stop elaborating the plan as soon as cross-leaf interfaces, owned write paths, dependency edges, and executable checks hold firm. Applying Parnas's design boundary, freeze public data shapes, error semantics, and side-effect constraints while leaving local variable names, private helpers, and line-level control flow to the assigned worker [@parnas1972, 1054]. <!-- L-55b --> Prescribing implementation code inside prose turns your frontier planner into a slow typist operating without a compiler or test harness. It also triggers brittle duplicate maintenance whenever a worker chooses a cleaner local idiom that passes every declared check. Strong plans define the box sharply and stay outside its interior.

> **Asset Note.** A linted workplan is a reusable decomposition capturing module boundaries, write ownership, and check bindings for one class of contract. Kept beside its contract and oracle, it lets your team replay or regenerate a feature without rediscovering repository seams from scratch. The chapter on Dynamic IP collects it inside the firm's generator inventory. <!-- spine -->

<!-- index: Asset Note -->
