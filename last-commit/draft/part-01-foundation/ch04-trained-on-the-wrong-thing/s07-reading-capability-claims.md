## Reading Capability Claims {#sec-4-7}

A capability claim is easier to interpret when you know who supplied the tasks and who judged them. Record what was in the worker's view, which serving revision answered, the harness around it and the date. If one of those details is missing, carry the uncertainty into the routing decision.

### What a Benchmark Measures {#sec-4-7-1}

Jimenez and colleagues built SWE-bench from issues and their resolving changes in open-source Python repositories. <!-- L-30 --> The benchmark counts an instance as resolved when the proposed patch applies and all its evaluation tests pass [@jimenez2024]. <!-- L-30 --> That tells a reader exactly what “resolved” meant in this evaluation. Whether a maintainer would accept the change and what happens when a release contains it are different observations. If the benchmark does not collect them, its score leaves them open.

A useful question for a team lead is whether the benchmark even contains the class of work under discussion. A collection of self-contained repairs offers limited evidence for a change requiring a permission decision from an absent owner. Also check the attempt policy, since a submission selected after repeated retries carries a different human and compute cost from a worker's first patch. Later learning chapters examine how public benchmark design shapes the claims an engineering team can carry home. <!-- spine -->

### Your Own Work as the Benchmark That Counts {#sec-4-7-2}

I judge any new model tier against our own replay suite before paying attention to public leaderboards. Choose accepted changes from work the team already routes, preserving the original request, the pre-repair checkout, the governing grant, and a protected check while blocking access to the historical solution. Record how the original decision was made so whoever scores the replay accepts valid alternate implementations rather than demanding identical syntax.

Before the replay, write down which failure sign you expect and why. A wrong forecast is useful when the record tells you how it was wrong. If the worker respected a convention but lost its way after a restart, a stronger convention check would have addressed the wrong problem. Keep an independent set for future model changes. Repeatedly tuning the setup against every example you own leaves no fresh case for the next decision.

> **Questions to Ask.** Before you give a model work:
>
> - Which model version will serve the request, and how will you know when it changes?
> - Which check decides that the work is done, and can the worker read or edit it?
> - What does the task need from your repository that no model could have learned elsewhere?
> - How long would the task take a skilled person, and how often has this tier finished tasks that long for you?
> - Which failure class do you expect first, and what would catch it?
> - When that class last came back after a fix, which place did the fix change: the code, the platform, the model, or the prompt?
> - Does your belief about this model come from your own suite, its maker, or a public benchmark?

> **Try It.** Take three failed agent tasks from your team, or use the qualification failure analyzed in Chapter 9. Assign each one its failure class from Table 4-1 and any underlying mismatch from Five Mismatches, then mark the exact layer where a durable fix belongs: the code, the platform, the weights, or the harness. If a failure fits none of them, write down the single missing observation required before picking a remedy.
