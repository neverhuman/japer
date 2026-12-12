## A Thesis You Can Test {#sec-12-13}

Chapter 4 named three remedies. Here we state the second, the code platform, as a falsifiable bet. <!-- spine --> <!-- index: T-05; Thesis -->

> **Thesis.** I believe the incumbent code platforms were built for human-paced change, and an agent-native forge can replace them with full compatibility. <!-- T-05 -->
>
> **Evidence today.** Exact-head gating, non-approving agent tokens, one tested CLI client version over REST, and a completed 120-PR local merge-queue replay (E-10), balanced against protocol, release-hosting, mirroring, and identity gaps noted below. <!-- T-05 R-JY-04 R-JY-05 R-JY-06 R-JY-11 R-JY-13 R-JY-14 E-10 -->
>
> **Test.** Live client-version parity matrices and migration rehearsal under E-5, plus one-day production forge telemetry under E-10 comparing incumbents against an agent-native forge. <!-- E-5 E-10 -->

### What an Agent-Native Forge Should Do Better {#sec-12-13-1}

This thesis turns on identity, exact-head integration, and queue mechanics under machine volume rather than raw Git storage speed. At reviewed 2026 snapshots, Jeryu enforces exact-head gating on `main`, scopes non-approving agent accounts, supports one pinned CLI version over REST, and exposes a small read-only GraphQL subset alongside a TypeScript web app [@jeryu-readme; @jeryu-graphql; @jeryu-agent-forge]. <!-- R-JY-01 R-JY-02 R-JY-05 R-JY-09 R-JY-11 R-JY-14 --> Because I built Jeryu, treat this thesis as an active engineering bet awaiting live fleet receipts. <!-- spine --> <!-- index: Jeryu; Engine Room -->

> **Engine Room.** Field Reference: Exact-Head Gating and Agent-First Forge Design (Jeryu, reviewed December 2026) [@jeryu-readme; @jeryu-graphql; @jeryu-scorecard]. <!-- R-JY-01 R-JY-02 R-JY-13 -->
>
> **What it is.** An Apache-2.0 local-first Git forge illustrating exact-head gated merges, dedicated non-approving agent principals, and explicit unknown-over-zero scorecards. <!-- R-JY-01 R-JY-02 R-JY-07 -->
>
> **Wins.** Enforces exact-head `main` advances, verifies published release installers, and supports one pinned CLI client over REST without pretending unsupported operations work [@jeryu-readme; @jeryu-scorecard]. <!-- R-JY-02 R-JY-05 R-JY-14 R-JY-16 -->
>
> **Gaps.** Open Edge: GraphQL remains read-only, hosted releases return `501`, downstream mirroring is unfinished, and Phase 0 still shares one service account [@jeryu-release; @jeryu-agent-forge; @jeryu-merge-queue]. <!-- R-JY-04 R-JY-05 R-JY-06 R-JY-09 R-JY-13 -->
>
> **Blocker.** Live client-version parity, hosted release storage, and per-agent account retirement remain open ahead of production forge replacement. <!-- B-06 B-03 -->
>
> **How it closes.** Complete live E-5 compatibility matrices and production E-10 queue comparisons, retire the shared service account, and track pinned revisions in the companion repository. <!-- E-5 E-10 B-03 -->

### The Measurements That Would Show It {#sec-12-13-2}

Two protocols settle T-05 cleanly. Experiment E-5 runs a frozen client-version parity matrix and live migration rehearsal, while Section 12.6's local E-10 replay awaits a live production-host comparison across rebases, wasted runs, queue wait, total integration time, and human review minutes. <!-- E-5 E-10 B-06 --> T-05 loses wherever an incumbent matches those numbers under equal exact-head rules, or where missing endpoints return `501`. <!-- E-5 E-10 --> Write your stop criteria before starting any 30-day pilot. <!-- illustrative --> <!-- index: E-5; E-10; B-06; My Advice -->

> **My Advice.** As of December 2026, keep your incumbent platform until your own queue telemetry shows it is the bottleneck. <!-- spine --> I view current incumbent hosts as legacy platforms built around human-paced pull requests, and I expect fleet operators to evaluate agent-native forges once parity matrices exist. Skip switching on a tagline or feature list. Migrate only when a tested matrix for your pinned client versions covers every operation your team relies on.
