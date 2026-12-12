## Planning {#sec-2-3}

Planning cuts one contract into pieces small enough to check, and says who may write where. It receives the contract from Intent and hands each worker a work order. A mistake here reaches every worker at once, because each one inherits the same plan.

### The Question, What It Produces, How It Fails {#sec-2-3-1}

How is it divided so that each piece can be checked? <!-- spine --> The product is a *workplan*{.def}, a dependency graph of work orders derived from one contract. <!-- spine --> The plan splits the contract into leaves, one work order each, and its typical failures are overlapping writers and a leaf with no check. <!-- spine --> Take a field rename with a leaf each for the service, its client library, a database migration, and the documentation. The service leaf and the migration leaf both edit the shared schema file, and the documentation leaf has no check at all. A rule that rejects any plan giving one file more than one writer is a computational sensor you can run before any worker starts. <!-- index: Planning; workplan -->

### One Contract, Many Work Orders, One Writer per Path {#sec-2-3-2}

A *work order*{.def} is the smallest unit of delegated work: one outcome, one owner, one writer per path, one check. <!-- spine --> A worker is an agent doing one work order. Every leaf traces back to one clause of the contract, so you can read the plan against the contract in both directions. A leaf with no clause is work nobody asked for, and a clause with no leaf is work nobody will do. <!-- index: work order; worker -->

One writer per path is the rule that keeps parallel work checkable. Workers can run side by side, each in its own checkout, and none sees another's change before the merge. When more than one writer touches a file, one can silently undo the other, and no check on either leaf sees it. <!-- index: one writer per path -->

### Why Planning Sets the Cost of the Others {#sec-2-3-3}

Every later stage inherits the plan's mistakes, which is why Planning sets the cost of all downstream stations. A missing leaf is invisible to every other leaf's check, so individual leaves can pass while the parent order breaks. When every leaf passes and the integrated order fails, inspect the plan first. Failures recurring at a shared interface point at Planning, whereas a failure confined inside one leaf with a sound check returns to Execution. A stronger planner earns its price when the downstream rework it prevents exceeds its own cost, a trade-off explored under E-2 in Appendix C; production routing is still unmeasured. <!-- E-2 --> <!-- index: planning, cost of -->
