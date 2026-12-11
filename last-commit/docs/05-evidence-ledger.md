# Evidence ledger (copy)

Source: `tips/07-evidence-ledger.md`, final edition, 10 December 2026. This file started as that source. A row that differs is named in the changelog, and this copy wins. It does not renumber an entry, strengthen a claim, or drop a conflict. A dagger mark still means the entry was carried and not re-read, unless the changelog says that row was re-read.

When this file and a later sentence disagree, this file wins on the fact. A missing experiment is not a result.

---

# The Last Commit: Evidence Ledger

Final edition · 10 December 2026 · repository facts read 6 December; market and model-book sources read 7 December; entries added on 10 December from the newly supplied archive are marked †; every chapter reference renumbered to the final structure (map in section 11)

Every factual claim in the manuscript traces to an entry here. Agents add entries; they do not print facts that have none.

ID prefixes: **R** repository fact at a pinned revision · **A** author input required before print · **X** external source · **S** sourced scene · **G** system gap register (wins, gaps, blocker, how it closes) · **C** conflict between the brief and the sources · **B** ranked engineering blocker · **M** market or model-book source.

Marks: **✓** read or reproduced on 6 December 2026 for this edition · **†** carried from the two earlier packages at the same pinned revision, not re-read for this edition. Re-check every † entry a chapter uses. Section 10 entries were read on the web or measured from the supplied PDF on 7 December 2026.

---

## 1. Sources and what was checked for this edition

All repositories were cloned read-only from GitHub on 6 December 2026. The revisions match the pins in both earlier packages.

| Source | Revision | Last commit | Checked for this edition |
|---|---|---|---|
| `neverhuman/jankurai` (same repository as `jankurai-audit`; the hub) | `b9d5e05d34b8`, auditor 1.7.6 | 2026-10-31 | README ✓ |
| `neverhuman/jankurai-audit-standard` | `c9ad653a1c15`, standard 0.9.0 | 2026-10-29 | `docs/mission.md` excerpts ✓ |
| `neverhuman/jankurai-audit-paper`, `-core` | `ac84c60fa193`, `1d301d234f4f` | | Heads confirmed; contents † |
| `neverhuman/admiralty` | `56e97250b487`, 0.1.0 source preview | 2026-12-01 | README, `data/history/README.md`, both history CSVs (tallied), routing playbook header, project briefs, `release-status.md`, `models.md`, metric dictionary ✓ |
| `neverhuman/jeryu` (same repository as `jeryu-forge`; the portal) | `ddad62bee9e3`, jeryu-v5.0.0-split.0 | 2026-10-30 | README ✓ |
| `neverhuman/jeryu-deploy` | `e86e44fbef08` | 2026-11-03 | `graphql.md`, `release.md`, `merge-queue.md`, `agent-forge.md`, `scorecard.md` excerpts ✓ |
| `neverhuman/jeryu-core` | `8b3a789f41f8` | | Head confirmed; contents † |
| `neverhuman/dope` | `3808969b45fa`, 3.0.0 | 2026-12-02 | README (stored copy of 25 November), `STATUS.md`, `ROADMAP.md`, v4 scoreboard ✓ |
| `neverhuman/jsr` (Isosyll) | `5b69bf1a9250`; models v4.2.0, runtime v5.0.0 | 2026-12-04 | README, v5.0.0 release record ✓ |
| `neverhuman/xsr` | `491381dfeba2`, v1.1.0 | 2026-12-04 | README head ✓ |
| `neverhuman/isr` | `325a57409e15` | 2026-12-06 | README ✓ |
| *Fundamentals of Data Engineering* (supplied PDF, 445 pages) | First edition, 2022 | | Contents and preface ✓ |
| The two earlier writing packages | 6 December 2026 | | All supplied files ✓. The six part files of the 24-chapter edition were not supplied; its Start Here, evidence and writers' room files were. |
| *EurekaZero: Learning the Next Algorithm* (author manuscript, 28 pp) | | | **Not available to this edition.** Facts about it are † from the 24-chapter package. See A-07. |
| `book_2.zip`, supplied 7 December 2026: three further candidate outlines of 22, 28 and 28 chapters with their evidence files, and copies of edition 2.0 | | | Vision, charter and outline files ✓. Chapter cards that one of them refers to were not in the archive. Facts taken from their evidence files are marked †. `Step18_Feature_Engineering.md` is the record of the feature-search campaign (R-OT-06). |
| *Fundamentals of Data Engineering*, restudied 7 December 2026 | Supplied PDF, 446 pages | | Word counts by chapter, preface, chapter anatomy, closers ✓ (M-01) |
| `v2.zip`, supplied 10 December 2026: four further candidate packages of 18, 24, 28 and 30 chapters, and nine speech-engineering proposals | | | Start-here and vision files, and the two "edition 4.0" specifications in the parts cited ✓. Chapter cards were not in the archive. Speech proposals: opening sections ✓. Facts taken from these files are marked †. |

**Before drafting:** pull each repository from its authority, not from GitHub. Jeryu's README states that no mirror push has succeeded on the family's host and that the GitHub copies are stale; the family forge is `git.jeryu.ai`. Update the revisions above and re-check every R entry a chapter uses.

**Sanitize before print.** The repositories contain host names, absolute paths, account names and model names. None appears in running text (format specification, section 8; style guide, section 6.1).

---

## 2. Repository facts

Paths are relative to the repository named. Wording in quotation marks is the project's own.

### Jankurai (the Canon)

| ID | Fact | Path |
|---|---|---|
| R-JK-01 † | Standard 0.9.0, published 12 May 2026. Thesis lines: "No proof, no merge; no receipt, no trust." | standard `docs/agent-native-standard.md`, `docs/mission.md` |
| R-JK-02 † | 48 stable rule IDs, HLT-001 to HLT-048. HLT-044 to 048 are advisory and experimental, off the hard-cap path. | standard §2 |
| R-JK-03 ✓ | "Score is posture. Witness is decision. Conformance is pass/fail." Closed decision enum † : `pass`, `review`, `block`, `ratchet_fail`, `release_fail`. "Proof" means repository-local evidence receipts, not formal proof of full program semantics †. | standard `docs/mission.md` |
| R-JK-04 † | Conformance levels HL0 (unscored) to HL5 (release contract). They measure adoption of the standard, not program reliability or an organization's autonomy. | standard §2 |
| R-JK-05 † | Adoption contract: short root `AGENTS.md` pointer, `agent/owner-map.json`, `agent/test-map.json`, `agent/generated-zones.toml`, `agent/standard-version.toml`, a CI-produced `repo-score.json`, one fast validation command, one full one, audit on every pull request. The forge portal itself carries these files ✓. | standard §2; `jeryu-forge/agent/` |
| R-JK-06 † | Hard size limits in the reference profile, for example: Rust domain file 350 lines, Rust function 70, React component 280, agent instruction file 180 lines. | standard §4 |
| R-JK-07 † | Agent-friendly exception contract: every error crossing a boundary carries name, purpose, reason code, message, ordered common fixes, docs link, owner, retryable, severity, correlation ID, source, contract version. | standard §12 |
| R-JK-08 ✓ | The Rust, TypeScript/React/Vite, PostgreSQL, exception-only-Python layout "is a reference profile... it is not Jankurai Core"; other stacks can have profiles. | standard `docs/mission.md` |
| R-JK-09 † | Field scan, 6 May 2026: auditor 0.8.8 scanned 30 public repositories; scores min 14, max 47, average 33.0; 20,024 findings. Framed as posture evidence, not certification. | paper `paper/jankurai.md` |
| R-JK-10 † | Stack rubric scores: Rust+TS+PostgreSQL 94, Go 90, .NET 89, TS with Rust/Go cells 88, JVM 87. "The scores are synthesis scores, not laboratory measurements." | paper `sections/03_rubric_and_rankings.md` |
| R-JK-11 ✓ | The auditor "reads the code and its configuration without running anything". Gate default: score at or above 85 and no new serious findings; some patterns cap the score. Hub self-score 91/100 at a stated revision. "Jankurai does not test a running application, and it does not check cloud accounts or permissions." | hub `README.md` |
| R-JK-12 ✓ | Conformance lane: 10 fixture directories and 12 historical expected files. A list of "gaps to keep visible" follows it. | standard `docs/mission.md` |
| R-JK-13 † | Operating loop: intent → kickoff → bounded authority → proof lanes → evidence → repair or exception expiry → reusable primitives. Adoption: no-write first, advisory by default, ratchet after baseline. | standard `docs/moonshot.md` |
| R-JK-14 ✓ | The hub assembles 14 component repositories. The hosted forge is the authority; GitHub is a publishing mirror. Releases are key-signed from v1.7.2. Linux x86-64 binaries only. | hub `README.md` |
| R-JK-15 † | "The scarce resource is rejection." Languages described as bottleneck compression. The sentence is in the repository's legacy planning companion. The published paper's TeX counterpart does not carry it. | paper `sections/01_language_history.md` |
| R-JK-16 † | Vibe-coding failure catalog: about forty named failures with hard rules. | standard §14 |
| R-JK-17 † | Token minimization: root instruction files are short pointers; owner and test maps replace prose path descriptions. | standard §16 |

### Admiralty (the harness and the fleet)

| ID | Fact | Path |
|---|---|---|
| R-AD-01 ✓ | "A local-first fleet console and durable coordination toolkit for engineering work." Owner → Admiral → Commodores → task workers. Rust HTTP service, SQLite event store, React/TypeScript/Vite console. Source preview 0.1.0. MIT. No published, qualified binary release yet. | `README.md` |
| R-AD-02 ✓ | "Task recording, routing proposals, a successful process or a green subset of checks does not establish executed or accepted work." | `README.md` |
| R-AD-03 † | Opt-in harness, `trusted_local` profile: one isolated Git worktree per task, commit trailers `Agent-Task` / `Agent-Model` / `Agent-Session`, a clean detached verification lane, a serialized merge train, adapters for several provider CLIs and a fake agent, scoped per-run worker tools revoked on exit. | `docs/operators/harness.md` |
| R-AD-04 † | Deterministic plan lint PL001–PL015 before execution: DAG validation; disjoint owned paths for parallel tasks; protected paths; check-program allow and deny lists; outcome coverage with verbatim source quotes; blocking open questions; features and bugfixes must own a test path and declare a base-failing check; context capsule budget; owned-path cap. Baseline preflight PB001–PB004. | `docs/operators/release-status.md`, crates |
| R-AD-05 † | Offline seeded-fault suite F1–F8 against named invariants (failed check never accepted; scope violation rejected; tree-mutating check rejected; two-writer prevention; crash recovery without burning attempts; 30 idle minutes produce zero model launches; overlap serialized; pool backoff), using real Git and SQLite paths and a fake provider. The 12-order comparative benchmark (single agent versus harness at concurrency 1, 3, 8, hidden final checks) is opt-in. The release notes list live-provider runs as still to implement, and the pin holds no benchmark result file. | `benchmarks/seeded/manifest.json`, `docs/operators/harness.md` |
| R-AD-06 ✓ | Model routing playbook, issued the evening of 17 October 2026: replaces a default of the strong tier at extra-high effort on every lane with "start each task on the cheapest model that can pass its success criteria, and move up only on objective failure." Ladder T0–T4; rubric simple, medium, hard †; escalate one tier on objective failure †; written justification for the top tier †; "Never escalate to get around a gate." † | `captains/MODEL_ROUTING_PLAYBOOK.md` |
| R-AD-07 ✓ | Metric dictionary: `luna_fp_rate` is "First judged event per task/project, pass share (%)" from a "Self-reported selected ledger cohort"; early values "are not comparable". "Do not present as independently verified acceptance." The same file describes the usage ledger as holding 503 records; the committed CSV at this revision holds 1,126 rows. | `docs/architecture/legacy-metric-dictionary.md` |
| R-AD-08 ✓ | Own-model tier: the example registry "starts with Ornith at tier 0, then Luna at tier 1. These are example data"; "Tier order expresses policy, not a measured price". | `docs/operators/models.md` |
| R-AD-09 † | Own-model qualification, 18 October 2026. First attempt: helper exited 0 after 97.565 s; independent verification exited 1; the implementation was still the stub; recorded as "a blocked checkout/tool workflow, not successful coding or proof that the model cannot solve the task." After a baseline commit, visible tests and a README contract: 30.039 s, all eight oracle methods and 80 seeded cases passed. "This qualifies one trusted-local coding loop for this installed tuple, not native fleet execution." | `docs/operators/opencode-ssh.md` |
| R-AD-10 ✓ | "General managed coding execution and the full native major release are still under qualification." "Production startup currently leaves general native execution unqualified." Open gates: production model admission, settlement, restart recovery, distribution, the isolated container runner and remote fleet (Phase 3). | `README.md`, `docs/operators/release-status.md` |
| R-AD-11 † | Attention governor defaults per 60 logical ticks: worker 12 ordinary wakes, Commodore-level 4, Admiral-level 2; delivery bodies capped at 8 KiB; "policy examples, not measured optimal settings." | `docs/architecture/context-governor.md` |
| R-AD-12 † | Economics component: fixed assignment cohorts; unknown amounts are never zero; `savings_claim` is always false; "Even a comparable pair is not a causal experiment." | `docs/architecture/economics.md` |
| R-AD-13 ✓ | "The repository has no Python"; completed migration to Rust. | `README.md`, `PY_TO_RUST_PLAN.md` |
| R-AD-14 † | Standing orders to fleet leads: validate every done item with real evidence; "Never invent hashes, never loosen a criterion's wording to make it pass, never relax gates or thresholds"; one writer per worktree. | `captains/captain_jarambit_BRIEF.md` |
| R-AD-15 † | Workplan import preview: bounded to 1 MiB and 1,000 tasks; rejects duplicate IDs and dependency cycles; deterministic order; content digests. "A preview is not an import transaction." | `docs/operators/workplan-import.md` |
| R-AD-16 † | Handoff and logging rules: per-lane changelog, per-task handoff note with last failing command and output tail, one model-usage line per attempt, "Escalated models read first." | playbook §4 |
| **R-AD-17 ✓** | **The dashboard snapshot.** `luna_fp_rate` reads 96.8 in the last exported snapshot, 2026-10-18T17:21:45Z. The export holds 350 snapshots from 04:17Z to 17:21Z that day. Values before about 05:00Z are "artificially low, around 11% instead of ~90%+" because the collector then counted a task's first event including `started`. | `data/history/timeseries/history.csv`, `data/history/README.md` |
| **R-AD-18 ✓** | **The ledger tally, reproduced for this edition** from the public export (1,126 event rows, 02:50Z to 17:22Z on 18 October 2026, five projects and one lead's own label). 351 tasks with an ID have a judged event (pass, fail, loop, timeout or escalated). **223 were first judged on the cheapest hosted tier (the model the fleet logs call Luna): 216 pass, 5 fail, 2 escalated (96.9%).** Five of those seven later passed on the same tier; two have no recorded pass. 78 tasks were first judged on the mid tier (77 pass) and 50 on other providers' models (48 pass). So tasks first judged on the cheapest tier are 63.5% of judged tasks. Dropping events before 05:00Z and then taking first judgments gives 149 first judged on the cheapest tier, 145 pass (97.3%). The other reading, whole-day first judgments at or after 05:00Z, is 144 of 148 and is not the figure used here. By project (pass/total): 61/61, 47/47, 39/41, 33/36, 35/36. A further pair, 1 of 2, is a fleet lead's own label, not a sixth project. Those 223 are task labels as the leads wrote them. 31 of the labels group more than one work item, and all 31 passed. The other 192 passed 185 times. 247 labels were first routed to the cheapest tier. 223 were first judged there, and 24 were never judged in the export. None of those 247 was first judged on another tier. Sorting the other way does not move 216 of 223. Two tied cheapest-tier rows at one timestamp can be read as 5 fail and 2 escalated, or as 7 fail and 0 escalated. This tally keeps file order. Difficulty labels on those 223: simple 31, medium 49, hard 4, other 10, none 129. **Token counts are present on 4 of 683 cheapest-tier event rows** (8 of 1,126 overall). One of those four fields is a literal zero, so three rows carry a non-zero count. 327 rows have no task ID and 306 have no outcome. A second analyst should reproduce this tally (B-02). | `data/history/ledger/model_usage.csv` |
| **R-AD-24 ✓** | Interval for the same count, computed for this edition: 216 of 223 is 96.86%, with a 95% Wilson interval of 93.7% to 98.5%. Dropping events before 05:00Z and then taking first judgments gives 145 of 149 (97.3%). The other reading is 144 of 148 and is not the figure used here. The interval treats the labels as independent and describes sampling error only. | computed from R-AD-18 |
| R-AD-19 ✓ | Published Codex credit rates used for routing, in credits per 1M tokens at Standard speed. The output column is cheapest tier 12.5; mid tier 250 (20x); top tier 1,250 (100x). "OpenAI doesn't publish exact per-model Pro-quota ratios. These credit rates are the proxy, and they're good enough to route by." | playbook §0 |
| R-AD-20 ✓ | The routing default changed at about 03:43Z on 18 October 2026. The dashboard's cost index is defined against an all-cheapest-tier baseline (1.0 = everything on the cheapest tier; the mid tier alone would be 20). Token yield "is an estimate" covering one host, with attribution coverage of about 57–59%. | `data/history/README.md` |
| R-AD-21 ✓ | Owner order, 21 October 2026: one project runs on a single provider, and a guard process terminates any other provider's agent working in that project's checkout and logs it. Merge policy of the same date removes mandatory second-reviewer approval: "never manufacture approval or switch identities to simulate it." | playbook header |
| R-AD-23 ✓ | The README's documentation index describes deployment "with versions, systemd units, readiness and rollback", a "readiness-gated rollout and automatic rollback" for a new or migrated host, and backup and restore rehearsals. These are documented procedures; no operator receipt of a production rollback was read for this edition. | `README.md` |
| R-AD-22 ✓ | Release status: the harness is "implemented and verified offline"; Phase 3 lists the isolated container runner, remote fleet execution and "opt-in live-provider runs of the 12-order comparative benchmark" as still to implement and qualify. "Provider identity remains unknown unless independently observed; requested names are not observations." | `docs/operators/release-status.md` |

### Jeryu (the forge)

| ID | Fact | Path |
|---|---|---|
| R-JY-01 ✓ | "A 100% Rust, local-first GitHub replacement built for AI agents." It "speaks GitHub's REST dialect (the real `gh` CLI works against it) and runs your CI on your own hardware." Apache-2.0. | portal `README.md` |
| R-JY-02 ✓ | Problem and answer table: forge as origin; gated merge at the exact head on a dedicated gate host; merge queue; one governed auditor identity; agents as accounts with scoped tokens and one MCP endpoint; pipeline event log feeding Flow, Yield and Scorecard; volume never shown without a quality guardrail. "The useful measure is verified changes that reach production per unit of time, not agents running or lines written." | portal `README.md` |
| R-JY-03 ✓ | Two routes to the same gate: a fleet pulling from a queue, and a person driving their own agent. "What stays with people by design: deciding what to build, approving a release, and activating a deployment." | portal `README.md` |
| R-JY-04 ✓ | "GitHub mirroring (not yet working)": "On the family's own host no mirror push has succeeded yet, so the `github.com/neverhuman/*` copies are stale." | portal `README.md` |
| R-JY-05 ✓ | GraphQL: "a small read-only subset of GitHub's GraphQL API plus the exact draft command adapter"; anything else is refused with a 501 that names the REST route. The supported set is published at `GET /api/v1/capabilities`. | deploy `docs/graphql.md` |
| R-JY-06 ✓ | Merge queue document: "Status: design, for review before implementation (2026-09-18)." Problem statement: every merge turned every other open pull request into a rebase, a fresh exact-head gate and another review pass; on that day "Nobody wrote new code in those cycles". A later section is headed "Proposal: enqueue on approval (not implemented, needs a decision)". | deploy `docs/merge-queue.md` |
| R-JY-07 ✓ | Scorecard: a successful change reached production, was not reverted or reworked in the following 14 days and has no incident traced to it; the observation is pending until the 14 days have elapsed and incident attribution for that period is available. A zero denominator, insufficient source coverage, or a missing required source "yields `unknown` with a reason, not zero." Percentiles are median and p85, "never mean". Defined terms: false done, escaped defect, review catch. Several tiles depend on sources the file marks New, calls a new source, or calls not currently durable †. | deploy `docs/scorecard.md` |
| R-JY-08 † | Workcell: folder-jailed editing with Landlock, seccomp-bpf, `no_new_privs` and cgroups v2; no Docker and no sudo; agent jobs fail closed; work leaves the cell only as a pull request. A later read of the same file reports that managed execution requires a verified Firecracker runner, that native, Docker, or auto selectors return `host_launch_denied`, and that earlier execution stays suspended until reviewed dispatch is connected. The jail above is the design in the body, not that admission path. | deploy `docs/workcell.md` |
| R-JY-09 ✓ | "Agent forge identity, phase 0": coding-agent sessions and an agent named Jarvi share one dedicated service account with one token. "Agents never submit approvals or switch identity to approve." The organization-owned bot model is the stated target †. | deploy `docs/agent-forge.md` |
| R-JY-10 † | 19 architecture decision records with a tested format. | deploy `docs/adr/` |
| R-JY-11 ✓ | Split family of 11 repositories. One of them, `jeryu-web`, is a "Vite/React/TypeScript app". | portal `README.md` |
| R-JY-12 ✓ | CI invokes only a receipt-verified, centrally pinned auditor identity. Migration tooling moves webhook and app metadata, not live secrets †. | portal `README.md` |
| **R-JY-13 ✓** | **Hosted releases are not implemented.** "Jeryu does not yet store hosted release resources or uploaded release assets." `POST /repos/{owner}/{repo}/releases` "returns `501 Not Implemented`". Durable release resources "remain in the parity program." | deploy `docs/release.md` |
| R-JY-14 ✓ | The real-client fixture names `gh` 2.45.0. Three GraphQL mutations (create pull request, merge pull request, add comment) are listed with the REST routes that replace them. | deploy `docs/graphql.md` |
| R-JY-15 † | Git tests assert merge behavior under fast-forward, conflict and linear-history requirements. A host runbook covers stage, switch, snapshot and rollback. | core `crates/jeryu-gitd/tests/merge.rs`; deploy `scripts/release/README.md` |
| R-JY-16 ✓ | The installer installs only a release it can verify: checksums, a cosign signature against one exact signer identity on the release tag. Release source and signer identity are site values with no default. | portal `README.md` |

### DOPE (data compilation)

| ID | Fact | Path |
|---|---|---|
| R-DP-01 ✓ | "Downstream Objective-Preserving Encoding": fits a small program to a table with a declared target and generates synthetic training rows from fitted summaries and schema. Artifact cap 2,048 bytes. Signed v3.0.0, Linux x86-64. MIT. | `README.md` |
| R-DP-02 ✓ | Development report splits, 4x sampling: DOPE 87.9 at a median 1,787 bytes; ARF 77.2; Gaussian copula 40.2; TVAE −3.9; CTGAN −69.2. References: a copy of the real training rows 96.1; bootstrap 91.2; independent marginals −22.2; label shuffle −16.4. A score of 100 "matches a second real training sample." The third-party generators ran at library defaults with no byte cap. | `README.md` |
| R-DP-03 ✓ | Paired difference against ARF: "+10.8 points (95% CI -3.5 to +29.5; interval includes zero)." No formal differential privacy mechanism; not de-identification †. | `README.md` |
| R-DP-04 † | Workflow: compile inside; review the small artifact; vendors sample and train outside; score returned models inside on real held-out rows. | `docs/briefs/ceo-brief.md` |
| R-DP-05 ✓ | Roadmap gaps: neural tier landed within noise of the analytic tier (−0.37, 95% CI −2.71 to +1.72); ARF scores higher on regression (92.9 versus 86.3) and on a held-out MLP auditor; boosted-tree discriminator AUC 0.967, "so synthetic rows remain easy to distinguish from real rows"; formal differential privacy and a sealed confirmation panel are future work. | `ROADMAP.md` |
| R-DP-06 † | Evidence invariants: fit-only by construction; support floor of 10 rows; no raw-value echo. | `ROADMAP.md` |
| **R-DP-07 ✓** | `STATUS.md` labels every listed DOPE, baseline, and control result (29 of 33 rows) `selection_exposed_validation` and "historical evidence; TDL unqualified". The other four rows are historical nulls, drafts, or an unrun entry. | `STATUS.md` |
| **R-DP-08 ✓** | v4 scoreboard: of six displayed panels, two development panels read PROMOTE under the scoreboard's own rule and four read HOLD; the official actuarial split "was already exposed, so it is a diagnostic only". The 24-chapter package reports that none met the stricter frozen v4 bar †. | `bench/real-world/results/scoreboard/v4.0.0/README.md` |
| R-DP-09 † | v4.0.1 ships learned encoder weights with gains of 0.5 to 3.4 transfer-score points on six development panels; the project's overall scientific status remains HOLD under its frozen v4 pre-registration bar. | supplied specification of 9 December |

### The speech spine: JSR (Isosyll), XSR, ISR

| ID | Fact | Path |
|---|---|---|
| **R-VX-01 ✓** | Isosyll live mode on one pinned Zen 2 core: 31.5× real time, 0.331 J per audio-second, 160 ms chunks, 60 MB INT8, 328 MB RAM. "2.2× the paired throughput of Zipformer INT8 at 57% of its energy per audio-second (paired R8 full-panel blocks)." Energy is "idle-subtracted core J per audio-second (CPU-domain registers only, not wall power)". | jsr `README.md` |
| **R-VX-02 ✓** | Accuracy beside it. Live: 5.08% panel WER, 3.08% dev-clean, against Zipformer INT8 5.25% and 3.03%. On unselected data, live versus Zipformer: "+0.09 [−0.12, +0.30] pp, inconclusive." Final pass: 14.8× real time, 0.721 J per audio-second, 2.63% dev-clean against 3.03%; −0.93 [−1.23, −0.66] pp against Zipformer on unselected data. The final pass therefore uses more energy per audio-second than the Zipformer row (0.593). | jsr `README.md` |
| **R-VX-03 ✓** | Comparator table of 12 timed public CPU recognizers on the same core, with footnotes for a 73-clip timing subset and shared-host interim rows. Examples: Zipformer INT8 0.593 J/audio-s at 14.0×; Moonshine Tiny Streaming 1.096 at 8.2×; Whisper.cpp Tiny 10.216 at 0.9×. | jsr `README.md` |
| **R-VX-04 ✓** | v5.0.0, 30 November 2026, speech-gated sleep on an Apple M4 Max, five counterbalanced pairs per condition, process CPU energy: silence −60.0%; sparse speech −31.9%; dense continuous speech +5.85%, "explicitly disclosed". "Descriptive 5-pair medians, no whole-machine or statistical-significance claim". Added wake latency p95 23.4 ms. A ten-burst acoustic playback witness "remains under investigation... and is not claimed as a soak pass." | jsr `docs/ultra/releases/v5.0.0.md` |
| **R-VX-05 ✓** | Engine: pure Rust, bit-exact, no external runtime; identical transcripts across 18 cross-ISA witness runs; every README number is generated from pinned evidence rows. Apache-2.0. "We are not reporting personal-adaptation results here". | jsr `README.md` |
| **R-VX-06 ✓** | XSR v1.1.0, a pure-Rust INT8 streaming synthesizer: on one Apple M4 Max core 77.4× real time, 2.80 ms compute time to first buffer, 82.9 ms "True Audible TTFA", 81.1 MB peak RAM, 2.48% WER as judged by a neutral recognizer (interval 1.68–3.43). On one Zen 2 core: 29.4×, 7.03 ms, 87.0 ms. The README reports signal metrics and recognizer-judged intelligibility. It reports no human listening panel. | xsr `README.md` |
| **R-VX-07 ✓** | ISR: a full-duplex Rust and TypeScript voice runtime pinning JSR v5.2.0 and XSR v1.1.0. Floor control: dynamic end-of-turn hangover of 160–900 ms, a 300 ms merge window, backchannel tolerance, echo cancellation and two-stage barge-in. **The Tape:** a single-writer, hash-chained log with six lanes (heard, known, thought, did, said, meta) that records spoken and unspoken text on an interrupt, with a private mode and retroactive redaction. An MCP hub with a policy gate. A critic and a fine-tuning stack with sealed splits by hash of conversation ID, registered gates and adapter promotion and rollback. Local by default; cloud use requires an explicit setting. | isr `README.md` |
| R-VX-08 † | ISR's end-to-end benchmark computes a software audible-onset milestone; its interruption fixture simulates echo. Room playback through a loudspeaker and microphone is not yet tested. | isr `crates/isr-cli/src/bench_e2e.rs`, `bench_interrupt.rs` |
| R-VX-09 † | JSR details from a supplied file: results bit-exact across 18 cross-architecture runs; a 60 MB INT8 model; 328 MB RAM; in the same harness the nearest streaming baseline used 0.593 J per audio-second and a small general-purpose recognizer 10.216 J; p95 wake from speech-gated sleep 23.4 ms. | supplied specification of 9 December |
| R-VX-10 † | XSR later versions: v4.0.0 at 48 kHz reports a predicted quality score of 4.14 to 4.15 and whole-sequence text accuracy on 863 of 1,099 items; a v5.0.0 head reports 72.0 times real time and 9.78 ms compute time to first audio on a workstation chip. No listening panel. Do not mix versions in one sentence. | supplied specification of 9 December |
| R-VX-11 † | JSR's live mode was released by owner override after missing gates the project had registered in advance. | supplied specification of 9 December |
| R-VX-12 † | Next-version proposals for the recognizer: five documents dated 9 December 2026, written from a source export without weights, receipts or audio. Each states that nothing in it has been run. Shared diagnosis, which the proposals quote from project records: on one desktop core, one 160 ms step reads all 55.2 MB of INT8 weights, and the time spent computing (3.77 ms) and the time spent fetching weights from memory (4.03 ms) are within 7% of each other. Proposed responses: 4-bit weights that stay in cache, fewer frames passed up the encoder, audio features that control what is computed, and phonetic outputs beside text. | supplied proposals; opening sections read as documents ✓; figures not re-verified |

### Invention work and other observations

| ID | Fact | Path |
|---|---|---|
| R-OT-01 ✓ | Jarvi shares the forge service account with coding-agent sessions. The file does not say what Jarvi is. | jeryu-deploy `docs/agent-forge.md` |
| R-OT-02 ✓ | Jarambit: the goal is the strongest evolved knife design that passes 16 engineering gates plus 10 hard gates through a fully automated, reproducible evolution pipeline. A historical snapshot records a wave that qualified 0 of 4 with no certified design at that time; the brief says the snapshot "is not a live merge-readiness assertion". | admiralty `captains/captain_jarambit_BRIEF.md` |
| R-OT-03 ✓ | The 2026 fleet briefs name four projects with work plans: Joil (160 tasks), DOPE (65), JopeDime self-play (66) and Jarambit. | admiralty `captains/` |
| R-OT-04 † | Evolved hand-tool design (Jarambit v6.1.2), as summarized in a supplied file: 247 warm-started islands for 20 rounds, 296,400 evaluations; the pooled best score rose from 63.4 to 75.5 against 59.6 for a fresh start; the design of record scores 74.40 at 88.4 g with a minimum load margin of 1.094 and one geometric overrun handled by a continuous penalty; an earlier wave qualified none of four candidates (R-OT-02). **Computational only: not printed, not tested.** | supplied specification of 9 December; project records not re-read |
| R-OT-05 † | Fluid-screen campaign (Joil): one search lane beat equal-budget random search on 8 of 8 seeds (sign test p = 0.0039, one-sided, recomputed ✓; two-sided p = 0.0078); the repaired original lane did not beat random. **Screen results only; nothing tested in water.** An automated audit of claims is part of the record. | supplied specification of 9 December |
| R-OT-06 † | Feature-search campaign (Step18): 356 candidate formulas on a synthetic file; test ROC-AUC intervals cross zero; two validation reversals; decision: keep the original baseline. The campaign's own file was supplied on 7 December and read then; it reports a negative result. Needs permission and an ethics check before print (A-21). | `Step18_Feature_Engineering.md` ✓ as a document; figures not recomputed |
| R-OT-07 † | EEG classification study from the author's group (the public study at X-25): a gradient-boosted baseline at 0.9008; an automated ensemble about 6.3% better; an evolved pipeline about 7.0% better; an adaptive fusion rule that weights two classifiers by their uncertainty on each sample. The published snippet differs from the full method. Metric and units to be confirmed from the primary. | supplied specification of 9 December |
| R-OT-08 † | Same manuscript as R-EZ-03. The supplied file adds that the ensemble baseline has 473 canonical recipes and that a bounded probe ranked 7 of 98. | supplied specification of 9 December; manuscript not seen |
| R-EZ-01 † | The author manuscript *EurekaZero: Learning the Next Algorithm* reports that a warm ten-task source-selection pilot returned fitted Rust in a median 13.26 ms before compilation, across ten synthetic regression tasks, and presents numerical model evaluation as a separate track. The manuscript itself leaves open the joint claim that one committed first program is clean, novel against an explicit inventory, and useful on held-out tasks. Its code link was unavailable to the earlier reviewer. | author manuscript, pp. 1–4 |
| R-EZ-02 † | The same manuscript, as summarized in a supplied evidence file: ten successful builds of the returned source; a median optimized compile of 0.394 s; the utility pilot and the source-generation pilot use different designs, so speed and usefulness are not shown on one artifact. | supplied evidence file; manuscript not seen |
| R-EZ-03 † | A second author manuscript on learned first moves (named InnovationZero and Move42 in the supplied files) reports 353 wins on 1,649 matched tasks against an ensemble of tabular foundation models; a displayed 600-task atlas made of the 353 wins and the 247 closest losses, which is therefore selected by outcome; a sealed first-move challenge result of 1108.8 Elo, rank 14 of 98; 36 generations, 375,522 rows and seven promotions. | supplied evidence file; manuscript not seen |

---

## 3. Author inputs required before print

A chapter can be drafted around these. It cannot be admitted while one it depends on is open.

| ID | Claim in the brief | Status and what the receipt must contain | Chapters |
|---|---|---|---|
| **A-01** | "97% of our coding tasks can be completed with Luna (low token budget)" | **Partly supported.** R-AD-18 supports a scoped sentence (section 9). The larger claim needs: a cohort fixed in advance covering all incoming orders; what "completed" means (first judged pass, eventual pass, or accepted and surviving 14 days); independent re-verification of a sample; the served model; a hard token cap and measured usage per attempt. | 3, 10, 14, 21 |
| **A-02** | ASR model that "uses 50% power"; "the world's most profound" | **Partly supported.** R-VX-01 to R-VX-05 support a scoped, project-reported sentence. "Half the power" needs: named comparator, device boundary (whole device, not CPU registers), speech duty cycle, average watts over equal elapsed time, with accuracy and lag. The superlative is not printable. | 18 |
| **A-03** | Real-time ASR → reasoning → TTS | **Partly supported.** Component numbers exist (R-VX-06, R-VX-07). Needed: an end-to-end waterfall with p50 and p95 per stage, measured acoustically, including interruption and action correctness; the target budget (C-04). | 18 |
| **A-04** | Forge is a "100% parity drop-in replacement", "built in 100% Rust" | **Not supported as worded** (C-01). Needed: a parity matrix by surface and client version generated from the capabilities endpoint; a conformance run; a migration and restore rehearsal; a language census for a stated system boundary. | 5, 12 |
| **A-05** | Fine-tuning 30–100B coding models on the canon is "a huge win" | **Open.** No training run, dataset or evaluation is in the repositories. Needed: base model, data and rights, method, a canon × post-training factorial on hidden task families, baselines, intervals, training cost. | 14 |
| **A-06** | Dynamic IP and the need for it | **Open.** The author's own definition (the bible carries a working one), two or three worked examples, one regeneration drill, counsel review for the US, UK and EU. | 1, 20 |
| **A-07** | New foundation models that go from problem to solution in a single shot | **Open.** A shareable, immutable copy of the EurekaZero manuscript with task manifest and an independent replay; which other models the author means; release status; who measured what. | 17 |
| **A-08** | Production invention cases | **Open.** Deployments with objective, evaluator, search budget, result against the incumbent, and failures. | 16, 17 |
| **A-09** | Jarambit outcome | **Open.** Current status: certified design or not, gates passed, wave history, the pipeline's reproducibility receipt. | 15, 16 |
| **A-10** | Cost by tier | **Open.** Tokens and cost per validated outcome by tier and task class. The public ledger has token counts on 8 of 1,126 rows. | 10, 21 |
| **A-11** | Canon predicts agent success; fewer languages and less human entropy help | **Open.** An experiment relating conformance or specific rules to first-pass rate or cost on matched tasks. | 6 |
| **A-12** | Harness beats a single agent | **Open.** A live run of the 12-order benchmark by arm. | 10 |
| **A-13** | Fleet scale | **Open.** Tokens per day, lanes, hosts, cost; whatever would support "one billion tokens a day". | 10 |
| **A-14** | Scenes and interviews | **Open.** The author's own last commit; the empty repository; ten to fifteen interviews with outside teams. | 1, 21 and throughout |
| **A-15** | DOPE's role in the software factory | **Open.** Intended downstream uses inside the fleet beyond tabular model bake-offs. | 13 |
| **A-16** | How the voice system is named in print | Repositories use JSR (Isosyll), XSR and ISR. Confirm (decision D-04). | 18 |
| **A-17** | Powerful models are needed to break up large workplans | **Open.** Plan quality by planner tier on the same parent orders: integrated outcome, repair cost, blocking questions asked. | 8, 10 |
| **A-18** | Permission and sanitization | Which log excerpts, briefs, model names and project names may be printed. | throughout |
| **A-19** | The diagnosis: models are "trained on the wrong thing" | **Open.** The author reviews the wording of the five mismatches and the three remedies before Chapter 4 is drafted. | 4 |
| **A-20** | Campaign currency | **Open.** The current status of each of the eight campaigns, confirmed on the day of drafting. | 16 |
| **A-21** | The feature-search campaign | **Open.** Permission to print, and an ethics check on the data behind it. | 16 |

---

## 4. External sources

Verified by search on 6 December 2026 where marked ✓. Re-verify at draft time; this field moves monthly.

| ID | Source | Use |
|---|---|---|
| X-01 ✓ | O'Reilly listing, *Agentic Engineering*, Addy Osmani: 350 pages, September 2027. The author's announcement says the final edition arrives in early 2027 and chapters are released progressively. https://www.oreilly.com/library/view/~/0642572392291/ | Positioning; span of supervision |
| X-02 ✓ | TechCrunch, 21 October 2026: Recursive releases Flint, a laptop coding model the company says its Eureka Machine helped build in under four months. https://techcrunch.com/2026/10/21/recursive-launches-flint-a-laptop-coding-model-it-says-was-largely-built-by-AI/ | 14, 15 |
| X-03 ✓ | MindStudio explainer on the Eureka Machine loop; Flint described as 40 billion parameters with about 2.5 billion active. Secondary source; prefer X-16. https://www.mindstudio.ai/blog/recursive-ai-eureka-machine-self-improvement | 15 |
| X-04 ✓ | The Decoder on Flint: the system proposes, builds, tests and plans follow-up experiments; the company acknowledges Flint needs more guidance on complex tasks than large proprietary coding models and recommends breaking bigger tasks down. https://the-decoder.com/recursive-shows-first-result-of-its-ai-driven-research-process-with-flint/ | 8, 14, 15 |
| X-05 ✓ | AI Engineer World's Fair 2026 talk, Richard Socher, "First Steps Toward Automated AI Research"; the abstract distinguishes self-improving research systems from short single-metric optimization runs. https://ai.engineer/talks/first-steps-toward-automated-ai-research | 15 |
| X-06 ✓ | METR, 20 November 2026 capability update: 50% time horizons reported as doubling roughly every 110 days; weaker results on judgment-heavy tasks. Read the primary before quoting. https://metr.org/blog/2026-11-20-q4-2026-capability-update/ ; https://www.technologyreview.com/2026/11/20/1149399/the-most-misunderstood-graph-in-ai-just-got-a-major-update/ | 3, 4, 13, 15 |
| X-07 ✓ | `karpathy/autoresearch`, March 2026: an agent edits one training file, each run has a fixed five-minute wall-clock budget, the data preparation file is not modified, and a short instruction file steers the agent. https://github.com/karpathy/autoresearch | 15 |
| X-08 † | Surveys: arXiv 2605.23204; arXiv 2605.18661 | 15 |
| X-09 † | EurekAgent, arXiv 2606.13662: environment engineering for research agents | 15 |
| X-10 † | "AgentDiscover: Autonomous Discovery with Minimal Search Scaffolding", arXiv 2610.05334 | 15, 17 |
| X-11 † | "Effective Harness Engineering for Algorithm Discovery with Coding Agents", arXiv 2605.15221 | 15 |
| X-12 † | "SWE-Spot: Building Small Repo-Experts with Repository-Centric Learning", arXiv 2601.21649 | 14 |
| X-13 † | "Agentic Reinforcement Learning for Real-World Code Repair", arXiv 2510.22075 | 14 |
| X-14 † | "Training Long-Context, Multi-Turn Software Engineering Agents with Reinforcement Learning", arXiv 2508.03501 | 14 |
| X-15 † | Author biography. https://sites.google.com/jepsontaylor.com/home/bio | Front matter |
| X-16 † | Recursive primary posts: https://recursive.com/updates/first-steps-toward-automated-ai-research ; https://recursive.com/updates/introducing-recursive-flint | 14, 15 |
| X-17 † | AlphaEvolve: DeepMind overview and released code and verification artifacts. https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/ ; https://github.com/google-deepmind/alphaevolve | 15 |
| X-18 † | SWE-agent (arXiv 2405.15793); OpenHands; Gas Town. Comparison harnesses. | 9, 10 |
| X-19 † | MotherNet (ICLR 2025): generates the weights of a child classifier from a new tabular training set in one forward pass. A precedent with a specific output type. | 17 |
| X-20 † | SWE-smith (arXiv 2504.21798): a 32B model trained on synthesized tasks from real repositories, 40.2% pass@1 on SWE-bench Verified as reported. SWE-Gym (arXiv 2412.21139). QLoRA (arXiv 2305.14314). | 14 |
| X-21 † | DORA metrics; SLSA provenance v1.2. | 10, 12, 19, 21 |
| X-22 † | U.S. Copyright Office, AI report Part 2 (copyrightability); USPTO revised inventorship guidance, November 2025; WIPO on trade secrets. `[COUNSEL]` | 19, 20 |
| X-23 † | Incumbent platforms' own agent documentation: GitHub cloud agent; GitLab Duo Agent Platform. | 5, 12 |
| X-24 † | Model cards for experiment arms: a dense 32B coder; a 40B-total mixture-of-experts coder. Re-check terms and hardware. | 14 |
| X-25 † | Public study from the author's group, "Unnatural Selection". https://veox.ai/resources/unnatural-selection. Listed in a supplied evidence file; not read for this edition. | 16, 17 |
| X-26 † | Origin of the term "agentic engineering" in a public post by a well-known researcher, February 2026. `[VERIFY]` primary. | 1 |
| X-27 † | An incumbent platform's agent-related product announcement, June 2026. `[VERIFY]` primary. | 12 |
| X-28 † | An incumbent platform's 2026 annual report, said to show more than 40% of pull requests opened by agents. `[VERIFY]` primary; do not print without it. | 12 |
| X-29 † | Reports in November 2026 of incumbents rebuilding their Git back ends. `[VERIFY]` primaries. | 12 |
| X-30 † | A foundation-hosted effort around a shared agent instruction file. `[VERIFY]` primary. | 5, 6 |

**Carried from blueprint v0.1, not re-verified. Mark `[VERIFY]` until checked:** the ZitPit paper (arXiv 2604.06241); title-overlap findings; the "1,000,000x engineers" quotation; harness-engineering articles; the five-levels article; the AGENTS.md measurement post; CodeEvolve (arXiv 2510.14150); "Agentic Harness Engineering" (arXiv 2604.25850); the cascade-versus-speech-to-speech vendor article; three early-career employment sources; the *Thaler v. Perlmutter* certiorari denial and practitioner guidance on protectability of generated code.

---

## 5. Scene bank

Sourced openings and Failure Files. Sanitize host names, paths, account names and model names.

| ID | Scene | Source | Best home |
|---|---|---|---|
| S-01 | **The night the default changed.** 17 October 2026, late evening: an order goes to every fleet lead. The strong model at extra-high effort on every lane is over. Start cheap; move up only on objective failure; buy more lanes with the same quota. | R-AD-06 | Ch 10 opening |
| S-02 | **Exit 0, verification 1.** A self-hosted model run ends with the helper exited 0 after about 97 seconds. The independent check fails: the file is still the stub. The record calls this a blocked checkout and tool workflow, not proof that the model cannot solve the task. With a baseline commit, visible tests and a contract, the same installed tuple passes all 80 cases in 30 seconds. | R-AD-09 | Ch 9 opening; Ch 2 and Ch 4 in brief; Ch 14 |
| S-03 | **Rebase day.** 18 September 2026: every merge turns every other open pull request into a rebase and a re-gate. Nobody writes new code. | R-JY-06 | Ch 12 opening |
| S-04 | **Thirty repositories, average 33.** An auditor reads thirty public repositories without running them. The best scores 47 out of 100. | R-JK-09 | Ch 6 opening |
| S-05 | **The interval that includes zero.** A project puts its headline number on the front page and, in the same sentence, the fact that its lead over the strongest baseline is not established. | R-DP-03 | Ch 13 Failure File |
| S-06 | **"Not yet working."** A forge's own README lists a headline feature and marks it as not yet working. | R-JY-04 | Ch 3 opening; Ch 12 Failure File |
| S-07 | **The metric with a warning label.** A dashboard metric's own dictionary entry says not to present it as verified acceptance. | R-AD-07 | Ch 10 Failure File; Ch 13 |
| S-08 | **"Never invent hashes."** Standing orders to an AI fleet lead. | R-AD-14 | Ch 11 Failure File; Ch 7 |
| S-09 | **The planner that must not code.** A planning agent that finds itself writing code stops, writes a packet and hands it to a cheap lane. | R-AD-06 † | Ch 8 opening |
| S-10 | **Thirty quiet minutes.** A test that passes only if an idle fleet launches no model at all for thirty simulated minutes. | R-AD-05 | Ch 9 Failure File; Ch 10 |
| S-11 | **Zero of four.** An evolution wave produces four candidates. None qualifies. The gates do not move. | R-OT-02 | Ch 15 opening |
| S-12 | **The evaluator that got gamed.** A research lab's founder is reported to have said the hardest problem was an evaluator that could not be gamed. Secondary source; verify against the talk. | X-03, X-05 | Ch 15 Failure File |
| S-13 | **The top-tier justification.** Before the most expensive model may be launched, a line must be written: why the tier below is insufficient, the attempts so far, the evidence path. | R-AD-06 † | Ch 10; Ch 8 |
| S-14 | **The author's last commit.** | A-14 | Ch 1 opening |
| **S-15** | **The hour the number jumped.** Around 05:00Z on 18 October 2026 the dashboard's first-pass readings before that hour were artificially low, around 11% instead of about 90% or higher, because the collector then counted a task's first event, including started. The file does not say the fleet was unchanged, and it does not say when that counting stopped. | R-AD-17 | Ch 10, "The 97% Question" |
| **S-16** | **216 of 223.** The count behind the headline, by project, with the 128 tasks that were first judged on another tier or provider and the four rows that carry tokens. | R-AD-18 | Ch 10 signature exhibit; Ch 3 |
| **S-17** | **501 Not Implemented.** A forge that speaks an incumbent's dialect answers a release request honestly: not yet. | R-JY-13 | Ch 12 Failure File |
| **S-18** | **"Inconclusive."** A recognizer's README prints its accuracy difference against the nearest baseline with an interval that spans zero and the word inconclusive. | R-VX-02 | Ch 18 Failure File |
| **S-19** | **Dense speech costs more.** A sleep gate saves 60% of energy in silence and costs 5.85% more in dense speech. The release note prints both. | R-VX-04 | Ch 18 Failure File |
| **S-20** | **Not claimed as a soak pass.** A ten-burst playback test goes silent for the last five bursts. The release ships with the test marked under investigation. | R-VX-04 | Ch 18; Ch 9 Failure File (alternative) |
| **S-21** | **The model guard.** An owner makes one project single-provider. The standing order names a guard that is specified to end any other provider's agent found working in that checkout and to log it. Neither the script nor a termination log is in the repository at the pin. | R-AD-21 | Ch 19 opening; Ch 10 |
| **S-22** | **Approval removed, not faked.** An owner removes a mandatory second approval from the merge policy and adds one sentence: never manufacture approval or switch identities to simulate it. | R-AD-21 | Ch 11 opening; Ch 19 |
| **S-23** | **"Break the task up."** The maker of a small local coding model is reported to recommend decomposing larger tasks for it. Reported; verify against the primary post. | X-04, X-16 | Ch 8; Ch 14 |
| **S-24** | **Selection-exposed.** A project's status file labels every one of its own results as selection-exposed validation. | R-DP-07 | Ch 13 opening |
| **S-25** | **Unspoken text.** On a hard interrupt, a voice runtime writes down what it said and what it was about to say. | R-VX-07 | Ch 18 opening |
| **S-26** | **160 tasks, 34 done, one packet accepted.** A fleet lead's brief for a large workplan: about 34 of 160 tasks recorded done, one packet formally accepted, and an audit holding several done items for weak evidence, with one instruction that a task's wording must stay as originally written. | R-OT-03; admiralty `captains/captain_joil_BRIEF.md` ✓ | Ch 8 (a plan that looked right) |
| **S-29** † | **Two lanes, two answers.** Two search lanes attack the same design problem. One beats random search on every seed. The other, after repair, does not. Both are reported. | R-OT-05 | Ch 16 opening |
| **S-30** † | **Two classifiers disagree.** A fusion rule gives more weight to whichever of two classifiers is less uncertain on each sample. | R-OT-07 | Ch 16 |
| **S-31** ✓ | **Nothing in this document has been run.** A 12,000-word engineering proposal opens with a status line saying so, and labels every number as quoted from the repository, published elsewhere, projected or estimated. | R-VX-12 | Ch 18 Engine Room; Ch 13 on reporting |

Chapter openings are plain by default in the final edition (bible, section 7.4), so a missing scene no longer blocks a chapter. A sourced scene from this bank may come first where the brief names one. Chapter 1 opens on a scene only the author can supply (A-14). Scenes come from the sources, the author or recorded interviews; agents do not write them.

---

## 6. System gap registers: wins, gaps, blockers, how each closes

Chapters draw their Engine Room boxes from here. The owner of each "how it closes" is the system's maintainer unless stated.

### G-JK: Jankurai

| Wins | Gaps | Blocker | How it closes |
|---|---|---|---|
| A normative, versioned standard with 48 stable rule IDs and a closed decision enum | Standard is 0.9.0, pre-1.0 | Governance: no durable change process or neutral steward | Publish 1.0 with a change process; offer stewardship to a neutral body (D-11) |
| Merge witness as a first-class artifact | Conformance corpus is 10 fixtures; no independent implementation | A second implementation needs a complete public conformance suite | Grow the corpus; fund or invite a second auditor |
| Reads a repository without running it; findings carry location and fix | Static only: no running application, cloud permissions or runtime authorization. A conforming change can still warn the operator twice. | By design | State the boundary; pair with a behavioral oracle (Chapter 11, B-01) |
| Field scan of 30 public repositories with a published data file | Small sample, one auditor version, one date | | Repeat on a larger, dated sample |
| Adoption path that starts no-write and advisory; used by the forge and speech repositories themselves | **No experiment shows that a higher score, or fewer languages, predicts a higher first-pass rate or lower cost (A-11)** | The experiment has not been run | **E-3** (B-05) |
| A reference profile with a rubric the reader can rerun | One profile; Linux x86-64 binaries only | Profile work for other stacks | Ship a second conformant profile with fixtures |

### G-AD: Admiralty

| Wins | Gaps | Blocker | How it closes |
|---|---|---|---|
| Work orders as typed contracts; deterministic plan lint before execution | General native coding execution is unqualified | Admission, settlement and restart recovery are components, not a composed, qualified path | Compose and qualify the native task loop end to end; publish the receipt (B-03) |
| One worktree per task, clean detached verification, serialized merge train | The fleet behind the 2026 data ran on terminal-multiplexer lanes and legacy lead scripts | Migration to the native harness | Run one project on the native harness; retire the legacy path with evidence |
| Seeded-fault suite against named invariants, offline, with real Git and SQLite paths | The comparative benchmark has never run with live providers; the planner's marginal value is unmeasured | Cost and qualification | **E-2** (B-04) |
| Routing ladder with objective escalation, handoff notes, commit trailers, a published first-pass count (R-AD-18) | The first-pass rate is self-reported, from one day, for work routed to the cheap tier; tokens are almost unrecorded | No fixed cohort, no independent verification, no token attribution | **E-1** (B-01, B-02) |
| Honest economics: unknown is not zero; no savings claim without a cohort | Isolation is `trusted_local` only; container and remote runners are Phase 3 | Engineering | Ship the isolated runner; re-run the seeded faults inside it |
| No Python; one binary; a console that shows requested and observed separately | No published, qualified binary release or installer | Distribution gates | Close the distribution gate |

### G-JY: Jeryu

| Wins | Gaps | Blocker | How it closes |
|---|---|---|---|
| The forge is the origin; `main` moves only through a gated merge at the exact head | Mirror push to GitHub has not yet succeeded on the family's host | Operational | Fix it; publish the mirror receipt |
| Agents as accounts, scoped tokens, one MCP endpoint, a rule that agents never approve | Phase 0 identity: one shared service account and one token | Migration to organization-owned bots | Adopt the target model; revoke the shared token (B-03) |
| Unprivileged workcell jail that fails closed | Merge queue is a design for review, not an implementation | Implementation | Build it; publish the queue's own gate receipts (B-06) |
| Speaks the incumbent's REST dialect; a named real client version works | GraphQL is a small read-only subset; hosted releases return 501; "100% parity" and "drop-in" are not what the documentation states. The family includes a TypeScript web application. | No published parity matrix; releases unimplemented | **E-5**: implement releases, publish the matrix by client version (B-06) |
| Scorecard judges outcomes, pairs volume with a guardrail, prints unknown as unknown | Several tiles need sources that are new or not yet durable | Outcome, incident and line-survival sources | Build the three sources; show the first full-coverage window |
| Local CI on own hardware; signed releases the installer refuses to install unverified | Install needs site release configuration; no default release source | Distribution | Publish a default verified release channel |

### G-DP: DOPE

| Wins | Gaps | Blocker | How it closes |
|---|---|---|---|
| Training value from an artifact under 2 KiB; ahead of three common generators on development splits | Lead over the strongest baseline is not established (interval includes zero); every result is labeled selection-exposed | Exposed panels | **E-8**: open a sealed confirmation panel on unseen families with matched budgets (B-08) |
| States its own limits on the front page and in a status file | No formal differential privacy; not de-identification | Mechanism is future work | Ship and audit it |
| A clean example of "preserve the objective, discard the rest" | Synthetic rows are easy to tell from real ones (AUC 0.967); weaker on regression | By design for training value | Constraint-aware decoding; regression work on the roadmap |
| Pure Rust, signed, with decision rules fixed before the run | **Tabular only. No bridge to code, traces or speech.** | Research | State the boundary in Chapter 13; do not imply it trains coders |

### G-VX: the speech spine

| Wins | Gaps | Blocker | How it closes |
|---|---|---|---|
| A streaming recognizer measured against 12 public CPU recognizers on one core, with paired runs and pinned evidence (R-VX-01 to R-VX-03) | Energy is CPU-register energy, not whole-device power; one hardware family for the headline; "half the power" is 57% in live mode against one comparator and does not hold for the final pass | No whole-device, duty-cycle-matched measurement | **E-6a** (B-11) |
| Accuracy printed with intervals, including the inconclusive ones | Read English on a public corpus; no domain-term, accent or noisy-room results in the README | Evaluation sets | Add a technical-vocabulary and far-field panel |
| A synthesizer with time to first audio under 100 ms on two CPU families | Intelligibility is recognizer-judged; no human listening panel | Panel not run | Blinded listener comparison on technical dialogue |
| A full-duplex runtime with a hash-chained causal ledger, consent modes and sealed training splits | End-to-end latency is a software milestone; interruption is tested with simulated echo; one playback test is under investigation | No acoustic loopback rig | **E-6b** (B-12) |
| All three are pure-Rust engines that conform to the canon's audit | No published result connecting a spoken request to a gated change in the forge | Integration | Run the Lab's read-only warning scenario end to end |

### G-TN: own-model tuning

| Wins | Gaps | Blocker | How it closes |
|---|---|---|---|
| A configured own-model tier below the cheapest hosted tier; one qualified coding loop (R-AD-09) | No training run, dataset or evaluation for a canon-tuned coder | The experiment has not been run | **E-4** (B-09) |

### G-IV: invention

| Wins | Gaps | Blocker | How it closes |
|---|---|---|---|
| An evolution pipeline with gates that did not move when a wave failed (R-OT-02) | No certified design on record in the sources | Status unknown | A-09 |
| A first-artifact pilot with a sub-15 ms median delivery (R-EZ-01) | Ten synthetic regression tasks; delivery and utility measured on separate tracks; no public artifact | No independent replay; the joint claim is open | **E-7** (B-10) |

---

## 7. Conflicts between the brief and the sources

| ID | Conflict | Resolution in this edition |
|---|---|---|
| C-01 | Brief: "GitHub 100% parity drop in replacement, built in 100% Rust." Sources: a REST dialect, a small read-only GraphQL subset, hosted releases returning 501, a merge queue at design stage, mirror push not working, and a TypeScript web application in the family. | Print a parity matrix by client version, not the phrase. Attribute "100% Rust" to the README headline and state the component map beside it. |
| C-02 | Brief: "97% of our coding tasks can be completed with Luna (low token budget)." Sources: 216 of 223 tasks first judged on that tier passed, self-reported, one day; 36.5% of judged tasks were first judged on another tier; tokens almost unrecorded. | Print the scoped sentence in section 9. Run E-1 for the larger claim. |
| C-03 | The brief gives three URLs for the forge. | `neverhuman/jeryu` and `neverhuman/jeryu-forge` are the same repository at the same commit. The Jankurai URL was a paste error. |
| C-04 | Outlines disagree on the voice latency target: under 500 ms in one, under 300 ms in two. | Author sets the target (D-14). Chapter 18 measures against it. |
| C-05 | Brief: "the world's most profound ASR model (uses 50% power)." Sources: 57% of one comparator's CPU energy per audio-second in live mode; accuracy difference inconclusive in that mode; the final pass uses more energy than the comparator. | Print the measured, scoped statement. No superlative. |
| C-06 | Role names: README says Commodores; the 2026 briefs say captains and super captain. | Use README terms; footnote the legacy names once. |
| C-07 | Outlines say JARVIS. Repositories say JSR (Isosyll), XSR and ISR. | Use the repository names. No part or chapter title uses the borrowed character name (D-04). |
| C-08 | Brief: DOPE is the "best real-data > synthetic" converter for downstream use. Sources: tabular; lead over the strongest baseline includes zero; results labeled selection-exposed. | Chapter 13 keeps to what is measured. |
| C-09 | Blueprint v0.1 gives the sixth zero to voice. | Invention is the sixth zero. Voice protects the denominator (D-02). |
| C-10 | The two earlier packages disagree on shape (24 chapters and a running case; 41 chapters and a ladder), on stage names, and on whether voice evidence exists. | This edition keeps the ladder and the loop, adopts the running case as the Lab, and uses the voice evidence. |
| C-11 | Brief: foundation models "coming online" that go from problem to solution in a single shot. Sources: one unpublished author manuscript; narrow public precedents for tabular prediction. | Chapter 17 is evidence-gated and stands on their conceptual sections until A-07 closes. |
| C-12 | Brief: fine-tuning 30–100B coders on the canon "is a huge win"; fewer languages and less human entropy help. | Hypotheses with a mechanism and an experiment (E-3, E-4) until measured. |
| C-13 | Brief: the harness "can have all gaps filled in". | Read as: print every Admiralty gap, with how it closes. G-AD does that. |

---

## 8. The big blockers, ranked

The order follows the path from an order to a reversible production outcome. **P0** blocks wider operating authority. **P1** blocks a product or scientific claim. **P2** qualifies a proposed pilot. A chapter may write about an open blocker now if it names the version, the boundary of the evidence and the test that would change its conclusion.

| Rank | What is blocked, and the evidence | Smallest fix and accountable role | Closes when | Stops promotion when |
|---|---|---|---|---|
| **B-01 · P0 · Behavioral acceptance** | Every automation rate inherits the quality of its success label. The fleet's pass labels are its own. The canon's auditor is static. (R-AD-07, R-JK-11) | Product owner and an independent verifier freeze acceptance for a sample of orders and hold back the hard traces: duplicates, restarts, timeouts, races. | The held-back replay exposes a seeded defect; the corrected change passes; a sample of fleet "pass" labels is re-verified and the agreement rate is published. | A false accept, or an expected result the worker can edit. |
| **B-02 · P0 · Cohort and cost identity** | 216 of 223 is a real count for one day and one routing class. It is not a rate for all orders, and it has no token budget. (R-AD-18) | Fleet analytics lead captures a roster before routing; joins order, task, attempt, requested and served model, hard budget, measured tokens, escalation, human touch, independent acceptance, shipment. | A second analyst reproduces numerator, denominator and coverage from frozen receipts, at task and order level. | Unresolved served-model identity, missing token ceilings, or an unreconciled denominator. |
| **B-03 · P0 · Authority, interruption and recovery** | Native execution is unqualified; isolation is trusted-local; forge identity is one shared account. (R-AD-10, R-AD-22, R-JY-09) | Runtime and release owners give one worker a read-only grant and an independent stop, bind the running digest to a rollout record, and rehearse worker loss and rollback. | A stopped worker cannot start new effects; a resumed run reconciles uncertain receipts; rollback preserves accepted state. | A missing digest link, a lost receipt, or an unknown active grant. |
| **B-04 · P1 · Planning versus execution** | The thesis that the strongest model belongs in the plan has mechanics and no live comparison. (R-AD-04, R-AD-05) | Harness lead crosses two planner tiers with two worker tiers on unseen orders at matched spend. | Held-out order-level results clear a preregistered quality floor and a cost or lead-time gain, with intervals. | Strong leaf pass rates with failing whole orders. |
| **B-05 · P1 · A canon that earns its maintenance** | No causal link from conformance or language count to agent outcomes. (G-JK) | Standards owner applies one profile to matched tasks across several repository families, holding model, context, hidden tests and budget fixed. | Localization and independent acceptance improve after maintenance cost, with a separate estimate for legacy code. | A score rise alone, or a family that consistently loses. |
| **B-06 · P1 · Forge parity for real clients** | Restricted GraphQL; releases 501; queue at design stage; mirror not working. (R-JY-05, R-JY-06, R-JY-13, R-JY-04) | Compatibility lead freezes a consumer workload and client-version matrix, implements the costliest missing operation, and rehearses migration and restore. | Every required cell matches externally visible state and documented errors. | A critical 501, silent state loss, or an unsupported client in the profile. |
| **B-07 · P1 · Rights and lineage for Dynamic IP** | A digest proves identity. Permission to train, retain, transfer or distribute has to be sourced for each artifact and its inputs. | IP steward, counsel and the model registry owner pilot one adaptation with a lineage graph, terms, retention and a stop-use procedure. | For a sampled release, recover digest, parents, terms and owner; withdraw one grant and enumerate what it touches. | Unknown rights on an artifact proposed for outside reuse. |
| **B-08 · P1 · A real downstream test for compiled data** | Results are development-panel and selection-exposed; tabular only. (R-DP-03, R-DP-07) | Data lead runs a fresh, family-disjoint cohort: real only, matched-byte real rows, compiled samples, at matched fit budgets. | A predeclared utility target clears its bound against the matched baseline. | Superiority only on an exposed split. |
| **B-09 · P1 · The 30–100B specialist** | A hypothesis with a mechanism and no run. (G-TN) | Training lead runs canonical versus legacy by base versus tuned, split by repository family and time, with training cost amortized. | The tuned checkpoint beats the named baseline on untouched workplans with a prespecified effect, at matched serving limits. | Leakage, unauditable terms, or a gain explained by retrieval. |
| **B-10 · P2 · One shot versus search** | Delivery speed and utility are measured on separate tracks; nothing is public. (R-EZ-01) | Research lead freezes unseen task families and a forbidden-feedback boundary; compares a single emission with retrieval, best-of-k, an agent loop and a human baseline under declared budgets. | One artifact, emitted before any hidden evaluation, clears a registered novelty test and a held-out utility margin on the same bytes. | Any verifier call used to select the candidate. |
| **B-11 · P2 · The ASR power headline** | 57% is one mode, one comparator, CPU registers. (R-VX-01, R-VX-02) | Speech benchmarking lead pins device, mode, comparator, duty cycle and thermal state; runs paired whole-device power over equal elapsed audio. | A preregistered power ratio passes together with accuracy and latency limits for a named use. | Excess error, wake misses, or unmatched modes. |
| **B-12 · P2 · A voice action that can be reconstructed** | Software timestamps and simulated echo. (R-VX-07, R-VX-08) | Voice integration owner runs the Lab's read-only scenario with hardware loopback, overlapping speech and an interruption after dispatch. | Meaning, tool effect, no queue mutation, p95 latency inside the budget, bounded interruption behavior. | A software timestamp offered as acoustic evidence. |
| **B-13 · P2 · Invention field cases** | No production case with numbers and failures is in the sources. (A-08, A-09) | Author supplies two or three cases and the current status of the evolved design. | Objective, evaluator, budget, result against the incumbent and failures are on record. | A fitness curve without its discarded candidates. |
| **B-14 · Editorial · Scenes and interviews** | No outside teams are on record. Openings are plain by default, so a missing scene no longer blocks a chapter. (A-14) | Author and managing editor. | Scenes supplied; ten to fifteen interviews recorded with permission. | An invented scene. |

---

## 9. Sentences a technical editor can defend today

Each row gives wording that the sources support now, and what the larger claim would need. Dates in this ledger are written day first; the manuscript uses the style guide's form (October 18, 2026). Named systems and models in these sentences follow the sanitization rules when printed: tiers are named generically outside dated exhibits.

| Topic | Printable now, with its scope | Needed for the larger claim |
|---|---|---|
| The cheapest tier | "On 18 October 2026, across five projects, fleet leads recorded a first judgment on the cheapest hosted tier for 223 tasks. 216 were judged a pass. Five of the other seven later passed on the same tier. The leads judged their own fleet's work; in the same hours 128 tasks were first judged on stronger or other models; and the export carries token counts for four of the 683 cheapest-tier events. A sixth pair in the by-project list, 1 of 2, is a fleet lead's own label and not a sixth project. The 145 of 149 figure drops events before 05:00Z and then takes first judgments. It is not the 144 of 148 reading. The 223 are task labels as the leads wrote them. 31 of those labels group more than one work item, and all 31 passed. The other 192 passed 185 times. 247 labels were first routed to the cheapest tier. 223 of them were first judged there, and 24 were never judged in the export. None of those 247 was first judged on another tier. Four of the 683 cheapest-tier rows carry a token field, and one of those fields is zero. File order reads 5 fail and 2 escalated. A tied pair at one timestamp can be read as 7 fail and 0 escalated. This sentence keeps file order." | E-1 |
| The cheapest tier, with its interval | "216 of 223 is 96.9%. A 95% interval for that proportion runs from 93.7% to 98.5%. The interval describes sampling error only; it does not correct for who judged the work or for the tasks first judged on another tier. The interval treats the labels as independent." | E-1 |
| The plan | "The fleet's routing order starts every task on the cheapest model that can pass its success criteria and escalates only on objective failure. Whether a stronger planner buys a better integrated outcome has a benchmark design and no result." | E-2 |
| The canon | "Jankurai defines agent-facing repository rules and statically audits a repository against them. Its own paper calls its stack scores synthesis scores." | E-3 |
| The forge | "Jeryu gates `main` at the exact head and treats agents as accounts. Its documentation supports a named version of the incumbent's command-line client against a REST dialect, a small read-only GraphQL subset, and refuses release creation with a 501." | E-5 |
| Compiled data | "On its development splits, DOPE's artifact of under 2 KiB scored 87.9 where a copy of the real rows scored 96.1; its lead over the strongest baseline has an interval that includes zero, and the project labels the results selection-exposed." | E-8 |
| Small coders | "Published work has trained capable coding agents at about 32 billion parameters, and one lab reports a 40-billion-parameter mixture-of-experts coder built with an automated research system. Whether a canon-tuned specialist improves retained changes per dollar on this stack is a proposed experiment." | E-4 |
| The ear | "In the project's paired runs on one desktop CPU core, Isosyll's live mode used 57% of the CPU energy per audio-second of the nearest efficient streaming baseline at 2.2 times its throughput; the accuracy difference between them in that mode was inconclusive." | E-6a |
| The voice loop | "The synthesizer reports a time to first audible audio of about 83 ms on one laptop core. The full-duplex runtime records what was heard, known, done and said in a hash-chained log. End-to-end latency in a room has not been measured." | E-6b |
| Auto research | "Recursive says its Eureka Machine proposed, implemented and tested experiments through most of the development of an open-weight coding model in under four months. The company has not published compute, agent counts or how much was human-guided." | Primary sources at draft time |
| The single shot | "An author manuscript reports that a model returned fitted source code for ten synthetic regression tasks in a median of about 13 ms. It does not yet show that the same first program is novel and useful on held-out tasks." | E-7 |
| Search in the weights | "A second author manuscript reports wins on 353 of 1,649 matched tasks, about 21%, against an ensemble baseline. The 600 tasks it displays were selected by outcome." | E-7 |
| Dynamic IP | "A firm can inventory and test its ability to regenerate a useful solution when data or constraints change. That is this book's operating concept, not a legal category." | E-9 and counsel |

---

## 10. Market and model-book sources

Read on 7 December 2026 unless noted. Re-verify every figure before it is quoted outside this package. Reader reviews are paraphrased, never quoted at length.

| ID | Source | What it supports | Used in |
|---|---|---|---|
| M-01 ✓ | *Fundamentals of Data Engineering*, supplied PDF, measured by script | 446 PDF pages; 11 chapters in three parts (4, 5, 2); about 140,000 words in the chapters; Part I chapters of 30 to 44 pages; about 110 figures; plain chapter openings with the lifecycle figure; closers "Whom You'll Work With", "Undercurrents and Their Impact on…", "Conclusion", "Additional Resources"; a preface that says what the book is not before what it is, names one primary and one secondary audience, and thanks about 150 people | Bible 8; style guide 2 |
| M-02 ✓ | Reader ratings and reviews of the same book on Goodreads. https://www.goodreads.com/book/show/61389271 | On this listing about 43% five-star and 35% four-star ratings. Praise for the framework and structure. Criticism: repetition, a high level of abstraction, material experienced readers already knew | Bible 8; pitfalls 1 |
| M-03 ✓ | Joe Reis, retrospective essay on the book two and a half years after publication (author's Substack; locate by title, "Fundamentals of Data Engineering – 2.5 Years Later") | He declined a publisher's request to imitate an existing popular book; the proposal was at first judged too ambitious; the aim was a lasting, tool-neutral foundation; writing for a general audience was harder than for experts; common criticism was that it was too basic; sales were sustained by word of mouth; his advice is to build a community through talks, podcasts and a newsletter | Bible 8 |
| M-04 ✓ | *Vibe Coding* (Kim and Yegge, IT Revolution, October 2025, 384 pages): publisher page and Goodreads listing | Foreword by a model-lab chief executive; an industry book award in 2026; ratings of about 27% five-star and 34% four-star; reviews from experienced agent users saying they had already reached most of its conclusions; some discomfort with the title | Bible 10; Chapter 1 |
| M-05 ✓ | *AI Engineering* (Huyen, O'Reilly, 2025, 532 pages, 10 chapters): author and publisher pages, reader reviews | Reported as the most-read title on the publisher's platform since release; praised as a map of the field and a reference to return to | Bible 10; Chapter 1 |
| M-06 ✓ | *Beyond Vibe Coding* (Osmani, O'Reilly, 2025, 254 pages): reader reviews | Criticized for repetition and padding, and for a preface that moves from a tenfold to a hundredfold gain | Chapter 3 instructions |
| M-07 ✓ | *Agentic Engineering* (Osmani, O'Reilly). https://www.oreilly.com/library/view/-/0642572392291/ and the author's public announcement | Listed at 350 pages for September 2027; in early release with chapters appearing progressively; the author has said the manuscript is submitted and the final edition is expected in early 2027; written for engineers already using at least one coding agent. Its description opens: "Code generation has become cheap. Verification has not." See also X-01 | Bible 10; Chapter 5 |
| M-08 ✓ | *Agentic Engineering at Scale*, also listed as *Enterprise Agentic Engineering* (Ford, O'Reilly). https://www.oreilly.com/library/view/agentic-engineering-at/0642572344306/ and https://www.thoughtworks.com/insights/books/agentic-engineering-scale | Listed at 400 pages for July 2027; in early release; covers legacy systems, harness engineering, guardrails, spec-driven development and coordinating many coding agents | Bible 10; Chapter 5 |
| M-09 ✓ | Joe Reis, statement on why he and other publishers decline nearly finished books, supplied by the author on 7 December 2026 | Sunk-cost rigidity; misaligned audience; hidden editorial cost; loss of collaborative momentum; writing as a minority of the work, with marketing where most authors fail; an exception for established authors; self-publishing as an option; he takes one to three authors a year | Runbook 4; pitfalls P-47 |
| M-10 ✓ | Reis's 2026 book *Mixed Model Arts* (474 pages), written in public | Serialized to paying subscribers while being written, with courses alongside | Decision D-27 |
| M-11 ✓ | Data engineering professional certificate from DeepLearning.AI and AWS on Coursera. https://www.coursera.org/specializations/data-engineering and https://aws.amazon.com/blogs/aws/data-engineering-professional-certificate-new-hands-on-specialization-by-deeplearning-ai-and-aws | Four courses built on the book and led by its first author; the vendor's announcement calls the book a bestseller; the first course's page lists tens of thousands of enrollments | Decision D-27 |
| M-12 ✓ | *Designing Data-Intensive Applications*, second edition (2026), publisher listing | About 670 pages | Outline 7 |
| M-13 ✓ | The archive supplied on 10 December 2026: the author's later syntheses run to 18, 24, 28 and 30 chapters, at about 490 pages or about 123,000 words. All keep the lifecycle, the ladder and the running case. Two add the "trained on the wrong thing" diagnosis, thesis-evidence-test boxes and campaign cards. | Shape and devices adopted in this edition | Outline 8 |

---

## 11. Chapter renumbering map

For anyone holding notes against the edition of 7 December.

| 7 December chapter | Final edition chapter |
|---|---|
| 1, 2, 3 | 1, 2, 3 (unchanged) |
| 6, section "What an Engineer Must Know About Models" | 4 Trained on the Wrong Thing (new) |
| 4, and the rest of 6 | 5 Designing Good Agentic Architecture |
| 5 | 6 The Canonical Codebase |
| 7 to 14 | 7 to 14 (unchanged) |
| 15 | 15 Invention |
| 15, section "Shipping an Algorithm Nobody Designed" | 16 Field Notes (new) |
| 16 | 17 The Single Shot |
| 17 | 18 Voice |
| 18 | 19 Security, Accountability, and Responsibility |
| 19 | 20 Dynamic IP |
| 20, 21 | 21 Initial Commit |
