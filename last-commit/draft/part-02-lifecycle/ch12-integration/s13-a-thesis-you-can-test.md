## A Thesis You Can Test {#sec-12-13}

Chapter 4 named three architectural remedies. Here I state the second, the code platform, as a falsifiable engineering bet. <!-- spine --> <!-- index: T-05; Thesis -->

> **Thesis.** I believe the incumbent code platforms were built for human-paced change, and an agent-native forge can replace them with full compatibility. <!-- T-05 -->
>
> **Evidence today.** Exact-head gating, non-approving agent tokens, one tested CLI client version over REST, compiled local CI with cache receipts, and a completed 120-PR local merge-queue replay, balanced against read-only GraphQL, `501` hosted releases, and unfinished mirroring noted below. <!-- T-05 R-JY-04 R-JY-05 R-JY-06 R-JY-11 R-JY-13 R-JY-14 E-10 -->
>
> **Test.** Live client-version parity matrices and migration rehearsal beside one-day production forge telemetry comparing incumbents against an agent-native forge. <!-- E-5 E-10 -->

Let me settle the positioning directly. **Jeryu** (`https://github.com/neverhuman/jeryu`, pinned release `jeryu-v5.0.0-split.0`, Apache-2.0, implemented entirely in Rust) is an **agent-native Git forge and GitHub replacement**, built on **forge now, change model next** [@jeryu-github]. <!-- R-JY-01 --> Its `v5.0.0-split.0` internal architecture combines six core subsystems around Git [@jeryu-github; @jeryu-scorecard]. <!-- R-JY-01 R-JY-02 --> Sandboxed web terminals isolate agent shells behind read-only root filesystems, PID and memory caps, `no-new-privileges`, per-session credential seeding, and live PTY streaming [@jeryu-github; @jeryu-workcell]. <!-- R-JY-08 --> A GitHub-compatible REST edge (`gh` CLI compatible) drives branch protection, linear-history gating, and an exact-head merge endpoint refusing to advance `main` without green checks [@jeryu-github; @jeryu-readme]. <!-- R-JY-02 R-JY-14 --> A local CI engine compiles workflows to an intermediate representation (IR) on self-hosted runners tested against adversarial sandbox-escape and cache-poisoning matrices, backed by a content-addressed build cache with poisoning defenses and cryptographic receipts [@jeryu-github]. <!-- R-JY-01 R-JY-12 --> Codegraph and MCP impact oracles flag blast radius and repeated-code clusters, while release pipelines emit `SHA256SUMS`, `cosign` signatures, SBOMs, provenance, and rollback evidence [@jeryu-github]. <!-- R-JY-02 R-JY-16 --> Table 12-4 contrasts that architecture against legacy platforms. Because I built Jeryu, treat this comparison as a falsifiable bet awaiting live production receipts. <!-- spine R-JY-01 R-JY-02 --> <!-- index: Jeryu; Engine Room; My Advice -->

Table: Table 12-4. Legacy Git forge (GitHub/GitLab) versus agent-native forge (Jeryu) across six control-loop surfaces. <!-- R-JY-01 R-JY-02 -->

| Control-loop surface | Legacy Git forge (GitHub/GitLab) | Agent-native forge (Jeryu) |
| ------------------------------- | ----------------------------------------------------- | ---------------------------------------------------------- |
| Merge authority | Branch-tip checks where `main` can merge stale bases | Exact-head provisional tree, `main` moves only green |
| Queue mechanics | Eager client rebasing or bolt-on serial queues | Dedicated warm-cache gate host and speculative merge queue |
| Auditor governance | Advisory CI scripts editable inside the PR branch | Centrally pinned governed auditor with cache receipts |
| Agent identity | Shared bot PATs or human tokens blurring blast radius | Non-approving agent accounts, workcells, single MCP edge |
| Delivery telemetry / scorecard | Merged-PR counts where missing metrics read zero | Event log, Flow/Yield/Scorecard, 14-day outcomes, `unknown` |
| Rollback / release record | Git tags and expiring CI logs detached from config | Composite digest `D1`, signed provenance, cold `D0` switch |

> **Engine Room.** Field Reference: Agent-Native Git Forge Architecture (Jeryu `v5.0.0-split.0`, reviewed December 2026, `https://github.com/neverhuman/jeryu`) [@jeryu-github; @jeryu-readme; @jeryu-graphql; @jeryu-scorecard]. <!-- R-JY-01 R-JY-02 R-JY-13 -->
>
> **What it is.** An Apache-2.0 local-first Rust Git forge combining hardened sandboxed web terminals (read-only rootfs, PID/memory caps, `no-new-privileges`, PTY streaming), exact-head merges over a `gh`-compatible REST edge, IR-compiled local CI with adversarial escape and cache-poisoning tests, content-addressed cache receipts, Codegraph/MCP impact oracles, and `cosign`/SBOM signed releases [@jeryu-github; @jeryu-scorecard]. <!-- R-JY-01 R-JY-02 R-JY-07 R-JY-16 -->
>
> **Wins.** Refuses to advance `main` without exact-head green checks, verifies signed release installers, serves pinned `gh` REST workflows, and prints explicit `unknown` cells instead of fake zeros [@jeryu-github; @jeryu-readme; @jeryu-scorecard]. <!-- R-JY-02 R-JY-05 R-JY-14 R-JY-16 -->
>
> **Gaps.** Open Edge: GraphQL stays read-only, hosted releases return `501`, outbound GitHub mirroring is unfinished, and Phase 0 deployments retire shared service accounts in favor of per-agent tokens [@jeryu-release; @jeryu-agent-forge; @jeryu-github]. <!-- R-JY-04 R-JY-05 R-JY-06 R-JY-09 R-JY-13 -->
>
> **Blocker.** Live multi-client compatibility matrices, hosted release storage, and production host-to-host queue telemetry await publication ahead of full cutover. <!-- B-06 B-03 -->
>
> **How it closes.** Publish live client-version matrices and production queue comparisons against incumbents while tracking pinned split releases in the companion repository. <!-- E-5 E-10 B-03 -->

> **My Advice.** As of December 2026, stay on your incumbent forge until your own queue telemetry shows it is the bottleneck. <!-- spine --> Skip switching on a tagline. Launch a shadow-forge pilot the week any of four operational triggers bites: you need a centrally governed auditor at the merge gate that agents cannot edit, per-agent non-approving principals with tight revocation, a 14-day Delivery Scorecard refusing fake zeros, or speculative queue relief from rebase storms. <!-- spine --> Cut over only once a tested compatibility matrix covers every pinned client operation your team relies on.
