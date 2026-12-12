## Measuring Leverage {#sec-3-1}

A worker can hand back a large patch before its owner has finished writing the test that will decide whether the patch works. Which part of that exchange belongs in the team's claim that the work got faster?

### Leverage Defined: Validated Outcomes per Hour of Human Attention {#sec-3-1-1}

*Leverage*{.def} means validated outcomes per hour of human attention, against a stated baseline. <!-- spine --> The numerator counts only validated outcomes as defined in Chapter 2, changes that reached production, met their contract, and survived their observation window without revert or rework. <!-- spine --> <!-- index: leverage; validated outcome -->

Jeryu's scorecard encodes the same boundary: a change counts as successful only after it reaches production, avoids revert or rework for 14 days, and has no incident traced to it [@jeryu-scorecard]. <!-- R-JY-07 --> Until those 14 days close and incident attribution arrives, the scorecard holds the change pending, noting where underlying telemetry sources remain new or not yet durable [@jeryu-scorecard]. <!-- R-JY-07 -->

Consider a repair to an installation guide whose contract requires clean execution on a fresh system. If the published update passes that check and survives its window, count one validated outcome. If you must replace the broken instructions again inside the window, reclassify the disposition and keep the human minutes from both attempts in the denominator so costly misses never vanish alongside the numerator.

Set your baseline from earlier repairs in the same work class counted under the same rule, rather than comparing routine updates against a ground-up manual rewrite. Track tokens, elapsed time, compute, and energy beside the attention log so any reviewer can inspect the full resource bill behind each shipped change.

### Why Lines of Code, Pull Requests and Tokens Are the Wrong Numerators {#sec-3-1-2}

Suppose a worker updates an obsolete flag in the command reference and another worker updates the installation example. Both open a pull request. The reviewer discovers that the command now behaves differently on a clean installation and closes both requests. On a dashboard that counts requests, this was a productive afternoon. The reader still has the same broken instructions. A change to how the team splits a patch can also move the count while leaving the published guide untouched. Ask what the proposed numerator would do if you doubled the token budget and accepted exactly the same repairs.

### The Multiplier Rule {#sec-3-1-3}

Under the *multiplier rule*{.def}, every multiplier states its numerator, its denominator, its baseline, its window, and who judged the outcomes. <!-- spine --> Overlapping gains are not multiplied together. <!-- spine --> A multiplier missing any of those five statements cannot be checked, and the book offers none as a finding. <!-- index: multiplier rule -->

Suppose an order took 10 hours of attention, and two changes, a better test suite and an agent that drafts the fix, each claim to halve it. <!-- illustrative --> If both removed the same 5 hours, the order now takes 5 hours, not the 2.5 that multiplying the two claims implies. <!-- illustrative -->

Keep a single before-and-after record for the combined change. Separate savings claims can then point to the actual minutes each removed from the original order.

### Peak Versus Average {#sec-3-1-4}

**One million-fold leverage is a theoretical peak on searchable, machine-checkable work, never a team-wide average.** <!-- spine --> Compare an automated search that scores candidate query plans against a database migration where a person must review every schema rule against customer expectations. Running faster searches produces far more scored candidates without taking a single migration off the reviewer's desk. Report a team average by bundling the migration and its human hours beside the search, and report a peak only by naming the exact searchable class where it occurred.

### The Arithmetic of a Million {#sec-3-1-5}

At a million-fold, one hour of attention stands for about 500 person-years of baseline work, which is only credible where a machine can check the result. <!-- spine --> One hour multiplied by a million is one million hours, or 500 years of one person's work at 2,000 working hours per year. <!-- spine illustrative --> No human reviewer can inspect that volume of diffs in an hour, and Amdahl's Law for Attention explains why that wall stays immovable. <!-- index: person-years -->
