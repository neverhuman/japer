## Choosing Models and Platforms {#sec-5-6}

Choosing a model picks where inference runs, while choosing a platform decides where authority, receipts, and history live. Those two decisions rarely share the same useful life even when one vendor bundles both.

Manage models as a portfolio across Chapter 4's four tiers: frontier, mid, small, and your own. <!-- index: model tier --> <!-- spine --> Hosted APIs, self-hosted open-weight checkpoints, and tuned internal specialists draw different data-residency boundaries. Any workload touching regulated tables that cannot leave your host rules out remote endpoints regardless of token price, so lock down data residency and required checks before comparing inference bills.

Of any forge, demand four non-negotiable guarantees: scoped per-agent accounts, exact-head gating bound to the merge revision, hard enforcement barring self-approval, and portable receipt export. GitHub documents that its cloud agent cannot approve or merge a pull request and bars the requester from approving it either [@github-agent-risks]. <!-- X-23 --> GitLab documents an agent workflow converting issues into merge requests [@gitlab-duo-agent-platform]. <!-- X-23 --> Turn vendor docs straight into an acceptance test: submit a pull request where author and approver collide and confirm the platform refuses it.

Treat platform compatibility as an explicit matrix rather than a marketing checkbox. On Jeryu, the reference forge, release docs state plainly that authenticated hosted-release creation returns HTTP 501 because hosted asset storage is not yet implemented [@jeryu-release]. <!-- spine R-JY-13 --> Put every API surface on a row and every pinned client version on a column so unsupported operations stay counted (Chapter 12). Verify exit portability before signing a long-term lock-in. Hand an engineer outside your pilot an exported contract, check suite, grant, receipt, and release history, then price every missing link they cannot reconstruct. <!-- index: portability; exit cost -->

> **Run the Numbers.** Suppose a framework migration takes 240 engineer-hours. <!-- illustrative -->\ <!-- index: Run the Numbers -->
> Review horizon: 52 weeks. <!-- illustrative -->\
> A ready alternative saves 4 hours per week with no up-front work. <!-- illustrative -->
>
> At 2 hours saved per week, migration costs more to start and saves less each week. <!-- illustrative --> At 6 hours saved, migration gains 2 hours a week over the alternative and takes 120 weeks to recover the extra 240. <!-- illustrative --> At 12 hours saved, it gains 8 a week and pays back in 30 weeks, inside the review horizon. <!-- illustrative -->

> **My Advice.** An integrated platform reduces the glue contracts you maintain across forge, runners, and workers, avoiding heavy migration hours. As of December 2026, I accept that convenience only when your team has verified its exit path. <!-- D-17 --> Demand a tested compatibility matrix plus an export another forge can import cleanly, and price full restore labor before committing. <!-- index: My Advice -->
