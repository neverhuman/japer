## The Case Against, Taken Seriously {#sec-1-8}

Serious skepticism isn't cynicism or nostalgia. It rests on mixed results, human-factors mechanisms, and unfilled gaps. <!-- index: counterarguments; skepticism -->

### Productivity Evidence That Cuts Both Ways {#sec-1-8-1}

One headline metric is the 50% *time horizon*{.def}, the typical human time for tasks an agent finishes half the time [@metr2026-q4]. <!-- X-06 --> On November 20, 2026, METR reported combined 50% time horizons across its TH1.1 and TH2 task-horizon benchmark versions doubling every 3.61 months, roughly 110 days, with a 95% confidence interval of 2.08 to 4.94 months [@metr2026-q4]. <!-- X-06 -->

Sharp measurement limits sit beside that curve. The older TH1.1 benchmark shows saturation, 34 of 36 new TH2 tasks rely on 31 researcher estimates plus 3 human baselines, and METR's lifecycle cost proxy uses a model judge rather than audited budgets [@metr2026-q4]. <!-- X-06 --> On 5 tasks across 4 families lacking clear empirical feedback, agents displayed weaker decision quality than human experts, with no growth rate reported and underelicitation judged plausible [@metr2026-q4]. <!-- X-06 --> Measuring leverage and cost per validated outcome remains open (GAP-17). <!-- GAP-17 --> <!-- index: time horizon; GAP-17; productivity studies -->

### Deskilling and Comprehension Debt {#sec-1-8-2}

Automating everyday work raises a classic human-factors hazard. In her November 1983 paper "Ironies of Automation," Lisanne Bainbridge examined industrial process control, a separate domain that offers a structural analogy rather than direct developer data [@bainbridge1983]. <!-- L-68d --> Removing routine operation strips away the daily practice sustaining operator judgment while still leaving people on duty for rare, abnormal failures. Commercial aviation mandates recurring manual simulator checks because long stretches of cruise autopilot erode hand-flying intuition before a rare emergency hits the cockpit. Merging generated code faster than engineers refresh mental models builds comprehension debt until an outage strikes someone unable to trace the system. <!-- index: deskilling; ironies of automation; comprehension debt; Bainbridge, Lisanne -->

### The Early-Career Pipeline {#sec-1-8-3}

When hand-typing small fixes stops being fastest, software's apprenticeship ladder loses its bottom rungs. Junior engineers traditionally learned invariants, debugging habits, and release risk by patching modest bugs under senior feedback. Radiology faces a parallel squeeze when triage models clear normal scans, shrinking the baseline volume trainees inspect before judging subtle abnormalities. Moving starter tasks into automated loops leaves an open training problem that teams must address deliberately through contract review, failure-mode drills, and supervised verification rather than pretending the old ladder still holds. <!-- index: early-career pipeline; apprenticeship; deskilling -->

### Hype Cycles and Survivor Stories {#sec-1-8-4}

Promotional claims in software regularly outrun measured delivery, and coding agents invite heavy selection bias. Public feeds amplify flashy demos while stalled migrations and reverted rollouts vanish inside private postmortems. Even thoughtful advocacy shows naming strain, as when Gene Kim and Steve Yegge argued for production-grade engineering under *vibe coding* and drew pushback from experienced readers wary of casual norms [@kim2025-vibecoding]. <!-- M-04 spine --> I distrust any productivity headline that omits its failed runs and reverted changes, so the Failure File below turns to a public randomized trial tracking experienced maintainers under controlled assignment. <!-- index: hype cycles; survivor bias -->

> **Failure File.** Between February and June 2025, Joel Becker, Nate Rush, Beth Barnes, and David Rein ran a randomized trial with 16 experienced open-source maintainers across 14 mature repositories, after 3 developers dropped out [@becker2025-metr-rct]. <!-- L-68e --> They randomized 136 of 246 real tasks to allow early-2025 interactive assisted-coding tools and 110 of 246 to disallow them. <!-- L-68e --> Maintainers forecast a 24% speedup beforehand and estimated a 20% speedup afterward, yet regression-adjusted completion time rose 19%, with a 34% unadjusted mean difference and 95% confidence intervals plotted across the paper's regression curves [@becker2025-metr-rct]. <!-- L-68e --> That July 25, 2025 preprint covers familiar repositories and early-2025 tools, distinct from autonomous fleets, pending published revision [@becker2025-metr-rct]. <!-- L-68e --> <!-- index: Failure File; productivity studies -->

### Why This Book Still Argues for Going Forward, and Under What Conditions {#sec-1-8-5}

Those four objections stand on real mechanism, so we answer them with four hard operating interlocks rather than optimism. First, one named person answers for every merged change, blocking anonymous bot merges. <!-- spine --> Second, you declare the allowed work class beforehand and hold out-of-scope tasks for people. <!-- spine --> Third, completion checks sit outside the worker's write path so the doer can never alter its judge. <!-- spine --> Fourth, unknown scorecard cells stay visibly blank. <!-- spine --> On order W-17, those interlocks block unattended runs until Station 1's obligations become protected checks. <!-- spine --> In fab control, you don't shut down automation because a loop can drift. You instrument the loop, cap its authority, and enforce hard stops. I advocate agentic engineering inside those four rails, and I accept that stepping outside them leaves the skeptic right. <!-- index: accountability; oracle; conditions; W-17 -->

> **Questions to Ask.** Is your team practicing agentic engineering or using agents? Test one active workflow against six operational criteria:
>
> - Before dispatching a worker, can you open a written contract naming outcome, non-goals, and stop rule, or does intent still reside in an improvised prompt?
> - If an input file held hostile instructions today, would the harness block forbidden writes and credential reads, or does the agent share a personal token?
> - Which protected check outside the worker's write scope can fail a flawed patch even when the worker's own tests exit green?
> - On your strictest customer cutoff, does alerting fire on external arrival timing or stop at an internal job status?
> - When an agent-authored change breaks production overnight, does the commit record name one accountable human owner rather than a tool handle?
> - Later in the release cycle, can an auditor pull a stored verification receipt tying a check digest to that exact revision rather than a chat screenshot? <!-- spine --> <!-- index: Questions to Ask -->

> **Try It.** Tomorrow morning, log the last code change you typed by hand and the concrete threshold (narrow blast radius, unfamiliar invariant, or outage urgency) that made typing beat delegating. Next, take one spoken or chat request from this week and split it into distinct testable obligations, naming the protected check that verifies each one. Circle every undefined word, like "once," and record the exact blocking question you will hold open until the requester signs it off. <!-- spine --> <!-- index: Try It -->
