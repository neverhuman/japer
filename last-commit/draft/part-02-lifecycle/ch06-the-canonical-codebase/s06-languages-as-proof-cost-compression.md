## Languages as Proof-Cost Compression {#sec-6-6}

Judge a language by the wrong programs it rejects before any test runs and what it charges each worker. That burden is *proof cost*{.def}, the expense of producing repository-local receipts showing a change passes checks, which a language compresses statically.[^ch06-lang-title] <!-- index: proof cost -->

### What a Compiler Rejects Before a Test Runs {#sec-6-6-1}

Compile-time checks replace tests you would otherwise author, route, and wait on inside every loop. Consider W-17's event timestamps, stored in UTC while customer deadlines live in the customer's zone. <!-- spine --> Distinct static types refusing bare comparison until explicit conversion align both timestamps structurally before any fixture runs. Weakening a compiler rule also leaves searchable tracks, like a cast, suppression directive, or loosened flag, letting automated gates count bypasses directly. Every language trades earlier rejection against build latency and learning curves, so price that trade without scorning any runtime.

### Counting Languages: Toolchain, CI Lane, Security Surface, Context, Model Competence {#sec-6-6-2}

Each added language bills per worker and per order rather than once at hiring. It adds another toolchain to upgrade, an extra CI lane on shared patches, a wider dependency and security surface, and more conventions hauled into context before edit one. Treat model competence locally, using your own held-out checks to see where operated models diverge across two stacks.

### A Reference Profile: One Core, One Surface, One Store {#sec-6-6-3}

This book uses one reference profile, one core language, one surface language, and one store, while giving the case for variety a full section below [DECISION: D-09] [AUTHOR: approve]. Place stronger static checks in the core where invariants sit, match the surface to users, and hold state in one primary store. Price each language beyond that triad before admitting it. The shape transfers across stacks, while one canon's dated stack appears later in the Engine Room.

### The Stack Rubric: Judgment, Not Measurement {#sec-6-6-4}

Stack rankings fold multiple tradeoffs into one number using chosen weights, making them judgment rather than physics. Publish the criteria, combining early rejection with the five costs above, and the weights so teammates can rerun the rubric under different priorities. The project's legacy planning notes call its own stack scores "synthesis scores, not laboratory measurements" [@jankurai-rubric-legacy]. <!-- R-JK-10 --> Put agent retry costs directly inside your own weights.

> **Run the Numbers.** Price one second language over a fleet-month. Every number below is illustrative. <!-- illustrative -->
>
> - 400 tasks run, and 40 touch the second language. <!-- illustrative -->
> - Each of those 40 loads 3,000 extra tokens of conventions and tests pre-edit. <!-- illustrative -->
> - Each triggers an extra 6-minute CI lane. <!-- illustrative -->
> - One owner spends 4 hours monthly on toolchain upgrades and security notices. <!-- illustrative -->
>
> That second language adds 120,000 tokens, 240 CI minutes, and 4 owner hours monthly beyond a single-language repository. <!-- illustrative --> Keep those currencies separate, since only the 4 owner hours draw on human attention, the denominator of leverage. <!-- spine --> Section 6.11 compares three-language failure rates directly on matched tasks. <!-- E-3 --> <!-- index: Run the Numbers -->

[^ch06-lang-title]: The section title is credited to the canonical paper section "Languages as Proof-Cost Compression" [@jankurai-language-compression-tex].
