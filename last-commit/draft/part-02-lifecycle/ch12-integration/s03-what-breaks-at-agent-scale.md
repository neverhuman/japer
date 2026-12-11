## What Breaks at Agent Scale {#sec-12-3}

Raising agent output strains integration superlinearly because generation scales with compute while human attention, shared branch heads, and serial checks stay bounded. You'll hit four bottlenecks long before Git object storage protests.

### Review Queues {#sec-12-3-1}

Your team's reading speed stays flat while automated diff creation grows with runner spend. Once incoming pull requests exceed review capacity, backlog depth climbs without self-limiting, stretching turnaround across every queued change. Deep queues push reviewers from thorough contract verification into rapid skimming, turning a human safeguard into expensive rubber-stamping delay. Coworkers also slow down informally when they spot buried teammates. Webhooks hold zero social hesitation, so automated branches stack up overnight and greet the on-call reviewer at dawn. <!-- index: review queue -->

### Rebase Storms {#sec-12-3-2}

A *rebase storm*{.def} occurs when each merge to a shared base branch invalidates other open changes on that same base, forcing repeated rebases and fresh gate runs before queued work lands. Figure 12-2 compares naive serial re-gates from 4 to 40 open changes (excluding initial runs) against an idealized zero-failure batch-of-four total run bound. <!-- illustrative --> Platforms automating conflict edits and pipeline repair save typing, yet they leave invalidation math and discarded compute intact. Disjoint small repositories skip this spike, because contention tracks concurrent diffs targeting one mutable branch head instead of organization-wide totals. <!-- index: rebase storm -->

![Figure 12-2. Illustrative daily re-gates under sequential exact-head gating as open changes on one base grow, beside a zero-failure batch-of-four bound.](../figures/ch12/fig-12-2-regating-load.svg){#fig-12-2 alt="Line chart starting at zero on both axes, with open changes on one shared base branch from 0 to 40 on the horizontal axis and gate runs per day from 0 to 800 on the vertical axis. A solid curve with filled circles shows naive serial re-gates using the formula m times m minus 1 divided by 2, rising sharply from 0 at 1, 6 at 4, 45 at 10, 120 at 16, 190 at 20, and 435 at 30 to 780 at 40, with a callout noting a 130-fold increase from 4 to 40. A dashed line with open squares near the bottom shows an idealized zero-failure batch-of-four bound rising linearly from 1 at 4 to 10 at 40. An inside note labels the chart illustrative and states that failed batches split and add retries."}

### Gate Capacity and Cost {#sec-12-3-3}

Adding faster workers to an unthrottled fleet run by one controller can raise delivery cost while lowering completed merges [DECISION: D-13]. Suppose 20 schema-linter and cache-key cleanups open together on one shared default branch with zero textual conflicts. <!-- illustrative --> Serial re-gating burns 190 discarded replays while an urgent certificate-rotation fix stalls behind them. <!-- illustrative --> Run the Numbers tracks that curve for 4, 10, and 40 daily changes. <!-- illustrative --> Count the whole job instead of pull requests opened, measuring queue wait, discarded replays, gate duration, and merge delay. When you divide total CI runs by merged pull requests over an operating week, a ratio far above 2 of every 1 merged pull request reveals severe invalidation waste. <!-- illustrative --> <!-- index: gate capacity; Run the Numbers -->

> **Run the Numbers.** Daily re-gates on one base branch (illustrative). <!-- illustrative -->
>
> Assumptions: *m* approved changes open together daily on one base, each starts with one initial gate, and merges run serially at 10 minutes per run with zero failures. <!-- illustrative -->
>
> Formula: *m*(*m* - 1) / 2 re-gates, or *m*(*m* + 1) / 2 total runs. <!-- illustrative -->
> - *m* = 4: 6 re-gates, 10 total runs (1.7 runner-hours). <!-- illustrative -->
> - *m* = 10: 45 re-gates, 55 total runs (9.2 runner-hours). <!-- illustrative -->
> - *m* = 40: 780 re-gates, 820 total runs (136.7 runner-hours). <!-- illustrative -->
>
> Going from 4 to 40 multiplies re-gates by 130, from 6 to 780. <!-- illustrative --> Separately, Ananthanarayanan et al. show that the last of 1,000 queued changes takes over 20 days (500 hours) to finish when each serial gate runs for 30 minutes [@ananthanarayanan2019, 3]. <!-- L-81 illustrative -->

### Shared Identities {#sec-12-3-4}

When concurrent agents share one personal access token or borrowed engineer login, four controls fail together. Audit logs collapse independent actors into one featureless string. Per-agent throttling breaks because every session drains one bucket. Revoking one stuck worker freezes your whole fleet until operators issue replacement keys across every runner host. Any token overlapping a human reviewer's login also erodes the structural barrier separating diff submission from merge approval. <!-- index: shared identity -->
