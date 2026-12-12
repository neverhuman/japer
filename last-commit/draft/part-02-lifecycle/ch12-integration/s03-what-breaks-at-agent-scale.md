## What Breaks at Agent Scale {#sec-12-3}

Raising agent output strains integration superlinearly because diff generation scales with compute while human attention, shared branch heads, and serial gates stay bounded. Four bottlenecks trip long before Git object storage complains.

The first ceiling is the human review queue. Reading speed stays flat while automated diff volume grows with runner spend. Deep queues push reviewers from careful inspection into skimming. Unlike teammates who pause informally when colleagues look buried, automated webhooks stack fresh pull requests overnight without noticing backlog depth. <!-- index: review queue -->

The second ceiling is the *rebase storm*{.def}, which hits when every merge to a shared base invalidates all other open changes on that base, forcing repeated rebases and discarded gate runs. Figure 12-2 contrasts naive serial re-gates across 4 to 40 open changes against an idealized zero-failure batch-of-four bound. <!-- illustrative --> Automated rebase bots save manual keystrokes without touching the quadratic invalidation curve underneath. <!-- index: rebase storm -->

![Figure 12-2. [MODEL] Daily re-gates under sequential exact-head gating as open changes on one base grow, beside a zero-failure batch-of-four bound.](../figures/ch12/fig-12-2-regating-load.svg){#fig-12-2 alt="Line chart plotting quadratic serial re-gates from 0 to 780 across 0 to 40 open changes against a linear idealized batch-of-four bound."}

The third ceiling is gate capacity and runner spend. Adding faster workers to an unthrottled fleet raises compute bills while lowering completed merges. Twenty low-priority cleanups opening together on one base burn 190 discarded serial replays while an urgent certificate fix waits behind them. <!-- illustrative --> Track total CI runs divided by merged pull requests each week. Crossing 2 runs per merge flags severe invalidation waste that faster workers will worsen. <!-- illustrative --> <!-- index: gate capacity; Run the Numbers -->

> **Run the Numbers.** [MODEL] Daily re-gates on one shared base branch. <!-- illustrative -->
>
> Assumptions: *m* approved changes open daily on one base, each gets one initial gate, and merges run serially at 10 minutes with zero failures. <!-- illustrative -->
>
> Formula: *m*(*m* - 1) / 2 re-gates, or *m*(*m* + 1) / 2 total runs. <!-- illustrative -->
> - *m* = 4: 6 re-gates, 10 total runs (1.7 runner-hours). <!-- illustrative -->
> - *m* = 10: 45 re-gates, 55 total runs (9.2 runner-hours). <!-- illustrative -->
> - *m* = 40: 780 re-gates, 820 total runs (136.7 runner-hours). <!-- illustrative -->
>
> Scaling from 4 to 40 multiplies re-gates 130-fold, from 6 to 780. <!-- illustrative --> Separately, Ananthanarayanan et al. show the last of 1,000 queued changes waits over 20 days (500 hours) under serial 30-minute gates [@ananthanarayanan2019, 3]. <!-- L-81 illustrative -->

The fourth ceiling is shared identity. Routing concurrent workers through one access token breaks four controls at once: audit trails collapse into one label, per-agent rate caps vanish, revoking one runaway worker halts the entire fleet, and tokens overlapping a human login erode self-approval barriers. <!-- index: shared identity -->
