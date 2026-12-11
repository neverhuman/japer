## What Makes Planning the Hard Part {#sec-8-3}

Writing code inside clean walls stays forgiving because targeted tests isolate local bugs quickly. Drawing those walls yourself demands global judgment across a live repository before a single line compiles. <!-- index: interfaces; information hiding; hidden dependencies -->

### Global Context and Local Action {#sec-8-3-1}

Planning absorbs repository-wide coupling upfront so individual workers can stay inside narrow context budgets under Principle 4. <!-- spine --> A worker updating one protocol parser reads a single interface header and its fixture suite instead of touring the whole tree. Your planner, however, must hold naming conventions, persistence boundaries, compatibility rules, and protected directories simultaneously. Every invariant the planner drops leaks straight into worker packets as silent ambiguity. Faced with unstated conventions, independent small models pick plausible local habits that clash harshly once their branches meet during assembly.

### Dependencies Nobody Wrote Down {#sec-8-3-2}

Static code-graph tools reveal explicit import edges automatically, yet the nastiest parallel failures travel along invisible wires. Analyzers routinely miss shared environment variables, database migration order, seed fixture files, shared build caches, and clock-zone assumptions because no import statement ties their directories together. Imagine an ingestion service and an archival batch job reading the same feature-flag key string from opposite corners of a repository with zero shared library. Both leaves appear completely independent on the import graph until one renames the string key and quietly starves the batch job. Clock conventions break identically when one leaf parses local timestamps while its peer writes UTC.

### Interfaces Between Leaves {#sec-8-3-3}

Drawing leaf borders revisits David Parnas's foundational analysis of modular decomposition and information hiding [@parnas1972, 1054, 1058]. <!-- L-55b --> Parnas observed that teams must settle "design decisions which must be made before the work on independent modules can begin" [@parnas1972, 1054]. <!-- L-55b --> Treating each work-order leaf as a module responsibility extends his human-engineering criterion to parallel agent execution. Hide whichever implementation detail is most likely to evolve behind a narrow boundary, the way a firmware register map insulates driver rewrites from bootloader internals. Strong seams let you replace a module's interior without reopening sibling leaves.
