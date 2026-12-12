## Gating at the Exact Head {#sec-12-5}

A passing check on a stale base authorizes nothing once concurrent commits advance your target branch.

### What Was Tested Is What Merges {#sec-12-5-1}

*Exact-head gating*{.def} runs every required check on the provisional commit formed by applying a candidate onto the exact current head of `main`, advancing `main` only if every check passes. Three-way Git merge tests line overlap, never semantics. Change A can rename a fallback key while change B calls the old key, passing isolated branch suites and merging with zero text conflict while breaking production.

Gating the combined tree catches that collision before `main` moves. Whenever `main` advances mid-run, prior receipts expire immediately and never carry across replayed trees. Graydon Hoare summarized the `bors` (2013) rule in February 2014 as keeping a repository "that always passes all the tests" [@hoare2014]. <!-- L-79 --> Keep two mechanics distinct ahead of Section 12.6. **Eager branch refreshing** forces every open PR to rebase and rerun CI whenever `main` moves. **Serial queue processing** tests one server-ordered exact-head candidate at a time. <!-- index: exact-head gating; bors; Hoare, Graydon -->

### Dedicated Gate Capacity {#sec-12-5-2}

Because integration throughput cannot beat test cycle time [@hoare2014], <!-- L-79 --> isolate warm-cache exact-head runners from bursty worker inner loops and run them under a centrally pinned auditor identity. Mixing exploratory retries into the merge pool inflates gate latency and widens the invalidation window. <!-- index: gate capacity -->
