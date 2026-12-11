## Linting the Plan {#sec-8-7}

Run a deterministic checker before human review. It catches malformed graphs in milliseconds and saves your attention for meaning. <!-- index: plan lint; admission; baseline preflight; content digest -->

### What a Machine Can Check: Cycles, Overlapping Writers, Missing Checks, Size Bounds {#sec-8-7-1}

A *plan lint*{.def} is a deterministic static check run on a proposed workplan after planning and before any worker executes. <!-- spine --> The term borrows from Stephen Johnson's 1978 static checker for C programs, adapting automated hygiene to delegated task graphs [@johnson1978]. <!-- L-55c --> Admiralty's core validator "Runs deterministic static plan validation (PL001–PL013) with zero I/O" [@admiralty-harness-lint]. <!-- R-AD-04 --> Rules PL001 through PL011 reject defective graphs, while PL012 and PL013 emit warnings only. <!-- R-AD-04 --> Release documentation drifts to PL015, yet the pinned implementation stops at PL013 [@admiralty-harness-lint; @admiralty-release-status]. <!-- R-AD-04 --> Defaults cap capsules at 2,500 tokens, plans at 64 tasks, and tasks at 12 owned paths, alongside baseline preflight PB001 through PB004 [@admiralty-harness-lint; @admiralty-harness-baseline]. <!-- R-AD-04 --> Lint runs after planning finishes and before any worker token is spent. Figure 8-5 shows the report bands. <!-- R-AD-04 R-AD-15 illustrative -->

![Figure 8-5. Illustrative static plan-lint report showing three hard rejections, one warning, and a passing read-only preview digest.](../figures/ch08/fig-08-5-lint-result-sample.svg){#fig-8-5 alt="Three stacked report bands showing illustrative static plan-lint admission outcomes using rule IDs from the reference harness. The top reject band, marked with a hatched stripe and an X icon, lists three errors blocking execution: PL002 for a cycle between leaf-b and leaf-d, PL003 for an overlapping write path on parallel leaves, and PL009 for a feature leaf missing a base-failing check. The middle warn band, marked with a dotted stripe and an exclamation icon, lists PL013 as a multi-outcome warning. The bottom pass band, marked with a solid double-bordered accent stripe and an OK icon, reports zero errors for PL001 to PL011, deterministic dependency-first order with ties broken by task ID, a truncated sample sha256 source digest, and a note that preview only submits no tasks."}

<!-- R-AD-04 R-AD-15 illustrative -->

### What It Cannot {#sec-8-7-2}

Clean wiring confirms graph shape, never sound business intent. As Johnson cautioned, "Many of the facts which lint needs may be impossible to discover" [@johnson1978]. <!-- L-55c --> A payment-retry plan hits PL003 whenever parallel leaves both claim `retry-policy.toml`, yet clears lint when one writes milliseconds and another reads seconds. <!-- R-AD-04 illustrative --> Setting `on_base=fail` confirms a test fails on current code without certifying it exercises the right rule. Table 8-1 maps verified checks beside adjacent blind spots. <!-- R-AD-04 spine -->

Table: Table 8-1. Selected static plan-lint checks versus adjacent blind spots needing human review.

| Rule ID | Static check catches | Human blind spot |
| -------- | -------- | -------- |
| `PL001` | Invalid schema | Wrong business goal |
| `PL002` | Dependency cycles | Missing runtime edge |
| `PL003` | Overlapping writes | Shared hidden table |
| `PL004` | Protected paths | Unprotected config |
| `PL005` | Disallowed binary | Weak allowed check |
| `PL007` | Missing quote | Misread intent |
| `PL008` | Open blockers | Unasked question |
| `PL009` | Missing `on_base=fail` | Trivial assertion |
| `PL010`–`PL011` | Token, task, path caps | Awkward inner cut |

<!-- R-AD-04 spine -->

### Lint as Admission to Execution {#sec-8-7-3}

Zero hard errors gate execution admission under Principle 1, the way infrastructure-as-code policy checks halt malformed templates before provisioning. <!-- spine --> Caps of 64 tasks or 12 paths can pinch wide mechanical renames, so apply logged overrides or codemods instead of disabling lint. <!-- R-AD-04 --> Admiralty's preview (`admiralty workplan --file`) handles up to 1 MiB and 1,000 tasks, prints deterministic order with `sha256:` digests, and warns that "a preview is not an import transaction or revision mechanism" [@admiralty-workplan-import]. <!-- R-AD-15 --> Paraphrasing Johnson's signal-to-noise warning, prune noisy alerts because engineers quietly bypass loud checkers [@johnson1978]. <!-- L-55c -->

> **Engine Room.** Admiralty (0.1.0 source preview, revision `56e97250b487`, read December 10, 2026). <!-- R-AD-04 --> **What it is.** A read-only planner driver capped at 3 runs with repair rounds by default, static plan lint (`PL001`–`PL013`), baseline discrimination preflight (`PB001`–`PB004`), and a read-only import preview command (`admiralty workplan --file`, bounded to 1 MiB and 1,000 tasks) [@admiralty-planner; @admiralty-harness-lint; @admiralty-harness-baseline; @admiralty-workplan-import]. <!-- R-AD-04 R-AD-15 --> **Wins.** Rejects dependency cycles and overlapping parallel write paths before any worker token is spent (`PL002`–`PL003`), generates `sha256:` source and per-task content digests, and runs offline seeded-fault suite `F1`–`F8` against real Git worktrees and SQLite using a fake agent [@admiralty-harness-lint; @admiralty-workplan-import; @admiralty-seeded-benchmark-test]. <!-- R-AD-04 R-AD-05 R-AD-15 --> **Gaps.** General native coding execution remains unqualified, runtime isolation is `trusted_local` only, release docs claim `PL015` though code ends at `PL013`, and release notes place live-provider runs of the 12-order comparative benchmark under work to implement with no result file present at the pinned revision [@admiralty-release-status; @admiralty-seeded-manifest]. <!-- R-AD-04 R-AD-05 --> **Blocker.** `B-04` (planner value unmeasured) and `B-03` (native task loop unqualified). <!-- B-04 B-03 --> **How it closes.** Proposal only: compose and qualify the native task loop, then run experiment `E-2` on unseen parent orders. <!-- E-2 -->

<!-- index: Engine Room -->
