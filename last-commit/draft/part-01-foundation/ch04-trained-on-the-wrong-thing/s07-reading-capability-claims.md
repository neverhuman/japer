## Reading Capability Claims {#sec-4-7}

A capability claim means little until you know who supplied the tasks, which serving revision answered, what harness wrapped the model, and who judged completion. If any of those four details is missing, carry that uncertainty explicitly into your routing policy.

Jimenez and colleagues built SWE-bench from issues and resolving patches in open-source Python repositories, counting an instance resolved when the candidate patch applies and its evaluation tests pass [@jimenez2024]. <!-- L-30 --> That tells you exactly what "resolved" measured in that harness. Whether a maintainer would merge the patch and whether the release held in production are separate questions the benchmark does not measure. Check whether a public benchmark even matches your work class, since self-contained bugfixes say little about changes requiring permission sign-off from an accountable owner. Check attempt policy too: a score achieved after repeated retries carries a completely different human and compute bill than a first-pass patch. Chapter 13 returns to evaluation design so you can separate durable signal from leaderboard noise. <!-- spine -->

I judge any new model tier on my own replay suite before trusting public leaderboards. Build that suite from accepted changes your team already routed, keeping the original request, pre-repair checkout, active grant, and protected check while blocking access to the historical patch. Record the acceptance criteria rather than requiring identical syntax so valid alternate implementations pass cleanly. Before running the replay, write down which failure class you expect and why. A wrong forecast teaches you fast: if the worker honored house conventions yet stalled after a crash, adding convention checks would fix the wrong layer. Keep a sealed holdout set untouched across tuning cycles so every future checkpoint faces fresh cases.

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
