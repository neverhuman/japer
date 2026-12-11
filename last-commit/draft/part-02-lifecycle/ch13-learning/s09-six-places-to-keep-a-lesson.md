## Six Places to Keep a Lesson {#sec-13-9}

The *tuning ladder*{.def} ranks six storage surfaces for a lesson introduced in Chapter 2, ordering memory, skills, the harness, the canon, the weights, and the solver by ascending change cost and reach.

### Memory, Skills, and the Harness {#sec-13-9-1}

Track one recurring bug up the bottom three rungs: binary floats creeping into currency rounding inside a tax-calculation service. *Memory* drops a scoped reminder straight into context, immediate to add or delete, yet it burns tokens on every invocation and slips when contexts grow crowded. *Skills* wrap that minor-unit convention in a versioned procedure triggered only on billing paths, sparing idle context unless routing fails to fire. *The harness* writes the rule in deterministic wrapper code (hooks, linters, tool guards, or retry caps), rejecting float currency annotations on diffs without relying on model compliance.

### The Canon {#sec-13-9-2}

Rung four promotes a local guard into the canon, a repo-wide, tool-enforced standard governing structural shape across every module. <!-- spine --> Forbidding binary-float money types in canonical rules steers workers before execution and blocks violations consistently at the gate. Reversal moves through repository governance, slower than deleting a memory note yet far lighter than retraining a model checkpoint.

### The Weights {#sec-13-9-3}

Rung five moves durable habits straight into the weights, erasing per-run prompt overhead completely. Specializing a coder to emit integer-money APIs across hundreds of canonical repositories pays off only with curated, licensed episodes and compute for full re-qualification, covered next. <!-- illustrative --> A tuned checkpoint doesn't inherit the prior model's qualification, and undoing a bad lesson means rolling back the whole checkpoint.

### The Solver {#sec-13-9-4}

Rung six reworks the solver, changing how candidate outputs are searched, checked, or emitted, the subject of Part III. <!-- spine --> Searching numerical tax routines against an exact-arithmetic verifier carries the highest engineering cost and hardest reversal on the ladder. Stronger search also amplifies every loophole in scoring logic, tying this rung tightly to an evaluator resilient against gaming.

### Choosing the Cheapest Place That Works {#sec-13-9-5}

Figure 13-5 lays out all six rungs across qualitative cost, turnaround speed, reversibility, and required rights. Dodge both month-one extremes: fine-tuning to replicate a lint rule, and stuffing prose patches into a root prompt file until context rot eats active attention. Climb a rung only when lower rungs stay red on your eval suite, recurring token or wrapper cost exceeds higher-rung upkeep, and rights plus rollback paths are cleared. I start at memory or the harness and move to weights only after a lower rung misses my eval suite [AUTHOR: approve]. <!-- index: tuning ladder; six places to keep a lesson; memory; skills; harness; canon; weights; solver -->

![Figure 13-5. The tuning ladder: six places to keep a lesson, ordered qualitatively from lowest to highest change cost.](../figures/ch13/fig-13-5-tuning-ladder.svg){#fig-13-5 alt="An ascending six-rung ladder diagram ordered from rung 1 at the bottom to rung 6 at the top across four aligned columns, Change cost, Turnaround speed, Reversibility, and Rights needed, using five-step shaded circle meters from empty to solid plus short labels. A vertical arrow on the left points upward reading Start at bottom and climb only if eval stays red. A vertical arrow on the right notes that the blast radius of a wrong lesson rises. From bottom to top the rungs are: 1 Memory, lowest cost, immediate speed, delete entry to reverse, scoped session rights; 2 Skills, low cost, fast speed, delete or pin file, internal procedure rights; 3 The harness, low to moderate cost, fast to medium speed, code or config rollback, repo write access; 4 The canon, moderate cost, medium speed, rule revert, repo governance; 5 The weights, high cost, slow speed, swap checkpoint, licensed training data; and 6 The solver, highest cost, slowest speed, low to medium reversibility, evaluation and search intellectual property. A footer legend states the circle meters are a qualitative ordinal scale."}
