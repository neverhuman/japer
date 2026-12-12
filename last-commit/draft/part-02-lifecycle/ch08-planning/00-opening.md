Watch a coding agent plan and edit in the same breath, and you watch architecture dissolve into local patching. It spots a minor bug mid-plan, edits three files before finishing the dependency graph, and silently bakes contradictory assumptions into every downstream module. The hard rule in our routing playbook is blunt. The moment a planning agent starts writing application code, stop it, emit a bounded handoff packet, and route the edit to an execution lane [@admiralty-playbook]. <!-- R-AD-06 --> Stopping mid-thought adds latency on a trivial tweak. On multi-file work, it keeps global seam design separate from local implementation. <!-- index: Planning; T-03 -->

A signed contract settles what the system must deliver, yet throwing that whole agreement at one worker invites colliding assumptions across modules. Planning answers one standing question across the lifecycle: how is the work divided so each piece can be checked independently? <!-- spine --> Skip that cut in a database migration or a multi-service refactor, and parallel workers invent rival schemas on your behalf. At the 1,000x Parallelism rung, your daily leverage shifts off reading diffs onto scrutinizing the task graph. <!-- spine -->

Remove a dependency from the plan. If work can still start, the planner has handed the integration bill to the last worker in line. Figure 8-1 marks the place to refuse it. <!-- illustrative -->

![Figure 8-1. Lifecycle focus, Planning.](../figures/ch08/fig-08-1-lifecycle.svg){#fig-8-1 alt="Lifecycle strip highlighting Planning."}

<!-- spine -->
