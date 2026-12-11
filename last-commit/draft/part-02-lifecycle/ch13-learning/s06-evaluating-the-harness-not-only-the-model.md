## Evaluating the Harness, Not Only the Model {#sec-13-6}

An agent combines a model with its harness, so altering both in one run destroys attribution for any score move. <!-- spine -->

### Same Model, Different Harness {#sec-13-6-1}

Principle 11 separates harness and model layers. <!-- spine --> Measure your harness edit by freezing the checkpoint, decoding settings, and token budget while changing one wrapper. On a protobuf schema-validation suite failing cross-file imports, swap a truncated raw-diff reader for ranked symbol-span search on the identical model snapshot. Any paired lift isolates that wrapper instead of a newer tier. Live API retries mask timing races behind latency variance until production load strikes. Tight tuning carries a limit too, because brittle tool prompts tailored to one checkpoint can slip when you switch tiers.

### Seeded Faults as an Eval {#sec-13-6-2}

Control-plane invariants deserve offline checks modeled on Chapter 11's seeded-fault drills, driven deterministically by a fake provider binary and clock. Admiralty, the reference harness, defines an offline suite (`F1` through `F8`) covering eight invariants (rejecting failed checks, scope violations, and tree-mutating checks, blocking two writers, crash recovery without burning attempts, 30 simulated idle minutes with zero model launches, overlap serialization, and pool backoff) over real SQLite storage and Git worktrees using a fake agent binary and fake clock [@admiralty-seeded-manifest; @admiralty-harness; @admiralty-seeded-benchmark-test; @admiralty-release-status]. <!-- R-AD-05 --> Its opt-in 12-order benchmark (single agent versus harness at concurrency 1, 3, and 8 with hidden checks) stays out of automated CI [@admiralty-seeded-manifest; @admiralty-harness]. <!-- R-AD-05 --> At revision `56e97250b487`, live-provider execution stays unimplemented in the release notes, with no comparative result file stored there [@admiralty-release-status]. <!-- R-AD-05 --> Offline fault suites check invariants alone, separate from task quality or multi-tenant isolation. <!-- index: harness, evaluating; seeded faults; regression testing -->
