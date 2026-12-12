## Linting the Plan {#sec-8-7}

Run a deterministic checker before human review. It catches broken graphs in milliseconds and reserves human attention for semantics. <!-- index: plan lint; admission; baseline preflight; content digest -->

A *plan lint*{.def} is a deterministic static validator run on a workplan before any worker starts. <!-- spine --> Borrowing the name from Stephen Johnson's 1978 C checker [@johnson1978], <!-- L-55c --> Admiralty's validator "Runs deterministic static plan validation (PL001–PL013) with zero I/O" [@admiralty-harness-lint]. <!-- R-AD-04 --> Rules `PL001` through `PL011` reject defective graphs (`<= 2,500` capsule tokens, `<= 64` tasks, `<= 12` paths per leaf), while `PL012` and `PL013` emit non-blocking advisories (`companion/w17-lab/tools/plan_lint.py`) [@admiralty-harness-lint]. <!-- R-AD-04 --> Figure 8-5 shows the report bands, and Table 8-1 lists all 13 rules verbatim beside the human blind spot each leaves open. <!-- R-AD-04 R-AD-15 illustrative -->

![Figure 8-5. [MODEL] Static plan-lint report showing three hard rejections, one warning, and a passing read-only preview digest.](../figures/ch08/fig-08-5-lint-result-sample.svg){#fig-8-5 alt="Three stacked report bands showing static plan-lint admission outcomes with hard rejections for cycle, overlapping writes, and missing base-failing check, a multi-outcome warning, and a passing read-only preview with deterministic order and sha256 digest."}

<!-- R-AD-04 R-AD-15 illustrative -->

Clean wiring confirms graph structure, never sound semantics. As Johnson warned, "Many of the facts which lint needs may be impossible to discover" [@johnson1978]. <!-- L-55c --> Two parallel leaves fail `PL003` if both edit `retry-policy.toml`, yet pass cleanly when one writes milliseconds and the other reads seconds. <!-- R-AD-04 illustrative -->

Table: Table 8-1. Complete static plan-lint catalog (PL001–PL013 from plan_lint.py) versus adjacent human blind spots [@admiralty-harness-lint]. <!-- R-AD-04 -->

| Rule ID | Level | Static check enforces | Human blind spot |
|---------|-------|-----------------------|------------------|
| `PL001` | Error | Valid schema, unique leaf IDs | Wrong business goal |
| `PL002` | Error | Valid `depends_on`, acyclic DAG | Missing runtime edge |
| `PL003` | Error | Disjoint write sets across leaves | Shared hidden table |
| `PL004` | Error | Protected deploy, prod, oracle, contract paths | Unprotected config |
| `PL005` | Error | Non-empty check, allowed binary | Weak allowed check |
| `PL006` | Error | One integration leaf covering all upstream leaves | Unwired runtime seam |
| `PL007` | Error | Contract quote and full group coverage | Misread intent |
| `PL008` | Error | `open_blockers` declared empty before admission | Unasked question |
| `PL009` | Error | Base-failing check (`on_base: fail`) | Trivial failure |
| `PL010` | Error | Budget cap (`<= 2500` tok, `<= 64` tasks, `<= 12` paths) | Awkward inner cut |
| `PL011` | Error | Valid tier, written rationale above `small` | Unjustified cost |
| `PL012` | Warn | Wide scope, near-cap capsule, or `frontier` start | Wide blast radius |
| `PL013` | Warn | Multi-outcome granularity advisory | Bundled hidden goals |

<!-- R-AD-04 spine -->

After static lint clears, Admiralty runs four baseline preflight rules (`PB001`–`PB004`) in a detached worktree [@admiralty-harness-baseline]: <!-- R-AD-04 -->

- `PB001`: Root feature or bugfix tasks require a base-failing check. <!-- R-AD-04 -->
- `PB002`: Refactor, docs, chore, or `on_base: Pass` checks must pass on base. <!-- R-AD-04 -->
- `PB003`: Infrastructure errors (missing binary exit `127`, timeouts) abort admission. <!-- R-AD-04 -->
- `PB004`: Baseline checks exceeding a fourth of worker deadline emit a warning. <!-- R-AD-04 -->

Zero hard errors gate execution admission (Principle 1). <!-- spine --> Admiralty's `workplan --file` previews up to 1 MiB and 1,000 tasks with deterministic digests, noting "a preview is not an import transaction or revision mechanism" [@admiralty-workplan-import]. <!-- R-AD-15 -->

> **Engine Room.** Field Reference: Read-Only Planning and Static Plan Lint (Admiralty `0.1.0`, reviewed December 2026, `https://github.com/neverhuman/admiralty`) [@admiralty-github]. <!-- R-AD-04 -->
>
> **What it is.** A pre-dispatch gate pairing a read-only planner (capped at 3 repair passes) with zero-I/O static graph linting (`PL001`–`PL013`), detached baseline preflight (`PB001`–`PB004`), and deterministic digest previews within a 1 MiB, 1,000-task ceiling [@admiralty-planner; @admiralty-harness-lint; @admiralty-harness-baseline; @admiralty-workplan-import]. <!-- R-AD-04 R-AD-15 -->
>
> **Wins.** Catches dependency cycles, overlapping write paths, missing base-failing checks, and oversized capsules in milliseconds before spending worker tokens [@admiralty-harness-lint; @admiralty-workplan-import]. <!-- R-AD-04 R-AD-15 -->
>
> **Gaps.** Preview does not execute import transactions or revisions, and live-provider comparative planner runs inside the reference repository are not yet collected [@admiralty-release-status; @admiralty-seeded-manifest]. <!-- R-AD-04 R-AD-05 R-AD-15 -->
>
> **Blocker.** Production matched-spend cohorts comparing planner tiers on unseen enterprise parent orders await collection beyond the controlled multi-file benchmark in Measuring Plan Quality. <!-- B-04 -->
>
> **How it closes.** Run matched-spend production cohorts on unseen parent orders, publish full parent-order tables, and track pinned releases in the companion repository. <!-- E-2 B-04 -->

<!-- index: Engine Room -->
