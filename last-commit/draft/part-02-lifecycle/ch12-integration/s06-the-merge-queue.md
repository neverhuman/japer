## The Merge Queue {#sec-12-6}

Client-side rebasing traps parallel workers in an unwinnable race. Server-controlled queueing preserves exact-head safety while overlapping gate work.

### Why Every Merge Invalidates Every Other {#sec-12-6-1}

A *merge queue*{.def} serializes, batches, or speculatively verifies approved diffs against a moving target branch so every commit stays exact-head gated without manual rebasing. Conventional pre-merge checks focus on individual diffs rather than concurrent merges [@ananthanarayanan2019, 2], <!-- L-81 --> while a strict serial queue caps daily throughput at 24 hours divided by gate duration [@brooks1975]. <!-- L-06 illustrative --> <!-- index: merge queue -->

### Batching and Speculation {#sec-12-6-2}

Three strategies outperform raw serial queues. Batching checks *b* diffs together, though at 1 in 20 failure (`p = 0.05`), an eight-diff batch fails 33.7% of the time (about 34 of 100 batches). <!-- illustrative --> *Speculative gating*{.def} evaluates queued entries concurrently atop provisional heads (Figure 12-3). Zuul's docs explain that "it assumes that all jobs will succeed and tests them in parallel accordingly" [@zuul-gating], starting its window at 20, incrementing by 1 per merge, and halving on failure [@zuul-gating]. <!-- L-80 --> Conflict-graph speculation (studied in Uber's 2019 SubmitQueue) splits disjoint subgraphs so independent modules advance in parallel [@ananthanarayanan2019]. <!-- L-81 --> <!-- index: batching; speculative gating; Zuul; Ananthanarayanan, Sundaram -->

![Figure 12-3. Speculative merge-queue steps showing provisional parallel checks atop one base head, eviction of a failing change, and replay.](../figures/ch12/fig-12-3-speculative-queue.svg){#fig-12-3 alt="Two-band diagram showing parallel speculative checks atop head H0, eviction of failing C2, mainline advance to H1 with C1, and replay of C3 atop H1."}

### Failure Isolation {#sec-12-6-3}

In Figure 12-3, clean `C1` advances `main` to `H1`, failing `C2` exits with its receipt, and `C3` replays cleanly on `H1`. <!-- illustrative --> Evict stalled front entries instead of bypassing gates, and repair flaky suites before adding fleet concurrency.

**Empirical Pilot (E-10, Pre-Registered, Dec 11, 2026).** Figure 12-4 reports a local **120-PR Git replay** (`experiments/e10_merge_queue/`, 40-module repository, 8-hour skewed Zipf arrival stream, seed 20261211, simulated `t_gate = 4.0 min`). <!-- E-10 --> Across 108 valid PRs plus 12 injected failures (6 conflicts, 6 test failures), all three policies merged 108 of 108 valid PRs and blocked 12 of 12 invalid ones. <!-- E-10 -->

First, separate **eager branch refreshing** from **serial queue processing**. Eager refreshing (ungated rebasing) burned 380 rebases and 375 gate runs (261 of 375 wasted, 69.6%) with p50 wait 6.64 minutes and p95 wait 15.62 minutes. <!-- E-10 --> Naive serial exact-head queueing dropped wasted runs to 0 of 114 (119 rebases). <!-- E-10 --> Yet head-of-line blocking behind failing PRs worsened wait to p50 9.63 and p95 23.64 minutes (mean +3.84 min, 95% CI [+3.11, +4.71]). <!-- E-10 --> Speculative batching (`K = 4`) held waste to 6 of 120 runs (5.0%, 125 rebases, −2.125 wasted gates per PR, 95% CI [−2.40, −1.86]). <!-- E-10 --> It cut queue wait to p50 0.00 and p95 0.01 minutes (−6.93 min, 95% CI [−7.93, −5.97] versus eager refreshing). <!-- E-10 -->

Second, separate **queue wait time** from **total end-to-end integration time**. That `0.01 min` p95 value measures pre-gate waiting alone. <!-- E-10 --> Every PR still pays its `4.0 min` simulated gate service time plus replay delay when a speculative predecessor fails. <!-- E-10 --> This pilot is a local Git replay with simulated timing, while live production forge telemetry remains open under E-10. <!-- E-10 --> <!-- index: failure isolation; E-10; Empirical Pilot -->

![Figure 12-4. Local 120-PR Git replay with simulated 4.0-minute gate service time (E-10, December 11, 2026), contrasting eager branch refreshing, serial queue processing, and speculative depth K = 4 across rebases, wasted gate runs, and pre-gate queue wait (distinct from total end-to-end integration time) (experiments/e10_merge_queue/).](../figures/ch12/fig-12-6-merge-queue-benchmark.svg){#fig-12-4 alt="Two-panel empirical chart for the local 120-PR Git replay comparing eager branch refreshing (380 rebases, 261 of 375 wasted gates, p95 wait 15.6 min), serial exact-head queue (119 rebases, 0 of 114 wasted gates, p95 wait 23.6 min), and speculative K equals 4 queue (125 rebases, 6 of 120 wasted gates, p95 queue wait 0.01 min before the 4.0-minute gate run)."}
