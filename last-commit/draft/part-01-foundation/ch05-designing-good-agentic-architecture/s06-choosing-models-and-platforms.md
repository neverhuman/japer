## Choosing Models and Platforms {#sec-5-6}

Choosing a model commits the team to a place where the work can run, while choosing a platform decides where its authority and history will live. They can have different useful lives even when the same purchase supplies both.

### A Portfolio by Tier: Hosted, Open-Weight, Your Own {#sec-5-6-1}

Manage models as a portfolio across Chapter 4's tiers: frontier, mid, small, and your own. <!-- index: model tier --> <!-- spine --> Hosted APIs, self-hosted open-weight checkpoints, and tuned internal specialists impose distinct operational and data-residency boundaries. Any workload touching regulated tables that cannot leave your host rules out remote calls regardless of token pricing, so map data boundaries and required checks before choosing a tier.

### What to Demand of Any Forge {#sec-5-6-2}

Demand scoped agent accounts, an immutable gate bound to the exact merge revision, and hard enforcement barring any worker from approving its own pull request, paired with full receipt export. GitHub documents that its cloud agent cannot approve or merge a pull request and bars the requester from approving it either [@github-agent-risks]. <!-- X-23 --> GitLab describes an agent workflow converting issues into merge requests [@gitlab-duo-agent-platform]. <!-- X-23 --> Turn vendor documentation straight into an acceptance test: submit a change where author and approver collide and verify that the platform blocks it.

### Compatibility as a Matrix {#sec-5-6-3}

Jeryu, the reference forge, illustrates why platform compatibility belongs in an explicit matrix rather than a marketing checklist. <!-- spine --> Its release documentation notes that authenticated hosted-release creation returns HTTP 501 because hosted release asset storage is not yet implemented [@jeryu-release]. <!-- R-JY-13 --> Put every API surface on a row and every client version on a column so partial support stays visible. Appendix C archives our local HTTP 501 probe and Git restore harness under E-5, while full live client compatibility matrices remain open (Chapter 12). <!-- A-04 E-5 -->

### Open Standards and Lock-In {#sec-5-6-4}

An open interface helps only for the state you can recover through it. Give someone outside the trial an exported contract, its checks, the revision's receipt and grant, and the release history. Can they reconstruct who authorized what? Price the recovery of each missing link before adopting the platform. <!-- index: portability; exit cost -->

> **Run the Numbers.** Suppose a framework migration takes 240 engineer-hours. <!-- illustrative -->\ <!-- index: Run the Numbers -->
> Review horizon: 52 weeks. <!-- illustrative -->\
> A ready alternative saves 4 hours per week with no up-front work. <!-- illustrative -->
>
> At 2 hours saved per week, migration costs more to start and saves less each week. <!-- illustrative --> At 6 hours saved, migration gains 2 hours a week over the alternative and takes 120 weeks to recover the extra 240. <!-- illustrative --> At 12 hours saved, it gains 8 a week and pays back in 30 weeks, inside the review horizon. <!-- illustrative -->

> **My Advice.** An integrated platform reduces the glue contracts you maintain across forge, runners, and workers, avoiding heavy migration hours. As of December 2026, I accept that convenience only when your team has verified its exit path. <!-- D-17 --> Demand a tested compatibility matrix plus an export another forge can import cleanly, and price full restore labor before committing. <!-- index: My Advice -->
