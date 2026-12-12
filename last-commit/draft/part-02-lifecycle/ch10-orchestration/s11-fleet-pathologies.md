## Fleet Pathologies {#sec-10-11}

Running parallel workers without active flow control creates distinct failure modes that never appear in single-agent sessions.

### Thrash, Duplicate Work, Rebase Storms, and Runaway Spend {#sec-10-11-1}

*Fleet thrash*{.def} hits when workers repeat broken attempts without advancing toward passing checks. Duplicate work appears when two lanes claim overlapping paths after leases drift. Rebase storms erupt when fast merges invalidate sibling branches in flight. Jeryu's merge-queue design recorded that stall on September 18, 2026: "Nobody wrote new code in those cycles" [@jeryu-merge-queue]. <!-- R-JY-06 --> Chapter 12 handles merge queues directly. Runaway spend strikes when uncapped retries or idle polling drain quota overnight. <!-- index: fleet thrash; rebase storm; duplicate work; runaway spend -->

### Detecting Each {#sec-10-11-2}

Wire deterministic tripwires into your controller so each pathology halts itself. Cap retries per leaf and require a changed diff hash to cut thrash. Enforce disjoint path locks at dispatch to stop duplicate work, and throttle concurrency when gate wait climbs. Pair hard per-order token caps with idle-silence tests like Admiralty's 30-minute zero-launch check [@admiralty-seeded-manifest]. <!-- R-AD-05 -->
