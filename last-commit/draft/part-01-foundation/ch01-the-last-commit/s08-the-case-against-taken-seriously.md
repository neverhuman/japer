## The Case Against, Taken Seriously {#sec-1-8}

Serious skepticism isn't cynicism or nostalgia. It rests on mixed results, human-factors mechanisms, and unfilled gaps. <!-- index: counterarguments; skepticism -->

### Productivity Evidence That Cuts Both Ways {#sec-1-8-1}

One headline metric is the 50% *time horizon*{.def}, the typical human time for tasks an agent finishes half the time [@metr2026-q4]. <!-- X-06 --> On November 20, 2026, METR reported combined TH1.1 and TH2 50% time horizons doubling every 3.61 months, roughly 110 days, with a 95% confidence interval of 2.08 to 4.94 months [@metr2026-q4]. <!-- X-06 --> Sharp measurement limits sit beside that curve. TH1.1 shows saturation, 34 of 36 new TH2 tasks use 31 researcher estimates plus 3 human baselines, and METR's lifecycle cost proxy uses a model judge instead of audited budgets [@metr2026-q4]. <!-- X-06 --> On 5 tasks across 4 families lacking clear empirical feedback, agents displayed weaker decision quality than human experts, with no growth rate reported and underelicitation judged plausible [@metr2026-q4]. <!-- X-06 --> Measuring leverage and cost per validated outcome remains open (GAP-17). <!-- GAP-17 --> <!-- index: time horizon; GAP-17; productivity studies -->

### Deskilling and Comprehension Debt {#sec-1-8-2}

Automating everyday work raises a classic human-factors hazard. In her November 1983 paper "Ironies of Automation," Lisanne Bainbridge examined industrial process control, a separate domain that offers a structural analogy instead of direct developer data [@bainbridge1983]. <!-- L-68d --> Removing routine operation strips away the daily practice sustaining operator judgment while still leaving people on duty for rare, abnormal failures. Commercial aviation mandates recurring manual simulator checks precisely because long stretches of cruise autopilot erode hand-flying intuition before a rare emergency hits the cockpit. Merging generated code faster than engineers refresh mental models builds comprehension debt until an outage strikes someone unable to trace the system. <!-- index: deskilling; ironies of automation; comprehension debt; Bainbridge, Lisanne -->

### The Early-Career Pipeline {#sec-1-8-3}

When hand-typing small fixes stops being fastest, software's apprenticeship ladder loses its bottom rungs. Junior engineers traditionally learned invariants, debugging habits, and release risk by patching modest bugs under senior feedback. Radiology faces a parallel squeeze when triage models clear normal scans, shrinking the baseline volume trainees inspect before judging subtle abnormalities. This chapter makes no forecast of headcount or future hiring because we hold no evidence here for a number. Even without a forecast, removing starter tasks into automated loops leaves an unanswered training gap. <!-- index: early-career pipeline; apprenticeship; deskilling -->

### Hype Cycles and Survivor Stories {#sec-1-8-4}

Promotional claims in software regularly outrun measured delivery, and coding agents invite selection bias. The counting chapter reviews published prefaces that stretch local gains past their data. Even thoughtful advocacy shows naming strain. Gene Kim and Steve Yegge argued for production-grade engineering under *vibe coding*, yet that phrase drew pushback from experienced readers wary of casual norms [@kim2025-vibecoding]. <!-- M-04 spine --> Public feeds also amplify survivors, circulating flashy demos while stalled migrations and reverted rollouts vanish inside private postmortems. We invent no fictional rollout failure here, turning instead to the Failure File below, where a public randomized trial preprint tracks how experienced maintainers fared under controlled assignment. <!-- index: hype cycles; survivor bias -->

> **Failure File.** Between February and June 2025, Joel Becker, Nate Rush, Beth Barnes, and David Rein ran a randomized trial with 16 experienced open-source maintainers across 14 mature repositories, after 3 developers dropped out [@becker2025-metr-rct]. <!-- L-68e --> They randomized 136 of 246 real tasks to allow early-2025 interactive assisted-coding tools and 110 of 246 to disallow them [DECISION: D-24]. <!-- L-68e --> Maintainers forecast a 24% speedup beforehand and estimated a 20% speedup afterward, yet regression-adjusted completion time rose 19%, with a 34% unadjusted mean difference and 95% confidence intervals shown as plotted curves [@becker2025-metr-rct]. <!-- L-68e --> That July 25, 2025 preprint covers familiar repositories and early-2025 tools, distinct from autonomous fleets, pending published revision [@becker2025-metr-rct]. <!-- L-68e --> <!-- index: Failure File; productivity studies -->

### Why This Book Still Argues for Going Forward, and Under What Conditions {#sec-1-8-5}

Those four objections remain standing. This book moves forward strictly inside four operational conditions, offered as deployment requirements instead of rebuttals or promised speedups. First, one named person answers for every merged change. <!-- spine --> Second, you declare the allowed class of work before delegating it. <!-- spine --> Third, completion checks sit outside the worker's write path, stopping it from altering its judge. <!-- spine --> Fourth, unknown scorecard cells stay visibly blank. <!-- spine --> On order W-17, those rules block unattended runs until station 1's obligations become protected checks. <!-- spine --> I still advocate agentic engineering inside those rails, and I accept that stepping outside them leaves the skeptic right [AUTHOR: approve]. <!-- index: accountability; oracle; conditions; W-17 -->

> **Questions to Ask.** Is your team practicing agentic engineering or using agents?
>
> - Which written contract states the outcome before the agent runs?
> - Does the harness bound reads, writes, and commands instead of sharing a human token?
> - Does a check separate from the worker verify completion?
> - Do dashboards measure the customer's clock instead of the job's exit code?
> - Which named person answers if a machine-written change fails after release?
> - Can a reviewer inspect the stored verification receipt next month? <!-- spine --> <!-- index: Questions to Ask -->

> **Try It.** Write down the last code change you typed by hand and one sentence explaining why typing beat delegating. Next, pick one spoken or chat request you received this week and split it into separate testable obligations. Circle any ambiguous word, like "once," that you won't guess without the requester's sign-off. <!-- spine --> <!-- index: Try It -->
