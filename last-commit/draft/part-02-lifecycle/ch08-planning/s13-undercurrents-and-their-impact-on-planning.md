## Undercurrents and Their Impact on Planning {#sec-8-13}

Every undercurrent encodes concrete fields onto the workplan before any worker boots. Table 8-3 summarizes all six before we unpack the three that bite hardest in Planning: Accountability, Security, and Economics. <!-- spine --> <!-- index: Accountability; Security; Provenance; Observability; Economics; Entropy -->

Table: Table 8-3. How the six undercurrents act on Planning.

| Undercurrent | Stage pressure | Plan control |
|--------------|-------------------------------------------------|-----------------------------------------------------------|
| Accountability | Frontier planners draft graphs they cannot own | Require one named human signer on every admitted plan |
| Security | Untrusted inputs can widen dynamic task graphs | Freeze the DAG upfront and bind minimal leaf grants |
| Provenance | Boundaries drift without explaining why | Hash plan and leaf bytes alongside lint logs and rulings |
| Observability | Green upstream waves hide stalled parent orders | Hold parent status pending until integration checks pass |
| Economics | Leaf count and retries silently set the bill | Cap retries per leaf and log unknown token costs openly |
| Entropy | Varied leaf schemas inflate planning friction | Standardize one repository-wide work-order schema |

### Accountability: Who Approved the Plan {#sec-8-13-1}

Bind one named human signer to every linted plan before dispatch (Principle 8). <!-- spine --> Frontier planners draft candidate graphs and surface tradeoffs, yet no model can answer for a broken production cut. Requiring the signer to confirm blocker rulings and written tier rationales prevents plan approval from degenerating into rubber-stamping. <!-- spine -->

### Security: Leaves That Touch Secrets or Production {#sec-8-13-2}

Tag privileged or external-facing leaves explicitly and bind minimal credentials per leaf (Principle 5). <!-- spine --> A certificate-rotation leaf carries a narrow scoped grant while sibling doc and test leaves hold zero secrets. Freeze the task graph before execution begins, because letting a worker split tasks dynamically after reading untrusted input lets prompt injection widen write scope (Chapter 19). <!-- spine -->

### Provenance: Plan Versions and Why They Changed {#sec-8-13-3}

Record content-addressed digests of the source plan and every leaf alongside rejected lint logs and blocker rulings so incident reviews trace boundary shifts cleanly (Principle 10). <!-- spine -->

### Observability: Progress Against the Graph {#sec-8-13-4}

Track node status across execution waves while holding the parent order pending until its integration order clears independent checks, keeping green leaves from masking a broken parent. <!-- spine -->

### Economics: The Plan Sets the Bill {#sec-8-13-5}

Leaf count, capsule token caps, and starting tiers lock expected spend before execution begins (Principle 12), and human review load rises alongside leaf count. <!-- spine --> Cap retries per leaf inside the plan so failing checks halt instead of burning quiet loops, and record missing token counts as unknown rather than zero.

### Entropy: Canonical Shapes for Leaves {#sec-8-13-6}

Standardize one work-order schema and uniform module paths across the repository so planners and workers stop re-learning structure on every contract (Principle 9). <!-- spine -->

> **Try It.** Take a recent change touching more than five files and write the workplan you wish you had received. Count the leaves a small model could pass, flag overlapping writes and missing base-failing checks, and run `make lint-plan` in `companion/w17-lab/` to inspect an admitted plan. <!-- spine -->

<!-- index: Try It -->
