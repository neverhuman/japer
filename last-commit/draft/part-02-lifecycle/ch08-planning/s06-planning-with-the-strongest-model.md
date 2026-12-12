## Planning with the Strongest Model {#sec-8-6}

Separating planner from worker reshapes context, tool access, and routing economics. Use stronger planners where decomposition complexity and fan-out earn their keep, never as an unexamined reflex. <!-- index: frontier tier; blocking questions; escalation justification; E-2 -->

### What the Planner Needs to See {#sec-8-6-1}

Supply structural maps rather than raw implementation dumps: the signed contract, authority grant, owner and test maps, canon rules, protected paths, and interface headers. Full function bodies drag attention into local quirks instead of module seams. Even vendors shipping compact local coding models in October 2026 echoed the split, with a secondary report noting, "The company recommends breaking bigger tasks into smaller steps" [@decoder2026-flint]. <!-- X-04 --> Keep the planner packet strictly on interface surfaces.

### The Planner That Must Not Code {#sec-8-6-2}

Prose reminders fail the moment a planner sees a one-line fix. Enforce separation by stripping write tools from the planner identity (Principle 5). <!-- spine --> In Admiralty, the planner driver runs strictly read-only with up to three repair passes to clear lint before any worker boots [@admiralty-planner]. <!-- R-AD-04 --> Emitting only work orders and blocking questions keeps its full budget on seam integrity.

### Asking Blocking Questions Before Work Begins {#sec-8-6-3}

Real contract ambiguities surface once the planner inspects live code. Instruct it to emit blocking questions whenever constraints collide, such as legacy data imports containing null postal codes under a strict non-null schema. <!-- illustrative --> Unresolved blockers halt dispatch until the contract owner rules.

### Paying for the Top Tier, and Justifying It in Writing {#sec-8-6-4}

Three frontier planner passes waste money and latency on a routine single-file fix, so make top-tier planning strictly conditional on leaf fan-out, contract ambiguity, and receipt data [@admiralty-planner]. <!-- R-AD-04 --> Admiralty's routing playbook starts every task on the cheapest tier capable of passing its criteria, escalates one rung only on objective failure, and states flatly, "Never escalate to get around a gate" [@admiralty-playbook]. <!-- R-AD-06 --> Reaching the top rung requires a written note naming why the lower tier fell short and pointing to the failing receipt [@admiralty-playbook]. <!-- R-AD-06 --> Chapter 10 covers fleet routing and cohort accounting, while Section 8.11 reports our controlled 12-order pilot alongside open production matched-spend cohorts under E-2. <!-- spine T-03 E-2 B-04 -->

> **My Advice.** In December 2026, I spend frontier planning tokens conditionally on cross-module seams, high-fan-out refactors, irreversible boundaries, and first-of-kind contracts. <!-- T-03 --> For routine single-file edits or well-mapped canonical modules, I skip frontier planning and send the leaf straight to a smaller worker. Let your receipt ledger settle where the crossover sits on each repository. <!-- E-2 B-04 -->

<!-- index: My Advice -->
