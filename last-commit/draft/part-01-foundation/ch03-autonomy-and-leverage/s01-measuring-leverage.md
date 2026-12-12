## Measuring Leverage {#sec-3-1}

A worker can hand back a large patch before its owner has finished writing the test that will decide whether the patch works. Which part of that exchange belongs in the team's claim that the work got faster?

### Leverage Defined: Validated Outcomes per Hour of Human Attention {#sec-3-1-1}

*Leverage*{.def} means validated outcomes per hour of human attention, against a stated baseline. <!-- spine --> The numerator counts each *validated outcome*{.def}: a change that reached production, met its contract, and was not reverted or reworked inside its observation window. <!-- spine --> <!-- index: leverage; validated outcome -->

Jeryu's scorecard defines a successful change in close terms: it reached production, was not reverted or reworked in the following 14 days, and has no incident traced to it [@jeryu-scorecard]. <!-- R-JY-07 --> Until those 14 days pass and incident attribution for them is available, the scorecard keeps the change pending [@jeryu-scorecard]. Several tiles depend on sources the file identifies as new or not currently durable [@jeryu-scorecard]. <!-- R-JY-07 -->

In a repair to an installation guide, the reader should be able to follow the revised instructions on a clean system. If that contract is met and the published change survives its window, count a repair. Replacing the instructions again inside the window calls for a different disposition. Keep the human time spent on both versions or the expensive failures disappear from the denominator alongside the numerator.

For a baseline, start with earlier repairs to the same kind of guide and apply the same outcome rule. A comparison against a complete manual rewrite would credit the worker for a difference in assignments. Keep tokens, elapsed time, compute and energy alongside the attention log so someone can see what resources purchased the change.

### Why Lines of Code, Pull Requests and Tokens Are the Wrong Numerators {#sec-3-1-2}

Suppose a worker updates an obsolete flag in the command reference and another worker updates the installation example. Both open a pull request. The reviewer discovers that the command now behaves differently on a clean installation and closes both requests. On a dashboard that counts requests, this was a productive afternoon. The reader still has the same broken instructions. A change to how the team splits a patch can also move the count while leaving the published guide untouched. Ask what the proposed numerator would do if you doubled the token budget and accepted exactly the same repairs.

### The Multiplier Rule {#sec-3-1-3}

Under the *multiplier rule*{.def}, every multiplier states its numerator, its denominator, its baseline, its window, and who judged the outcomes. <!-- spine --> Overlapping gains are not multiplied together. <!-- spine --> A multiplier missing any of those five statements cannot be checked, and the book offers none as a finding. <!-- index: multiplier rule -->

Suppose an order took 10 hours of attention, and two changes, a better test suite and an agent that drafts the fix, each claim to halve it. <!-- illustrative --> If both removed the same 5 hours, the order now takes 5 hours, not the 2.5 that multiplying the two claims implies. <!-- illustrative -->

Keep a single before-and-after record for the combined change. Separate savings claims can then point to the actual minutes each removed from the original order.

### Peak Versus Average {#sec-3-1-4}

A million-fold leverage figure describes a peak on searchable, machine-checkable work [DECISION: D-03]. <!-- spine --> Think of a search that scores candidates cheaply and a migration that requires a person to read each schema change against a customer's expectations. Running more searches can produce more candidate scores. It cannot take a migration off the reviewer's desk. To report an average for the team, include the migration work and the reviewer's hours alongside the search. To report a peak, name the class in which it occurred.

### The Arithmetic of a Million {#sec-3-1-5}

At a million-fold, one hour of attention stands for about 500 person-years of baseline work, which is only credible where a machine can check the result. <!-- spine --> One hour times a million is a million hours. <!-- spine --> If a working year is about 2,000 hours, a million hours is 500 years of one person's work. <!-- illustrative --> No one can review that much work in an hour, and the section on Amdahl's Law for Attention shows where that limit comes from. <!-- index: person-years -->
