## Languages as Proof-Cost Compression {#sec-6-6}

Judge a programming language by the wrong programs its toolchain rejects before a single test executes and by what each extra runtime bills your fleet. That recurring expense is *proof cost*{.def}, the total compute and attention spent generating repository-local evidence receipts that a change satisfies its checks, which strong static tooling compresses ahead of runtime execution.[^ch06-lang-title] <!-- index: proof cost -->

Compile-time checks replace tests you would otherwise author, maintain, and wait on inside every agent retry loop. On W-17, event timestamps are stored in UTC while customer contractual deadlines resolve in customer-local IANA time zones. <!-- spine --> Distinct static wrapper types that refuse bare comparison catch a time-zone mix-up during compilation before any fixture or container starts. Dynamic stacks shift that same check into runtime tests and custom static linters. When a worker writes a bare `except Exception: pass` handler to silence a flaky webhook call, a compiler with exhaustive result types blocks the commit on line one, whereas a dynamic language requires an explicit static rule to catch the swallowed error. Weakening a compiler's checks leaves greppable type casts or lint suppressions that CI gates can count and cap directly. Price that early rejection honestly against compilation latency and team familiarity using measured retry rates rather than habit.

Every additional language added to a repository bills across five recurring lines: toolchain and compiler upgrades, dedicated CI lanes, expanded third-party dependency surfaces, extra pre-edit context tokens spent loading conventions, and measured model competence on your held-out verification suite. For greenfield repositories, I start on a single triad: one core language for business invariants, one surface language matched to user interfaces, and one primary data store. Any language beyond that triad must pay for its upkeep under the exception rules in Section 6.10.

Treat published language rankings with healthy skepticism. Any stack rubric compresses engineering tradeoffs into chosen weights, making it documented judgment rather than laboratory physics. Jankurai's own planning documents explicitly label its stack rankings "synthesis scores, not laboratory measurements" [@jankurai-rubric-legacy]. <!-- R-JK-10 --> If you adopt a scoring rubric for stack admission, publish the weights openly and place measured agent retry cost directly inside the formula.

> **Run the Numbers.** [MODEL] Price one second language over a fleet-month. <!-- illustrative -->
>
> - 400 tasks run, and 40 touch the second language. <!-- illustrative -->
> - Each of those 40 loads 3,000 extra tokens of conventions and tests pre-edit. <!-- illustrative -->
> - Each triggers an extra 6-minute CI lane. <!-- illustrative -->
> - One owner spends 4 hours monthly on toolchain upgrades and security notices. <!-- illustrative -->
>
> That second language adds 120,000 tokens, 240 CI minutes, and 4 owner hours monthly beyond a single-language tree. <!-- illustrative --> Keep those currencies separate, because only the 4 owner hours draw on human attention, the denominator of leverage. <!-- spine --> Section 6.11 tests language count directly on matched tasks. <!-- E-3 --> <!-- index: Run the Numbers -->

[^ch06-lang-title]: Credited to the canonical paper section "Languages as Proof-Cost Compression" [@jankurai-language-compression-tex].
