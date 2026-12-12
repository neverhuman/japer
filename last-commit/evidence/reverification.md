# Re-verification log

Wave 0 re-read the ledger's repository entries at the revisions the ledger pins (`docs/05-evidence-ledger.md`, section 1). Local mirrors whose heads equal those pins were read with `git show <revision>:<path>`, `git ls-tree` and `git grep`; the two repositories with no local copy (XSR and ISR) were read on GitHub at the same pins. Nothing was written to any repository. All entries were read on December 10, 2026, by four research agents, and checked by the lead.

How the tools use this file:

- A status that begins **confirmed** clears an entry's dagger (†) for the verifier (check L10).
- **Confirmed with correction** means the fact stands only in the corrected wording given under Corrections. A chapter that uses the entry prints that wording, never the ledger's.
- **Not checkable** means the entry rests on a supplied file that is in no repository. It keeps its dagger, and a chapter that uses it carries `[VERIFY]`.
- `tools/evidence_pack.py` copies an entry's correction into every chapter pack that names the entry.

The ledger itself is not edited here. Corrections are proposed to its owner in `records/proposals-for-the-package.md`.

## Original Wave 0 summary

| Family | Entries read | Confirmed | Confirmed with correction | Not confirmed | Not checkable |
|---|---:|---:|---:|---:|---:|
| Jankurai | 17 | 9 | 8 | 0 | 0 |
| Admiralty | 24 | 17 | 7 | 0 | 0 |
| Jeryu | 16 | 12 | 4 | 0 | 0 |
| DOPE | 9 | 5 | 3 | 0 | 1 |
| Voice (JSR, XSR, ISR) | 12 | 6 | 2 | 0 | 4 |
| Other author material | 8 | 2 | 1 | 0 | 5 |
| Supplied earlier editions | 3 | 0 | 0 | 0 | 3 |
| Scene bank | 7 | 3 | 4 | 0 | 0 |
| Engine registers | 1 | 0 | 1 | 0 | 0 |
| **All** | **97** | **54** | **30** | **0** | **13** |

## Status by entry

| ID | Status | Ledger mark | Repository | Revision | Read | Paths read |
|---|---|---|---|---|---|---|
| R-JK-01 | confirmed with correction | † | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/agent-native-standard.md; standard:docs/mission.md; standard:agent/standard-version.toml; standard:agent/JANKURAI_STANDARD.md; standard:VERSION |
| R-JK-02 | confirmed | † | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/agent-native-standard.md |
| R-JK-03 | confirmed with correction | ✓ | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/mission.md; paper:paper/jankurai.md |
| R-JK-04 | confirmed with correction | † | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/agent-native-standard.md; standard:agent/JANKURAI_STANDARD.md; paper:paper/tex/sections/06_jankurai_standard.tex; paper:paper/citation-index.md |
| R-JK-05 | confirmed with correction | † | jankurai-audit-standard; jeryu (forge clause only) | c9ad653a1c15; jeryu ddad62bee9e3 | 2026-12-10 | standard:docs/agent-native-standard.md; jeryu:AGENTS.md; jeryu:agent/standard-version.toml; jeryu:agent/ (tree listing only) |
| R-JK-06 | confirmed | † | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/agent-native-standard.md; standard:docs/release-plan.md; standard:docs/audit-rubric.md |
| R-JK-07 | confirmed with correction | † | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/agent-native-standard.md |
| R-JK-08 | confirmed | ✓ | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/mission.md; paper:paper/jankurai.md |
| R-JK-09 | confirmed | † | jankurai-audit-paper | ac84c60fa193 | 2026-12-10 | paper:paper/jankurai.md; paper:paper/data/public-repo-scores-20260506T014156Z.json; paper:paper/data/public-repo-scores-20260505T184426Z.json; paper:paper/tex/sections/08_public_repo_scoring.tex; paper:paper/tex/generated/public_repo_score_tables.tex; paper:paper/tex/appendices/b_artifact_manifest.t |
| R-JK-10 | confirmed with correction | † | jankurai-audit-paper | ac84c60fa193 | 2026-12-10 | paper:paper/sections/03_rubric_and_rankings.md; paper:paper/sections/README.md; paper:paper/tex/sections/08_stack_ranking.tex; paper:paper/tex/sections/07_stack_rubric.tex; paper:paper/figures/stack-ranking.md; paper:docs/testing.md |
| R-JK-11 | confirmed | ✓ | jankurai | b9d5e05d34b8 | 2026-12-10 | hub:README.md; hub:agent/jankurai-badge.json |
| R-JK-12 | confirmed | ✓ | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/mission.md; standard:docs/jeps/JEP-0001-governance-and-rfc-process.md |
| R-JK-13 | confirmed | † | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/moonshot.md |
| R-JK-14 | confirmed with correction | ✓ | jankurai | b9d5e05d34b8 | 2026-12-10 | hub:README.md; hub:family.lock; hub:repos.manifest.toml; hub:docs/install.md; hub:docs/release.md; hub:CHANGELOG.md |
| R-JK-15 | confirmed with correction | † | jankurai-audit-paper | ac84c60fa193 | 2026-12-10 | paper:paper/sections/01_language_history.md; paper:paper/sections/README.md; paper:paper/tex/sections/03_language_compression.tex; paper:paper/tex/sections/01_new_bottleneck.tex |
| R-JK-16 | confirmed | † | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/agent-native-standard.md |
| R-JK-17 | confirmed | † | jankurai-audit-standard | c9ad653a1c15 | 2026-12-10 | standard:docs/agent-native-standard.md |
| R-AD-01 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | README.md; Cargo.toml; LICENSE |
| R-AD-02 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | README.md |
| R-AD-03 | confirmed with correction | † | admiralty | 56e97250b487 | 2026-12-10 | docs/operators/harness.md; docs/operators/release-status.md; docs/operators/harness-migration.md; configs/examples/models.json |
| R-AD-04 | confirmed with correction | † | admiralty | 56e97250b487 | 2026-12-10 | crates/admiralty-core/src/harness/lint.rs; crates/admiralty-core/src/harness/mod.rs; crates/admiralty-harness/src/baseline.rs; crates/admiralty-harness/src/planner.rs; docs/operators/release-status.md; docs/AGENT_GUIDE.md |
| R-AD-05 | confirmed with correction | † | admiralty | 56e97250b487 | 2026-12-10 | benchmarks/seeded/manifest.json; docs/operators/harness.md; tests/integration/harness_seeded_benchmark.rs; docs/operators/release-status.md |
| R-AD-06 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | captains/MODEL_ROUTING_PLAYBOOK.md |
| R-AD-07 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | docs/architecture/legacy-metric-dictionary.md; data/history/ledger/model_usage.csv; data/history/ledger/model_usage_2026-10-18.jsonl |
| R-AD-08 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | docs/operators/models.md; configs/examples/models.json |
| R-AD-09 | confirmed | † | admiralty | 56e97250b487 | 2026-12-10 | docs/operators/opencode-ssh.md; tests/fixtures/providers/opencode/qualification-metadata.json; tests/fixtures/providers/opencode/qualification-corrected-metadata.json; docs/plans/admiralty-v2/EXECUTION.md |
| R-AD-10 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | README.md; docs/operators/release-status.md |
| R-AD-11 | confirmed with correction | † | admiralty | 56e97250b487 | 2026-12-10 | docs/architecture/context-governor.md; crates/admiralty-core/src/governor.rs; docs/operators/native-observer.md; docs/operators/live-console.md |
| R-AD-12 | confirmed | † | admiralty | 56e97250b487 | 2026-12-10 | docs/architecture/economics.md; crates/admiralty-core/src/economics.rs |
| R-AD-13 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | README.md; PY_TO_RUST_PLAN.md; crates/admiralty-tools/src/opencode_probe/workload.rs; tests/integration/python_policy.rs; docs/operators/opencode-ssh.md |
| R-AD-14 | confirmed | † | admiralty | 56e97250b487 | 2026-12-10 | captains/captain_[project code name]_BRIEF.md |
| R-AD-15 | confirmed with correction | † | admiralty | 56e97250b487 | 2026-12-10 | docs/operators/workplan-import.md |
| R-AD-16 | confirmed | † | admiralty | 56e97250b487 | 2026-12-10 | captains/MODEL_ROUTING_PLAYBOOK.md |
| R-AD-17 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | data/history/README.md; data/history/timeseries/history.csv; data/history/timeseries/history_2026-10-18.jsonl; captains/MODEL_ROUTING_PLAYBOOK.md |
| R-AD-18 | confirmed with correction | ✓ | admiralty | 56e97250b487 | 2026-12-10 | data/history/ledger/model_usage.csv; data/history/ledger/model_usage_2026-10-18.jsonl; data/history/README.md |
| R-AD-19 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | captains/MODEL_ROUTING_PLAYBOOK.md |
| R-AD-20 | confirmed with correction | ✓ | admiralty | 56e97250b487 | 2026-12-10 | data/history/README.md; data/history/timeseries/history.csv |
| R-AD-21 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | captains/MODEL_ROUTING_PLAYBOOK.md; captains/captain_[project code name]_BRIEF.md; captains/[project code name]_BRIEF.md |
| R-AD-22 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | docs/operators/release-status.md |
| R-AD-23 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | README.md; docs/operators/deployment-systemd.md; deploy/ROLLBACK.md; deploy/2026-10-21-ui591-rollout.md; docs/plans/admiralty-v2/EXECUTION.md; receipts/integration/browser-navigation-20261019.json |
| R-AD-24 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | data/history/ledger/model_usage.csv; data/history/README.md |
| R-JY-01 | confirmed | ✓ | jeryu | ddad62bee9e3 | 2026-12-10 | portal README.md; portal LICENSE; portal VERSION |
| R-JY-02 | confirmed | ✓ | jeryu | ddad62bee9e3 | 2026-12-10 | portal README.md; deploy docs/scorecard.md (cross-check only) |
| R-JY-03 | confirmed | ✓ | jeryu | ddad62bee9e3 | 2026-12-10 | portal README.md |
| R-JY-04 | confirmed | ✓ | jeryu | ddad62bee9e3 | 2026-12-10 | portal README.md |
| R-JY-05 | confirmed | ✓ | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/graphql.md; deploy crates/jeryu-api/src/web.rs (grep only) |
| R-JY-06 | confirmed with correction | ✓ | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/merge-queue.md |
| R-JY-07 | confirmed with correction | ✓ | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/scorecard.md |
| R-JY-08 | confirmed with correction | † | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/workcell.md; portal README.md |
| R-JY-09 | confirmed | ✓ | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/agent-forge.md; deploy docs/adr/0008-team-bots-owned-by-an-organization.md (header lines) |
| R-JY-10 | confirmed | † | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/adr/README.md; deploy crates/jeryu-api/tests/adr_records.rs; deploy docs/adr/0001 to 0019 (tree listing; title and Status line of each) |
| R-JY-11 | confirmed | ✓ | jeryu | ddad62bee9e3 | 2026-12-10 | portal README.md |
| R-JY-12 | confirmed with correction | ✓ | jeryu; jeryu-deploy | ddad62bee9e3; e86e44fbef08 | 2026-12-10 | portal README.md; deploy docs/MIGRATION_WEBHOOKS_AND_APPS.md; deploy docs/adr/0011-central-approved-release-pin-for-the-governed-auditor.md (header lines); deploy docs/adr/0012-authenticate-auditor-anchor-rotation-and-bootstrap.md (header lines) |
| R-JY-13 | confirmed | ✓ | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/release.md; deploy crates/jeryu-api/src/github/releases.rs; deploy crates/jeryu-api/API_SURFACE.md (lines 30-42) |
| R-JY-14 | confirmed | ✓ | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/graphql.md; deploy crates/jeryu-api/tests/fixtures/gh-pr-view/run.py; deploy crates/jeryu-api/tests/fixtures/gh-pr-view/request.json; deploy crates/jeryu-api/src/web/tests/gh_pr_view_tests.rs (lines 108-150) |
| R-JY-15 | confirmed | † | jeryu-core; jeryu-deploy | 8b3a789f41f8; e86e44fbef08 | 2026-12-10 | core crates/jeryu-gitd/tests/merge.rs; deploy scripts/release/README.md |
| R-JY-16 | confirmed | ✓ | jeryu | ddad62bee9e3 | 2026-12-10 | portal README.md; portal scripts/lib/release-verify.sh (lines 1-120) |
| R-DP-01 | confirmed with correction | ✓ | dope | 3808969b45fa | 2026-12-10 | README.md; docs/briefs/ceo-brief.md; CHANGELOG.md; engine/Cargo.toml |
| R-DP-02 | confirmed | ✓ | dope | 3808969b45fa | 2026-12-10 | README.md |
| R-DP-03 | confirmed with correction | ✓ | dope | 3808969b45fa | 2026-12-10 | README.md; docs/briefs/ceo-brief.md |
| R-DP-04 | confirmed | † | dope | 3808969b45fa | 2026-12-10 | docs/briefs/ceo-brief.md |
| R-DP-05 | confirmed | ✓ | dope | 3808969b45fa | 2026-12-10 | ROADMAP.md |
| R-DP-06 | confirmed | † | dope | 3808969b45fa | 2026-12-10 | ROADMAP.md |
| R-DP-07 | confirmed with correction | ✓ | dope | 3808969b45fa | 2026-12-10 | STATUS.md |
| R-DP-08 | confirmed | ✓ | dope | 3808969b45fa | 2026-12-10 | bench/real-world/results/scoreboard/v4.0.0/README.md; bench/real-world/results/scoreboard/v4.0.0/table.md; bench/real-world/results/scoreboard/v4.0.0/results.json |
| R-DP-09 | confirmed with correction | † | V4 primary review | 3808969b45fa | 2026-12-12 | CHANGELOG.md lines 3–30. Version 4.0.1 keeps the 4.0.0 weights. Six development panels gained 0.5–3.4 transfer points over v3. The frozen scientific gate remained on hold. |
| R-VX-01 | confirmed | ✓ | jsr | 5b69bf1a9250 | 2026-12-10 | README.md; CHANGELOG.md |
| R-VX-02 | confirmed | ✓ | jsr | 5b69bf1a9250 | 2026-12-10 | README.md; CHANGELOG.md |
| R-VX-03 | confirmed | ✓ | jsr | 5b69bf1a9250 | 2026-12-10 | README.md |
| R-VX-04 | confirmed | ✓ | jsr | 5b69bf1a9250 | 2026-12-10 | docs/ultra/releases/v5.0.0.md; CHANGELOG.md; crates/isosyll/Cargo.toml |
| R-VX-05 | confirmed | ✓ | jsr | 5b69bf1a9250 | 2026-12-10 | README.md; LICENSE; Cargo.toml; docs/paper/data/README.md; docs/paper/data/raw/MANIFEST.txt |
| R-VX-06 | confirmed with correction | ✓ | xsr | 491381dfeba2 | 2026-12-10 | README.md; Cargo.toml; docs/paper/sections/protocol.tex |
| R-VX-07 | confirmed | ✓ | isr | 325a57409e15 | 2026-12-10 | README.md; pins.toml; Cargo.toml |
| R-VX-08 | confirmed with correction | † | isr | 325a57409e15 | 2026-12-10 | crates/isr-cli/src/bench_e2e.rs; crates/isr-cli/src/bench_interrupt.rs; crates/isr-audio/src/barge_in.rs; crates/isr-audio/src/aec.rs; README.md; docs/testing.md; docs/architecture.md; docs/release.md |
| R-VX-09 | not checkable | † | none (supplied file) | n/a; cross-check at 5b69bf1a9250 | 2026-12-10 | README.md; docs/ultra/releases/v5.0.0.md |
| R-VX-10 | not checkable | † | none (supplied file) | n/a; cross-check at 491381dfeba2 | 2026-12-10 | README.md; Cargo.toml |
| R-VX-11 | confirmed with correction | † | V4 primary review | 5b69bf1a9250 | 2026-12-12 | README.md, measured on one pinned core paragraph. The live release missed its registered edit gates. The owner decided to release. The final pass met its gates. |
| R-VX-12 | not checkable | † | none (supplied file) | n/a; cross-check at 5b69bf1a9250 | 2026-12-10 | research/H51_engine_efficiency/pq/README.md; docs/ultra/NEXT_WAVES_PROPOSAL.md; research/H17_spec_corrections/README.md |
| R-OT-01 | confirmed with correction | ✓ | jeryu-deploy | e86e44fbef08 | 2026-12-10 | docs/agent-forge.md |
| R-OT-02 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | captains/captain_[project code name]_BRIEF.md |
| R-OT-03 | confirmed | ✓ | admiralty | 56e97250b487 | 2026-12-10 | captains/captain_[project code name]_BRIEF.md; captains/captain_dope_BRIEF.md; captains/captain_[project code name]_BRIEF.md; captains/captain_[project code name]_BRIEF.md; captains/addendum2_[project code name].md; captains/addendum1_[project code name].txt; captains/kickoff_[project code name].txt |
| R-OT-04 | not checkable | † | none (supplied file) | n/a | 2026-12-10 |  |
| R-OT-05 | confirmed with correction | † | V4 primary review | 452246cf588a and paired receipts | 2026-12-12 | Replayed both tools/experiments screen scripts against pinned Git objects. Both outputs matched evidence/experiments byte for byte. Eight wins in eight pairs at 768,384 evaluations per arm and seed. Zero in ten at 450. Different endpoints, no pooled estimate or physical claim. |
| R-OT-06 | not checkable | † | none (supplied file) | n/a | 2026-12-10 |  |
| R-OT-07 | not checkable | † | none (supplied file) | n/a | 2026-12-10 |  |
| R-OT-08 | not checkable | † | none (supplied file) | n/a | 2026-12-10 |  |
| R-EZ-01 | confirmed with correction | † | V4 primary review | 6e8ac6427658 | 2026-12-12 | EurekaZero.tex lines 462, 915, 1029 and 1374. Warm synthetic source return had a median of case medians of 13.26 ms. Numerical utility belongs to a separate track. |
| R-EZ-02 | confirmed with correction | † | V4 primary review | 6e8ac6427658 | 2026-12-12 | EurekaZero.tex lines 480 and 1378. Ten successful builds, one optimized compilation per case, median 0.394 seconds. |
| R-EZ-03 | not checkable | † | none (supplied file) | n/a | 2026-12-10 |  |
| S-01 | confirmed | none | admiralty | 56e97250b487 | 2026-12-10 | captains/MODEL_ROUTING_PLAYBOOK.md |
| S-07 | confirmed with correction | none | admiralty | 56e97250b487 | 2026-12-10 | docs/architecture/legacy-metric-dictionary.md; captains/MODEL_ROUTING_PLAYBOOK.md; data/history/README.md |
| S-13 | confirmed | none | admiralty | 56e97250b487 | 2026-12-10 | captains/MODEL_ROUTING_PLAYBOOK.md |
| S-15 | confirmed with correction | none | admiralty | 56e97250b487 | 2026-12-10 | data/history/README.md; data/history/timeseries/history.csv; data/history/ledger/model_usage.csv; captains/MODEL_ROUTING_PLAYBOOK.md |
| S-16 | confirmed | none | admiralty | 56e97250b487 | 2026-12-10 | data/history/ledger/model_usage.csv; data/history/ledger/model_usage_2026-10-18.jsonl; data/history/README.md |
| S-17 | confirmed with correction | none | jeryu-deploy | e86e44fbef08 | 2026-12-10 | deploy docs/release.md; deploy crates/jeryu-api/src/github/releases.rs; deploy crates/jeryu-api/API_SURFACE.md (lines 30-42); portal README.md |
| S-21 | confirmed with correction | none | admiralty | 56e97250b487 | 2026-12-10 | captains/MODEL_ROUTING_PLAYBOOK.md; captains/captain_[project code name]_BRIEF.md; captains/[project code name]_BRIEF.md |
| G-AD | confirmed with correction | none | admiralty | 56e97250b487 | 2026-12-10 | README.md; docs/operators/release-status.md; docs/operators/harness.md; docs/operators/harness-migration.md; docs/operators/single-binary.md; docs/operators/models.md; docs/architecture/economics.md; benchmarks/seeded/manifest.json; crates/admiralty-harness/src/planner.rs; crates/admiralty-harness/p |
| X-18 | confirmed with correction | † | V4 primary review | arXiv 2405.15793v1 | 2026-12-12 | SWE-agent, ACI design principles, first principle. Paraphrase the recommendation for simple actions with few options. No scope claims about other products. |
| X-21 | confirmed with correction | † | V4 primary review | DORA metrics and SLSA 1.2 | 2026-12-12 | DORA delivery metrics guide, five metrics. SLSA tracks and source provenance. No claim of a particular implementation level. |
| X-23 | confirmed with correction | † | V4 primary review | GitHub Copilot and GitLab Duo | 2026-12-12 | GitHub risks and mitigations, human review before merging. The cloud agent cannot approve or merge. GitLab Duo Agent Platform, reviewer recommendations. No assertion about requester approval. |
| X-08 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | arXiv 2605.23204 and 2605.18661 abstracts. Workflow phases, automated research and critique. Survey scope only. |
| X-09 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | arXiv 2606.13662 abstract. EurekAgent frames environment engineering for iterative discovery. |
| X-10 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | arXiv 2610.05334 abstract. AgentDiscover records attempts and relationships in a server-maintained database. |
| X-11 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | arXiv 2605.15221 abstract. Fixed-token comparison of breadth and depth. Removed the unverified poster and packing details. |
| X-12 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | arXiv 2601.21649 abstract. Peng et al. study 4B repository experts. Removed the specific release date. |
| X-13 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | arXiv 2510.22075 abstract. Zhu et al. describe the 32B repair study and failure to generalize across environments. |
| X-14 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | arXiv 2508.03501 abstract. Golubev et al. use a 72B model with execution feedback. |
| X-16 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | Recursive, Introducing Flint, opening description, and First Steps Toward Automated AI Research, benchmark table. Rounded 40B total and 2.5B active. No licensing or aggregate training cost conclusion. |
| X-17 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | Google DeepMind AlphaEvolve announcement, kernel optimization section. Removed the repository date and implementation claim. |
| X-19 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | MotherNet arXiv 2312.08598 abstract. Generates child network weights from a training set. No extrapolation to source generation. |
| X-20 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | SWE-smith 2504.21798 and SWE-Gym 2412.21139 abstracts for training tasks. QLoRA 2305.14314 abstract for frozen quantized weights and adapters. No claim of internal deployment. |
| X-22 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | USCO NewsNet 1060, Supreme Court docket 25-449, USPTO revised guidance notice, WIPO Guide to Trade Secrets and Innovation publication 4748 (2024), UKSC 2021/0201, GOV.UK report of 18 March 2026, EPO J 8/20, EUR-Lex 32009L0024 and WTO TRIPS Article 39.2(b). Bibliographic and scope check only. Counsel still required. |
| X-25 | confirmed with correction | † | V4 primary review | cited editions | 2026-12-12 | VEOX Research, Unnatural Selection, seven-dataset comparison and EEG Eye State example. Author-affiliated description of entropy weighting only. Removed timing, mock-code and independent validation assertions. |

## Corrections

Each block gives what the files say, the correction, and any note the reader of the file thought a drafter should know. Quotations are the files' own words.

### R-JK-01

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** docs/agent-native-standard.md: Standard version: `0.9.0` | Published: `2026-05-12` | Public thesis line: `No proof, no merge; no receipt, no trust.`
- **Correction.** MATERIAL, path and wording. The version, the date and the quoted line are in docs/agent-native-standard.md (lines 3, 4, 6) and also in agent/JANKURAI_STANDARD.md (lines 3, 4, 8). docs/mission.md holds none of the three. Its own line is: Public thesis line: "Find the vibe. Prove the merge. Repair the repo." (line 7). The standard file says 'Public thesis line' (singular); the ledger prints 'Thesis lines' but quotes one. Fix: cite docs/agent-native-standard.md for the quoted line, the version and the date; keep docs/mission.md only if the entry also quotes its different line.
- **Note.** Quotation is exact. Version also in agent/standard-version.toml (standard_version = "0.9.0"). The repository VERSION file reads 1.7.0-split.0, which is the split release, not the standard version. The paper repository carries a copy of docs/agent-native-standard.md that differs by one line (the paper PDF path), so the file is correctly placed in the standard repository. 'Pre-1.0' in G-JK holds (0.9.0).

### R-JK-02

- **Status.** confirmed (ledger mark †).
- **What the files say.** docs/agent-native-standard.md: `HLT-044-WORKTREE-SPRAWL` and `HLT-045-GENERATED-ZONE-GOVERNANCE` are advisory experimental governance guards that stay off the hard-cap path until each is promoted with its own cap.
- **Note.** Section 2 (heading '2. Adoption Contract') holds the 'Stable rule IDs' table: 48 rows, lines 71-118, HLT-001-DEAD-MARKER to HLT-048-CANONICAL-CI-GAP. Rows 044 to 048 each end '(advisory, experimental)'. Line 120 says 044 and 045 stay off the hard-cap path until each is promoted with its own cap, and that 046, 047 and 048 'also stay off the hard-cap path until promoted'. No ID above HLT-048 appears in any of the four repositories at the pins (paper repository tips folder excluded from that search).

### R-JK-03

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** docs/mission.md: Score is posture. Witness is decision. Conformance is pass/fail. | In this project, "proof" means repository-local evidence receipts. It does not mean formal proof of full program semantics.
- **Correction.** MINOR. The file says: It does not mean formal proof of full program semantics. The ledger's 'not formal proof' drops 'of full program semantics' and so claims slightly more than the file. Use the file's wording.
- **Note.** The mark beside the ID is a check mark; the entry carries two dagger marks inside it (the enum, the proof sentence). All three parts are in docs/mission.md: line 33 (quotation exact), line 27 (a closed decision enum: `pass`, `review`, `block`, `ratchet_fail`, `release_fail`, the same five values in the same order), line 11 (the file writes "proof" in lowercase inside quotation marks). The enum is also listed in paper/jankurai.md under Core Interfaces.

### R-JK-04

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** docs/agent-native-standard.md: | `HL0` | unscored or unrouted repository | ... | `HL5` | release contract across audit, tests, security, contracts, DB, e2e, and versions |
- **Correction.** MATERIAL. The first sentence holds (HL0 to HL5). The second sentence, 'They measure adoption of the standard, not program reliability or an organization's autonomy', is not in the standard, and no file in the four repositories at the pins says it (searched: reliab, autonom, organi[sz]ation, 'measure adoption'). The standard defines each level by what the audit enforces: HL1 'advisory audit emits JSON/Markdown', HL2 'guarded critical caps block merge', HL3 'standard score floor and high/critical blocking', HL4 'ratchet mode prevents score regression without exception'. Drop the sentence, or print it as the book's own gloss and not as the project's statement.
- **Note.** Levels table is lines 56-65 of docs/agent-native-standard.md; the HL3-or-higher gates are lines 30 and 463. The paper TeX (06_jankurai_standard.tex lines 179-184) words the levels differently (Advisory, Guarded, Standard, Ratchet, Release contract). paper/citation-index.md row HB-34 says levels are used 'rather than a binary adoption claim' (proposed doctrine); that is the only nearby use of the word adoption.

### R-JK-05

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** docs/agent-native-standard.md: Every repository claiming `HL3` or higher MUST include: ... `agent/JANKURAI_STANDARD.md` copied or vendored from this standard. ... `.jankurai/repo-score.json` produced by CI.
- **Correction.** MATERIAL, the list is not the contract. (1) Section 2 binds repositories 'claiming `HL3` or higher'; the ledger does not say so. (2) The file lists two items the ledger leaves out: `agent/JANKURAI_STANDARD.md` (copied or vendored) and `agent/zyal/**/*.zyal` (the canonical ZYAL runbook root). (3) The CI product is `.jankurai/repo-score.json`, not a bare repo-score.json. (4) The file says `agent/generated-zones.toml` 'or equivalent generated-file manifest'. The ledger's other items match: AGENTS.md at repo root with a short pointer, agent/owner-map.json, agent/test-map.json, agent/standard-version.toml, one command for fast validation, one for full validation, a CI job that runs the audit on every pull request.
- **Note.** Standard half read at c9ad653a1c15 (section 2, lines 28-54). The forge clause 'The forge portal itself carries these files' is outside the four mirrors named for this job; I read it, read-only, from the local jeryu mirror at ddad62bee9e3 (the ledger's section 1 pin; commit date 2026-10-30). Present there: AGENTS.md, agent/owner-map.json, agent/test-map.json, agent/generated-zones.toml, agent/standard-version.toml, agent/JANKURAI_STANDARD.md. Not present: any .jankurai/ folder, agent/zyal. A stored baseline agent/baselines/main.repo-score.json is committed. The portal's agent/standard-version.toml has three keys (standard = "jankurai", version = "1.0.0", phase = "portal-governed-auditor"), not the version bindings that section 2 describes. Only file presence was checked on the portal; I did not check its fast and full commands or its pull-request audit.

### R-JK-06

- **Status.** confirmed (ledger mark †).
- **What the files say.** docs/agent-native-standard.md section 4: | Rust domain file | 220 LOC | 350 LOC | ... | Rust function | 40 LOC | 70 LOC | ... | TypeScript React component | 180 LOC | 280 LOC | ... | Markdown agent instruction | 100 lines | 180 lines |
- **Note.** Section 4 'Hard LOC Limits', lines 174-195; the four ledger figures are the 'Hard max' column (Rust domain file 350 LOC, Rust function 70 LOC, TypeScript React component 280 LOC, Markdown agent instruction 180 lines). Section 4 does not use the words 'reference profile' (docs/mission.md calls the Rust, TypeScript, PostgreSQL layout a reference profile); section 3 lists 'Too-large file' and 'Too-large function' as blocking gates. Do not mix in the other limit tables in the same repository: docs/release-plan.md 'File And Refactor Limits' gives hard limits of 500 LOC (Rust domain file), 350 (TypeScript component), 200 lines (Markdown instruction file) and 100 LOC (function); docs/audit-rubric.md lines 126-127 say 'split before 500 LOC, prefer under 300 LOC' and 'keep under 80 LOC by default'. Cite section 4 by number.

### R-JK-07

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** docs/agent-native-standard.md: Every controlled exception/error crossing a boundary MUST carry: ... `name` ... `purpose` ... `reason_code` ... `message` ... `common_fixes` ... `docs_url` ... `owner` ... `retryable` ... `severity` ... `correlation_id` ... `source` ... `contract_version`
- **Correction.** MINOR. The file says: Every controlled exception/error crossing a boundary MUST carry. The ledger's 'every error crossing a boundary carries' drops 'controlled' and turns a MUST into a statement of fact. All twelve fields match the file.
- **Note.** Section 12, heading at line 389, the sentence at line 393, fields at lines 395-406: name, purpose, reason_code, message, common_fixes ('ordered fixes an agent can attempt'), docs_url ('direct link to repo documentation'), owner, retryable, severity (debug, info, warn, error, fatal), correlation_id, source, contract_version. The section also lists forbidden patterns (string-only errors at service boundaries, HTTP 500 without stable error payload).

### R-JK-08

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** docs/mission.md: The Rust/TypeScript/React/Vite/PostgreSQL/exception-only-Python layout is a reference profile. It is useful because it gives agents and CI a concrete implementation shape, but it is not Jankurai Core.
- **Note.** docs/mission.md line 29. The ledger's ellipsis stands for 'It is useful because it gives agents and CI a concrete implementation shape, but'; the quoted words are exact. The ledger's last clause is looser than the file, which says Go, .NET, JVM, Rails, Python, Elixir 'or other profiles can conform when they emit equivalent owner routes, proof receipts, generated-zone evidence, security/UX evidence where applicable, repair queues, and merge witnesses'. Print the condition if the claim is used. paper/jankurai.md calls the same layout 'a non-normative reference profile, not the standard'.

### R-JK-09

- **Status.** confirmed (ledger mark †).
- **What the files say.** paper/jankurai.md: Jankurai 0.8.8 scanned 30 public GitHub repositories ... Aggregate posture: min 14, max 47, average 33.0 ... 20,024 total findings ... repair-oriented posture evidence, not certification
- **Note.** paper/jankurai.md lines 31 and 109-110. Reproduced from paper/data/public-repo-scores-20260506T014156Z.json: jankurai_version 0.8.8, generated_at 2026-05-06T01:41:56Z, 30 rows, 30 successful, scores min 14, max 47, mean 33.03, findings sum 20,024 (19,651 hard, 373 soft). The canonical TeX (08_public_repo_scoring.tex and the generated aggregate table) says the same, and appendices/b_artifact_manifest.tex has auditor_version = "0.8.8", which supports the ledger's word 'auditor' (the md says 'Jankurai 0.8.8'). paper/jankurai.md calls itself an agent companion, not the canonical source. The repository also holds an earlier scan file (20260505T184426Z: jankurai_version 0.7.0, 30 repositories, min 14, max 48, mean 33.4) that the paper does not use. The data file names every scanned repository with its score; the paper keeps its body aggregate-first.

### R-JK-10

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** paper/sections/03_rubric_and_rankings.md: The scores are synthesis scores, not laboratory measurements. ... Rust + TS/Vite/React + PostgreSQL 94 ... Kotlin/Java JVM + TS/Vite/React 87
- **Correction.** MATERIAL, path and source status. (1) Path: the repository root has no sections/ folder at the pin; the file is paper/sections/03_rubric_and_rankings.md. (2) The five scores and the sentence are exact in that file, but paper/sections/README.md at the pin says: These Markdown files are legacy-only planning companions. They are not release source material. The canonical paper (paper/jankurai.tex inputs paper/tex/sections/08_stack_ranking.tex) prints score bands, not these points: Rust core + TypeScript/React/Vite + PostgreSQL 91--97; Go services 86--94; C#/.NET 85--93; TypeScript product plane + Rust/Go compute cells 82--94; Kotlin/Java JVM 82--92. It calls them 'illustrative, policy-weighted, and non-normative' and 'reproducible policy assumptions, not empirical universals'. The sentence 'The scores are synthesis scores, not laboratory measurements.' is not in the TeX. Do not attribute the point scores to the published paper: attribute them to the repository's legacy planning section, or use the bands.
- **Note.** Exact bar-chart rows in the md (lines 51-55): Rust + TS/Vite/React + PostgreSQL 94; Go + TS/Vite/React + PostgreSQL 90; C#/.NET + TS/Vite/React + PostgreSQL 89; TS product plane + Rust/Go cells 88; Kotlin/Java JVM + TS/Vite/React 87 (ANSS, 'Agent-Native Stack Score'). The quotation is line 58. The same five points appear in paper/figures/stack-ranking.md, the data for an EPS figure that docs/testing.md says 'is not included by any TeX file'. The point scores fall inside the TeX bands.

### R-JK-11

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** README.md: It reads the code and its configuration without running anything. ... the floor (85 by default) ... Jankurai does not test a running application, and it does not check cloud accounts or permissions.
- **Note.** Both quotations wrap across two lines in the file (lines 3-4 and 12-13); the words are exact. Gate sentence lines 10-13. The 91/100 'is the stored full ratchet of `fb97e59`' (lines 19-22), a revision other than the hub pin; agent/jankurai-badge.json at the pin also reads score 91, minimum_score 85. The G-JK row also relies on 'findings carry location and fix' and 'runtime authorization'; both are in the README (lines 7-8 'Each finding says where the problem is and how to fix it'; lines 25-27 'Application pentests, cloud IAM, Terraform or Kubernetes posture, and runtime authorization are outside it') but not in R-JK-11's wording; add them to the entry.

### R-JK-12

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** docs/mission.md: It has 10 fixture directories, 12 historical expected JSON files ... World-class open-source gaps to keep visible:
- **Note.** docs/mission.md lines 43-52. The file says '12 historical expected JSON files'. The gap list has six items: broader conformance corpus with independent implementations; accessible HTML or tagged PDF edition; durable JEP/RFC governance documents; independent implementation compatibility path; public evidence registry and badge policy; release checklist that binds schemas, rules, profiles, paper edition, and generated artifacts. For the G-JK blocker 'no durable change process': docs/jeps/JEP-0001-governance-and-rfc-process.md exists at the pin with 'Status: Accepted' (created 2026-05-05), a JEP lifecycle and governance board roles, while the mission still lists durable JEP/RFC governance documents as a gap. Word the blocker as one accepted JEP, not none.

### R-JK-13

- **Status.** confirmed (ledger mark †).
- **What the files say.** docs/moonshot.md: intent -> kickoff -> bounded authority -> proof lanes -> evidence -> repair or exception expiry -> reusable primitives ... no-write first: ... advisory by default: ... ratchet after baseline:
- **Note.** docs/moonshot.md line 8 (ASCII arrows in the file); the 'Adoption Promise' section, lines 53-61, carries the three adoption phrases. The same file's first-hour route (line 66) is a shorter loop (intent -> kickoff -> context-pack -> prove -> witness -> repair / exception); do not merge the two.

### R-JK-14

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** README.md: This hub assembles 14 component repositories via `family.lock`. ... v1.7.2 and later are signed with our pinned release key ... The v1.7.6 release provides Linux x86-64 binaries
- **Correction.** MINOR. 'Linux x86-64 binaries only': the README says 'The v1.7.6 release provides Linux x86-64 binaries' and lists native Windows, Intel macOS, Linux ARM64 and Alpine/musl as unsupported; it does not use 'only' and does not name Apple Silicon. 'Only' comes from docs/install.md (lines 5-6: 'This release has no macOS assets; Apple Silicon builds require a separate macOS build host'). docs/release.md (line 186) says Apple Silicon macOS binaries were 'shipped through v1.7.1', so scope the sentence to v1.7.2 and later or to the current release.
- **Note.** README line 110: 14 component repositories; family.lock at the pin has 14 [[repo]] entries; repos.manifest.toml says expected_repo_count = 15 (the hub plus the 14), and the Action repository is mirror-only. Signing: README lines 71-73 and docs/release.md lines 8-9 ('v1.7.2 was the first key-signed release'). Authority: README lines 33-39 ('GitHub is a publishing mirror only'). family.lock locks the standard at 9b0ff5d4845e and the paper at 7f089c0d6922, earlier commits than the ledger's pins for those two repositories; the core entry matches the ledger pin 1d301d234f4f.

### R-JK-15

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** paper/sections/01_language_history.md: The scarce resource is rejection. ... ## Languages as Bottleneck Compression
- **Correction.** MATERIAL, path and source status. (1) Path: the repository root has no sections/ folder at the pin; the file is paper/sections/01_language_history.md. (2) The sentence is exact there (line 9) and the heading reads 'Languages as Bottleneck Compression', but paper/sections/README.md at the pin says: These Markdown files are legacy-only planning companions. They are not release source material. The canonical TeX counterpart, paper/tex/sections/03_language_compression.tex, is titled 'Languages as Proof-Cost Compression' and has neither the sentence nor the phrase 'bottleneck compression'; no other file in the four repositories has the sentence. Attribute the line to the legacy planning section, not to the published paper, or use the TeX framing (proof-cost compression).
- **Note.** Line 9 reads: syntax familiarity is no longer the scarce resource. The scarce resource is rejection. The repository has to make wrong code easy to detect, localize, prove, and repair. Line 3 calls language history 'a history of bottleneck compression'.

### R-JK-16

- **Status.** confirmed (ledger mark †).
- **What the files say.** docs/agent-native-standard.md: ## 14. Vibe-Coding Failure Catalog ... | Failure | Hard rule | ... | God file | Non-generated file exceeds LOC hard max | ... | Stale docs | public behavior changed without docs/runbook/decision update |
- **Note.** Section 14, lines 517-572. The 'Failure | Hard rule' table has 39 rows (lines 534-572), so 'about forty' is fair; print 39 if a number is wanted. A separate six-row 'TLR' table (Top-Level Risk, lines 523-530) sits above it. The section opens: The audit MUST detect or require explicit exceptions for these problems.

### R-JK-17

- **Status.** confirmed (ledger mark †).
- **What the files say.** docs/agent-native-standard.md: Root `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, Cursor rules, and Copilot instructions should be short pointers, not full manuals. ... Use `agent/owner-map.json` and `agent/test-map.json` instead of prose path descriptions.
- **Note.** Section 16, lines 589-603 (the two bullets are lines 593 and 596). The file states rules ('should be short pointers, not full manuals'), not a report of what repositories do. The list names AGENTS.md, CLAUDE.md, GEMINI.md, Cursor rules and Copilot instructions; vendor and tool names are a sanitization concern.

### R-AD-01

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** README.md: "A local-first fleet console and durable coordination toolkit for engineering work." | "Owner → Admiral → Commodores → task workers" | "source preview, version `0.1.0`" | "There is no published, qualified binary release or supported one-command installer yet."
- **Note.** Every fact present. The Rust/SQLite/React-TypeScript-Vite sentence is a paraphrase of README line 9 ("A Rust HTTP service and SQLite event store support a React, TypeScript and Vite console."), not a quotation. Cargo.toml [workspace.package] has version 0.1.0 and license MIT; LICENSE begins "MIT License".

### R-AD-02

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** README.md line 102: "Task recording, routing proposals, a successful process or a green subset of checks does not establish executed or accepted work."
- **Note.** Quotation is word-for-word.

### R-AD-03

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** harness.md: "Each task executes in an isolated worktree" | "seals commits with `Agent-Task` / `Agent-Model` / `Agent-Session` trailers" | "clean detached verify lane" | "serialized merge train" | "revoked immediately upon worker exit". release-status.md: "(`codex`, `claude`, `agy`, `grok`, `opencode`, `fake`)"
- **Correction.** The cited file docs/operators/harness.md supports everything except "adapters for several provider CLIs and a fake agent". harness.md says only "configured CLI providers" and never mentions a fake agent. The adapter list "probe-based CLI provider adapters (`codex`, `claude`, `agy`, `grok`, `opencode`, `fake`)" is in docs/operators/release-status.md line 18, and "`admiralty-fake-agent`" is in line 20. Add that path to the entry.
- **Note.** The harness is default-off ("Without `--harness-config <path>`, `admiraltyd` does not mount `/v2/harness/*`") and "does not claim container/VM isolation". Worktree and branch names are per attempt: `adm/wo-<order>/t-<task>-a<n>`. The same three trailer names are required of the legacy lanes by playbook section 10.

### R-AD-04

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** lint.rs: "Runs deterministic static plan validation (`PL001`–`PL013`) with zero I/O." release-status.md: "deterministic plan linting (`PL001`–`PL015`)". baseline.rs: "Baseline discrimination (`PB001`–`PB004`)"
- **Correction.** Ledger says PL001–PL015; the code defines 13 lint codes. In crates/admiralty-core/src/harness/lint.rs the enum HarnessLintCode runs Pl001InvalidContract to Pl013MultiOutcomeWarning, and its doc comment (line 166) and crates/admiralty-harness/src/planner.rs line 1 both say PL001–PL013. PL012 and PL013 are warnings only. The range PL001–PL015 appears only in docs/operators/release-status.md line 18 and docs/AGENT_GUIDE.md line 33; no PL014 or PL015 exists anywhere at the pin. Print PL001–PL013 (or say the docs claim PL015). PB001–PB004 is correct. The path 'crates' should read crates/admiralty-core/src/harness/lint.rs and crates/admiralty-harness/src/baseline.rs.
- **Note.** All listed rule descriptions match the code: PL002 DAG, PL003 disjoint owned paths for parallel tasks, PL004 protected paths, PL005 allow/deny check programs, PL007 outcome coverage with verbatim source_quote, PL008 blocking questions, PL009 test path plus an on_base=fail check, PL010 capsule budget (default 2,500 tokens), PL011 task and owned-path caps (64 tasks, 12 owned paths). The lint runs on the output of a planner model run, with repair rounds (see G-AD).

### R-AD-05

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** manifest.json: "Opt-in 12-order comparative evaluation (single-agent baseline vs Admiralty c=1, c=3, c=8 with hidden final checks). Never executed automatically in CI." harness_seeded_benchmark.rs: "executes all 8 seeded fault scenarios against real SQLite `Store`, Git worktrees"
- **Correction.** Two attribution points. (1) "real Git and SQLite paths and a fake provider" is not in the two cited files; it is in tests/integration/harness_seeded_benchmark.rs ("against real SQLite `Store`, Git worktrees, `MergeTrain`, `Admiral`, `reconcile_startup`, and `FakeClock`", run with the `admiralty-fake-agent` binary) and release-status.md line 20. Add those paths. (2) "has not run with live providers" is an inference: release-status.md lists "opt-in live-provider runs of the 12-order comparative benchmark" under "Implement and qualify", harness.md says it "never runs in automated CI", and no benchmark result file exists at the pin. No file says "has not run".
- **Note.** F1–F8 map to invariants I4, I5, I4, I1, I8, I11, I10, I9; the ledger's parenthetical order matches manifest order. Arms: single_agent (concurrency 1, harness off), admiralty_c1, c3, c8 (concurrency 1, 3, 8). 12 orders bench-core-01 to 12, each with a hidden final check. F6 is "Quiescent orders across 30 simulated minutes produce zero model launches and zero Admiral model turns".

### R-AD-06

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** captains/MODEL_ROUTING_PLAYBOOK.md: "start each task on the cheapest model that can pass its success criteria, and move up only on objective failure." | "Never escalate to get around a gate." | "T4 requires a written justification."
- **Note.** All four dagger sub-claims were read and match: ladder T0–T4 (section 1), simple/medium/hard rubric (section 2), "Escalate ONE tier" on objective failure (section 3), T4 justification (section 1), "Never escalate to get around a gate." (section 3, bold). Time is local: "Issued: Oct 17 2026, ~9:45 PM MDT, by Grok Bot for Jepson", about 03:45Z on 18 October (data/history README: MDT = UTC-6), which fits R-AD-20. The replaced default is "every Codex screen on gpt-6.1-sol xhigh", labelled "Strong tier (Tiers 2-3)" in section 0. The file's head also carries an owner order dated 2026-10-21 that post-dates the issue.

### R-AD-07

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** legacy-metric-dictionary.md: "First judged event per task/project, pass share (%)" | "Self-reported selected ledger cohort; early pre-unification values counted `started` and are not comparable. Do not present as independently verified acceptance." | "503 JSONL records, CSV mirror"
- **Note.** Exact warning words: "Do not present as independently verified acceptance." Full cohort cell: "Self-reported selected ledger cohort; early pre-unification values counted `started` and are not comparable." The ledger's "early values" is the file's "early pre-unification values". The dictionary's 503 describes an earlier export (its source pin is 1e8ed17eff27; it also mentions an older 449-row ledger). Committed model_usage.csv has 1,127 lines = header + 1,126 rows; model_usage_2026-10-18.jsonl has 1,126 lines.

### R-AD-08

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** docs/operators/models.md: "starts with Ornith at tier `0`, then Luna at tier `1`. These are example data" | "Tier order expresses policy, not a measured price or a claim about provider quality."
- **Note.** Quote 1 differs only by the Markdown backticks around 0 and 1. Quote 2 is a fragment; the sentence continues "or a claim about provider quality." configs/examples/models.json confirms ids ornith (tier 0) and gpt-6-luna (tier 1); a disabled "ornith-ssh-profile" entry is also tier 0.

### R-AD-09

- **Status.** confirmed (ledger mark †).
- **What the files say.** opencode-ssh.md: "The helper exited 0 after 97.565 seconds; independent verification exited 1." | "It completed in **30.039 seconds**" | "This qualifies one trusted-local coding loop for this installed tuple, not native fleet execution."
- **Note.** Quoted words match: "a blocked checkout/tool workflow, not successful coding or proof that the model cannot solve the task." First attempt: stub (`NotImplementedError`) unchanged, five tool calls, unborn-HEAD Git lookup failure, then a rejected external read; fixture classification blocked_checkout_permission_workflow, task_accepted false. Second run was an owner-authorized "one setup-corrected attempt" on the same private fixture; the model was told to read only that checkout and change only gaps.py; helper and verifier exit 0; 8 oracle methods, 80 seeded reference cases. File adds: "No Luna escalation was needed, and the setup failure was not counted as a model correctness failure." The date "On 18 October 2026" opens the observed-installation section (node, OpenCode 1.19.3, probes); the two attempts have no separate date. Cautions for scene S-02: the file says the helper "exited 0", not that the model reported success; and the first run is "not ... proof that the model cannot solve the task", which is weaker than "the cause is the checkout, not the model".

### R-AD-10

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** README.md: "General managed coding execution and the full native major release are still under qualification." release-status.md: "Production startup currently leaves general native execution unqualified."
- **Note.** Gate list is supported by release-status.md rows (Model admission with settlement/release, Recovery, Distribution, Harness Phase 3: "isolated` OCI container runner", "remote SSH fleet worker execution") and README line 102 ("admission, trusted verification, settlement and restart recovery remain separate release gates"). The file's table has more open rows (browser command journeys, dashboard availability, compatibility retirement, full work packets), so the ledger's list is a subset.

### R-AD-11

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** context-governor.md: "per 60 logical ticks" | rows "Task worker | 12 | 2 | 16", "Captain | 4 | 2 | 16", "Super captain | 2 | 2 | 8" | "8 KiB by default" | "They are policy examples, not measured optimal settings."
- **Correction.** The file's role names are "Task worker", "Captain" and "Super captain", not Commodore and Admiral. The mapping captain to Commodore and [project code name] to Admiral is stated in docs/operators/native-observer.md line 12 (and live-console.md line 53), not in context-governor.md. Cite that path or use the file's role names.
- **Note.** Numbers match the doc table and the code (crates/admiralty-core/src/governor.rs Default: 12/2/16, 4/2/16, 2/2/8; window_ticks 60; max_delivery_bytes 8_192). Ledger omits the critical reserve (2 each) and the maximum references per wake (16, 16, 8). Status words in the doc: "`admiralty_core::governor` is a pure prototype"; "It is not active fleet policy until the coordinator wires and qualifies it"; offline tests "do not establish prospective fleet token savings". Do not describe these budgets as the live fleet's settings.

### R-AD-12

- **Status.** confirmed (ledger mark †).
- **What the files say.** economics.md: "always leaves `savings_claim` false. Even a comparable pair is not a causal experiment" | "It does not treat zero accepted roots as a zero denominator or an unknown amount as zero."
- **Note.** Quotation is a faithful fragment; in the file the sentence continues after a colon: "Even a comparable pair is not a causal experiment: cohort assignment, quality guardrails, uncertainty, costs, and latency require a higher-level preregistered evaluation." The closing period inside the ledger's quotation marks is the ledger's. `cohort_compare` returns the literal `savings_claim: false` (economics.rs line 669). The doc calls the module "a component candidate: it does not collect provider usage, assign work, reserve budgets, determine acceptance, or make execution decisions", so it is not a fleet cost report. Fixed cohorts: `CohortSpec` "freezes a unique set of `RootId`s".

### R-AD-13

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** README.md: "The repository has no Python; see [the completed migration](PY_TO_RUST_PLAN.md)." PY_TO_RUST_PLAN.md: "The migration finished on 21 October 2026. The repository contains no Python and no logic-bearing shell scripts."
- **Note.** Limits on "no Python anywhere": Python source still ships as data files (crates/admiralty-tools/src/opencode_probe/payload/owner_oracle.txt and remote_harness.txt) that a remote node's /usr/bin/python3 interprets; opencode-ssh.md says "no Python file exists in this repository for them". Three shell files remain, all reviewed and pinned by tests/integration/python_policy.rs: the test double tests/qualification/codex/P08Q_fake_codex.sh and two one-line `exec` entry points (scripts/deploy/rollout.sh, tools/security-lane.sh).

### R-AD-14

- **Status.** confirmed (ledger mark †).
- **What the files say.** captains/captain_[project code name]_BRIEF.md: "Validate every done item against its success criteria with real evidence" | "Never invent hashes, never loosen a criterion's wording to make it pass, never relax gates or thresholds." | "One writer per checkout/worktree."
- **Note.** Orders are headed "Standing orders for every captain (Jepson, Oct 17 2026, 8:30 PM MDT)"; "fleet leads" = captains. The quotation is word-for-word (item 4); the writer rule is item 2. The brief's own model-routing section is superseded for [project code name] by the 21 October owner order.

### R-AD-15

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** workplan-import.md: "Import is bounded to 1 MiB and 1000 tasks." | "a preview is not an import transaction or revision mechanism."
- **Correction.** The quotation is not exact. File (lines 44-45): "The reducer still rejects resubmitting an existing task ID; a preview is not an import transaction or revision mechanism." The ledger capitalizes "A" and ends the sentence at "transaction." Quote the full words "a preview is not an import transaction or revision mechanism" or paraphrase without quotation marks. The phrase "A preview is not an import transaction." occurs nowhere at the pin.
- **Note.** Other facts match: bound of 1 MiB and 1000 tasks; rejects duplicate task IDs, missing, duplicate or self dependencies, and cycles; deterministic dependency-first order (ties by task ID); a `sha256:` digest of the source bytes plus per-task `task_digests`. The command is `admiralty workplan --file`; "It never submits tasks or enables native execution."

### R-AD-16

- **Status.** confirmed (ledger mark †).
- **What the files say.** Playbook section 4: "Per-lane `CHANGELOG.md`" | "Per-task handoff note" | "Last failing command plus a 30-80 line output tail" | "Model-usage ledger, one line per attempt" | "Escalated models read first."
- **Note.** Section 4a–4d match. Section 4c says "one line per attempt" (text MODEL line), while 4e and section 9 (the dashboard JSONL) say one JSON line per attempt event, so the committed ledger carries several lines per attempt (started, then pass/fail/escalated). Use "per attempt event" when describing the CSV.

### R-AD-17

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** data/history/README.md: "**`luna_fp_rate` values before ~05:00Z are therefore artificially low**, around 11% instead of ~90%+." | "The collector also counted a task's first event, including `started`, when computing `luna_fp_rate`." history.csv last row: 2026-10-18T17:21:45Z, luna_fp_rate 96.8
- **Note.** Exact words about early values (README line 73): "**`luna_fp_rate` values before ~05:00Z are therefore artificially low**, around 11% instead of ~90%+." The ** are Markdown bold. history.csv holds 350 data rows (jsonl also 350 lines): first 2026-10-18T04:17:32Z, last 2026-10-18T17:21:45Z with luna_fp_rate 96.8. Series: 18 snapshots from 04:17:32Z to 04:55:28Z read 6.9–11.8 (last 7.3); the step is at 04:58:09Z (97.1); the other 332 snapshots read 95.5–97.8. The dashboard's 96.8 and this edition's tally 216/223 = 96.86% (96.9%, R-AD-18) are from different instants (snapshot 17:21:45Z, ledger ends 17:22:35Z), so label both if both appear.

### R-AD-18

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** data/history/README.md: "`ledger/model_usage.csv` | one line per model-attempt event, normalized" | "The ledger starts at 02:50Z (back-filled by captains)." The file exists at the pin (209,611 bytes).
- **Correction.** Wording only. "five projects" is right (CSV project values: admiralty 77 rows, dope 171, [project code name] 292, [project code name] 177, [project code name] 166) but the by-project list has six pairs. The sixth pair (1/2) is the label "[project code name]" (4 rows), not a project; 239 rows have a blank project. Say "five projects and a super-captain bucket" or label the pairs. The data/history README itself speaks of "the four projects" (token files).
- **Note.** Scoped as instructed: file exists; 1,127 lines = header + 1,126 rows; first row 2026-10-18T02:50:00Z, last 17:22:35Z; README calls the folder "A sanitized, git-friendly export". A read-only tally done for S-16 also reproduced the ledger's numbers: 351 tasks with a judged event; 223 first judged on gpt-6-luna (216 pass, 5 fail, 2 escalated); 78 on gpt-6.1-sol (77 pass); 50 on other models (48 pass); from 05:00Z 149 and 145; 327 rows without task ID; 306 without outcome; 683 luna rows of which 4 carry tokens (8 of 1,126 overall). By project: [project code name] 61/61, [project code name] 47/47, dope 39/41, [project code name] 33/36, admiralty 35/36, [project code name] 1/2.

### R-AD-19

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** Playbook section 0 rows: gpt-6-luna "12.5 | 1x"; gpt-6.1-sol "250 | 20x"; gpt-6-astra "1250 | 100x". "OpenAI doesn't publish exact per-model Pro-quota ratios. These credit rates are the proxy, and they're good enough to route by."
- **Note.** The ledger's quotation is a prefix; the file sentence continues ", and they're good enough to route by." Table basis is "credits per 1M tokens, Standard speed". Tier labels map: cheapest = gpt-6-luna (Tiers 0-1, DEFAULT), mid = gpt-6.1-sol ("Strong tier (Tiers 2-3)"), top = gpt-6-astra ("Last resort only (Tier 4)"). These are Codex credits, not dollars; section 11 says Codex credits and Claude USD must not be compared.

### R-AD-20

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** data/history/README.md: "Model routing changed at 2026-10-18 ~03:43Z" | "1.0 = everything on gpt-6-luna; gpt-6.1-sol alone would be 20." | "Token yield is an estimate. It covers [host] only" | "Attribution coverage was **~57-59%** overnight."
- **Correction.** "attribution coverage of about 57–59%" drops the README's time limit: "Attribution coverage was ~57-59% overnight." The committed series does not stay there: ty_coverage_pct in history.csv runs from 59 (04:30:58Z) down to 34.4 (16:16:29Z) and reads 39.3 in the last snapshot (17:21:45Z). Print "about 57–59% overnight".
- **Note.** README adds: the index is "Codex cost index vs all-Luna", "Codex only (Claude and agy aren't included)"; yield "covers [host] only ([host]/[host] sessions aren't counted)". README writes the range with a hyphen (57-59%).

### R-AD-21

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** Playbook head: "`[project code name]-model-guard.sh` terminates any of them working in a [project code name] checkout on [host]/2/3 and logs it to" | "Mandatory second-reviewer/[bot account] approval is removed; never manufacture approval or switch identities to simulate it."
- **Note.** Both parts dated 2026-10-21 ("OWNER ORDER 2026-10-21: [project code name] is Claude-only"; "Current engineering merge policy (owner, 21 October 2026)"). Banned for that project: codex/gpt, agy/gemini, grok and local models (Ornith, ollama). The guard script [project code name]-model-guard.sh is only named (playbook head, [project code name] brief line 45 "kills them", [project code name] brief line 10); neither the script nor any kill log is in the repository at the pin, so the files evidence the order and the described behavior, not an enforcement event.

### R-AD-22

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** release-status.md: "is implemented and verified offline" | "opt-in live-provider runs of the 12-order comparative benchmark" | "Provider identity remains unknown unless independently observed; requested names are not observations."
- **Note.** All three quotations are word-for-word. The Phase 3 row reads "Implement and qualify the `isolated` OCI container runner (...), remote SSH fleet worker execution, and opt-in live-provider runs of the 12-order comparative benchmark".

### R-AD-23

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** README.md: "Deploy with versions, systemd units, readiness and rollback" | "Set up a new or migrated host with systemd units, readiness-gated rollout and automatic rollback" | "backups and restore rehearsals"
- **Note.** README lines 137, 140, 98 (line 138: "Back up, rehearse recovery or install an explicit archive"). The last sentence concerns the edition's reading, so it is not checkable from the file. Context for the drafter: the pin does record one rolled-back launch. EXECUTION.md line 11: "The sole deployment owner rolled back the5512531 daemon launch"; browser-navigation-20261019.json: "attempted5512531, blocked at daemon launch and rolled back18:36:07Z". That is an observation inside a test receipt, not a rollback receipt. deploy/ROLLBACK.md and deployment-systemd.md are procedures; deploy/2026-10-21-ui591-rollout.md is a UI-only publish that saved the original index for rollback and records no rollback.

### R-AD-24

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** data/history/README.md: "one line per model-attempt event, normalized" | "The ledger starts at 02:50Z (back-filled by captains)." The CSV exists at the pin.
- **Note.** Scoped as instructed. Arithmetic re-checked by hand: 216/223 = 96.86%; 95% Wilson interval 93.66% to 98.47% (rounds to 93.7%–98.5%); 145/149 = 97.32%; 223/351 = 63.5%; 128/351 = 36.5% (C-02).

### R-JY-01

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** portal README.md: A 100% Rust, local-first GitHub replacement built for AI agents. // speaks GitHub's REST dialect (the real `gh` CLI works against it) and runs your CI on your own hardware. // Apache-2.0 — see [LICENSE](LICENSE).
- **Note.** Tagline is README L5 (bold). The second quotation runs across L9-10 and is exact with the line break read as a space. LICENSE at the pin is the Apache License, Version 2.0 text; VERSION reads jeryu-v5.0.0-split.0, matching section 1. Caution for print: the same README calls jeryu-web a Vite/React/TypeScript app (R-JY-11) and deploy scripts/release/README.md says the SPA is built with npm ci and vite build, so 100% Rust may be quoted only as the project's own tagline, never stated as a fact. The README also names Claude Code and Codex (see hazards).

### R-JY-02

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** portal README.md: The useful measure is verified changes that reach production per unit of time, not agents running or lines written. // Volume is never shown without a quality guardrail beside it
- **Note.** EXACT WORDS for the anchor chapter (README L32-33): “The useful measure is verified changes that reach production per unit of time, not agents running or lines written.” The ledger quotation matches character for character; the file soft-wraps it after “unit of”. The next README sentence is “Jeryu's pages are built to report that measure and to be honest about what they cannot yet measure.” The table (L22-30) has seven rows and every item in the ledger list maps to one, in order. The last row reads, exactly, “Volume is never shown without a quality guardrail beside it, and missing evidence is shown as unknown, never as zero” (the ledger paraphrases it; do not turn the paraphrase into a quotation). Caution: the event-log row says Scorecard covers “lead time, escaped defects, recovery, cost per successful change”, but deploy docs/scorecard.md at the pin lists escaped_defects_to_main, escaped_defects_to_prod, time_to_detect and time_to_restore among tiles still unknown (see R-JY-07). The book must not say the forge measures escaped defects or recovery.
- **README table, exact (README lines 24-30; links removed; re-read December 11, 2026 at ddad62bee9e3).** Problem at agent scale, then what Jeryu does, in the file's order. Copy a term from these words, not from the ledger's summary:
  - L24. Evidence minted outside the system of record cannot be trusted: The forge is the origin and the only authority; mirrors are downstream.
  - L25. A green check on an old head says nothing about the merge: `main` moves only through a gated merge that requires the required context green at the exact head, run on a dedicated gate host with a warm cache.
  - L26. Every merge turns every other open PR into a rebase and a re-gate: A merge queue batches and replays heads so people and agents stop paying rebase cycles.
  - L27. The tool that judges code can itself be changed by the code under test: One governed auditor identity, installed from a receipt and pinned centrally, produces every audit and proof (ADR 0011, ADR 0012).
  - L28. Agents act under borrowed human logins: Agents are accounts: scoped tokens, one MCP endpoint, bots owned by an account or an organization, and a presence registry (ADR 0005, 0006, 0008, 0009).
  - L29. Nobody can see the delivery line as a whole, only one PR at a time: A pipeline event log feeds Flow (where work sits and backs up), Yield (what it cost), and Scorecard (lead time, escaped defects, recovery, cost per successful change) (ADR 0004, ADR 0010, ADR 0013).
  - L30. Activity counts reward busy systems, not working ones: Volume is never shown without a quality guardrail beside it, and missing evidence is shown as unknown, never as zero.

### R-JY-03

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** portal README.md: Both routes end at the same gate, the same review, and the same merge endpoint. // What stays with people by design: deciding what to build, approving a release, and activating a deployment.
- **Note.** Section is Two ways to work on a Jeryu forge (L36-54): bullets A fleet pulling from a queue and A person driving their own agent, led in by Both routes end at the same gate, the same review, and the same merge endpoint. Neither gets a shortcut. The closing quotation spans L53-54 and is exact with the line break read as a space. The second bullet names Claude Code and Codex (hazards).

### R-JY-04

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** portal README.md: GitHub mirroring (not yet working) // On the family's own host no mirror push has succeeded yet, so the `github.com/neverhuman/*` copies are stale.
- **Note.** Both quotations exact (README L77-82, a bullet under Highlights, so S-06 holds). The bullet also says the forge can try to push the new main tip to github.com/<your-org> after each merge, records the result as a jeryu/github-mirror check-run, and that a failed push never blocks the merge. The statement is time-bound (yet) to the README at the 2026-10-30 commit; nothing at the pin shows the state on 2026-12-10. WHAT THE PORTAL README SAYS ABOUT MIRRORS AND THE FORGE HOST: (a) the bullet closes with Use [the family's forge host] as the source of truth; (b) L10-12: the family is developed on the hosted forge at [the family's forge host] the clone entrypoint defaults to that name, and [the bootstrap forge host] remains available as an explicit bootstrap host; L149-150: the authority manifest's recorded remotes remain on [the bootstrap forge host] during this transition; (c) L24: The forge is the origin and the only authority; mirrors are downstream (ADR 0001); (d) L203-214: the release authority is jeryu-deploy, its GitHub mirror is neverhuman/jeryu-deploy, and release receipts, checksums, SBOMs, provenance and rollback evidence are published on that GitHub mirror, so the README calls the GitHub copies stale and also sends readers to GitHub for release evidence. The book must print no host name; say the family's own forge and a downstream mirror.

### R-JY-05

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** deploy docs/graphql.md: a small read-only subset of GitHub's GraphQL API plus the exact draft command adapter below. // Anything else is refused with a `501` that names the REST route serving the same intent. // `GET /api/v1/capabilities` carries it under `graphql_support.supported_operations`
- **Note.** Quotation exact (L3-5; the file continues with the word below). The 501 sentence is L5-6. The publication sentence is L9-13: the read subset is carried by GET /api/v1/capabilities under graphql_support.supported_operations, also by GET /api/v1/docs/rest and in the 501 body; the file says those lists describe the read subset and the draft adapter is separately named in gh_command_map (web.rs L1965-1980 builds graphql_support and gh_command_map, grep only). Nuance: L41 says other GraphQL queries return 403 insufficient_scope for scoped agent tokens (jat_), so 501 for anything else holds for account credentials.

### R-JY-06

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** deploy docs/merge-queue.md: Status: design, for review before implementation (2026-09-18). // every other open PR on the same base into a rebase // Nobody wrote new code in those cycles // Proposal: enqueue on approval (not implemented, needs a decision)
- **Correction.** Three differences. (1) The file says Every merge therefore turns every other open PR on the same base into a rebase, a fresh exact-head gate and another review pass (L9-10); the ledger drops on the same base (the README table row, L26, also omits it). (2) Nobody wrote new code in those cycles refers to the full cycles spent on named pull requests on 2026-09-18 (jeryu-deploy #50→#52, #23→#26; jeryu-web #5, #6, #14), not to the whole day or the whole team; the ledger's on that day is looser, and S-03's Nobody writes new code is wider than the file. (3) The Status line is dated 2026-09-18 and is overtaken by the body of the same file, which describes a running queue (stacks, retry, an implementation note on where queue state lives, a worker advancing entries every 10 seconds, 19 of 186 entries rebuilt and gated again between 2026-09-19 and 10-15, a governed-proof section dated 2026-10-31), and merge-queue code exists at the pin (crates/jeryu-api/src/web/merge_queue.rs). Only the enqueue-on-approval proposal is marked not implemented.
- **Note.** Quotations exact: Status: design, for review before implementation (2026-09-18). (L3); Nobody wrote new code in those cycles (L12-13, which continues with a semicolon and people and agents just rebased and waited.); the heading Proposal: enqueue on approval (not implemented, needs a decision) (L255, a level-3 heading under Gate latency: head gate vs queue gate (2026-09-19)). The document is not evidence that the queue is unbuilt.

### R-JY-07

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** deploy docs/scorecard.md: A zero denominator, insufficient source coverage, or missing required source yields `unknown` with a reason, not zero. // report median (p50) and p85, never mean.
- **Correction.** The ledger gives one condition for the pending state where the file gives two: The observation is pending until 14 days have elapsed and incident attribution for that period is available (L21). Smaller differences: the ledger's A zero denominator or missing source is shorter than the file's A zero denominator, insufficient source coverage, or missing required source (L15); and not yet durable is the ledger's paraphrase, the file's words being New (Sources table L126-134), is a new source (L33) and not currently durable (L54).
- **Note.** EXACT WORDS for the anchor chapter. L15: A zero denominator, insufficient source coverage, or missing required source yields `unknown` with a reason, not zero. L16: Percentiles use nearest-rank; report median (p50) and p85, never mean. L21: A successful change reached production by deployment or, for a tag-released repository, by the first release tag containing the change; it was not reverted or reworked during the following 14 days and has no incident traced to it. The ledger's two quotations (yields `unknown` with a reason, not zero. and never mean) are exact. The three defined terms are at L22-24 (False done, Escaped defect, Review catch); the file also defines successful change and Rework. The † clause is now supported (Sources table L121-134; L33; L54). Later sections say more than the ledger: an outcome_ledger (migration 0019) and a line-survival job are built (L184-248), while L250-255 list twelve tiles as still unknown (raw_net_lines_per_day, escaped_defects_to_main, escaped_defects_to_prod, review_catch_rate, main_red_time_per_repo, time_to_detect, time_to_restore, human_minutes_per_successful_change, worker_slot_utilisation, runner_utilisation, hypotheses_checked_and_met, eta_error); L273-296 describe hypothesis recording and an Outcomes tab in the present tense, so that list may lag the text. Escaped defect and review catch are therefore defined but not measured at the pin; the book must report no values for them.

### R-JY-08

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** deploy docs/workcell.md: It needs **no Docker and no `sudo`** // **agent jobs are fail-closed** // it leaves the cell only as a **pull request** // Managed sessions, agent runs, workcell and MCP agent work, and companion terminals require a verified Firecracker runner.
- **Correction.** Narrower than the file. Every listed fact is in docs/workcell.md, but its last section, Managed Firecracker admission (L362-375), says managed sessions, agent runs, workcell and MCP agent work require a verified Firecracker runner, that explicit native, Docker or auto selectors return host_launch_denied, that the admission foundation suspends legacy execution until reviewed runner dispatch is connected, and that it does not prove working virtual sessions, provider qualification, publication, or production cutover. The Landlock and seccomp jail is the design the document describes, not the admission path in force at the pin; the ledger entry says nothing of this.
- **Note.** docs/workcell.md: title Workcell — folder-jailed code editing (L1); no Docker and no sudo (L19-20); primitives table with Landlock, seccomp-bpf, no_new_privs and cgroups v2 (L22-27); agent jobs fail closed (L27, L29); work leaves the cell only as a pull request (L8). The † is now re-read. The portal README (L58-61) gives a third description of the agent sandbox: an agent runs in a hardened container (read-only rootfs, pid/memory caps, no-new-privileges). So the sources give three accounts (native jail with no Docker; hardened container; Firecracker admission) that are not reconciled; the book should not present one mechanism as settled. Names in the file: Claude, Codex, jekko, jnoccio-router, jailgun (hazards).

### R-JY-09

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** deploy docs/agent-forge.md: Agent forge identity, phase 0 // Claude and Codex sessions and Jarvi share the dedicated `agent-forge` account. // Phase 0 uses a marked service login and one PAT // Agents never submit approvals or switch identity to approve.
- **Note.** Heading quotation exact (L1); Agents never submit approvals or switch identity to approve. exact (L6). One token is one PAT (L11) and The sole agent PAT (L18). The file's first sentence is Claude and Codex sessions and Jarvi share the dedicated agent-forge account; the ledger generalises the two products to coding-agent sessions (right for print) and calls Jarvi an agent, which the file does not say: it lists Jarvi beside the sessions and never says what Jarvi is. The † clause is supported: L9-14 say ADR 0008 is the target team-bot model (organization ownership, stewards and the bot's own non-admin grants) and A service login is not an organization-owned bot; ADR 0008 is Accepted at the pin. The file also names accounts this identity is never to be: alton, alton2, pragent (hazards).

### R-JY-10

- **Status.** confirmed (ledger mark †).
- **What the files say.** deploy docs/adr/README.md: `crates/jeryu-api/tests/adr_records.rs` checks the numbering (unique, from 0001, no gap), the header lines, the section order, and that every supersession points both ways. // One file per decision, named `NNNN-kebab-title.md`
- **Note.** docs/adr/ holds 19 numbered records, 0001 to 0019, plus README.md. The format test is crates/jeryu-api/tests/adr_records.rs (not named in the ledger Path column): unique numbering from 0001 with no gap, the header lines, the Context, Decision, Consequences order, and supersession pointing both ways. The test was not run here. At the pin the 19 are not all in force: 16 Accepted, 2 Superseded (0004 by 0013, 0011 by 0012) and 1 Proposed (0014); do not write 19 decisions in force.

### R-JY-11

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** portal README.md: ## Split Repository Map // | `jeryu-web` | Split member | Vite/React/TypeScript app, rendered UX QA, and generated contract mirror. | // this table follows it
- **Note.** Quotation exact (README L195). The README never states the number: 11 is the row count of the Split Repository Map (L186-198): jeryu (Public portal), jeryu-release-ops (Control plane) and nine rows labelled Split member (jeryu-core, jeryu-ci-runner, jeryu-cache, jeryu-intelligence, jeryu-jira, jeryu-web, jeryu-deploy, jeryu-tool, jeryu-tool-finder). L200-201 says the family list of record is required_repos in jeryu-release-ops/repos.manifest.toml and that the table follows it; that manifest is not in the three mirrors read here. Write eleven repositories in the family map, not eleven split members.

### R-JY-12

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** portal README.md: CI invokes only the receipt-verified `[a home path]` identity rendered by `jeryu-tool`. // One governed auditor identity, installed from a receipt and pinned centrally, produces every audit and proof // deploy docs/MIGRATION_WEBHOOKS_AND_APPS.md: JeryuMirror migrates webhook and app *metadata*, not live secret values.
- **Correction.** Wrong path for the second sentence. Migration tooling moves webhook and app metadata, not live secrets is not in the portal README (its only match for migrat is durable DB migrations in the split map, L190). It is in deploy docs/MIGRATION_WEBHOOKS_AND_APPS.md (the same file is also in jeryu-core), L3: JeryuMirror migrates webhook and app *metadata*, not live secret values. The Path column should read: portal README.md; deploy docs/MIGRATION_WEBHOOKS_AND_APPS.md. Also, centrally pinned in the first sentence comes from the README table row (L27), not from the CI sentence (L246).
- **Note.** The † sentence is now supported by the deploy file. The README table row at L27 cites ADR 0011 and ADR 0012; at the pin ADR 0011 is Superseded by 0012. README L246-248 adds: The 1.6.11 auditor cutover is CI authority only; it does not change this repository's product version, release tag, or artifacts. The home-relative path in the sentence must not be printed.

### R-JY-13

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** deploy docs/release.md: Jeryu does not yet store hosted release resources or uploaded release assets. // Authenticated, repository-authorized `POST /repos/{owner}/{repo}/releases` returns `501 Not Implemented` // Durable release resources, assets and lifecycle operations remain in the parity program.
- **Note.** All three quotations exact (docs/release.md L19, L21, L24). The file's last sentence has a wider subject than the ledger's: Durable release resources, assets and lifecycle operations remain in the parity program. The 501 applies to an authenticated, repository-authorized POST; the file adds it creates neither a release nor a Git tag, The compatibility list is empty, and Git tags can be pushed and fetched through Git independently. Code at the pin agrees: crates/jeryu-api/src/github/releases.rs (create_release answers 501 with Hosted release creation is unavailable on this forge; list_releases returns an empty page) and API_SURFACE.md L36-38. Time-bound to the 2026-11-03 commit (does not yet). Contrast to keep in view: the portal README lists releases among the forge's features (L7-8) and Signed releases among its highlights (L75-76); the sources do not say whether those include hosted release resources, so the book should not imply they do.

### R-JY-14

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** deploy docs/graphql.md: GitHub CLI **2.45.0** is tested with this exact command // It requires `gh` 2.45.0, Python 3 and OpenSSL on PATH // `mutation { createPullRequest }` // `mutation { mergePullRequest }` // `mutation { addComment }`
- **Note.** docs/graphql.md: GitHub CLI 2.45.0 is tested with this exact command (L47); It requires gh 2.45.0, Python 3 and OpenSSL on PATH (L64); The real binary fixture requires gh 2.45.0 (L91). The fixture runner crates/jeryu-api/tests/fixtures/gh-pr-view/run.py asserts the output of gh --version starts with gh version 2.45.0; request.json itself names no version. The three mutations are in the L109-116 table (createPullRequest to POST /repos/{owner}/{repo}/pulls; mergePullRequest to PUT /repos/{owner}/{repo}/pulls/{number}/merge; addComment to POST /repos/{owner}/{repo}/issues/{number}/comments); the same table also lists three read queries. Cautions: (1) the exact gh pr create --draft form is served through a GraphQL PullRequestCreate adapter (L71-88), so create-pull-request is refused only outside that form, and gh pr merge is not supported; (2) docs/graphql.md calls the real-client test required, but its source (crates/jeryu-api/src/web/tests/gh_pr_view_tests.rs L115-121) marks it ignored and says it needs gh at exactly 2.45.0 plus python3 and openssl on PATH, which no CI lane pins, so it is opt-in, while the captured request is covered on every lane by in-process tests. Do not say CI runs the real gh client on every change.

### R-JY-15

- **Status.** confirmed (ledger mark †).
- **What the files say.** core crates/jeryu-gitd/tests/merge.rs: fn merge_pull_fast_forward_advances_base() // fn merge_pull_conflict_is_rejected_and_base_unchanged() // fn merge_pull_refuses_non_ff_when_linear_required() // deploy scripts/release/README.md: **`stage-release.sh [COMMIT]`** // **`switch.sh`** // snapshots `forge`/`work`/`codegraph`/`shift` with SQLite's backup API // **`rollback.sh`**
- **Note.** core crates/jeryu-gitd/tests/merge.rs holds six tests (L15-248): merge_pull_fast_forward_advances_base; merge_pull_advances_main_even_when_pre_receive_blocks_wire_update; merge_pull_creates_real_merge_commit_when_diverged; merge_pull_conflict_is_rejected_and_base_unchanged (expects MergeConflict, base unmoved); merge_pull_rejects_synthetic_sha; merge_pull_refuses_non_ff_when_linear_required (require_fast_forward true, expects NonFastForwardRequired, base unmoved). Each returns early when git is unavailable. The tests were not run here. deploy scripts/release/README.md (title: Releasing the forge: run every release command on the release host) covers stage (stage-release.sh), switch (switch.sh), snapshot (done inside switch.sh, which snapshots forge/work/codegraph/shift with SQLite's backup API; there is no separate snapshot script) and rollback (rollback.sh, which restores the pre-switch snapshot). Caution: the runbook opens with Releases are unsigned and built from a commit of this repository (L9-10; staged ids end in -unsigned), so it must not be presented as one pipeline with the signed-release installer of R-JY-16.

### R-JY-16

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** portal README.md: The installer only installs a release it can verify // has cosign verify the signature against one exact signer identity on the release tag // Release sources, signer identity and the remote allowlist are not configured by default
- **Note.** README L91-96 and L98-114. scripts/lib/release-verify.sh at the pin matches: no defaults for release base URL, signer identity or OIDC issuer (unset means refuse); cosign verify-blob against one identity and issuer; the identity must end at the version's tag ref; latest and an empty version are refused; a missing cosign or signature asset is a refusal. Caution: deploy's host runbook (scripts/release/README.md L9-10) calls its own production releases unsigned; R-JY-16 describes the installer for a published release, not that path.

### R-DP-01

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** (markup removed) README.md: 'D.O.P.E.: Downstream Objective-Preserving Encoding'; 'into a small program'; 'Install signed DOPE v3.0.0 on Linux x86-64'; MIT badge. docs/briefs/ceo-brief.md: 'fitted statistical summaries and schema'.
- **Correction.** (1) README.md has no 'fits a small program', 'declared target' or 'fitted summaries and schema'. Its words are 'Compile a sensitive table and its prediction target inside your firewall into a small program'. 'fitted statistical summaries and schema' and 'declared business target' are in docs/briefs/ceo-brief.md (line 8; 'declared prediction target' at line 23), so cite that path for them. (2) Version label: section 1 gives 3.0.0 for the pin. The README presents signed v3.0.0 as the installable release, but at the pin engine/Cargo.toml reads version = '4.0.1' and CHANGELOG.md opens 'Engine 4.0.1 - 2026-12-02', saying 4.0.0 was pushed but never published. 'Signed v3.0.0' is right for the README only.
- **Note.** Stored-copy check: README.md at the pin was last changed by commit a888ef43 (2026-11-25 15:45 -0700) and no later commit touches it, so the pinned README is the 25 November text and carries no v4 content. The stored copy is not on this machine, so no line-by-line diff was run. Every number and quotation in R-DP-01 to R-DP-03 was compared with the pinned README. README writes the cap as 2048 / 2048 B without a comma; the CEO brief writes '≤ 2,048-byte'.

### R-DP-02

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** (markup removed) README.md: 'DOPE v3 ranks first at 87.9 (4× sampling)'; 1,787 B; ARF 77.2; Gaussian copula 40.2; TVAE -3.9; CTGAN -69.2; 'A score of 100 matches a second real training sample.'; 'uncapped with library defaults'
- **Note.** All ten scores, the 1,787 B median and the quoted sentence match the pinned README (copy 96.1, bootstrap 91.2, independent marginals -22.2, label shuffle -16.4). The README's dagger footnote adds that every third-party file exceeds 2048 B and that applying the 2048 B cap penalty without re-fitting scores 0.0. The ledger uses U+2212 minus signs where the README uses hyphens.

### R-DP-03

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** (markup removed) README.md: 'paired difference vs ARF is +10.8 points (95% CI -3.5 to +29.5; interval includes zero)'; 'no formal differential privacy mechanism and not HIPAA de-identification'
- **Correction.** 'not de-identification' is broader than the file. README.md (line 105) says 'no formal differential privacy mechanism and not HIPAA de-identification'; docs/briefs/ceo-brief.md lines 11 and 56 also say 'not HIPAA de-identification'. Restore the word HIPAA.
- **Note.** The quoted +10.8 sentence matches the README exactly once its bold markers are removed. The dagger on the privacy half of the entry can be lifted: the README at the pin carries it (with HIPAA).

### R-DP-04

- **Status.** confirmed (ledger mark †).
- **What the files say.** (markup removed) docs/briefs/ceo-brief.md: 'Compile inside your firewall'; 'Review a ≤ 2,048-byte artifact'; 'Let external vendors build outside'; 'Score inside on real held-out data'
- **Note.** Section 2 of the brief lists these four steps. Step 3 reads 'Any number of vendors use the shared public dope tool to draw synthetic training rows from that tiny file, train and tune models normally, and return the trained models.' Step 4: 'Your team evaluates every returned model on real rows that never left your systems.'

### R-DP-05

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** (markup removed) ROADMAP.md: 'landed within noise on fresh splits (-0.37, 95% CI [-2.71, +1.72])'; 'ARF scores higher on regression (92.9 vs. 86.3)'; 'so synthetic rows remain easy to distinguish from real rows'
- **Note.** The quoted words match. ARF also leads on the held-out MLP auditor (77.0 vs. 65.1). The roadmap gives no unit for -0.37 and neither does the ledger. Future-work items are in section 1 item 4 ('add formal (ε, δ) differential privacy'; 'open a sealed confirmation panel') and the v4.0 row of section 4. The boosted-tree figure is called 'C2ST AUC' in the roadmap; the ledger says 'discriminator AUC'.

### R-DP-06

- **Status.** confirmed (ledger mark †).
- **What the files say.** (markup removed) ROADMAP.md: 'FIT-only by construction'; 'Support floor'; 'Never emit statistics backed by fewer than 10 fitting rows'; 'Zero raw-value echo'
- **Note.** ROADMAP.md section 3 says 'Respect the 5 Evidence Bank Invariants (enforced by tests)'. The ledger names three; the other two are 'Permutation & order symmetry' and 'Bounded & masked'. Do not print the three as the full list.

### R-DP-07

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** STATUS.md: 29 of 33 rows read 'selection_exposed_validation' and 'historical evidence; TDL unqualified'; MFS-v2, MFS-v3, MFS-v4 read 'historical'; TDL reads 'specified_unrun'.
- **Correction.** 'every listed result' is too broad. 29 of the 33 rows carry `selection_exposed_validation` and 'historical evidence; TDL unqualified'. The other four do not: MFS-v2 release score (`historical`, 'release score null'), MFS-v3 (`historical`, 'release score null'), MFS-v4 (`historical`, 'historical draft'), TDL (`specified_unrun`, 'unfrozen; no measured headline'). Safe wording: every listed DOPE, baseline and control result (29 rows).
- **Note.** The quoted phrase 'historical evidence; TDL unqualified' is exact. The file's own opening line: 'The v2 panel is selection-exposed validation. MFS-v2/v3/v4 release scores are historical and null; TDL is specified and unrun.' STATUS.md was last changed 2026-10-16.

### R-DP-08

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** (markup removed) bench/real-world/results/scoreboard/v4.0.0/README.md: PROMOTE on two DEV panels, HOLD on four; 'was already exposed, so it is a diagnostic only'; 'No panel meets it.'
- **Note.** The six-row table has PROMOTE for 'DEV v250, seeds 29-32' and 'DEV v250, seeds 49-52 (prereg v3)' and HOLD for the other four. The sentence marked as carried from the 24-chapter package is in this file itself: 'The pre-registered v4 bar was ΔTRG ≥ +0.020 with CI low ≥ +0.005, a null false-promote rate ≤ 0.05 and all guards. No panel meets it.' under 'Outcome: HOLD under the frozen v4 bar'. The scoreboard is headed 'DEV only'.

### R-DP-09

- **Status.** confirmed with correction.
- **Correction.** CHANGELOG.md lines 3–30. Version 4.0.1 keeps the 4.0.0 weights. Six development panels gained 0.5–3.4 transfer points over v3. The frozen scientific gate remained on hold.


### R-VX-01

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** (markup removed) README.md: '31.5× real time and 0.331 J/audio-s'; '2.2× the paired throughput of Zipformer INT8 at 57% of its energy per audio-second (paired R8 full-panel blocks)'; 'idle-subtracted core J per audio-second (CPU-domain registers only, not wall power)'
- **Note.** Both quoted sentences match once the README's bold markers are removed; 160 ms chunks, 60 MB INT8, 328 MB RAM and 'one pinned Zen 2 core' are in the README. Version caution: the figures are the v4.1.0 live results (CHANGELOG v4.1.0: 'live 31.5× real time at 0.331 J per audio-second, 2.22× Zipformer INT8's throughput at 57% of its energy'; README: live is 'unchanged since v4.1.0'). The README's final row is 'Isosyll v4.2.0 final' and it makes no claim for the v5.x runtime at the pin.

### R-VX-02

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** README.md: live 5.08 / 3.08 vs Zipformer INT8 5.25 / 3.03; '+0.09 [−0.12, +0.30] pp, inconclusive.'; final 14.8×, 0.721, 2.63; '−0.93 [−1.23, −0.66] pp'
- **Note.** The +0.09 interval is 'Unselected DEV C-half, v4.1 live vs. Zipformer INT8'; the −0.93 interval is the final pass 'On the unselected DEV C-half'. 0.721 J is above the Zipformer row's 0.593 J, so the closing sentence holds. The quoted words match character for character, including the U+2212 minus signs.

### R-VX-03

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** README.md: 'all 12 timed public CPU speech recognizers'; '§ = 73-clip timing subset, ‡ = shared-host H0 interim'; Zipformer INT8 14.0× 0.593; Moonshine Tiny Streaming 8.2× 1.096; Whisper.cpp Tiny 0.9× 10.216
- **Note.** Twelve comparator rows counted in the table (README lines 31 to 42) beside the two Isosyll rows. The three examples match the table.

### R-VX-04

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** (markup removed) docs/ultra/releases/v5.0.0.md: '(2026-11-30)'; '5 pairs × 3 conditions'; '−60.0%'; '−31.9%'; '+5.85%, explicitly disclosed'; 'p95 = 23.4 ms'; 'remains under investigation (bursts 6–10 produced no partial events despite active forwarding) and is not claimed as a soak pass.'
- **Note.** All figures match. Case only: the file reads 'descriptive 5-pair medians, no whole-machine or statistical-significance claim' (lower case, mid-sentence); the ledger capitalises the first letter. The ledger's ellipsis drops '(bursts 6–10 produced no partial events despite active forwarding)', which is material. The paired acceptance ran on commit d303ca28, 'identical runtime code to v5.0.0 except version string', on macOS 15.7.5. The release record says 'app CPU energy' and 'RUSAGE_INFO_V6 process CPU energy'. Runtime label: this record describes v5.0.0 correctly, but the jsr pin itself is crate version 5.2.0 (see summary).

### R-VX-05

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** (markup removed) README.md: 'Bit-exact pure-Rust engine. No external runtime or BLAS'; 'identical transcripts across 18 cross-ISA witness runs'; 'We are not reporting personal-adaptation results here'; 'License: Apache-2.0'
- **Note.** README: 'Every number in this README and in the paper is generated from docs/paper/data/: evidence rows plus receipts pinned by sha256 in docs/paper/data/raw/MANIFEST.txt'. The ledger's 'pinned evidence rows' compresses that: the sha256 pin is on the raw receipts, and docs/paper/data/README.md says curated.json holds 'Numbers that exist only in docs'. LICENSE is Apache License 2.0 and the workspace license is Apache-2.0.

### R-VX-06

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** (markup removed) README.md: '77.4× real-time (2.80 ms compute TTFB, 82.9 ms True Audible TTFA, 81.1 MB peak RAM, 2.48% neutral whisper-large-v3-turbo WER)'; '(1.68–3.43)'; '29.4× RT (7.03 ms TTFB, 87.0 ms True Audible TTFA'
- **Correction.** The ledger expands TTFB as 'compute time to first buffer'. The README never expands 'compute TTFB'. The paper source at the pin (docs/paper/sections/protocol.tex) defines TTFB = t_first_pcm - t_request ('first-byte arrival'), that is, time to the first PCM audio; the ledger's own R-VX-10 says 'time to first audio'. Use the project's definition or 'first audio'. Every number matches.
- **Note.** 'True Audible TTFA' is exact. No human listening panel: the README has no listening test or MOS; its only 'human' hit is 'export WAVs for human or AI listening' (a feature) and its 'panel' hits are prompt sets (dev_panel, adversarial_panel). Metrics reported are buzz dB, mel ripple, periodicity, PESQ-WB, STOI, MCD, mel L1 and recognizer WER. Cargo.toml workspace version is 1.1.0.

### R-VX-07

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** (markup removed) README.md: 'pinning neverhuman/jsr (v5.2.0) and neverhuman/xsr (v1.1.0)'; '160–900 ms'; '300 ms merge window'; '6-lane causal log (heard | known | thought | did | said | meta)'; 'cloud requires explicit allow_cloud = true'
- **Note.** Every element of the entry is in the README (floor control, 256-tap NLMS AEC, 2-stage barge-in, spoken_text vs unspoken_text on a hard interrupt, Private Mode, tape redact, Policy Gate, sealed splits H(conversation_id) mod 100, gates G1-G7, adapter promotion/rollback). pins.toml and Cargo.toml at the isr pin name jsr rev 5b69bf1a92507140e4d40baa68c5b431c9d26a1e as v5.2.0 and xsr rev 491381dfeba207b4fc62cc86bb65d703758e08d4 as v1.1.0: the same revisions the ledger pins, which is why the ledger's 'runtime v5.0.0' label for jsr needs correcting (see summary).

### R-VX-08

- **Status.** confirmed with correction (ledger mark †).
- **What the files say.** (markup removed) bench_e2e.rs: 'M8: First audible speech sample (> audible_dbfs) at playback'; bench_interrupt.rs: 'Simulates a 32 ms delayed 3-tap room echo of the assistant's speaker output for 1.0 s'
- **Correction.** The third sentence, 'Room playback through a loudspeaker and microphone is not yet tested', is not stated in either named file or anywhere else read at the pin (README.md and docs/testing.md were read; docs/architecture.md, docs/release.md, docs/boundaries.md, AGENTS.md and the ops/demo scripts were searched for room, loudspeaker, microphone, echo, 'not yet', untested, simulat). The files show only that these two benchmarks use synthetic signals: M8 is computed from the synthesized PCM stream with no microphone capture, and the echo is built by simulate_room_echo (32 ms delay, 3 taps). Reword to 'neither benchmark plays audio through a loudspeaker and microphone'. A comment in crates/isr-audio/src/barge_in.rs (duck_settle_frames) cites '160 ms real MacBook CoreAudio DAC+room+mic settle', so some real-device observation exists; 'not yet tested' is an inference from absence.
- **Note.** First two sentences confirmed. bench_e2e.rs computes M8 in software as max(chunk_ready_time, M7 + leading_silence_ms). bench_interrupt.rs is headed 'Deterministic open-speaker barge-in & NLMS AEC benchmark' and mixes a user WAV onto the simulated echo. Both files exist at the pin at the ledger's paths.

### R-VX-09

- **Status.** not checkable (ledger mark †).
- **What the files say.** Cross-check only. README.md: 'identical transcripts across 18 cross-ISA witness runs'; Zipformer INT8 0.593; Whisper.cpp Tiny 10.216; v5.0.0.md: 'p95 = 23.4 ms'
- **Note.** The ledger names a supplied specification, not a repository file. Every figure in the entry is also in the pinned jsr: 18 cross-ISA witness runs, 60 MB INT8, 328 MB RAM, 0.593 J (Zipformer INT8), 10.216 J (Whisper.cpp Tiny) in README.md; p95 23.4 ms in docs/ultra/releases/v5.0.0.md. 'Nearest streaming baseline' is the ledger's reading of the Zipformer row.

### R-VX-10

- **Status.** not checkable (ledger mark †).
- **What the files say.** none (source is a supplied file); the pinned xsr README has no 4.14, 4.15, 863, 1,099, 9.78, 72.0 or 'v4.0.0'
- **Note.** The xsr repository at the pin is v1.1.0 only (Cargo.toml version 1.1.0; isr pins v1.1.0), so the later versions in this entry are not in it. Do not borrow two lookalikes from the pinned README: its only 'v5.0.0' is 'isosyll v5.0.0' (the JSR recognizer used as a second judge), and its only '48 kHz' is the playback resampler (16 to 48 kHz), not a model output rate. 'No listening panel' is consistent with the pinned README for v1.1.0.

### R-VX-11

- **Status.** confirmed with correction.
- **Correction.** README.md, measured on one pinned core paragraph. The live release missed its registered edit gates. The owner decided to release. The final pass met its gates.


### R-VX-12

- **Status.** not checkable (ledger mark †).
- **What the files say.** Cross-check only. research/H51_engine_efficiency/pq/README.md: '129 distinct matrices, 55.2 → 27.6 MB per step'; 'INT8 at M = 4 is already about as compute-bound as it is bandwidth-bound'
- **Note.** The ledger names supplied proposals, not repository files. Arithmetic: (4.03 - 3.77) / 3.77 = 6.9%, so 'within 7%' holds. Pinned jsr records agree in part: 55.2 MB INT8 (27.6 MB at 4 bits) and 'about as compute-bound as it is bandwidth-bound' at chunk 4 (hot compute '3.8–4.2 ms vs 4.06 ms of DRAM time'). I did not find 3.77 ms and 4.03 ms as a compute and fetch pair. Two cautions: docs/ultra/NEXT_WAVES_PROPOSAL.md says 'We are compute-bound' (batching amortises at most 8% on Zen 2), and the pinned code already has a live phoneme head (crates/ultra-engine/src/phone_head.rs; --phonemes off|on, default off, from commits labelled v5.1.0 and v5.2.0), so 'phonetic outputs beside text' is not purely unbuilt; neither is in the README or CHANGELOG.

### R-OT-01

- **Status.** confirmed with correction (ledger mark ✓).
- **What the files say.** docs/agent-forge.md: 'Claude and Codex sessions and Jarvi share the dedicated `agent-forge` account. It is a service account (`kind: service`)'
- **Correction.** The file does not say what Jarvi is. It says only that Claude and Codex sessions and Jarvi share the dedicated agent-forge service account. 'The name of an agent' is the ledger's inference from the account's purpose (file title: 'Agent forge identity, phase 0'). Safe wording: Jarvi shares the agent-forge service account with Claude and Codex sessions.
- **Note.** A search of jeryu-deploy README.md, AGENTS.md and docs/README.md and of admiralty README.md, captains/COMMON.md, captains/[project code name]_BRIEF.md and captains/MODEL_ROUTING_PLAYBOOK.md found no other mention of Jarvi. The file names accounts alton, alton2 and pragent (see sanitization list). Commit date 2026-11-03 matches section 1.

### R-OT-02

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** captains/captain_[project code name]_BRIEF.md: 'ALL 16 engineering gates plus the 10 RS-karambit-v2 hard gates'; 'w313 qualified 0/4; no certified design yet'; 'this snapshot is not a live merge-readiness assertion'
- **Note.** The file says 'karambit design'; the ledger writes 'knife design' (a karambit is a knife; R-OT-04 says 'hand-tool'). The brief says '0/4' and does not say what the four are. The pipeline words are 'a fully automated, reproducible ./evolve.sh pipeline'. The file is full of paths, host names, account names and model names (see sanitization list); commit date 2026-12-01 matches section 1.

### R-OT-03

- **Status.** confirmed (ledger mark ✓).
- **What the files say.** captains/: [project code name] '~34/160 tasks'; DOPE 'Progress 5/65'; [project code name] '66-task self-play work plan'; [project code name] brief 'no single work-plan file yet'; addendum2_[project code name].md '31 tasks are IN_PROGRESS in WORKPLAN.md'
- **Note.** Counts: [project code name] V5 'Progress ~34/160 tasks recorded done'; DOPE unified-spec 'Progress 5/65 (all 5 planning tasks P00-P04 done; 0/60 implementation)'; [project code name] 'Drive the 66-task self-play work plan' and 'Progress 0/66'. [project code name] has no task total anywhere read: its brief says 'There is no single work-plan file yet' and makes writing docs/WORKPLAN.md the first deliverable; captains/addendum2_[project code name].md later refers to 'WORKPLAN.md' with '31 tasks' in progress. Do not give [project code name] a count. All briefs are dated 17 October 2026 ([project code name] also carries 21 October owner orders).

### R-OT-04

- **Status.** not checkable (ledger mark †).
- **What the files say.** none (source is a supplied file)
- **Note.** Source is a supplied file, not a repository file. One cross-reference holds: the admiralty [project code name] brief says 'w313 qualified 0/4' (R-OT-02), but it does not say the four were 'candidates'. The version v6.1.2, the 247 islands, 296,400 evaluations and the scores have no counterpart in a repository I could read.

### R-OT-05

- **Status.** confirmed with correction.
- **Correction.** Replayed both tools/experiments screen scripts against pinned Git objects. Both outputs matched evidence/experiments byte for byte. Eight wins in eight pairs at 768,384 evaluations per arm and seed. Zero in ten at 450. Different endpoints, no pooled estimate or physical claim.


### R-OT-06

- **Status.** not checkable (ledger mark †).
- **What the files say.** none (source is a file in a supplied archive)
- **Note.** Source is a file from an archive, not a repository. Wording flag only: 'test ROC-AUC intervals cross zero' cannot be literal for an AUC (which does not sit near zero); presumably the interval for the difference from the baseline crosses zero. Confirm against the file. The ledger itself says permission and an ethics check are needed before print (A-21).

### R-OT-07

- **Status.** not checkable (ledger mark †).
- **What the files say.** none (source is a supplied file)
- **Note.** Source is a supplied file and an external study, not a repository file. The ledger itself says metric and units are to be confirmed from the primary.

### R-OT-08

- **Status.** not checkable (ledger mark †).
- **What the files say.** none (source is a supplied file)
- **Note.** Source is a supplied file about a manuscript the ledger says was not seen. Two different ranks out of 98 appear across entries (7 for the bounded probe here, 14 for the sealed first-move result in R-EZ-03); keep them apart in prose.

### R-EZ-01

- **Status.** confirmed with correction.
- **Correction.** EurekaZero.tex lines 462, 915, 1029 and 1374. Warm synthetic source return had a median of case medians of 13.26 ms. Numerical utility belongs to a separate track.


### R-EZ-02

- **Status.** confirmed with correction.
- **Correction.** EurekaZero.tex lines 480 and 1378. Ten successful builds, one optimized compilation per case, median 0.394 seconds.


### R-EZ-03

- **Status.** not checkable (ledger mark †).
- **What the files say.** none (source is a supplied file)
- **Note.** Source is a supplied evidence file about a manuscript the ledger says was not seen. Internal arithmetic holds: 353 wins + 247 closest losses = 600, the displayed atlas size.

### S-01

- **Status.** confirmed (ledger mark none).
- **What the files say.** Playbook: "Issued: Oct 17 2026, ~9:45 PM MDT" | "Applies to captain_[project code name], captain_dope, captain_[project code name], captain_[project code name] and every worker they own." | "The point is to buy more lanes with the same quota"
- **Note.** Matches R-AD-06. "Late evening" is the scene's gloss on a local time of about 9:45 PM MDT; the same instant is about 03:45Z on 18 October, so the night is 17 October local and 18 October UTC. The 21 October owner order at the head of the same file post-dates the scene; keep it out of this scene.

### S-07

- **Status.** confirmed with correction (ledger mark none).
- **What the files say.** legacy-metric-dictionary.md: "Self-reported selected ledger cohort; early pre-unification values counted `started` and are not comparable. Do not present as independently verified acceptance."
- **Correction.** The scene says the entry says not to present the metric "as verified acceptance". The file says "Do not present as independently verified acceptance." The word "independently" matters: the pass label is the captain's own check (playbook 4e: "`pass`: you (the captain) checked the success criteria and they passed"), so the rate is verified by the lead but not independently. Use the exact words, and add the other half of the label: "Self-reported selected ledger cohort".
- **Note.** The entry sits in docs/architecture/legacy-metric-dictionary.md ("Legacy metrics and import boundaries"), the repository's dictionary for the legacy dashboard's metrics, and `luna_fp_rate` is a column of the dashboard history export (data/history README). The dictionary also says it "does not ... certify the old metric formulas".

### S-13

- **Status.** confirmed (ledger mark none).
- **What the files say.** Playbook section 1: "T4 requires a written justification." "Before launching it, add a line to the lane's CHANGELOG and the coordination log: `ASTRA JUSTIFICATION <task>: <why T3 is insufficient, attempts so far, evidence path>`."
- **Note.** All three required elements are present (why the tier below is insufficient, attempts so far, evidence path). Scope it to the Codex ladder: T4 is gpt-6-astra, "LAST RESORT: T3 failed twice, or a defect only Astra can plausibly solve". Equivalent lines exist for Claude C3 ("FABLE JUSTIFICATION <task>: ...") and Grok G3 ("GROK XHIGH JUSTIFICATION <task>: ..."), and the playbook says Codex credits and Claude dollars cannot be compared, so "the most expensive model" is only safe as "the top tier of the Codex ladder". The file instructs captains to add the line; it does not describe a mechanism that blocks a launch without it.

### S-15

- **Status.** confirmed with correction (ledger mark none).
- **What the files say.** data/history/README.md: "Ledger format unification at 2026-10-18 ~05:00Z" | "The collector also counted a task's first event, including `started`, when computing `luna_fp_rate`." | "artificially low**, around 11% instead of ~90%+." history.csv: 04:55:28Z 7.3; 04:58:09Z 97.1
- **Correction.** Three limits. (1) The README does not say the collector was changed at about 05:00Z or when it stopped counting `started`; it says early values are "artificially low" because of that counting and dates the schema unification (playbook section 9 heading: "Schema unified 11:00 PM MDT", which is 05:00Z). That the collector "stops counting `started`" then is an inference. (2) "about 11%" is the README's figure; the snapshots fall from 11.8 (04:17:32Z) to 7.3 (04:55:28Z) before the step, and the step lands at 04:58:09Z (97.1), two minutes before 05:00Z. Afterwards all 332 snapshots read 95.5–97.8. (3) "The fleet did not change. The definition did." is not in the file; the supporting data point is that luna_fail_total reads 3 on both sides of the step.
- **Note.** README: "before that, two schemas coexisted (see `source_format`)". In the CSV, legacy_s9 rows run 03:41:00Z to 05:25:48Z (14 in the 05:xx hour), so the unification is approximate. Routing had changed earlier, at about 03:43Z (README).

### S-16

- **Status.** confirmed (ledger mark none).
- **What the files say.** model_usage.csv header: "ts,project,task,screen,host,tier,model,effort,outcome,escalated_to,reason,tokens,source_format,class,attempt,minutes". Read-only tally of the file: 223 first judged on gpt-6-luna (216 pass); 78 + 50 others; 4 luna rows carry tokens.
- **Note.** Reproduced from the file: 216 of 223; 128 = 78 (gpt-6.1-sol, 77 pass) + 50 (other models, 48 pass); the four rows that carry tokens are the 4 of 683 gpt-6-luna rows (8 of 1,126 overall). By-project pairs, if the scene prints them: [project code name] 61/61, [project code name] 47/47, dope 39/41, [project code name] 33/36, admiralty 35/36, [project code name] 1/2; the last is a label, not a project (see R-AD-18). 216/223 = 96.86%, while the dashboard's last snapshot reads 96.8 (R-AD-17).

### S-17

- **Status.** confirmed with correction (ledger mark none).
- **What the files say.** deploy docs/release.md: Authenticated, repository-authorized `POST /repos/{owner}/{repo}/releases` returns `501 Not Implemented`; it creates neither a release nor a Git tag. // deploy crates/jeryu-api/API_SURFACE.md: `GET /repos/{o}/{r}/releases` returns an empty compatibility collection.
- **Correction.** Wider than R-JY-13 supports. The 501 answers release creation only: Authenticated, repository-authorized POST /repos/{owner}/{repo}/releases returns 501 Not Implemented (docs/release.md L20-21), while GET /repos/{o}/{r}/releases returns an empty compatibility collection (API_SURFACE.md L36-38; releases.rs list_releases). Not yet is the document's wording (does not yet store); the response body says Hosted release creation is unavailable on this forge. A release request should read a request to create a release.
- **Note.** A forge that speaks an incumbent's dialect is supported by README L9 (R-JY-01). The code agrees with docs/release.md: releases.rs create_release answers 501 after the repository lookup (an unknown repository gets the lookup error instead). Keep in view that the README lists releases among the forge's features (L7-8) and Signed releases among its highlights (L75-76); the sources do not say whether those include hosted release resources, so the Failure File should not imply the README is silent or wrong.

### S-21

- **Status.** confirmed with correction (ledger mark none).
- **What the files say.** Playbook head: "`[project code name]-model-guard.sh` terminates any of them working in a [project code name] checkout on [host]/2/3 and logs it to". [project code name] brief: "Never launch codex, agy, gemini, grok or local models for [project code name]. `[project code name]-model-guard.sh` kills them."
- **Correction.** The last sentence, "Policy enforced by a process, not a paragraph.", is stronger than the files. At the pin there is only the paragraph: three documents name [project code name]-model-guard.sh and say what it does; the script and any log of a termination are not in the repository. Write that the order says a guard terminates and logs other providers' agents; do not describe a termination as having happened.
- **Note.** Order is dated 2026-10-21. Banned for that project: codex/gpt, agy/gemini, grok and local models (Ornith, ollama); scope is checkouts on three hosts. Escalation is allowed only within Claude ("Haiku 5.5 -> Opus 5.5"). "Ends" in the scene = "terminates" in the playbook.

### G-AD

- **Status.** confirmed with correction (ledger mark none).
- **What the files say.** planner.rs: "Read-only Planner driver with static linting (`PL001`–`PL013`)"; release-status.md: "Implement and qualify the `isolated` OCI container runner"; single-binary.md: "copies `bin/admiralty`, `bin/admiraltyd` and `bin/admiralty-observe`"
- **Correction.** Four cells say more than the files. (1) "deterministic plan lint before any token is spent": the planner is itself a model run (planner.rs propose_plan launches the planner, then lint_plan, with repair rounds, three planner runs at most by default), so lint runs after planner tokens are spent and before any worker runs; say "before any worker token is spent". (2) "The comparative benchmark has never run with live providers": the files list live-provider runs as still to "Implement and qualify" and hold no benchmark result; "never" is an inference. (3) "a published first-pass count (R-AD-18)": the project publishes the rate series and event rows; the 216-of-223 count is this edition's tally. (4) "No Python; one binary": README says "The repository has no Python" (but see R-AD-13: Python source ships as data for a remote probe) and that `cargo xtask dist` builds "one self-contained `admiralty` executable", while single-binary.md says dist copies three executables.
- **Note.** Other cells match: general native coding execution unqualified; admission, settlement and restart recovery are components, not a composed path (release-status.md); `trusted_local` isolation with container and remote runners in Phase 3; fleet ran on GNU Screen lanes (harness-migration.md "Legacy Screen Captains"; CSV screen names like 2403925.dope_w1_c01_codex); unknown is not zero (economics.md, models.md); requested and observed kept separate (README); no published, qualified binary release or installer (README line 42). "How it closes" cells are proposals, not facts.

## Sanitization

The four readers listed 34 kinds of name in the pinned files that must never print: the fleet's host names and machine directories, absolute and home paths, forge host names, account and organization names outside repository links, mirror repository names, and third-party repository owners and account handles in the audit paper's data. The verifier's private-terms list (kept outside this public repository) carries them; L11 fails a chapter that prints one.

<!-- Private names are redacted to their labels, as in the evidence packs. An unredacted copy for local reproduction is kept outside Git, under the repository's .agent/private/ folder. -->

### X-18

- **Status.** confirmed with correction.
- **Correction.** SWE-agent, ACI design principles, first principle. Paraphrase the recommendation for simple actions with few options. No scope claims about other products.


### X-21

- **Status.** confirmed with correction.
- **Correction.** DORA delivery metrics guide, five metrics. SLSA tracks and source provenance. No claim of a particular implementation level.


### X-23

- **Status.** confirmed with correction.
- **Correction.** GitHub risks and mitigations, human review before merging. The cloud agent cannot approve or merge. GitLab Duo Agent Platform, reviewer recommendations. No assertion about requester approval.

### X-08

- **Status.** confirmed with correction.
- **Correction.** arXiv 2605.23204 and 2605.18661 abstracts. Workflow phases, automated research and critique. Survey scope only.

### X-09

- **Status.** confirmed with correction.
- **Correction.** arXiv 2606.13662 abstract. EurekAgent frames environment engineering for iterative discovery.

### X-10

- **Status.** confirmed with correction.
- **Correction.** arXiv 2610.05334 abstract. AgentDiscover records attempts and relationships in a server-maintained database.

### X-11

- **Status.** confirmed with correction.
- **Correction.** arXiv 2605.15221 abstract. Fixed-token comparison of breadth and depth. Removed the unverified poster and packing details.

### X-12

- **Status.** confirmed with correction.
- **Correction.** arXiv 2601.21649 abstract. Peng et al. study 4B repository experts. Removed the specific release date.

### X-13

- **Status.** confirmed with correction.
- **Correction.** arXiv 2510.22075 abstract. Zhu et al. describe the 32B repair study and failure to generalize across environments.

### X-14

- **Status.** confirmed with correction.
- **Correction.** arXiv 2508.03501 abstract. Golubev et al. use a 72B model with execution feedback.

### X-16

- **Status.** confirmed with correction.
- **Correction.** Recursive, Introducing Flint, opening description, and First Steps Toward Automated AI Research, benchmark table. Rounded 40B total and 2.5B active. No licensing or aggregate training cost conclusion.

### X-17

- **Status.** confirmed with correction.
- **Correction.** Google DeepMind AlphaEvolve announcement, kernel optimization section. Removed the repository date and implementation claim.

### X-19

- **Status.** confirmed with correction.
- **Correction.** MotherNet arXiv 2312.08598 abstract. Generates child network weights from a training set. No extrapolation to source generation.

### X-20

- **Status.** confirmed with correction.
- **Correction.** SWE-smith 2504.21798 and SWE-Gym 2412.21139 abstracts for training tasks. QLoRA 2305.14314 abstract for frozen quantized weights and adapters. No claim of internal deployment.

### X-22

- **Status.** confirmed with correction.
- **Correction.** USCO NewsNet 1060, Supreme Court docket 25-449, USPTO revised guidance notice, WIPO Guide to Trade Secrets and Innovation publication 4748 (2024), UKSC 2021/0201, GOV.UK report of 18 March 2026, EPO J 8/20, EUR-Lex 32009L0024 and WTO TRIPS Article 39.2(b). Bibliographic and scope check only. Counsel still required.

### X-25

- **Status.** confirmed with correction.
- **Correction.** VEOX Research, Unnatural Selection, seven-dataset comparison and EEG Eye State example. Author-affiliated description of entropy weighting only. Removed timing, mock-code and independent validation assertions.
