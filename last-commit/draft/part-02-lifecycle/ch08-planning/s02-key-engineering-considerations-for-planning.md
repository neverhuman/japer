## Five Upfront Checks Before Dispatching a Plan {#sec-8-2}

Five upfront checks separate disciplined decomposition from expensive ceremony. <!-- index: Planning; one writer per path -->

First, verify that every leaf can be checked without waiting on another leaf. Each leaf needs an isolated executable check verifying its own behavior on base code. Coupling sibling leaves hides broken seams until late integration. <!-- spine -->

Second, confirm that zero mutable paths have two concurrent writers. Assign each file or directory to one active leaf at a time. Parallel edits to a shared file turn concurrency into merge collisions and silent overwrites, whereas disjoint ownership or an explicit dependency edge keeps execution waves predictable. <!-- spine -->

Third, require a written rationale for every leaf starting above the small tier. Start routine leaves on the small tier (Principle 3). <!-- spine --> Whenever subtle concurrency, open ambiguity, or cross-module plumbing requires starting higher, record a one-line rationale on the leaf so model escalation stays auditable.

Fourth, multiply every shared plan assumption by its leaf fan-out before dispatch. Price every shared schema name, unit, or field contract by the number of leaves inheriting it. High fan-out shifts payoff squarely toward slower, sharper planning. <!-- spine -->

Fifth, decide what should stay whole rather than decomposed. Keep single-thought logic, unprobed external APIs, and tightly coupled edits inside one focused leaf. Splitting them multiplies integration glue and drops net leverage below a single worker. <!-- spine -->
