## Gating at the Exact Head {#sec-12-5}

A passing test suite on a stale base authorizes nothing once concurrent commits move your target branch.

### What Was Tested Is What Merges {#sec-12-5-1}

*Exact-head gating*{.def} runs every required check on the temporary revision formed by applying a candidate change onto the exact current head of the target branch, advancing that branch if and only if every check passes. Three-way Git merge inspects line overlap instead of program semantics. Suppose change A renames a fallback configuration key inside a rate-limiter library while change B, branched from the same earlier commit, calls the old key in a new endpoint. Both pass branch tests separately and merge without conflict.

Gating the combined candidate tree catches the break before mainline turns red. If mainline advances mid-run, the prior receipt expires immediately, rejecting the merge and spawning a new candidate linked back to the earlier revision. Prior audit receipts never carry across replayed trees. Graydon Hoare stated this rule in February 2014 (read from its July 2026 archive snapshot) while describing `bors` (2013), built to "automatically maintain a repository of code that always passes all the tests" [@hoare2014]. <!-- L-79 --> <!-- index: exact-head gating; bors; Hoare, Graydon -->

### Dedicated Gate Capacity {#sec-12-5-2}

As Hoare noted, integration cycle time can't beat test cycle time [@hoare2014]. <!-- L-79 --> Keep your merge-gate runners on dedicated, warm-cache hosts separate from exploratory agent retries, executing a centrally pinned auditor identity. Sharing pools lets bursty inner-loop retries inflate tail latency, widening the mainline drift window and multiplying invalidated runs. Even dedicated gating won't catch flaky tests, which stall clean queues, or gaps inside your check suite. Audit main-branch protection whenever up-to-date gating sits disabled to see how many untested tree combinations land hourly. <!-- index: gate capacity -->
