## Undercurrents and Their Impact on Planning {#sec-8-13}

Every undercurrent writes concrete fields onto the workplan before any worker boots. Table 8-3 summarizes all six controls before turning to the three undercurrents that bite hardest in Planning: Accountability, Security, and Economics. <!-- spine --> <!-- index: Accountability; Security; Provenance; Observability; Economics; Entropy -->

Table: Table 8-3. How the six undercurrents act on Planning.

| Undercurrent | Stage pressure | Plan control |
|--------------|-------------------------------------------------|-----------------------------------------------------------|
| Accountability | Frontier planners draft graphs they cannot own | Require one named human signer on every admitted plan |
| Security | Untrusted inputs can widen dynamic task graphs | Freeze the DAG upfront and bind minimal leaf grants |
| Provenance | Boundaries drift without explaining why | Hash plan and leaf bytes alongside lint logs and rulings |
| Observability | Green upstream waves hide stalled parent orders | Hold parent status pending until integration checks pass |
| Economics | Leaf count and retries silently set the bill | Cap retries per leaf and log unknown token costs openly |
| Entropy | Varied leaf schemas inflate planning friction | Standardize one repository-wide work-order schema |

**Accountability** binds one named human signer to every linted plan before dispatch (Principle 8). <!-- spine --> Frontier planners draft candidate graphs and surface tradeoffs, yet no model can answer for a broken production cut. Requiring the signer to confirm blocker rulings and written tier rationales prevents plan approval from turning into rubber-stamping. <!-- spine -->

**Security** isolates privileged leaves and freezes the task graph before execution begins (Principle 5). <!-- spine --> A certificate-rotation leaf carries a narrow scoped grant while sibling doc and test leaves hold zero secrets. Letting a worker spawn new tasks dynamically after reading untrusted input lets prompt injection widen write scope across the repository (Chapter 19). <!-- spine -->

**Economics** locks expected spend before the first worker launches (Principle 12). <!-- spine --> Leaf count, capsule token ceilings, and starting tiers determine both compute cost and human review load. Cap retries per leaf directly inside the plan so failing checks halt cleanly rather than burning quiet loops, and record missing token counts as unknown rather than zero.

> **Try It.** Take a recent change touching more than five files and write the workplan you wish you had received. Count the leaves a small model could pass, flag overlapping writes and missing base-failing checks, and run `make lint-plan` in `companion/w17-lab/` to inspect an admitted plan. <!-- spine -->

<!-- index: Try It -->
