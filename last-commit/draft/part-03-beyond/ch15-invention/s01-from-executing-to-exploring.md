## From Executing to Exploring {#sec-15-1}

Execution ships a change you specify. Search proposes changes you left open.

### Doing What Was Asked, Proposing What Was Not {#sec-15-1-1}

Execution stops once a build satisfies a fixed contract, whereas exploration generates unspecified candidates scored against a mechanical objective. That shift expands your options because human ideas stop acting as the sole design source once a machine can reliably verify the answer. Consider compiler pass ordering or SQL index selection, where latency measurements stay deterministic even when the fastest ordering catches the author off guard. The opening's 0 of 4 wave separates genuine search from wishful drafting [A-09]. <!-- R-OT-02 spine --> Prompting a coding agent for a batch of brainstormed patches feels faster on paper, yet unranked proposals without a mechanical gate push triage work straight back onto human review instead of searching the space.

### Search as a Loop Around the Lifecycle {#sec-15-1-2}

Search adds zero new lifecycle stages. It runs inside Execution and Learning while Intent names the objective, Planning bounds what changes, Verification scores candidates, and Integration gates the winner. Figure 15-1 maps that placement by highlighting Execution and Learning. <!-- spine -->

![Figure 15-1. The agentic engineering lifecycle, with Execution and Learning highlighted for invention.](../figures/ch15/fig-15-1-lifecycle.svg){#fig-15-1 alt="Six equal boxes arranged left to right representing Intent, Planning, Execution, Verification, Integration, and Learning, with Execution and Learning filled and outlined more heavily, joined by forward and feedback arrows above a substrate band and a band holding six undercurrents."}

<!-- spine -->

On the leverage ladder in Chapter 3, invention marks the sixth zero, carrying a projected peak 1,000,000x ratio over hand-typed baseline work on searchable, machine-checkable tasks across extreme cases rather than routine delivery [DECISION: D-02] [DECISION: D-03]. <!-- spine T-10 --> Replaying candidate database-cache eviction policies or packet-scheduler rules offline keeps your loop tightly bounded and safely reversible. Exploration strengthens planning instead of replacing it, because unscoped runs waste compute on malformed edits without tighter pre-run boundaries. <!-- index: Execution; Learning; T-10 -->

### The Black Space: The Part of a Design Space Nobody Has Looked At {#sec-15-1-3}

"The Black Space" is the author's term for the unexplored region of a design space outside hand-drawn templates [DECISION: D-22]. <!-- spine --> Unvisited thermal-fin geometries and unusual battery charging curves sit there beside invalid junk. Naming empty territory measures zero engineering value on its own, because every unvisited point remains unsettled until an evaluator scores it. Vast spaces promise volume alone, since viable designs cluster inside narrow feasible pockets where thermal, structural, and timing constraints hold together. <!-- index: The Black Space -->

> **Engine Room.** **What it is.** The author's reproducible evolution pipeline targeting an evolved hand-tool design (December 2026 Admiralty repository pin, read December 10), configured to require 16 engineering gates plus 10 hard gates ahead of certification [A-18]. <!-- R-OT-02 --> **Wins.** Every gate held firm when a historical wave logged 0 of 4 qualifying entries instead of loosening thresholds to rescue a passing build. <!-- R-OT-02 --> **Gaps.** No certified design sits on record yet, and companion hand-tool and fluid-screen files remain unverified outside the repository, holding screen status only [A-09] [VERIFY]. <!-- R-OT-02 R-OT-04 R-OT-05 --> **Blocker.** B-13 (P2) stays open because no production field case combines objective, evaluator, budget, baseline, and discard pile. <!-- B-13 --> **How it closes.** Publish verified production field cases and current wave outcomes to resolve A-08 and A-09 [A-08] [A-09]. <!-- B-13 R-OT-02 --> A fitness curve lacking its discarded candidates halts promotion. <!-- B-13 --> <!-- index: Engine Room; blocker B-13 -->
