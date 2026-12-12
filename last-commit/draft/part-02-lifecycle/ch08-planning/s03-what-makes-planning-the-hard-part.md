## What Makes Planning the Hard Part {#sec-8-3}

Writing code inside clean boundaries is forgiving because local tests catch local bugs fast. Drawing those boundaries demands global judgment across a live repository before a single line compiles. <!-- index: interfaces; information hiding; hidden dependencies -->

Planning absorbs repository-wide coupling upfront so individual workers run inside narrow context budgets (Principle 4). <!-- spine --> A worker updating one parser reads a single interface header and fixture suite rather than touring the whole tree. The planner holds naming rules, persistence seams, compatibility guarantees, and protected paths in view at once. Every invariant the planner omits lands inside worker capsules as silent ambiguity, prompting independent small models to invent habits that clash at integration.

Static import graphs surface explicit links automatically, yet the nastiest parallel failures travel along unwritten wires: shared environment variables, migration ordering, seed fixtures, build caches, and clock-zone assumptions. An ingestion service and an archival batch job reading the same feature-flag key string look completely disjoint on an import graph until one renames the key and quietly starves the other.

Drawing leaf borders revisits David Parnas's classic analysis of modular decomposition [@parnas1972, 1054, 1058]. <!-- L-55b --> Parnas singled out "design decisions which must be made before the work on independent modules can begin" [@parnas1972, 1054]. <!-- L-55b --> Hide whichever detail is most likely to shift behind a narrow interface, the way a register map insulates driver rewrites from firmware internals, so any leaf's interior can be regenerated without reopening sibling leaves.
