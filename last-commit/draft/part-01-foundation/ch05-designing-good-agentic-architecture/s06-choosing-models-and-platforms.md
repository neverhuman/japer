## Choosing Models and Platforms {#sec-5-6}

Choosing a model commits the team to a place where the work can run, while choosing a platform decides where its authority and history will live. They can have different useful lives even when the same purchase supplies both.

### A Portfolio by Tier: Hosted, Open-Weight, Your Own {#sec-5-6-1}

Here *tier*{.def} means a class of model by capability and cost: frontier, mid, small, your own. <!-- index: model tier --> <!-- spine --> A hosted model, an open-weight model running on your machines, and a model tuned for your own work have different demands on data access and operations. A task involving tables that cannot leave their host rules out a remote call with those tables, whatever its price. List the data the task requires, where it may go, and the check each eligible tier must pass.

### What to Demand of Any Forge {#sec-5-6-2}

Demand accounts with scoped grants for agents, a gate on the revision that would merge, and a rule preventing an agent from approving its own change. Ask to follow a proposed change from a session to its receipt and to export the receipt with its history. GitHub's documentation says its cloud agent cannot approve or merge a pull request, and the person who asked it to open one cannot approve it [@github-agent-risks] [VERIFY]. <!-- X-23 --> GitLab describes an agent platform with a flow that turns issues into merge requests [@gitlab-duo-agent-platform] [VERIFY]. <!-- X-23 --> A description of either workflow gives you a question for a trial: what does the platform refuse when the proposed author is also the approver?

### Compatibility as a Matrix {#sec-5-6-3}

Jeryu, the reference forge, illustrates why compatibility belongs in a matrix [DECISION: D-06]. <!-- spine --> Its release documentation says an authenticated, repository-authorized request to create a hosted release returns 501, and that the forge does not yet store hosted release resources or uploaded release assets [@jeryu-release] [A-18]. <!-- R-JY-13 --> Give each operation its own row and each tested client version its own column. A client that opens a change successfully has exercised one surface. The full comparison for this forge remains unrun [EXPERIMENT NOT RUN] [A-04]. <!-- A-04 E-5 --> Chapter 12 develops that test.

### Open Standards and Lock-In {#sec-5-6-4}

An open interface helps only for the state you can recover through it. Give someone outside the trial an exported contract, its checks, the revision's receipt and grant, and the release history. Can they reconstruct who authorized what? Price the recovery of each missing link before adopting the platform. <!-- index: portability; exit cost -->

> **Run the Numbers.** Suppose a framework migration takes 240 engineer-hours. <!-- illustrative -->\ <!-- index: Run the Numbers -->
> Review horizon: 52 weeks. <!-- illustrative -->\
> A ready alternative saves 4 hours per week with no up-front work. <!-- illustrative -->
>
> At 2 hours saved per week, migration costs more to start and saves less each week. <!-- illustrative --> At 6 hours saved, migration gains 2 hours a week over the alternative and takes 120 weeks to recover the extra 240. <!-- illustrative --> At 12 hours saved, it gains 8 a week and pays back in 30 weeks, inside the review horizon. <!-- illustrative -->

> **My Advice.** An integrated platform leaves fewer contracts to maintain between forge, runners, and workers [DECISION: D-08]. Staying also avoids the hours a migration would consume. As of December 2026, I would accept that convenience where the team can demonstrate its exit [AUTHOR: approve]. <!-- D-17 --> Ask for a tested matrix and an export another forge can read. Record the labor and expenses of migrating and restoring before pricing the exit. <!-- index: My Advice -->
