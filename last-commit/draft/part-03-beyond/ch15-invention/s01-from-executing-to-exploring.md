## From Executing to Exploring {#sec-15-1}

Execution ships a change you specify. Search proposes changes you left open.

### Doing What Was Asked, Proposing What Was Not {#sec-15-1-1}

Execution stops once a build satisfies a fixed contract, whereas exploration generates unspecified candidates scored against a mechanical objective. Human ideas stop acting as the sole source of designs once a machine can verify the answer reliably. Compiler pass ordering, SQL index selection, and packet-scheduler tuning all fit this pattern because deterministic measurements reveal winners an engineer would never draft by hand. Holding a 0 of 4 evaluation wave at zero separates search from brainstorming. <!-- R-OT-02 spine --> Generating a dozen unranked patches with a coding agent without a mechanical gate shifts triage straight back onto human review.

### Search as a Loop Around the Lifecycle {#sec-15-1-2}

Search adds zero lifecycle stages. It runs inside Execution and Learning while Intent names the objective, Planning bounds mutable paths, Verification scores candidates, and Integration gates the winner. Figure 15-1 highlights Execution and Learning on the lifecycle map. <!-- spine -->

![Figure 15-1. The agentic engineering lifecycle, with Execution and Learning highlighted for invention.](../figures/ch15/fig-15-1-lifecycle.svg){#fig-15-1 alt="Six equal boxes arranged left to right representing Intent, Planning, Execution, Verification, Integration, and Learning, with Execution and Learning filled and outlined more heavily, joined by forward and feedback arrows above a substrate band and a band holding six undercurrents."}

<!-- spine -->

On the capability model in Chapter 3, invention marks the sixth zero: a projected peak 1,000,000x ratio over hand-typed baseline work on searchable, machine-checkable tasks rather than an average across routine delivery. <!-- spine T-10 --> Replaying candidate cache-eviction rules or routing heuristics offline keeps exploration bounded and reversible. Search depends on tighter planning rather than less planning, because loose boundaries burn compute on malformed edits. <!-- index: Execution; Learning; T-10 -->

### The Black Space: The Part of a Design Space Nobody Has Looked At {#sec-15-1-3}

"The Black Space" names the unexplored region of a design space outside hand-drawn templates. <!-- spine --> Non-obvious query plans, cache policies, and hardware geometries sit there alongside invalid junk. Empty territory carries zero value on its own because every unvisited point stays unsettled until an evaluator scores it. Viable software and hardware designs cluster inside narrow feasible pockets where latency, memory, and safety constraints hold together. <!-- index: The Black Space -->

> **Engine Room.** **Field reference:** Fail-closed multi-gate evolution pipeline (Admiralty pipeline record, read December 2026). <!-- R-OT-02 --> **What it is.** A reproducible evolution loop enforcing 16 engineering gates and 10 hard gates ahead of any promotion. <!-- R-OT-02 --> **Wins.** When a four-entry wave posted 0 of 4 qualifying designs, the hard gates held firm rather than relaxing thresholds to manufacture a passing build. <!-- R-OT-02 --> **Gaps.** Open Edge: no certified design sits on record yet, and companion physical-domain runs remain computational screens pending external verification. <!-- R-OT-02 R-OT-04 R-OT-05 --> **Blocker.** No completed production case pairs objective, evaluator, budget, random control, and full discard pile end to end. <!-- B-13 --> **How it closes.** Publishing a replayed field campaign with its full discard archive closes the open gate. <!-- B-13 R-OT-02 --> <!-- index: Engine Room; blocker B-13 -->
