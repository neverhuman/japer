## Evaluating the Harness, Not Only the Model {#sec-13-6}

If you replace the harness while upgrading the model, you lose the comparison that would tell you which change helped. <!-- spine -->

### Same Model, Different Harness {#sec-13-6-1}

Freeze the model checkpoint, decoding parameters, and token budget while swapping one harness component at a time (Principle 11). <!-- spine --> Replacing a truncated diff reader with ranked symbol-span lookup on the identical snapshot isolates the wrapper's paired lift cleanly, though brittle checkpoint-specific prompts can slip when you later change tiers.

### Seeded Faults as an Eval {#sec-13-6-2}

Gate harness regressions with deterministic offline fault drills before spending live tokens. Admiralty runs eight offline control-plane faults (`F1` through `F8`, Chapter 11) over real Git worktrees and SQLite with a fake agent and fake clock [@admiralty-seeded-manifest; @admiralty-harness; @admiralty-seeded-benchmark-test; @admiralty-release-status]. <!-- R-AD-05 --> Offline fault suites verify harness invariants cleanly while live-provider comparative runs stay outside CI and open in the companion tracker [@admiralty-release-status]. <!-- R-AD-05 --> <!-- index: harness, evaluating; seeded faults; regression testing -->
