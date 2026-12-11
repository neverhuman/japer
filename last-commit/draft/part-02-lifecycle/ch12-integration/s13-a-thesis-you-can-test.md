## A Thesis You Can Test {#sec-12-13}

Chapter 4 named three remedies. This section states the second, the code platform, as a falsifiable claim [DECISION: D-34]. <!-- spine --> <!-- index: T-05; Thesis -->

> **Thesis.** I believe the incumbent code platforms were built for human-paced change, and an agent-native forge can replace them with full compatibility. <!-- T-05 -->
>
> **Evidence today.** Exact-head gating and one tested CLI client version over REST, balanced against inspected protocol, release-hosting, queue, mirroring, and identity gaps itemized in the Engine Room below. <!-- T-05 R-JY-04 R-JY-05 R-JY-06 R-JY-11 R-JY-13 R-JY-14 -->
>
> **Test.** E-5 (local parity harness built, production matrix unrun) and E-10 (local Git queue benchmark complete, one-day production comparison open) [E-5] [E-10] [EXPERIMENT NOT RUN]. <!-- E-5 E-10 -->

### What an Agent-Native Forge Should Do Better {#sec-12-13-1}

This thesis rests on trust, identity, and exact-head integration invariants under automated load, independent of raw Git storage speed. Incumbents may narrow or close that gap before print. At its pinned commits, Jeryu supports exact-head gating on `main`, dedicated agent accounts issuing scoped tokens that can't approve, one named version of the incumbent's command-line client via a REST dialect [DECISION: D-24], and a small read-only GraphQL subset [@jeryu-readme; @jeryu-graphql; @jeryu-agent-forge]. <!-- R-JY-01 R-JY-02 R-JY-05 R-JY-09 R-JY-14 -->

The Engine Room below consolidates every inspected capability and open gap across Jeryu's eleven-repository map, where a TypeScript web app also rules out any single-language label [@jeryu-readme]. <!-- R-JY-11 --> Because I built Jeryu, I treat this thesis as a bet awaiting live measurements instead of a settled verdict [AUTHOR: approve]. <!-- spine --> <!-- index: Jeryu; Engine Room -->

> **Engine Room.** Jeryu, the reference forge: portal `jeryu-v5.0.0-split.0` (`ddad62bee9e3`) and deployment repository (`e86e44fbef08`), inspected on December 10 and December 11, 2026. <!-- R-JY-01 R-JY-02 R-JY-13 -->
>
> **What it is.** Apache-2.0, local-first Git forge for agents and humans [@jeryu-readme]. <!-- R-JY-01 -->
>
> **Wins.** Exact-head gated merges on `main`. Agent-account model with scoped non-approving tokens. REST dialect with one tested CLI version. Scorecard reporting unknown over zero. Verified published-release installer [@jeryu-readme; @jeryu-graphql; @jeryu-scorecard]. <!-- R-JY-01 R-JY-02 R-JY-05 R-JY-07 R-JY-14 R-JY-16 -->
>
> **Gaps.** Read-only GraphQL subset. <!-- R-JY-05 --> Hosted release creation returns 501. <!-- R-JY-13 --> Mirroring marked not yet working. <!-- R-JY-04 --> Phase 0 shares one service account. <!-- R-JY-09 --> Enqueue-on-approval unimplemented. <!-- R-JY-06 --> TypeScript web app. <!-- R-JY-11 --> Unsigned host-deploy runbook. <!-- R-JY-15 --> Twelve unknown scorecard tiles [@jeryu-readme; @jeryu-release; @jeryu-agent-forge; @jeryu-merge-queue; @jeryu-scorecard; @jeryu-release-scripts]. <!-- R-JY-07 -->
>
> **Blocker.** B-06 for parity, with shared account under B-03. <!-- B-06 B-03 -->
>
> **How it closes.** Run E-5 and E-10, and retire shared account [E-5] [E-10] [EXPERIMENT NOT RUN]. <!-- E-5 E-10 B-03 -->

### The Measurements That Would Show It {#sec-12-13-2}

Two protocols test T-05 directly, with local harnesses built while live production cohorts remain open. <!-- E-5 E-10 --> Experiment E-5 freezes a consumer workload and pinned client-version matrix, adds missing operations including hosted releases, and rehearses migration [A-04] [E-5] [EXPERIMENT NOT RUN]. <!-- E-5 B-06 --> A Rust core says nothing about client compatibility. <!-- E-5 --> Section 12.6's completed local `E-10` Git benchmark across 120 pull requests is charted in Figure 12-4, while a full one-day replay comparing rebases, re-runs, queue wait, and human review minutes on live production hosts remains open. <!-- E-10 B-06 --> Thesis T-05 loses if an incumbent matches those counts under equivalent rules, or if required calls return `501` or lose state. <!-- E-5 E-10 --> I still read a one-day test cautiously because multi-year patching remains unmeasured, so write your stop rule before starting any 30-day pilot. <!-- illustrative --> <!-- index: E-5; E-10; B-06; My Advice -->

> **My Advice.** As of December 2026, keep your incumbent platform until your own queue measurements show it's the bottleneck. <!-- spine --> I view today's incumbent hosts as legacy platforms built around human-paced pull requests, and I expect fleet operators to evaluate agent-native forges once parity matrices exist [AUTHOR: approve]. Skip switching on a tagline or feature list. Migrate only when a tested matrix for your pinned client versions covers every operation your team relies on.
