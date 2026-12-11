## A Thesis You Can Test {#sec-12-13}

Chapter 4 named three remedies. This section states the second, the code platform, as a falsifiable claim [DECISION: D-34]. <!-- spine --> <!-- index: T-05; Thesis -->

> **Thesis.** I believe the incumbent code platforms were built for human-paced change, and an agent-native forge can replace them with full compatibility. <!-- T-05 -->
>
> **Evidence today.** A gate at the exact head. One tested client version against a REST dialect. A restricted GraphQL subset, 501 on hosted release creation, a merge-queue document with an overtaken design header and unimplemented enqueue-on-approval, mirroring not yet working, and one TypeScript web repository. <!-- T-05 R-JY-04 R-JY-05 R-JY-06 R-JY-11 R-JY-13 R-JY-14 -->
>
> **Test.** E-5 (client-version parity matrix) and E-10 (one-day incumbent workload comparison) [E-5] [E-10] [EXPERIMENT NOT RUN]. <!-- E-5 E-10 -->

### What an Agent-Native Forge Should Do Better {#sec-12-13-1}

This thesis rests on trust, identity, and exact-head integration invariants under automated load, independent of raw Git storage speed. Incumbents may narrow or close that gap before print. At its pinned commits, Jeryu supports exact-head gating on `main`, dedicated agent accounts issuing scoped tokens that can't approve, one named version of the incumbent's command-line client via a REST dialect [DECISION: D-24], and a small read-only GraphQL subset [@jeryu-readme; @jeryu-graphql; @jeryu-agent-forge]. <!-- R-JY-01 R-JY-02 R-JY-05 R-JY-09 R-JY-14 --> Balanced against those strengths sit inspected gaps including `501` refusal when creating hosted releases, a September 18, 2026 merge-queue header overtaken by later running-queue notes while enqueue-on-approval stays unimplemented, downstream mirrors marked not yet working, one shared Phase 0 service account, and a TypeScript web app inside its eleven-repository family map [@jeryu-readme; @jeryu-release; @jeryu-merge-queue; @jeryu-agent-forge]. <!-- R-JY-04 R-JY-06 R-JY-09 R-JY-11 R-JY-13 --> No single-language label fits that family. <!-- R-JY-11 --> Because Jeryu is my own forge, read this thesis as a bet awaiting measurements instead of a verdict [AUTHOR: approve]. <!-- spine --> <!-- index: Jeryu; Engine Room -->

> **Engine Room.** Jeryu, the reference forge: portal `jeryu-v5.0.0-split.0` (`ddad62bee9e3`) and deployment repository (`e86e44fbef08`), read December 10 and 11, 2026. <!-- R-JY-01 R-JY-02 R-JY-13 -->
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

Two unrun experiments test T-05 directly. Experiment E-5 freezes a consumer workload and pinned client-version matrix, fills each cell from capability endpoints and conformance checks while keeping unsupported journeys visible, adds the costliest missing operations including hosted releases, and rehearses migration and restore [A-04] [E-5] [EXPERIMENT NOT RUN]. <!-- E-5 B-06 --> A Rust core says nothing about client compatibility. <!-- E-5 --> Experiment E-10 counts one day of agent-heavy work across an incumbent host and replays it on the reference forge, comparing rebases, re-run gates, queue wait, and human review minutes per merged change, printing a null if found [E-10] [EXPERIMENT NOT RUN]. <!-- E-10 B-06 --> Thesis T-05 loses if an incumbent matches those counts under equivalent identity and exact-head rules, or if required calls return `501` or lose state. <!-- E-5 E-10 --> Even a strong one-day test leaves multi-year operations and patching unmeasured. Write your two-line stop rule before starting any 30-day pilot. <!-- illustrative --> <!-- index: E-5; E-10; B-06; My Advice -->

> **My Advice.** As of December 2026, keep your incumbent platform until your own queue measurements show it's the bottleneck. <!-- spine --> I view today's incumbent hosts as legacy platforms built around human-paced pull requests, and I expect fleet operators to evaluate agent-native forges once parity matrices exist [AUTHOR: approve]. Skip switching on a tagline or feature list. Migrate only when a tested matrix for your pinned client versions covers every operation your team relies on.
