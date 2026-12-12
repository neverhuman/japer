## Linting the Plan {#sec-8-7}

Run a deterministic checker before human review. It catches broken graphs in milliseconds and reserves your attention for semantics. <!-- index: plan lint; admission; baseline preflight; content digest -->

### What a Machine Can Check: Cycles, Overlapping Writers, Missing Checks, Size Bounds {#sec-8-7-1}

A *plan lint*{.def} is a deterministic static validator run on a workplan before any worker starts. <!-- spine --> Borrowing the name from Stephen Johnson's 1978 C checker [@johnson1978], <!-- L-55c --> Admiralty's core validator "Runs deterministic static plan validation (PL001–PL013) with zero I/O" [@admiralty-harness-lint]. <!-- R-AD-04 --> Rules PL001 through PL011 reject defective graphs, PL012 and PL013 warn, and defaults bound capsules at 2,500 tokens, plans at 64 tasks, and tasks at 12 owned paths alongside baseline preflight checks PB001 through PB004 [@admiralty-harness-lint; @admiralty-harness-baseline]. <!-- R-AD-04 --> Figure 8-5 displays the report bands. <!-- R-AD-04 R-AD-15 illustrative -->

![Figure 8-5. [MODEL] Static plan-lint report showing three hard rejections, one warning, and a passing read-only preview digest.](../figures/ch08/fig-08-5-lint-result-sample.svg){#fig-8-5 alt="Three stacked report bands showing static plan-lint admission outcomes with hard rejections for cycle, overlapping writes, and missing base-failing check, a multi-outcome warning, and a passing read-only preview with deterministic order and sha256 digest."}

<!-- R-AD-04 R-AD-15 illustrative -->

### What It Cannot {#sec-8-7-2}

Clean wiring confirms graph structure, never sound business semantics. As Johnson warned, "Many of the facts which lint needs may be impossible to discover" [@johnson1978]. <!-- L-55c --> Two parallel leaves fail PL003 if both edit `retry-policy.toml`, yet clear lint cleanly when one writes milliseconds and the other reads seconds. <!-- R-AD-04 illustrative --> Table 8-1 maps static catches against adjacent human blind spots. <!-- R-AD-04 spine -->

Table: Table 8-1. Companion plan-lint rules versus adjacent blind spots needing human review.

| Rule ID | Static check catches | Human blind spot |
|------------|------------------------|------------------------|
| `PL001` | Invalid schema | Wrong business goal |
| `PL002` | Dependency cycles | Missing runtime edge |
| `PL003` | Overlapping writes | Shared hidden table |
| `PL004` | Protected paths | Unprotected config |
| `PL005` | Disallowed binary | Weak allowed check |
| `PL006` | Missing parent integration leaf or dependency | Integration checks the wrong behavior |
| `PL007` | Missing quote | Misread intent |
| `PL008` | Open blockers | Unasked question |
| `PL009` | Missing `on_base=fail` | Trivial assertion |
| `PL010` | Missing budget or exceeded cap | Work fits the cap but splits badly |
| `PL011` | Invalid tier or absent rationale | Poor routing despite a rationale |
| `PL012` | Advisory on scope, budget or starting tier | Expensive work may justify the tier |
| `PL013` | Advisory on multiple outcomes | Coupled outcomes may belong together |

<!-- R-AD-04 spine -->

### Lint as Admission to Execution {#sec-8-7-3}

Zero hard errors gate execution admission (Principle 1). <!-- spine --> When mechanical renames exceed caps like 64 tasks or 12 paths, use logged overrides or codemods instead of disabling lint. <!-- R-AD-04 --> Admiralty's read-only preview (`admiralty workplan --file`) handles up to 1 MiB and 1,000 tasks, prints deterministic digests, and warns that "a preview is not an import transaction or revision mechanism" [@admiralty-workplan-import]. <!-- R-AD-15 --> Prune noisy warnings aggressively, because engineers quietly route around loud checkers [@johnson1978]. <!-- L-55c -->

> **Engine Room.** Field Reference: Read-Only Planning and Static Plan Lint (Admiralty 0.1.0, planner, December 2026). <!-- R-AD-04 -->
>
> **What it is.** Admission uses a universal pre-dispatch gate pairing a read-only planner (capped at 3 repair passes) with zero-I/O static graph linting (`PL001`–`PL013`), baseline preflight (`PB001`–`PB004`), and deterministic digest previews up to 1 MiB and 1,000 tasks [@admiralty-planner; @admiralty-harness-lint; @admiralty-harness-baseline; @admiralty-workplan-import]. <!-- R-AD-04 R-AD-15 -->
>
> **Wins.** Catches dependency cycles, overlapping write paths, missing base-failing checks, and oversized context capsules in milliseconds before spending worker tokens [@admiralty-harness-lint; @admiralty-workplan-import]. <!-- R-AD-04 R-AD-15 -->
>
> **Gaps.** Open Edge: preview does not execute import transactions or revisions, and live-provider comparative planner runs inside the reference tree remain unfinished [@admiralty-release-status; @admiralty-seeded-manifest]. <!-- R-AD-04 R-AD-05 R-AD-15 -->
>
> **Blocker.** Production matched-spend cohorts comparing planner tiers on unseen enterprise parent orders remain open beyond Section 8.11's controlled pilot. <!-- B-04 -->
>
> **How it closes.** Run live production E-2 cohorts at matched spend, publish full parent-order tables, and retain the revision used for planning. <!-- E-2 B-04 -->

<!-- index: Engine Room -->
