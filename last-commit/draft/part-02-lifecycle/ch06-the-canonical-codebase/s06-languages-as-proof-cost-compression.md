## Languages as Proof-Cost Compression {#sec-6-6}

Judge a language by the wrong programs it rejects before any test runs and by what it charges each worker that touches it. That burden is *proof cost*{.def}, the expense of producing repository-local receipts showing a change passes its checks, which a language compresses by ruling out broken states statically.[^ch06-lang-title] <!-- index: proof cost -->

### What a Compiler Rejects Before a Test Runs {#sec-6-6-1}

Compile-time checks replace tests you would otherwise author, route, and wait on inside every loop. Consider W-17's event timestamps, stored in UTC while customer deadlines live in the customer's zone. <!-- spine --> Distinct static types refusing bare comparison until explicit conversion align both timestamps structurally before any fixture runs. A second fleet advantage matters equally: weakening a compiler rule leaves searchable tracks, such as a cast, suppression directive, or loosened flag, letting automated gates count bypasses directly. Every language trades earlier rejection against build latency and developer learning curves, so measure that trade without scorning any runtime.

### Counting Languages: Toolchain, CI Lane, Security Surface, Context, Model Competence {#sec-6-6-2}

Each added language charges its price per worker and per order, rather than as a one-time hiring decision. It adds another toolchain to upgrade, an extra CI lane on shared patches, a wider dependency and security surface, and more conventions hauled into context before edit one. Treat model competence as a local empirical condition, because where operated models behave unevenly across two languages, only your own held-out checks show which way the gap tilts.

### A Reference Profile: One Core, One Surface, One Store {#sec-6-6-3}

This book uses one reference profile, one language for the core, one for the surface, and one store, and I give the case for variety a full section of its own [DECISION: D-09] [AUTHOR: approve]. Place stronger static checks in the core where invariants sit, match the surface to users, and hold state in one primary store. Price each language beyond that triad before admitting it. The shape transfers across stacks, while one canon's dated stack appears later in the Engine Room.

### The Stack Rubric: Judgment, Not Measurement {#sec-6-6-4}

Stack rankings fold multiple tradeoffs into one number using chosen weights, making them judgment rather than physics. Publish the criteria, combining early rejection with the five costs above, alongside the chosen weights so teammates can rerun the rubric under different priorities. The project's legacy planning notes call its own stack scores "synthesis scores, not laboratory measurements" [@jankurai-rubric-legacy]. <!-- R-JK-10 --> Put agent retry and failure costs directly inside your own weights.

> **Run the Numbers.** Price one second language over a fleet-month. Every figure below is illustrative. <!-- illustrative -->
>
> - 400 tasks run, and 40 touch the second language. <!-- illustrative -->
> - Each of those 40 loads 3,000 extra tokens of conventions and tests before editing. <!-- illustrative -->
> - Each triggers an extra 6-minute CI lane. <!-- illustrative -->
> - One owner spends 4 hours monthly on toolchain upgrades and security notices. <!-- illustrative -->
>
> That language adds 120,000 tokens, 240 CI minutes, and 4 owner hours a month beyond a single-language repository. <!-- illustrative --> Keep those three currencies separate. Only the 4 owner hours draw on human attention, the denominator of leverage, making that line the bottleneck to watch. <!-- spine --> Failed attempts in the second language sit outside this sum until E-3 runs. <!-- E-3 --> <!-- index: Run the Numbers -->

[^ch06-lang-title]: The section title is credited to the canonical paper section "Languages as Proof-Cost Compression" [@jankurai-language-compression-tex].
