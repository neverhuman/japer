## Key Engineering Considerations for Planning {#sec-8-2}

Five upfront checks separate disciplined planning from guesswork, though you can exempt trivial one-file fixes under the final rule. <!-- index: Planning; one writer per path -->

### Can Each Leaf Be Checked Without Reference to Another Leaf? {#sec-8-2-1}

Each leaf needs an isolated test verifying its result alone, without waiting on sibling branches. In a billing-invoice PDF generator, a font-loading helper checks cleanly against static glyph bytes, while coupling leaves hides failures until final assembly. <!-- spine -->

### Does Any Path Have Two Writers? {#sec-8-2-2}

Assign each mutable file or path to one active leaf at a time. When parallel tasks edit the shared invoice layout template, merge conflicts and silent overwrites erase concurrency gains, whereas disjoint ownership or an explicit dependency edge keeps parallel branches predictable. <!-- spine -->

### Which Leaves Need a Stronger Tier, and Why, in Writing? {#sec-8-2-3}

Principle 3 starts routine leaves on the small tier. <!-- spine --> Whenever subtle concurrency, open ambiguity, or delicate cross-module wiring demands starting higher, write that reason directly onto the leaf so model upgrades stay auditable instead of becoming quiet habits.

### What Does One Plan Error Cost When Multiplied Across the Leaves? {#sec-8-2-4}

Multiply every shared schema, field name, or assumption by the downstream fan-out inheriting it before you dispatch workers. One misnamed partition column in an ETL warehouse backfill replicates cleanly across every loader script. High fan-out shifts payoff squarely toward slower, sharper planning. <!-- spine -->

### What Should Not Be Decomposed at All? {#sec-8-2-5}

Keep single-thought logic, unprobed interfaces, and tightly coupled edits whole. Splitting them multiplies integration glue and review drag while dropping net leverage below one focused worker, so reserve those seams for a single coherent leaf. <!-- spine -->
