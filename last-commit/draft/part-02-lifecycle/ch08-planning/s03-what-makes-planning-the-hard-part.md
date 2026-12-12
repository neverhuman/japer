## What Makes Planning the Hard Part {#sec-8-3}

Writing code inside clean boundaries stays forgiving because local tests catch local bugs fast. Drawing those boundaries demands global judgment across a live repository before a single line compiles. <!-- index: interfaces; information hiding; hidden dependencies -->

### Global Context and Local Action {#sec-8-3-1}

Planning absorbs repository-wide coupling upfront so individual workers stay inside narrow context budgets (Principle 4). <!-- spine --> A worker updating one parser reads a single interface header and fixture suite rather than touring the whole tree. The planner holds naming conventions, persistence seams, compatibility rules, and protected paths at once. Every invariant the planner drops lands inside worker packets as silent ambiguity, prompting independent small models to invent habits that clash at integration.

### Dependencies Nobody Wrote Down {#sec-8-3-2}

Static import graphs reveal explicit links automatically, yet the nastiest parallel failures travel along invisible wires: shared environment variables, migration ordering, seed fixtures, build caches, and clock-zone assumptions. An ingestion service and an archival batch job reading the same feature-flag key string look completely disjoint on an import graph until one renames the key and quietly starves the other.

### Interfaces Between Leaves {#sec-8-3-3}

Drawing leaf borders revisits David Parnas's classic analysis of modular decomposition [@parnas1972, 1054, 1058]. <!-- L-55b --> Parnas singled out "design decisions which must be made before the work on independent modules can begin" [@parnas1972, 1054]. <!-- L-55b --> Hide whichever detail is most likely to shift behind a narrow interface, the way a register map insulates driver rewrites from firmware internals, so any leaf's interior can be regenerated without reopening sibling leaves.
