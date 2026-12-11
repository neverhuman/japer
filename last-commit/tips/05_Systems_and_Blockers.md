# 05 — Systems, Wins, Gaps, and Closure Work

**Book:** The Last Commit  
**Editorial freeze:** December 10, 2026  
**Purpose:** Give chapter writers and technical reviewers a concrete, source-grounded account of the systems that make the book distinctive.  
**Primary chapter ownership:** Chapter 10, the forge; Chapter 12, DOPE; Chapter 20, efficient speech recognition; Chapter 21, the voice-to-action loop. Jankurai and Admiralty support the earlier standards, planning, execution, verification, and operations chapters. Research and learned-model implications belong in Chapters 16–19.  
**Status:** Final authoring specification. Engineering improvements and experiments described below remain work to perform unless a dated receipt establishes otherwise.

## 1. The editorial decision

The book should use these projects as connected engineering case studies. Their strongest contribution is the opportunity to show how a team makes an ambitious idea executable, measurable, and recoverable. A reader should leave each case with an artifact they can adapt: a contract, compatibility matrix, evaluation protocol, provenance record, release decision, or failure-recovery design.

Do not make the book depend on every project winning every comparison. A well-explained negative result can teach more than a broad victory claim. Preserve the ambition of autonomous programming and innovation while making the frontier visible.

Every case must answer six questions:

1. What recurring engineering problem makes this system necessary?
2. What specific mechanism changes the problem?
3. What did the inspected implementation actually contain?
4. What result was measured, by whom, against which baseline and scope?
5. Which gap still prevents the desired use?
6. What work and evidence would close that gap?

The chapter should spend most of its space on the mechanism, the decision, and the lesson. Keep detailed source inventories and full test matrices in the companion material. Never turn a chapter into a repository README.

## 2. Evidence boundaries and immutable snapshots

### 2.1 What this package reviewed

The systems review inspected repository metadata, commit identities, complete tree listings, selected implementation files, tests, manifests, release notes, and benchmark records. No repository code, installer, test suite, acoustic model, benchmark, or service was executed for this authoring package. Descriptions below are **source-observed** or **repository-reported**, not independently reproduced measurements.

The evidence register must retain five separate states:

| State | What the writer may say | What it does not establish |
| --- | --- | --- |
| Source-observed | A pinned file implements or declares the described mechanism | That the mechanism runs correctly in every environment |
| Repository-reported | The project reports a result with a stated protocol and artifact | Independent replication or generalization |
| Independently reproduced | A reviewer reran the specified procedure and retained the evidence | Performance outside the stated workload |
| Proposed | This package or a supplied specification describes future work | Implementation or achieved gains |
| Unknown or inaccessible | Required evidence was unavailable to the review | Failure, absence, or impossibility |

Tests found in source are tests present in source. A green CI badge is evidence only for the exact revision, lanes, fixtures, and exercised paths recorded by that run. A test that returns early without assets did not witness model behavior.

### 2.2 Snapshot table

| System | Pinned public revision | Publication boundary |
| --- | --- | --- |
| Jankurai hub | b9d5e05d34b87c491941f309d42b0099b32d32ff | The requested jankurai URL resolves to jankurai-audit; GitHub is a publishing mirror |
| Admiralty | 56e97250b487a1a22d4764412cc297446b4f5c9d | Opt-in trusted-local harness and broader native-production qualification are different scopes |
| DOPE | 3808969b45fa086e385151c638d4d6c0c5ea6fa3 | Head is a 4.0.1 release bump; README benchmarks still describe v3 development evidence |
| Jeryu portal | ddad62bee9e38824edbd50343511bfb202d75628 | jeryu and jeryu-forge are the same repository identity after a redirect |
| Jeryu core mirror | 8b3a789f41f83fc5dbacbad4b8c6dc77bc740c24 | Public mirror only |
| Jeryu web mirror | 89d13c256b7dba2cea9e8dc8abf980aabc25c285 | React/TypeScript/Vite product surface |
| Jeryu deploy mirror | e86e44fbef0807be971b10072c3e4a638628df82 | Selected Rust API and queue implementation inspected |
| Jeryu release-ops mirror | 753bea3456a31f379f405c5ed0bd2ed53e4d546b | Family authority manifest inspected |
| JSR / Isosyll | 5b69bf1a92507140e4d40baa68c5b431c9d26a1e | v5.2.0 runtime; benchmark claims name older acoustic artifacts |
| ISR | d309c0ac65cec45947fe2f35451224e9b484e921 | v1.0.1 integrates pinned speech dependencies |
| XSR | 913390224a3d4287a3c1dbfbc8b353e6b39878b6 | v6 Kestrel published December 10; newer than ISR's model pin |

The Jeryu portal says the hosted forge is authoritative and its GitHub copies are stale because mirror pushes had not succeeded. Hosted documentation could not be retrieved through the available web tool. Therefore this package does not establish the current deployed forge's feature set or reliability. A later author must obtain a signed family manifest or an authoritative source snapshot before describing deployment state. [Jeryu portal](https://github.com/neverhuman/jeryu-forge/blob/ddad62bee9e38824edbd50343511bfb202d75628/README.md)

At chapter freeze, record **source SHA, artifact hash, configuration hash, dataset identity, evaluator identity, hardware, run date, and evidence location** separately. A code version does not identify a model or benchmark result. A model version does not identify its host integration.

## 3. How the projects form a useful system

| Project | Durable role in the book | Artifact the reader should learn to produce |
| --- | --- | --- |
| Jankurai | Reduce unnecessary variation and make repository obligations machine-readable | Canonical contract with ownership, test mapping, generated zones, and exception policy |
| Admiralty | Decompose work, route it, manage attempts, and verify integration | Executable workplan with dependencies, budgets, exact acceptance checks, and recovery state |
| Jeryu | Make concurrency, evidence, and integration properties of the platform | Change identity and admission protocol bound to the merge candidate |
| DOPE | Move useful learning capability across a data boundary | Bounded generative artifact plus independent utility, privacy, and release evidence |
| JSR | Spend computation where speech requires it | Reproducible quality–latency–energy operating-point report |
| ISR | Connect uncertain speech and reasoning to controlled actions | Causal turn record with authentic inputs, tool authority, delivery evidence, and learning eligibility |
| XSR | Produce useful speech while keeping quality and runtime cost measurable | Speech bundle and evaluation report that distinguish model quality, audio delivery, and modeled economics |

These roles create a coherent argument: constrain the representation; compile intent into work; execute under bounded authority; verify the exact result; integrate it; retain the evidence; learn from outcomes. Each arrow is an interface with failure modes. The architecture becomes credible when the book shows those interfaces explicitly.

## 4. Jankurai and Admiralty integration

### 4.1 Jankurai: useful structure with a measured scope

The inspected Jankurai hub describes a static repository auditor, with findings tied to risky or missing structure. It explicitly does not test the running application, cloud accounts, or runtime authorization. The hub assembles a locked family; its score is for a specific repository and revision, and its scan excludes fused member code that is scored separately. This makes the score interpretable if the writer preserves its denominator. [Pinned hub README](https://github.com/neverhuman/jankurai-audit/blob/b9d5e05d34b87c491941f309d42b0099b32d32ff/README.md)

**Win to explain:** a standard can transform recurring questions into inspectable obligations: who owns a path, which tests protect it, which files are generated, which boundaries may be crossed, and which variation is permitted.

**Gap to explain:** conformance and software correctness are different properties. A static score cannot establish a useful product, an honest benchmark, sound authorization, or successful deployment. Canonical migration can also preserve style while changing semantics.

**Closure program:**

- Build a labeled corpus of real changes and independently reviewed violations. Measure detector precision and recall by rule, severity, language, and repository type.
- Relate scores and findings to actual accepted-change outcomes and escaped defects. Do not choose a passing floor solely because it looks strict.
- Add semantic conformance witnesses for transformations that alter code shape or dependencies.
- Bind every result to the family lock, actual auditor binary, policy revision, and scanned source set.
- Make exceptions explicit, scoped, owned, and time-bounded. An agent must not invent an exception or mechanically delete a justified one.

The Jankurai hub says its own family workflow uses no Git worktrees. Admiralty supports managed isolated worktrees. Explain this as a scope question: a repository's contributor rule is not a universal theorem against managed execution lanes. The writing agent must quote the applicable policy and document the deliberate integration contract; it must not silently override either project's rules.

### 4.2 Admiralty: distinguish a harness from a qualified production service

The pinned release-status document describes implemented native components and an opt-in trusted-local harness, including provider adapters, isolated worktree management, deterministic plan linting, detached verification, resumable state, and a merge train. It reports eight deterministic seeded-fault scenarios using a fake agent. It separately says general native production execution remains unqualified; isolated OCI runners, remote fleet execution, and the live-provider comparative benchmark remain open work. [Release scope and remaining gates](https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/docs/operators/release-status.md)

**Win to explain:** the harness turns a large plan into bounded attempts, captures state, and provides seams for independent verification and recovery.

**Gap to explain:** having admission, dispatch, provider adapters, verification, and settlement components does not prove the complete chain. Authentication, observed provider identity, resource custody, restart behavior, and final acceptance must compose.

**Closure program:**

- Qualify the complete route from authenticated policy and admission through actual dispatch, observed start, candidate publication, independent verification, acceptance, and settlement.
- Demonstrate that restart and retry cannot silently relaunch unknown work or accept a stale result.
- Implement and qualify the isolated runner and remote-worker boundary before calling trusted-local execution hostile-code isolation.
- Run the live-provider comparison on frozen tasks and retain all attempts, including failures and escalations.
- Reconcile clean-machine installation, release provenance, recovery, and distribution separately from a developer-host demonstration.

The author's 97% Luna statement belongs in the book as a motivating internal result only with its exact denominator and lifecycle meaning. The coordinated ledger review reconstructs 216/223 first judged passes, or 96.86%, while noting unjudged outcomes and sparse token coverage. That is not yet an accepted autonomous-completion rate or a complete low-token economic result. The claim register and model-training specification own the final cohort protocol; this chapter uses their approved wording.

## 5. Chapter 10: Jeryu and the agent-scale forge

### 5.1 The chapter's real question

When agents create changes faster than a team can integrate them, what should the forge make easy and what should it make impossible?

Begin with a change that passed a check, then became stale before integration. The dramatic problem is the relationship between a result and the exact object it claims to validate. The reader should discover why repository state, evaluator identity, queue behavior, and recovery are platform concerns.

### 5.2 Source-observed mechanisms and wins

| Mechanism | Evidence inspected | Reusable lesson |
| --- | --- | --- |
| Version- and signer-bound installer | release-verify.sh rejects floating versions, missing configuration, missing assets, or unverified signatures | Integrity and provenance answer different questions |
| Independent audit admission | Queue tests vary identity, base, branch, candidate head, auditor digest, and mode, checking rejection and ticket behavior | A report must be authorized for the exact candidate |
| Queue replay | Rust replay code and its tests | Integration creates a new state that needs its own evidence |
| GitHub dialect behavior | Rust merge-settings implementation with persistence tests | Compatibility is a collection of observable contracts |
| Split ownership | Portal and family manifest | A product family needs a coherent release identity |

Sources: [installer verifier](https://github.com/neverhuman/jeryu-forge/blob/ddad62bee9e38824edbd50343511bfb202d75628/scripts/lib/release-verify.sh), [installer tests](https://github.com/neverhuman/jeryu-forge/blob/ddad62bee9e38824edbd50343511bfb202d75628/tests/install-verify.sh), [queue admission tests](https://github.com/neverhuman/jeryu-deploy/blob/e86e44fbef0807be971b10072c3e4a638628df82/crates/jeryu-api/src/web/merge_queue_audit_admission_tests.rs), [replay code](https://github.com/neverhuman/jeryu-deploy/blob/e86e44fbef0807be971b10072c3e4a638628df82/crates/jeryu-api/src/web/merge_queue/replay.rs), [merge settings](https://github.com/neverhuman/jeryu-deploy/blob/e86e44fbef0807be971b10072c3e4a638628df82/crates/jeryu-api/src/github/merge_settings.rs).

### 5.3 Resolve the language claim precisely

The portal presents Jeryu as a Rust forge, while its split map includes a Vite/React/TypeScript web app. The actual web package declares React, TypeScript, and Vite dependencies. The product-family claim “100% Rust” is therefore not supported as written. Use “Rust forge services with a TypeScript/React web interface” unless a separately audited runtime boundary justifies stronger language. [Web manifest](https://github.com/neverhuman/jeryu-web/blob/89d13c256b7dba2cea9e8dc8abf980aabc25c285/apps/web/package.json)

Explain why reducing language count can reduce operational and representational variation without pretending the best count is always one. List each language's owned boundary, toolchain, generated interface, and migration cost. The argument is about eliminating unnecessary variation and preserving useful specialization.

### 5.4 Turn “100% parity” into a falsifiable contract

The phrase requires a denominator. Use a versioned compatibility matrix with these dimensions:

| Surface | Minimum evidence required |
| --- | --- |
| Git transport | Clone/fetch/push, shallow/partial behavior, tags, large repositories, SSH and HTTP semantics, interrupted transfers |
| Identity and authority | Users, organizations, teams, token scopes, revocation, branch protection, impersonation boundaries |
| REST and GraphQL | Versioned endpoint inventory, pagination, errors, rate limits, conditional requests, unsupported behavior |
| gh and other clients | Pinned client versions and representative command journeys, including failures |
| Pull requests and checks | Reviews, required contexts, stale checks, force-pushes, merge methods, queue races |
| Automation | Workflow syntax, actions, secrets, artifacts, caches, permissions, cancellation, resource isolation |
| Integrations | Webhooks, retries, ordering, signatures, deliveries, app identities |
| Data and recovery | Migration fidelity, backups, restore, corruption handling, audit logs, exports |
| Product experience | Browser journeys, accessibility, notifications, search, administrative controls |

For each row record supported, partial, unsupported, unknown, and intentionally different. State the reference platform version and the date. A command smoke test cannot close a feature family.

**Publication acceptance:** a scoped compatibility claim can appear when its matrix and conformance suite exist. Universal parity remains unavailable until the declared entire reference surface is covered, including negative behavior. Unsupported features must remain visible in the published denominator.

### 5.5 Compare with current incumbents

GitHub currently documents agents that research repositories, plan changes, work on branches, and create pull requests. GitLab documents an agent platform and flows across software development. Do not build the argument on their having no agents. [GitHub workflow documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/research-plan-iterate), [GitLab Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/)

The book's proposed comparison is narrower and stronger: under the same task mix, does the candidate platform improve accepted changes per hour, queue time, independent-evidence coverage, recovery behavior, cost per accepted change, or operator burden? This is a research question. Existing platform features do not settle it, and project rhetoric does not settle it either. Recheck the official product documentation at manuscript freeze.

### 5.6 Case artifact and chapter exit

Produce a two-page “change passport” containing source identity, base identity, candidate identity, policy, evaluator identity, required checks, result provenance, dependency changes, approval scope, merge result, rollout/rollback reference, and retention policy.

The reader must be able to explain why a successful check for one candidate cannot authorize a different candidate. A companion fault exercise changes the head after verification, replays an audit submission, restarts the queue between acceptance and merge, and delays one runner. The expected behavior is refusal or safe recovery with an explicit reason, never silent acceptance.

## 6. Chapter 12: DOPE and portable learning capability

### 6.1 The chapter's real question

What must remain true when useful learning leaves the place where the original records live?

Start with an organization that can run a model locally but cannot send its complete records to an external research environment. The chapter develops a small executable generator as one possible boundary. It then separates utility, disclosure, rights, and deployment.

### 6.2 Supported mechanism and evidence

DOPE's README describes compiling a table and target into a bounded program that can generate synthetic rows elsewhere. Its v3 report gives a development Transfer Score of 87.9 with a median artifact of 1,787 bytes; the paired interval against ARF includes zero. It explicitly marks the release's evidence as development selection and disclaims formal DP. These values are historical repository reports, not newly measured results for the current head. [README and benchmark boundary](https://github.com/neverhuman/dope/blob/3808969b45fa086e385151c638d4d6c0c5ea6fa3/README.md)

V4 producer documentation describes a group-aware encoder and a synthesize-then-learn objective, with a closed wire representation and source-free sampling. The fixed-draw Rust/Python fixture test checks numerical conformance, not utility retention, privacy, or deployment qualification. [V4 producer](https://github.com/neverhuman/dope/blob/3808969b45fa086e385151c638d4d6c0c5ea6fa3/docs/v4-producer.md), [producer parity test](https://github.com/neverhuman/dope/blob/3808969b45fa086e385151c638d4d6c0c5ea6fa3/engine/dope-core/tests/mlc_v4_producer_parity.rs)

### 6.3 The four independent questions

| Question | Appropriate evidence | Invalid shortcut |
| --- | --- | --- |
| Does downstream learning retain useful performance? | Held-out real tasks, fixed learners, controls, uncertainty, failure accounting | File size or visual similarity |
| What can a recipient infer? | Declared attacker, measured attack power, positive controls, composition scope | Synthetic appearance |
| Is there a formal privacy guarantee? | Implemented mechanism, proof assumptions, accountant, complete private-read ledger | Passing empirical attacks |
| May this artifact be released? | Asset-specific rights and organization authorization | A utility score or model author's preference |

DOPE implements these as separate release-profile axes. Its default verifier rejects receipts; export requires verified utility, empirical screening, and legal authorization, with separate rules for formal DP. The documentation says trusted evidence/rights-owner integration remains absent for the relevant conversion path. This is both a useful design and a practical blocker. [Privacy and release profiles](https://github.com/neverhuman/dope/blob/3808969b45fa086e385151c638d4d6c0c5ea6fa3/docs/privacy.md), [release-profile code](https://github.com/neverhuman/dope/blob/3808969b45fa086e385151c638d4d6c0c5ea6fa3/rust/release/profile.rs)

### 6.4 Evaluation design the chapter must teach

1. Split source data by the unit that can leak: entity, site, time period, dataset family, or another justified group.
2. Fit the generator using only the declared fit view. Freeze preprocessing and target definitions.
3. Compare fixed downstream learners trained on real data, generated data, resampled stored rows, independent marginals, and an intentionally broken control.
4. Report both a fixed-byte-budget comparison and a best-practical-quality comparison. Do not penalize competitors with a cap while presenting the result as their unconstrained quality.
5. Evaluate on untouched real queries and preserve all failed encodings and unsupported datasets in the denominator.
6. Separate predictive utility from causal transportability and subgroup harm. Preserving a target score does not prove preservation of every relationship.
7. Test disclosure and release conditions independently, including repeated artifacts, sidecars, failed attempts, data-dependent lengths, and metadata.
8. Bind the full report to the exact artifact inventory and release scope.

The role-binding source explicitly says its digest detects inconsistent declarations but does not authenticate row origin or disjointness. Use that detail to teach custody: a well-formed hash can faithfully identify a dishonest claim. [Declared evidence roles](https://github.com/neverhuman/dope/blob/3808969b45fa086e385151c638d4d6c0c5ea6fa3/engine/dope-core/src/dvs/roles.rs)

### 6.5 Case artifact and chapter exit

Produce a portable-learning contract with schema, target, allowed recipient operation, generator artifact identity, fit/tune/test custody, sampling seed semantics, full byte inventory, utility scope, disclosure profile, rights manifest, release decision, and expiration/revalidation triggers.

The reader should be able to reject three tempting but invalid inferences: “small therefore private,” “synthetic therefore safe,” and “good prediction therefore causal fidelity.” The constructive ending is an independently verified release route with useful scoped performance.

## 7. Chapter 20: JSR and the economics of listening

### 7.1 The chapter's real question

How does an always-listening system spend less computation without discarding the evidence needed to understand the speaker?

Use silence, uncertain onset, ordinary speech, difficult names, and an utterance-end revision as five different workloads. This makes conditional computation tangible before introducing kernels and quantization.

### 7.2 Keep the reported operating points intact

| Repository-reported operating point | Throughput | Energy | Quality scope |
| --- | ---: | ---: | --- |
| Isosyll live, 160 ms chunks | 31.5× real time | 0.331 J/audio-s | 5.08% pooled panel WER; 3.08% panel dev-clean |
| Isosyll final, utterance-end pass | 14.8× real time | 0.721 J/audio-s | 4.24% pooled panel WER; 2.63% panel dev-clean |

The reported live comparison is 57% of paired Zipformer energy in R8. It is idle-subtracted CPU-domain energy on one pinned Zen 2 core, not total system wall power. The README also identifies development selection, confirmation limitations, and the different release-gate outcomes of live and final modes. Do not recompute a paired ratio from a table that mixes timing campaigns. Do not combine live energy with final WER. [Pinned JSR README](https://github.com/neverhuman/jsr/blob/5b69bf1a92507140e4d40baa68c5b431c9d26a1e/README.md)

The author's shorthand “uses 50% power” should become a research question or the precise scoped measurement above. A whole-device power claim needs a whole-device experiment. “World's most profound” is authorial enthusiasm, not an empirical rank.

### 7.3 Concrete mechanisms worth teaching

- The engine makes optional phoneme computation opt-in and exposes chunk, quantization, endpoint, and replay controls. Explain how idle work differs from active inference work.
- The personal-data snapshot code verifies hashes, identities, splits, and ledger associations. Explain why training convenience needs provenance.
- The endpoint-reset test depends on external model/audio assets and returns early if they are unavailable. Explain the distinction between a test existing, a test running, and a meaningful model witness passing.

Sources: [engine](https://github.com/neverhuman/jsr/blob/5b69bf1a92507140e4d40baa68c5b431c9d26a1e/crates/ultra-engine/src/engine.rs), [portable snapshot](https://github.com/neverhuman/jsr/blob/5b69bf1a92507140e4d40baa68c5b431c9d26a1e/crates/ultra-personal/src/snapshot.rs), [endpoint test](https://github.com/neverhuman/jsr/blob/5b69bf1a92507140e4d40baa68c5b431c9d26a1e/crates/ultra-engine/tests/endpoint_reset.rs).

### 7.4 Use the supplied speech proposals as a controlled research portfolio

The attached major-upgrade, phoneme-expansion, NIBBLE, Resident & Rate, Two-Wall, and other v5/v6 specifications are not one jointly executed roadmap. They propose overlapping and sometimes competing mechanisms. Consolidate them into these questions:

| Research question | Plausible mechanism | Required discriminating experiment |
| --- | --- | --- |
| Are bytes or arithmetic limiting the live step? | Packed low-bit kernels and weight residency | Layer-shape microbenchmarks plus whole-engine timing on the same hardware |
| Can low precision preserve recognition? | Quantization-aware recovery and distillation | Matched training budget and seed controls; speaker-cluster quality intervals |
| Can cheap features remove neural work? | Regime routing, smaller student, conditional depth | Compute-matched ablation against ordinary retraining |
| Does new acoustic information help? | Phase or temporal-coherence features | Hold model capacity and compute budget constant; measure the targeted error classes |
| Can phonetic supervision improve words? | Separate lexical phonemes, acoustic phones, and uncertainty | Text WER, phone quality, calibration, and runtime cost measured separately |
| Can a personal system learn safely? | Speaker/device identity and curated replay | Held-out phrase families, sessions, microphones, and withdrawal/reversion checks |

Treat the numeric gains and scheduled wave names in supplied plans as proposals until source-controlled preregistration and actual run receipts are located. A document calling a wave pre-registered is not the registration receipt.

Keep kernel-level detail subordinate to the general lesson. The chapter should show one failed optimization and one well-controlled successor. Detailed arithmetic contracts belong in companion material.

### 7.5 Case artifact and chapter exit

Produce a single operating-point card with model/decoder identity, input sample rate, channel, chunking, lookahead, endpoint policy, thread count, hardware, quality distribution, energy domain, idle treatment, cold-start behavior, peak memory, and failure conditions.

A publication-quality energy comparison must include active speech, silence, mixed conversation, startup, realistic capture rates, and end-to-end service operation. Predefine quality and latency margins before tuning. Report a Pareto frontier when no single configuration dominates.

## 8. Chapter 21: ISR, XSR, and the voice-to-action loop

### 8.1 The chapter's real question

What must a system know before a spoken hypothesis becomes an action, and what must it remember before that action becomes training data?

Open with an interrupted instruction. The partial transcript changes; a tool call is waiting; the system has already begun speaking. The challenge is causal identity across hearing, interpretation, authorization, state, execution, and delivery.

### 8.2 Architecture and source-observed wins

ISR's current manifest is explicitly a Rust + TypeScript workspace with a Python training boundary. It pins JSR to 5b69bf1 and XSR engine to ddc56b92 with a v5 model bundle. The XSR v6 results cannot be attributed to this integration until the actual model/engine combination is updated and qualified. [ISR README](https://github.com/neverhuman/isr/blob/d309c0ac65cec45947fe2f35451224e9b484e921/README.md), [manifest](https://github.com/neverhuman/isr/blob/d309c0ac65cec45947fe2f35451224e9b484e921/Cargo.toml), [pins](https://github.com/neverhuman/isr/blob/d309c0ac65cec45947fe2f35451224e9b484e921/pins.toml)

Useful implemented seams include:

- A causal Tape with hash chaining, state reconstruction, private-mode payload handling, and redaction.
- A policy evaluator separating tool side effects and confirmation levels.
- Turn generations and TTS cancellation that can prevent old output from surviving a new turn.
- Snapshot export, conversation grouping, promotion gates, and adapter rollback.

These are good architectural ingredients. The chapter should show how to verify their composition. It should avoid treating “zero-leak,” “universal undo,” or “full duplex” as complete guarantees without naming the surfaces and failure cases covered.

### 8.3 Concrete integration concerns to repair or qualify

These findings are source-level observations, not executed exploits and not an exhaustive security review.

| Boundary | Observed concern | Required closure |
| --- | --- | --- |
| Policy input | Runtime constructs PolicyInput with tainted=false and confidence 1.0, while the evaluator has taint and low-confidence escalation | Carry authenticated provenance and measured confidence to the gateway; exercise low-confidence and tainted paths through real entrypoints |
| Approval identity | Approval resolver calls execution with owner approval true; this function does not itself show channel authentication, expiry, or binding to current state/catalog/generation | Trace and test the complete caller chain; bind approval to exact action, arguments, actor, authority, state, revision, expiry, and one-time use |
| Training admission | Snapshot loop visibly excludes private/tombstoned/empty turns but does not explicitly filter human SKIP or negative critic outcomes there | Define eligibility as a first-class policy; demonstrate negative-label and failed-outcome exclusion |
| Split enforcement | DPO export includes all split labels in one file | Make trainer ingestion enforce train-only rows; poison nontrain rows in a negative-control test |
| Promotion numerics | Gate comparisons do not explicitly reject nonfinite/range-invalid metrics | Validate metrics and intervals before decision; reject NaN, infinity, missing evidence, and impossible counts |
| Promotion identity | Registry promotion accepts a passed receipt without an adapter-content binding at that boundary | Bind receipt to candidate/base/data/evaluator/policy identities; verify authenticity and freshness before activation |

Sources: [runtime action and approval path](https://github.com/neverhuman/isr/blob/d309c0ac65cec45947fe2f35451224e9b484e921/crates/isr-runtime/src/lib.rs), [policy implementation and tests](https://github.com/neverhuman/isr/blob/d309c0ac65cec45947fe2f35451224e9b484e921/crates/isr-tools/src/lib.rs), [training export and promotion](https://github.com/neverhuman/isr/blob/d309c0ac65cec45947fe2f35451224e9b484e921/crates/isr-forge/src/lib.rs), [Tape projection](https://github.com/neverhuman/isr/blob/d309c0ac65cec45947fe2f35451224e9b484e921/crates/isr-tape/src/lib.rs).

For each concern, the engineering owner should first reproduce the behavior at the intended public entrypoint. If an upstream control already closes it, retain the end-to-end witness and describe that control. Do not label a suspected integration risk a confirmed exploit.

### 8.4 XSR: quality evidence that survives a useful benchmark

The current XSR release reports separate compute and audible first-audio latency, Rust inference, and hardware-specific energy. Its benchmark record explicitly separates assumed-TDP economics from measured energy. The energy abstraction labels core, package, and process domains and says IOReport and NVML sources are not implemented. [Benchmark record](https://github.com/neverhuman/xsr/blob/913390224a3d4287a3c1dbfbc8b353e6b39878b6/benchmarks/v6/engines/xsr_v6_0_0_int8.json), [energy implementation](https://github.com/neverhuman/xsr/blob/913390224a3d4287a3c1dbfbc8b353e6b39878b6/crates/xsr-bench/src/energy/mod.rs)

Its README also records limits that belong in a serious case study: overlap between training objectives and composite evaluation, indirect pressure on some held-out judges, invalid early sentinel ratios, a corrected comparator configuration, and no human listening study. Present these as the reasons to separate evaluation layers. [XSR README](https://github.com/neverhuman/xsr/blob/913390224a3d4287a3c1dbfbc8b353e6b39878b6/README.md)

The sentinel-gradient suite includes active-feature negative controls and tests that become live when the split is disabled. This offers a strong research lesson: a test must be capable of detecting the failure it claims to exclude. [Sentinel test suite](https://github.com/neverhuman/xsr/blob/913390224a3d4287a3c1dbfbc8b353e6b39878b6/python/xsr/tests/test_rt45_sentinel_zero_grad_suite.py)

Before a perceptual superiority claim, require a blinded listening study with balanced samples, preregistered analysis, matched playback, text/domain coverage, participant criteria, and independent model comparisons. A MOS predictor, ASR judge, or hand-designed composite is not a human listening study.

### 8.5 End-to-end benchmark and reader artifact

The voice-loop benchmark must track at least:

| Stage | Measure |
| --- | --- |
| Hearing | WER, semantic slot errors, confidence calibration, false activations |
| Turn control | Endpoint delay, interruptions, backchannels, false barge-ins, stale-generation output |
| Reasoning | Task correctness, grounded state use, tool-selection accuracy |
| Authority | Unauthorized-action rate, required-confirmation behavior, authentic approval binding |
| Execution | Tool success, retries, idempotence, state consistency, recovery |
| Speaking | Intelligibility, naturalness, audible first output, interrupted-versus-delivered words |
| Learning | Eligible examples, label quality, split separation, negative controls, rollback outcome |
| System economics | Whole-loop latency distribution, idle/active energy, memory, real resource and operator cost |

The reader artifact is a causal turn contract: audio identity; raw and revised transcript; confidence; speaker/device context; relevant state version; plan/tool request; action authority; actual tool result; generated speech; delivered speech; interruption; outcome; retention/consent; training eligibility; and immutable dependencies.

Keep real-time thresholds as proposed design requirements until measured. The word “realtime” must name the task deadline and the observed tail behavior.

## 9. Priority blocker register

**Priority meaning:** P0 prevents the advertised production use or core claim; P1 prevents generalization, dependable operation, or a stronger claim; P2 improves scale or experience after the foundations are qualified. Owners below are required roles, not assignments to named people.

| ID | Priority / owner | Blocker | Closure work | Exit artifact and acceptance evidence |
| --- | --- | --- | --- | --- |
| B01 | P0 / evidence lead | Claims drift across source, model, deployment, and benchmark versions | Bind identities and scope; resolve stale mirrors and inherited claims | Signed freeze manifest; every headline resolves to its exact artifact and protocol |
| B02 | P0 / harness lead | Components are mistaken for a complete autonomous delivery chain | Compose authenticated admission, provider dispatch, observed start, independent verification, acceptance, and settlement | Live-provider end-to-end receipt; crash/retry/stale-result cases preserve identity and authority |
| B03 | P0 / platform security lead | Trusted-local execution is used as if it were isolated execution | Implement and qualify runner isolation, resource limits, credential scope, egress policy, and termination | Adversarial runner report; denied escapes and bounded termination/resource outcomes |
| B04 | P0 / forge lead | Parity claim lacks a reference inventory | Publish supported surface and run conformance including failures | Versioned compatibility matrix with honest denominator and reproducible client journeys |
| B05 | P0 / voice runtime lead | Real confidence/provenance may not reach the policy gate | Carry validated values across every entry path; bind approvals | End-to-end low-confidence/taint/expired-approval test receipts; no unsupported bypass |
| B06 | P0 / learning lead | Training or promotion accepts the wrong data or candidate | Enforce eligibility/splits, finite metrics, content-bound promotion evidence | Poisoned-label/split tests fail closed; stale or forged candidate receipts rejected |
| B07 | P0 / data release lead | DOPE release authority has no trusted production adapter | Integrate rights-owner/evidence authority for exact artifacts and channels | Authorized scoped export plus tamper/replay/wrong-scope refusals; no invented DP assurance |
| B08 | P1 / evaluation lead | Luna pass rate lacks lifecycle and full-cost denominator | Reconstruct task/attempt lineage, unjudged outcomes, escalations, acceptance, and all costs | Frozen cohort ledger and uncertainty report; numerator/denominator independently recomputed |
| B09 | P1 / research lead | DOPE utility evidence is selection-exposed or too narrow | Hold out dataset families; freeze learners, budgets, controls, and failure treatment | Untouched real-task evaluation with full cohort, intervals, and equal-budget/unconstrained tracks |
| B10 | P1 / ASR evaluation lead | Energy shorthand exceeds measured domain and workload | Paired host/device measurement across realistic duty cycles and input regimes | Quality–latency–energy card; exact energy boundary and reproducible paired baseline |
| B11 | P1 / speech quality lead | TTS judge improvement is mistaken for human preference | Independent blinded listening study and text/domain stress tests | Listening-study report and distributional failures beside automatic metrics |
| B12 | P1 / canonical standard lead | Static score is mistaken for semantic correctness or autonomy | Calibrate rules and measure semantic migration outcomes | Labeled rule-validation corpus and accepted-change analysis |
| B13 | P1 / operations lead | Recovery is demonstrated only in orderly paths | Exercise abrupt process death, host loss, duplicate messages, stale leases, partial writes | Recovery matrix with no double execution/acceptance and explicit unknown-state reconciliation |
| B14 | P1 / product integration lead | Speech component releases are not qualified as a combined loop | Pin actual ASR, reasoning, tool, TTS, and audio-device stack | End-to-end turn benchmark; dependency upgrade accepted only with new joint evidence |
| B15 | P2 / distribution lead | Developer-host success is treated as broad deployment readiness | Test clean install, upgrade, rollback, backup/restore, multiple supported hosts | Clean-machine and operational qualification package |
| B16 | P2 / research systems lead | Proposed optimizations accumulate without attribution | Stage ablations and stop unpromising arms before integration | Mechanism-level result ledger; rejected arms retained and survivor gains reproduced |

A closure item is complete when its evidence answers the stated blocker, not when a pull request merges. A code change can close an implementation gap while leaving a measurement or operational gap open.

## 10. Casebook scene specifications

Each scene below is a **proposed teaching reconstruction**. Use a real dated incident only after its source is located and approved for attribution. Never invent dialogue, operational history, participant behavior, or achieved results.

| Scene | Opening tension | Discovery | Ending artifact |
| --- | --- | --- | --- |
| The green check on the wrong change | A candidate passed before another merge moved the base | Verification has identity and freshness, not just a color | Change passport and replay rule |
| The score that could not authorize a release | The repository passes static checks but a production trust boundary is incomplete | Static conformance and operational authority are separate | Qualification map with actual exit criteria |
| The tiny file with a large responsibility | A generator is small enough to move outside the firewall | Utility, disclosure, formal guarantees, and rights are independent | Portable-learning release contract |
| The faster model that costs more at the wall | A kernel benchmark improves while an always-on app barely changes | Duty cycle, capture, UI wakeups, and end-to-end accounting matter | Paired whole-loop energy report |
| The policy that never saw uncertainty | The policy has a low-confidence branch but receives a constant confidence | Correct local logic can be defeated by an incorrect interface | Authentic policy-input contract |
| The training example the user rejected | A feedback label exists, but the export path treats label presence as approval | Data admission is executable policy | Eligibility state machine and poisoned-label test |
| The voice that beat its own judge | A composite improves, but its terms overlap training | Independence is a property to measure and test | Evaluation ladder ending in blinded listening |

Each scene should contain a concrete artifact excerpt, one reader prediction, the observed or hypothetical result clearly labeled, and a decision the reader can transfer to another stack. Do not end every scene with a warning; end with a working design rule and its cost.

## 11. Claims writers may and may not publish

| Tempting wording | Approved direction |
| --- | --- |
| “Jeryu has 100% GitHub parity.” | “Jeryu implements a GitHub-compatible surface; the publication must name the tested feature and client matrix.” |
| “The whole platform is 100% Rust.” | Name the audited Rust runtime or server components and the TypeScript/React/Python boundaries that remain |
| “GitHub and GitLab are not ready for agents.” | Compare current platforms on a frozen agent workload and measurable coordination/evidence requirements |
| “DOPE is the best real-to-synthetic system.” | State the benchmark, byte constraint, downstream learners, uncertainty, selection exposure, and unsupported cases |
| “Synthetic means the records are safe to share.” | State utility, attack screening, formal privacy, and rights decisions separately |
| “JSR uses half the power.” | Quote the exact paired energy result and domain, or label a broader target as unmeasured |
| “Personalization gets WER to zero.” | Report held-out phrase/session/device performance and residual failure modes |
| “A static score proves autonomous readiness.” | Explain what the score observes and pair it with runtime, outcome, and recovery evidence |
| “A model solved 97% of the work.” | Name the cohort, task granularity, attempt policy, judged-pass meaning, missing outcomes, final acceptance, and cost coverage |
| “XSR sounds human.” | Present a specific listening-study result if available; otherwise describe automatic metrics and their limits |
| “A passing promotion receipt proves the model is safe to activate.” | Verify the receipt's authenticity, finite metrics, candidate identity, scope, freshness, and rollback state |

A repository's own headline is not an editorial waiver. Quote sparingly when its wording is the subject of analysis; otherwise paraphrase within the evidence's supported scope.

## 12. Technical-review acceptance checklist

Before a case is accepted for manuscript integration, the reviewer must be able to answer yes to these questions:

- Is the source snapshot explicit, and does the prose distinguish mirror, source, artifact, and deployment identities?
- Is every empirical claim attached to the actual dataset, baseline, mode, hardware, evaluator, and uncertainty?
- Are proposed improvements labeled as proposals, including numeric targets copied from the supplied speech specifications?
- Does the case identify an implemented mechanism and at least one concrete unresolved boundary?
- Does every stated blocker have a named owner role, a closure action, and evidence that would actually close it?
- Have failed runs, missing judgments, skipped model tests, stale checks, and unsupported cases remained visible?
- Does a competitor comparison use current official documentation and a reproducible scope?
- Does the reader receive an artifact or decision procedure they can apply without adopting these projects?
- Is the narrative engaging without invented events, false certainty, or repetitive qualification language?
- Has the chapter stayed within its page and word budget, moving deep inventories to the companion?

The strongest version of this book shows a team doing the hard work of making autonomy dependable. Its systems chapters should make the engineering frontier clearer, and make the next experiment or implementation step unmistakable.
