## Key Engineering Considerations for Planning {#sec-8-2}

Five upfront checks separate disciplined decomposition from expensive ceremony. <!-- index: Planning; one writer per path -->

### Can Each Leaf Be Checked Without Reference to Another Leaf? {#sec-8-2-1}

Every leaf needs an isolated check verifying its result alone, without waiting on sibling branches. Coupling leaves hides seam defects until late integration. <!-- spine -->

### Does Any Path Have Two Writers? {#sec-8-2-2}

Assign each mutable path to one active leaf at a time. Parallel edits to a shared file turn concurrency gains into merge collisions and silent overwrites, whereas disjoint ownership or an explicit dependency edge keeps waves predictable. <!-- spine -->

### Which Leaves Need a Stronger Tier, and Why, in Writing? {#sec-8-2-3}

Start routine leaves on the small tier (Principle 3). <!-- spine --> Whenever delicate concurrency, open ambiguity, or cross-module plumbing requires starting higher, record a one-line rationale on the leaf so model escalation stays auditable.

### What Does One Plan Error Cost When Multiplied Across the Leaves? {#sec-8-2-4}

Multiply every shared schema, field name, or assumption by the fan-out inheriting it before dispatch. High fan-out shifts payoff squarely toward slower, sharper planning. <!-- spine -->

### What Should Not Be Decomposed at All? {#sec-8-2-5}

Keep single-thought logic, unprobed external APIs, and tightly coupled edits whole. Splitting them multiplies integration glue and drops net leverage below one focused worker. <!-- spine -->
