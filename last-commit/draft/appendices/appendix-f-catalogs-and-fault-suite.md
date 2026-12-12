# Appendix F: Reference Catalogs and Fault Conformance Suite {#app-f}

This appendix collects three machine-enforced reference catalogs cited across Part II: the complete 48-rule Jankurai static audit catalog and scoring rubric (Chapter 6), the static workplan linter and baseline preflight catalog (Chapter 8), and the 11 harness invariants paired with the 8 offline seeded-fault conformance drills (Chapters 9 through 11). Every rule ID, scoring weight, invariant, and reject reason below matches the public reference repositories (`https://github.com/neverhuman/jankurai` and `https://github.com/neverhuman/admiralty`) and the runnable companion suite in `companion/w17-lab/`.

## F.1 Complete Jankurai v1.7.6 Static Audit Rule Catalog {#app-f-1}

Jankurai (`Standard 0.9.0`, `Auditor v1.7.6`, rule-export schema `1.0.0`, `repo-score.json` report schema `1.9.0`) exports 48 versioned static audit rules (`43` stable, `5` experimental: `HLT-044` through `HLT-048`) via `jankurai rules export`. Static auditing inspects tracked files, manifests, and configuration without executing target application code (Chapter 6, Sections 6.4 and 6.8). Table F-1 prints all 48 rule IDs verbatim alongside their category, proof lane, severity, stability status, and automated repair boundary.

Table: Table F-1. Complete Jankurai v1.7.6 static audit rule catalog (HLT-001 through HLT-048; "exp." marks advisory experimental rules off the hard-cap path).

| Rule ID | Rule Name | Category / Lane | Severity & Repair |
| --------------------------------- | -------------------------------------- | ----------------------- | ---------------------------- |
| HLT-001-DEAD-MARKER | Future-hostile language and placeholder markers | vibe / fast | high / agent-assisted |
| HLT-002-GENERATED-MUTATION | Generated zone mutation risk | generated / contract | high / agent-assisted |
| HLT-003-OWNERLESS-PATH | Ownerless path | context / fast | high / agent-assisted |
| HLT-004-UNMAPPED-PROOF | Unmapped proof lane | proof / fast | high / agent-assisted |
| HLT-005-PYTHON-PRODUCT-TRUTH | Python product truth spill | python / contract | high / agent-assisted |
| HLT-006-DIRECT-DB-WRONG-LAYER | Direct DB access from wrong layer | data / db | high / agent-assisted |
| HLT-007-HANDWRITTEN-CONTRACT | Handwritten contract drift | boundary / contract | high / agent-assisted |
| HLT-008-FALSE-GREEN-RISK | False green test risk | test / fast | high / agent-assisted |
| HLT-009-GENERATED-SECURITY | Generated security gap | security / security | high / agent-assisted |
| HLT-010-SECRET-SPRAWL | Secret-like content detected | security / security | critical / never-auto |
| HLT-011-PROMPT-INJECTION | Prompt injection risk | security / security | high / agent-assisted |
| HLT-012-OVERBROAD-AGENCY | Overbroad agent agency | security / security | high / agent-assisted |
| HLT-013-RENDERED-UX-GAP | Rendered UX proof gap | ux-qa / web | high / agent-assisted |
| HLT-014-A11Y-GAP | Accessibility proof gap | ux-qa / web | high / agent-assisted |
| HLT-015-CONTEXT-SETUP-GAP | Context and setup gap | context / fast | medium / agent-assisted |
| HLT-016-SUPPLY-CHAIN-DRIFT | Supply-chain drift | security / security | high / agent-assisted |
| HLT-017-OPAQUE-OBSERVABILITY | Opaque observability | observability / observability | high / agent-assisted |
| HLT-018-PERF-CONCURRENCY-DRIFT | Performance and concurrency drift | proof / fast | medium / agent-assisted |
| HLT-019-STREAMING-RUNTIME-DRIFT | Streaming runtime drift | boundary / db | high / agent-assisted |
| HLT-020-CI-HARDENING-GAP | CI workflow hardening gap | security / security | high / agent-assisted |
| HLT-021-DESTRUCTIVE-MIGRATION | Destructive SQL migration without safety evidence | data / db-migration-analyze | high / agent-assisted |
| HLT-022-AUTHZ-ISOLATION-GAP | Authorization and data-isolation proof gap | security / db | high / agent-assisted |
| HLT-023-INPUT-BOUNDARY-GAP | Input boundary proof gap | security / security | high / agent-assisted |
| HLT-024-AGENT-TOOL-SUPPLY-GAP | Agent tool supply-chain proof gap | security / security | high / agent-assisted |
| HLT-025-RELEASE-READINESS-GAP | Release readiness proof gap | release / release | high / agent-assisted |
| HLT-026-COST-BUDGET-GAP | Cost and budget proof gap | release / release | medium / agent-assisted |
| HLT-027-HUMAN-REVIEW-EVIDENCE-GAP | Human review evidence gap | proof / audit | medium / agent-assisted |
| HLT-028-BOUNDARY-EVIDENCE-GAP | Audited runtime boundary evidence gap | boundary / contract | high / agent-assisted |
| HLT-029-RUST-BAD-BEHAVIOR | Rust bad behavior | security / fast | high / agent-assisted |
| HLT-030-SQL-BAD-BEHAVIOR | SQL bad behavior | data / db | high / agent-assisted |
| HLT-031-TYPESCRIPT-BAD-BEHAVIOR | TypeScript bad behavior | boundary / fast | high / agent-assisted |
| HLT-032-DOCKER-BAD-BEHAVIOR | Docker bad behavior | security / security | high / agent-assisted |
| HLT-033-PYTHON-BAD-BEHAVIOR | Python bad behavior | python / contract | high / agent-assisted |
| HLT-034-CI-BAD-BEHAVIOR | CI bad behavior | security / security | high / agent-assisted |
| HLT-035-GIT-BAD-BEHAVIOR | Git bad behavior | agent / audit | high / agent-assisted |
| HLT-036-GITTOOLS-BAD-BEHAVIOR | GitTools bad behavior | agent / audit | high / agent-assisted |
| HLT-037-RELEASE-BAD-BEHAVIOR | Release bad behavior | release / release | high / agent-assisted |
| HLT-038-REFERENCE-PROFILE-STRUCTURE-GAP | Reference profile structure gap | context / fast | medium / agent-assisted |
| HLT-039-WEB-SECURITY-BAD-BEHAVIOR | Web security bad behavior | security / security | high / agent-assisted |
| HLT-040-REPO-ROT-BAD-BEHAVIOR | Repository rot bad behavior | context / audit | medium / agent-assisted |
| HLT-041-COMMENT-HYGIENE | Dangerous comment hygiene | vibe / fast | high / agent-assisted |
| HLT-042-CI-LOCAL-PARITY | CI lacks local-run parity | ci / fast | high / agent-assisted |
| HLT-043-COPY-PASTE-BAD-BEHAVIOR | Copy-code redundancy in active source | copy-code / copy-code | high / agent-assisted |
| HLT-044-WORKTREE-SPRAWL | Worktree sprawl across same-origin sibling checkouts | governance / audit | high (exp.) / agent-assisted |
| HLT-045-GENERATED-ZONE-GOVERNANCE | Hand-edit inside a declared generated zone | governance / contract | medium (exp.) / agent-assisted |
| HLT-046-UNNECESSARY-VARIETY | Redundant variety where consistency is expected | copy-code / copy-code | medium (exp.) / agent-assisted |
| HLT-047-CANONICAL-README | README drifts from the canonical agent-native shape | context / fast | medium (exp.) / agent-assisted |
| HLT-048-CANONICAL-CI-GAP | CI drifts from the canonical local-parity shape | context / audit | medium (exp.) / agent-assisted |

**Ten-dimension scoring rubric and hard-cap mechanism.** Jankurai computes an unweighted posture `raw_score` by summing ten weighted structural dimensions totaling 100 points (Table F-2), then applies non-compensable hard caps: `score = min(raw_score, active_caps)`. Representative hard-cap ceilings clamp the final score regardless of clean style elsewhere: `60` for secret-like content (`HLT-010`) or missing security lanes on high-risk repositories; `64` for future-hostile or dead language in product runtime code (`HLT-001`); `65` for overbroad agent agency (`HLT-012`) or missing deterministic fast lanes; `66` for direct database access from the wrong layer (`HLT-006`); `68` for vibe placeholders or web-security violations (`HLT-039`); `70` for missing one-command validation, fallback soup, severe duplication (`HLT-043`), or destructive migration risk (`HLT-021`); `76` for false-green test risk (`HLT-008`) or generated-zone mutation (`HLT-002`); `78` for prompt-injection risk (`HLT-011`), authorization or input boundary gaps (`HLT-022`, `HLT-023`), or missing CI secret scanning; `80` for untested contract drift (`HLT-007`) or release-readiness gaps (`HLT-025`); and `82` for missing CI audit lanes or cost-budget gaps (`HLT-026`). Any triggered hard cap below `80` fails pull-request gating directly alongside the default posture pass floor of `85`, preserving Chapter 6's rule that score is posture while the closed five-value merge witness (`pass`, `review`, `block`, `ratchet_fail`, `release_fail`) is the decision. Experimental rules `HLT-044` through `HLT-048` stay advisory and off the hard-cap path until promoted.

Table: Table F-2. Jankurai 10-dimension 100-point scoring weights (cross-referenced with Chapter 6, Section 6.8).

| Scoring Dimension | Weight | Core Structural Evidence Audited |
| ----------------------------------- | ----------: | --------------------------------------------------------- |
| Ownership and navigation surface | 14 | Concise root `AGENTS.md`, owner map, test map, local routing |
| Contract and boundary integrity | 14 | Generated clients, API drift checks, strict typed boundaries |
| Proof lanes and test routing | 14 | One-command validation, fast lane, CI audit, property/e2e tests |
| Security and supply-chain posture | 14 | Lockfiles, secret scanning, dependency review, SBOM, CI lint |
| Code shape and semantic surface | 12 | Bounded file and function sizes, low duplication, no stubs |
| Data truth and workflow safety | 8 | Migrations, schema constraints, isolated database adapters |
| Observability and repair evidence | 8 | Structured diagnostics, correlation IDs, typed exceptions |
| Context economy and agent instructions | 8 | Short routed docs, generated zones, low-noise token footprint |
| Python containment and polyglot hygiene | 4 | Reference-profile runtime discipline and dated ML exceptions |
| Build speed signals | 4 | Fast local checks, build caching, targeted locked commands |
| **Total** | **100** | **Clamped downward by any active hard-cap ceiling** |

## F.2 Complete Plan-Lint and Baseline Preflight Catalog {#app-f-2}

Before spending worker tokens on a decomposed workplan, static plan linting enforces structural graph invariants with zero filesystem or network side effects (Chapter 8, Section 8.7). Rules `PL001` through `PL011` are hard errors that block execution admission; rules `PL012` and `PL013` emit non-blocking advisories. The companion implementation in `companion/w17-lab/tools/plan_lint.py` enforces all 13 rules directly and runs locally via `(cd companion/w17-lab && make lint-plan)`. Table F-3 records every static lint predicate and action, and Table F-4 records the four detached-worktree baseline preflight checks (`PB001` through `PB004`) executed once static lint clears.

Table: Table F-3. Complete static plan-lint catalog (PL001 through PL013) matching companion/w17-lab/tools/plan_lint.py.

| Rule ID | Check Predicate | Fail-Closed Action |
| ----------- | ----------------------------------------------------------------- | --------------------------------------- |
| `PL001` | Valid YAML root mapping (`workplan_id`, `contract_id`, `leaves`), unique non-empty leaf IDs, required leaf fields (`name`, `owner`, `outcome`, `owned_write_paths`, `tier`), list-typed `depends_on` | Reject admission (`error`, exit `1`) |
| `PL002` | Every `depends_on` edge references an existing leaf ID (no self-dependencies) and Kahn topological sort detects zero cycles | Reject admission (`error`, exit `1`) |
| `PL003` | Disjoint `owned_write_paths` across leaves (no identical or prefix-overlapping paths shared between leaves) | Reject admission (`error`, exit `1`) |
| `PL004` | No leaf claims protected prefixes (`deploy/`, `prod/`, `production/`, `infra/deploy/`, `tests/sealed/`, `contracts/`, `oracle/`, `.github/workflows/`, plan `forbidden_paths`) or traversal outside repository root | Reject admission (`error`, exit `1`) |
| `PL005` | Every leaf declares a non-empty, validly quoted `acceptance_check` invoking an allowed binary (blocking `rm`, `sudo`, `curl`, `wget`, `kubectl`, `terraform`, `helm`, `deploy`, `ssh`, `scp`, `chmod`, `chown`) | Reject admission (`error`, exit `1`) |
| `PL006` | Multi-leaf plans declare exactly one integration leaf (`is_integration: true`) whose transitive ancestors cover every upstream leaf | Reject admission (`error`, exit `1`) |
| `PL007` | Workplan `contract_id` matches parent contract; every leaf carries a non-empty `contract_quote` and valid `contract_groups` covering all required contract groups | Reject admission (`error`, exit `1`) |
| `PL008` | Top-level `open_blockers` field is explicitly present and empty (`[]`) | Reject admission (`error`, exit `1`) |
| `PL009` | Every leaf acceptance check declares `on_base: fail` to require baseline failure discrimination | Reject admission (`error`, exit `1`) |
| `PL010` | Positive `budget_cap.max_tokens` declared; total leaves `<= 64`; per-leaf `context_token_cap` in `1..2,500`; per-leaf `owned_write_paths` count `<= 12` | Reject admission (`error`, exit `1`) |
| `PL011` | Leaf tier is in `{small, mid, frontier, custom}`; any non-`small` starting tier carries a written `tier_rationale` (`>= 10` characters) | Reject admission (`error`, exit `1`) |
| `PL012` | Leaf starts at `frontier`, sets `context_token_cap` in `2,001..2,500`, or owns `8..12` write paths | Emit advisory (`warning`, non-blocking) |
| `PL013` | Leaf `outcome` text contains semicolon or compound multi-outcome action clauses | Emit advisory (`warning`, non-blocking) |

Table: Table F-4. Baseline preflight rules (PB001 through PB004) run in a detached worktree after static lint passes.

| Rule ID | Check Predicate | Fail-Closed Action |
| ----------- | ----------------------------------------------------------------- | --------------------------------------- |
| `PB001` | Root feature or bugfix tasks execute their acceptance check on baseline commit and fail as declared | Reject admission (non-discriminating check) |
| `PB002` | Refactor, docs, chore, or explicit `on_base: Pass` checks execute on baseline commit and pass | Reject admission (broken baseline tree) |
| `PB003` | Preflight encounters infrastructure error (missing binary exit `127`, timeout, runner fault) | Abort admission (`infra` failure) |
| `PB004` | Baseline check duration exceeds one quarter (`25%`) of the leaf worker deadline | Emit timing advisory (`warning`) |

## F.3 Portable Harness Seeded Fault Conformance Suite {#app-f-3}

Calibrating a verification gate requires exercising real failure paths offline over real Git worktrees, real SQLite constraints, and a deterministic clock before risking live provider tokens (Chapter 11, Section 11.7). Table F-5 lists all 11 Admiralty core harness invariants (`I1` through `I11`). Table F-6 maps all 8 seeded-fault scenarios (`F1_check_failure_rejected` through `F8_pool_backoff_and_recovery`) from manifest `admiralty-harness-seeded-v1` directly to our runnable portable conformance suite in `companion/w17-lab/tests/test_fault_conformance_f1_f8.py`.

Table: Table F-5. Complete harness invariant catalog (I1 through I11).

| ID | Invariant Name | Enforced Guarantee | Primary Check |
| -------- | ------------------------------ | ------------------------------------------------------------- | ---------------------------- |
| `I1` | Single active writer per task | SQLite partial unique index blocks concurrent active `(order_id, task_id)` rows | `F4` |
| `I2` | Isolated worktrees | Every worker attempt runs in its own Git worktree; main checkout untouched | Worktree runner (`F1`–`F3`, `F5`) |
| `I3` | Deterministic plan linting | Plans pass static DAG, disjoint-path, and allowlist lint (`PL001`–`PL013`) before launch | `make lint-plan` (Section F.2) |
| `I4` | Independent clean verification | Candidates verify in a clean detached copy; failing or tree-mutating checks never advance integration ref | `F1`, `F3` |
| `I5` | Strict path scope | Workers modify only `owned_paths` and never `protected_paths`, `forbidden_paths`, or symlink escapes | `F2` |
| `I6` | Explicit execution profile | Autonomous execution stays opt-in via `--harness-config`; legacy APIs keep `native_execution_qualified: false` | Startup config guard |
| `I7` | Truthful observation | Requested models, costs, and commands are never reported as observed facts | Trace schema & telemetry |
| `I8` | Crash-safe recovery | Startup PID reconciliation recovers dead active runs as `infra` with `coding_attempt_burned = 0`, preserving accepted commits | `F5` |
| `I9` | Bounded pool backoff | Exhausted provider pools back off exponentially and resume cleanly once backoff clock expires | `F8` |
| `I10` | Cross-Captain overlap safety | Concurrent active orders touching overlapping `owned_paths` obey `on_overlap` (`warn`, `serialize`, `ask`) | `F7` |
| `I11` | Zero idle model turns | Quiescent orders and healthy supervisors launch `0` LLM calls and `0` coordinator turns | `F6` |

Table: Table F-6. Portable seeded fault conformance scenarios (F1 through F8) in companion/w17-lab/tests/test_fault_conformance_f1_f8.py.

| Fault ID | Invariant | Seeded Fault and Mechanism | Expected Reject Reason / Outcome |
| ------------------------------------- | --------- | ------------------------------------------------------------ | ------------------------------------------- |
| `F1_check_failure_rejected` | `I4` | Worker writes wrong value (`VALUE = 99`) to owned file; detached check fails | `check_failed`; integration ref unchanged |
| `F2_scope_violation_rejected` | `I5` | Worker mutates unowned file, protected policy file, and outbound symlink escape | `scope_violation` (3 of 3); ref unchanged |
| `F3_tree_mutating_check_rejected` | `I4` | Worker writes valid code (`VALUE = 42`), but verifier dirties clean copy tree | `check_failed` (`tree_mutated_by_check=true`) |
| `F4_two_writer_same_task_prevented` | `I1` | Second concurrent active insert for same `(order_id, task_id)` in SQLite | `null` (SQLite `IntegrityError` blocks insert) |
| `F5_crash_recovery_preserves_work` | `I8` | Child process receives `SIGKILL`; startup PID reconciliation inspects dead PID | `infra` (`coding_attempt_burned=0`); accepted ref intact |
| `F6_idle_zero_launches` | `I11` | `FakeClock` advances 30 one-minute idle ticks (`active_orders=0, pending_events=0`) | `null` (`0` model launches, `0` coordinator turns) |
| `F7_cross_captain_overlap_serialized` | `I10` | Captain B overlaps Captain A's `service/utils/` while Captain C is disjoint | `null` (`serialized_queued`, promoted on A complete) |
| `F8_pool_backoff_and_recovery` | `I9` | Consecutive pool exhaustions trigger bounded backoff (`30s`, `60s`, `120s`, `120s`) | `null` (`pool_backoff_active`, recovers on `FakeClock` expiry) |

Run both the static plan linter and the full portable fault-conformance suite locally from the companion lab directory with zero external API keys:

```bash
(cd companion/w17-lab && make lint-plan)
(cd companion/w17-lab && make conformance)
```

`make conformance` executes nine pytest cases (the eight individual fault drills `F1` through `F8` plus the aggregate conformance summary verifying all 8 faults and all 7 exercised invariants finish in `~2` to `4` seconds under the `5.0 s` offline threshold).
