# Evidence, claims, and publication rules

**Role:** the shared evidence contract for every author, researcher, technical reviewer, figure maker and editor.

**Edition baseline:** 2026-12-10. **Scope:** publication evidence, not permission to execute a repository, deploy a service, train on private data or publish a manuscript. Drafting continues when a product claim is unproved: explain the architecture, show the available evidence and specify the missing experiment.

Read this file with [05_Systems_and_Blockers.md](05_Systems_and_Blockers.md), [07_Model_Training_and_Evaluation.md](07_Model_Training_and_Evaluation.md), [09_Agent_Production_and_Review.md](09_Agent_Production_and_Review.md) and [10_Sources.md](10_Sources.md). The chapter briefs own narrative placement. This file owns the meaning and admissibility of claims.

## 1. The editorial commitment

The book argues that autonomous engineering is an achievable systems program. Its credibility comes from showing the relationship between a requested outcome, an implementation, a check, an accepted artifact and a result in use. Preserve that relationship even when a shorter sentence would sound more impressive.

Treat the reader as an engineering peer. A failure boundary is useful information. A source-preview component can illustrate an excellent design without being described as a finished production platform. A promising observational result can justify a controlled experiment without proving its outcome in advance.

Every substantive claim must answer four questions: **what was observed, on which exact subject, by which method, and what follows from it?** If the fourth answer is an inference, identify it as one. This does not require a disclaimer after every sentence. Establish scope at the start of the passage, put the decisive limitation beside the number or figure, and keep language consistent within that scope.

## 2. Evidence has separate dimensions

Do not arrange every fact on one simplistic ladder. A verified source file and a well-designed prospective experiment answer different questions. Store these dimensions independently.

| Dimension | Allowed values | Meaning |
| --- | --- | --- |
| Claim kind | observation, attributed report, derived arithmetic, interpretation, design proposal, forecast, normative argument | Whether the sentence describes evidence, reasons from it or proposes something |
| Artifact state | absent, specified, source-inspected, built, tested, deployed, operationally-observed | The state actually established for the cited artifact |
| Verification | author-reported, source-corroborated, independently-recomputed, independently-reproduced | What this review added beyond the original assertion |
| Evaluation setting | synthetic fixture, seeded fault, public benchmark, private holdout, production cohort | The population to which the measurement belongs |
| Scope | component, child task, parent request, project, fleet, business outcome | The unit that passed or failed |
| Availability | public immutable, public mutable, private reviewable, unavailable | Whether another reviewer can inspect the support |

“Source-inspected” means that a reviewer read the relevant implementation. It does not mean it was executed. “Independently-recomputed” means arithmetic was reproduced from available records. It does not validate whether those records truthfully describe the world. “Independently-reproduced” requires a new execution under a declared protocol, not a copied receipt.

A source-bound test proves only its asserted conditions. A passing fake-provider test is evidence about harness behavior under that fixture. A benchmark declaration is a plan. An installed provider configuration is not proof that the requested model served the response. A successful child task does not imply the complete parent request is correct.

## 3. The claim register

Maintain one machine-readable register alongside the manuscript. The following is a **schema example**, not a measured result or an instruction to create these values blindly.

```yaml
claim_id: CLM-EXAMPLE-001
sentence: "The candidate rejects a tree-mutating verification command."
kind: observation
artifact_state: source-inspected
verification: source-corroborated
scope: component
population: "declared verification flow at the pinned source revision"
source_ids: [SRC-ADM-VERIFIER]
source_revision: "56e97250b487a1a22d4764412cc297446b4f5c9d"
locator: "crates/admiralty-harness/src/verifier.rs::verify_candidate_in_clean_lane"
method: "read source; no execution"
limitations: ["does not establish full adversarial coverage"]
counterevidence_ids: []
allowed_chapters: [CH07, CH09]
last_checked: "2026-12-10"
recheck_trigger: "source revision or verification policy changes"
publication_state: supported_with_scope
review_owner: technical_editor
```

For a numeric result add: dataset digest, cohort construction, numerator, denominator, exclusions, missingness, metric formula, units, direction of improvement, baseline, uncertainty method, hardware, software, random seeds, repetitions, cost coverage and analysis code digest. Use `not_applicable` when genuinely irrelevant and `unknown` when missing. Never replace unknown cost, energy or failed-work counts with zero.

For a claim about a product comparison add: compared versions, date, workload, feature definition, relevant configuration and evidence for each side. For a legal assertion add jurisdiction, date and official authority; keep business strategy distinct from legal entitlement.

Publication states are `supported`, `supported_with_scope`, `attributed_only`, `proposal`, `needs_evidence` and `retired`. A `needs_evidence` entry may appear in an engineering gap or experiment box. It may not appear as established fact in the abstract, introduction, chapter opening, caption or marketing copy.

## 4. Source identity and inspected coverage

The following pins were established during this authoring-package review. They are immutable inspection baselines, not statements that the deployed systems are current to these commits. Source and implementation pins for DOPE, Jeryu and the voice systems are recorded in [05_Systems_and_Blockers.md](05_Systems_and_Blockers.md); keep its inspected-source table linked in the combined source index.

| Source ID | Repository and revision | Inspection boundary |
| --- | --- | --- |
| SRC-JAN-HUB | `neverhuman/jankurai-audit` at `b9d5e05d34b87c491941f309d42b0099b32d32ff` | README, architecture, family lock and tree metadata |
| SRC-JAN-CORE | `neverhuman/jankurai-audit-core` at `1d301d234f4ffa8c3f6f1374cb45c6f0cd66d6b3` | Locked family member; README, rule catalog, local gate implementation and tree metadata |
| SRC-JAN-STANDARD | `neverhuman/jankurai-audit-standard` at `9b0ff5d4845e76dd483d2aeae4614357b9fd337b` | Locked family member; standard, audit rubric, README and tree metadata |
| SRC-ADM-HEAD | `neverhuman/admiralty` at `56e97250b487a1a22d4764412cc297446b4f5c9d` | Workspace manifest, routing/release/operator docs, selected implementation and test sources, exported ledger |

The requested Jankurai URL redirected to repository ID `1235920841`; GitHub search returned `neverhuman/jankurai-audit` for that same ID. Its README identifies the hosted forge as authoritative and GitHub as a publishing mirror. The hub's `family.lock` pins fourteen component repositories; inspecting the hub alone would miss the auditor implementation. These facts are recorded in the [pinned hub README][jan-readme], [architecture][jan-architecture] and [family lock][jan-lock].

No project was built, no CI job was rerun, no provider was invoked and no deployment was independently qualified for this review. The public ledger arithmetic in Section 6 was independently recomputed. Documentation and source inspection support the remaining implementation observations.

### 4.1 Required source-manifest fields

For each inspected repository preserve requested URL, resolved repository identity, repository ID when available, public/private status, authoritative host, observed default branch, exact commit, inspected paths, release label, source timestamp, inspection timestamp and coverage limitations. For split families include the lockfile revision and the exact member commits used. Record mirror lag as unknown unless directly measured.

For attachments preserve filename, checksum and relevant section/page locators. The supplied outlines are editorial inputs and may contain unsupported claims. The supplied *Fundamentals of Data Engineering* is a reference for general craft; it does not validate this book's engineering assertions. Do not reproduce its text, diagrams, exercises or distinctive expressions.

## 5. What the current source supports

### 5.1 Canonical programming

The pinned Jankurai standard publishes a reduced reference stack, explicit ownership and test maps, generated-zone rules, validation lanes and agent-readable failure information. These are strong examples of turning conventions into navigable contracts. It describes several canonical-shape and variety controls as advisory experimental rules. It does not establish that a particular score, language count or file-length limit causes a given improvement in software outcomes. [Source: standard][jan-standard].

The local gate's implementation separates findings from enforcement. Blocking is opt-in; advisory mode can exit successfully while findings remain. A documented local bypass also returns success. Therefore “the hook returned zero” is insufficient evidence of conformance or protected merge enforcement. The book should show the report, enforcement mode and independent publication gate. This is an architectural distinction, not an allegation that a local convenience mechanism is intended as a security boundary. [Source: gate implementation][jan-gate].

The hub limits its audit to static policy and structure and excludes runtime application testing and cloud account permissions. Preserve those limits when explaining scores. A badge is bound to its recorded revision and auditor version; it is not a correctness probability. [Source: hub README][jan-readme].

### 5.2 Harness behavior

Admiralty's inspected source includes deterministic plan validation for dependencies, requested-outcome coverage, owned paths, protected paths, blocking questions and checking policy. The candidate verifier checks scope and verification results, rejecting tree mutation by checking commands. These are concrete design examples. They do not establish complete verification coverage. [Sources: plan lint][adm-lint]; [candidate verifier][adm-verifier].

The release documentation distinguishes an opt-in `trusted_local` harness from general native production execution. Worktree isolation, a serialized merge train and scoped worker tools are documented; OCI isolation, remote fleet execution and live-provider comparative qualification remain separate work. Preserve this boundary. An isolated Git worktree does not isolate credentials, processes or network effects. [Sources: release status][adm-release]; [operator manual][adm-harness].

The seeded test source covers eight deterministic fault scenarios using a fake agent. The twelve-order comparison is a declared opt-in specification excluded from automated CI. A source reader can report these facts; a writer may not invent the comparative result. [Sources: test][adm-seeded-test]; [manifest][adm-seeded-manifest].

### 5.3 Avoid accidental doctrinal rewriting

Jankurai's reference product stack names PostgreSQL. Admiralty's observed store is SQLite. Describe the actual system and explain the decision rather than silently changing the repository facts to match a preferred architecture. Similarly, reconcile Jankurai's advisory worktree-sprawl rule with Admiralty's managed worktree lanes through explicit ownership, leases, fencing and cleanup. Neither a policy slogan nor an exception alone proves correct coordination.

## 6. The Luna 97% case: exact scope and arithmetic

This is the strongest current numeric teaching case because it contains both a promising result and a visible measurement gap.

### 6.1 Immutable input

| Field | Value |
| --- | --- |
| Repository commit | `56e97250b487a1a22d4764412cc297446b4f5c9d` |
| Path | `data/history/ledger/model_usage_2026-10-18.jsonl` |
| Git blob SHA-1 | `951efbbe8b9c6a797f1b2d3cb91697f791a473b8` |
| Bytes | 395,937 |
| SHA-256 | `8d4964e78e39427616d1fd7f0d8ab19c1b280cd5f74a79e12bca5a60fb24f42d` |
| Earliest record | 2026-10-18 02:50:00 UTC |
| Latest record | 2026-10-18 17:22:35 UTC |
| Parsed distinct JSON objects | 1,126 |

The byte hash was checked against the fetched Git blob. The reconstruction below is arithmetic on these records, not a new execution of Admiralty. [Source: exact ledger][adm-ledger].

### 6.2 Cohort construction

1. Parse nonblank JSONL records; retain the original bytes and all rows.
2. Define judged outcomes as `pass`, `fail`, `loop`, `timeout` or `escalated`. `started`, `deescalated` and null are not judgments.
3. Exclude rows with missing `project` or `task` from project/task grouping and report their count separately.
4. Group valid rows by the pair `(project, task)`. These are labels, sometimes compound labels; do not rename them atomic coding tasks.
5. For each group find the earliest timestamp with a judged outcome. Consider every record tied at that timestamp.
6. Admit a Luna group only when the earliest tied judgments all identify the model as exactly `gpt-6-luna` and agree on binary `pass` versus non-pass. Preserve disagreement between different non-pass reasons in the detailed record. A pass/non-pass or identity disagreement is ambiguous, not a free choice for the analyst.
7. Count a pass only when the admitted earliest judgment is `pass`. Compute numerator divided by denominator, preserving the underlying counts.

Two Luna groups have simultaneous `fail` and `escalated` entries. Both are non-pass, so the binary result is insensitive to their ordering. One Sol group has a simultaneous pass/fail conflict; it does not enter the Luna cohort. This rule prevents file order from deciding a favorable result.

### 6.3 Recomputed result

| Project label | First-judged Luna groups | Marked pass |
| --- | ---: | ---: |
| jopedime | 61 | 61 |
| super_captain | 2 | 1 |
| jarambit | 47 | 47 |
| dope | 41 | 39 |
| joil | 36 | 33 |
| admiralty | 36 | 35 |
| **Total** | **223** | **216** |

The resulting fraction is `216 / 223 = 96.8609865%`, reported as **96.9%** or approximately **97%**, with the full cohort label adjacent. The project rows are descriptive breakdowns; they are not independent comparative model trials. [Derived from exact ledger][adm-ledger].

**Allowed manuscript wording:** “In a public October 18 Admiralty routing ledger, 216 of 223 project/task groups whose first recorded judgment was on the Luna route were marked pass, a 96.9% self-reported first-judgment pass share. The ledger does not independently establish accepted delivery or complete token cost.”

### 6.4 Missingness and alternative denominators

| Coverage fact | Recomputed value | Interpretation |
| --- | ---: | --- |
| Rows with null outcome | 306 | Unknown judgments remain unknown |
| Judged rows missing project/task | 8 | Exclude from grouped result; retain as data-quality exceptions |
| Valid project/task groups | 397 | Includes multiple models, reviews and operational work |
| Valid groups with any judgment | 351 | Selected observed population |
| Valid groups with no judgment | 46 | Cannot be silently counted as successes |
| Valid groups mentioning Luna at least once | 255 | Different population from first-judged Luna |
| Luna-mentioned groups with no judgment | 24 | Demonstrates selection risk |
| Groups whose first chronological event is Luna | 247 | “First routed” is not “first judged” |
| First-judged Luna groups with medium effort recorded | 221 of 223 | Two have missing effort |
| First-judged Luna groups with a token value | 3 of 223 | Inadequate coverage for a token-cost claim |
| All ledger rows with a token value | 8 of 1,126 | Values include different models, outcomes and grains |

The eight unkeyed judged rows are separate from the 306 null-outcome rows. The raw outcome counts are 398 started, 372 pass, 14 fail, one loop, five escalated, 30 deescalated and 306 null. None of these row totals is an attempt count. [Derived from exact ledger][adm-ledger].

### 6.5 What the result does not establish

The cohort is selected by recorded judgment, not by randomized assignment. It mixes task granularity and work types. The record can contain a selected route, a self-reported outcome and incomplete costs without an independent acceptance receipt. Parent workplans may receive substantial planning and integration help. The requested route name is not independently observed provider identity. Medium reasoning effort is not a numeric token cap. Missing outcomes and selective escalation can distort comparisons.

Accordingly, the result does not establish 97% completion of all software work, 97% accepted parent requests, 97% success at a fixed token budget, a universal model capability, a causal benefit from Jankurai or a validated autonomous release rate. Avoid a binomial confidence interval presented as if these were independent randomly sampled tasks. For prospective results use the clustered analysis in [07_Model_Training_and_Evaluation.md](07_Model_Training_and_Evaluation.md).

The historical metric dictionary explicitly describes self-reported selected cohorts and incomplete accounting. Its 503-row source refers to an older source pin; an earlier 449-row proposal is separately marked unverified. Do not sum or compare these as independent experiments. [Sources: dictionary][adm-dictionary]; [source manifest][adm-source-manifest]; [export semantics][adm-history].

### 6.6 Figure and narrative use

CH08 may use a simple cohort flow table or a count graphic: 397 valid groups; 351 with judgments; 223 first-judged Luna groups; 216 marked pass. Do not imply that 351 minus 223 are model failures. Put 46 unjudged groups and the source/date in the caption. Keep the route-specific 24 unjudged groups as a separate annotation because they overlap the all-model population.

The chapter's narrative turn should be: a compelling low-cost execution signal prompts the team to ask what “done” means and build stronger acceptance/accounting. CH09 explains independent verification; CH13 turns accepted trajectories into training material; CH15 evaluates the improved system prospectively. The same 97% observation is not reintroduced as a new result in each chapter.

## 7. High-risk claim register for the book

| Claim ID | Requested idea | Permitted treatment now | Evidence needed for a stronger statement |
| --- | --- | --- | --- |
| CLM-LUNA-97 | “97% of tasks completed with Luna” | Use Section 6's exact first-judgment cohort and limitations | Immutable parent/request/attempt/acceptance ledger, complete costs, stable cohort, independent oracles and reopen follow-up |
| CLM-LUNA-BUDGET | “low token budget” | Describe configured effort and the economic hypothesis | Numeric per-request token/currency budgets, observed usage coverage and all planning/retry/verification costs |
| CLM-CANON-LIFT | Reduced human entropy improves agents | Mechanistic thesis plus controlled trial | Behavior-preserving paired repositories, randomized/paired requests, cost and defect outcomes |
| CLM-SPECIALIST | Fine-tuned 30–100B models win | Research program with historical precedent | Frozen base/checkpoint, rights-cleared data, held-out repositories and time, matched budgets, production follow-up |
| CLM-FORGE-PARITY | “100% GitHub/GitLab drop-in parity” | Precisely scoped compatibility objective or measured feature slice from 05 | Versioned API/Git/auth/CI/webhook/UI/migration contract matrix, independent client probes and operational recovery tests |
| CLM-FORGE-RUST | “100% Rust” | State the measured component boundary | Source/language inventory, generated and vendored code rules, runtime dependencies, UI and deployment scope |
| CLM-ASR-POWER | “50% power” | Hypothesis or attributed result unless 05 supplies a matched measured cohort | Equal task quality/latency, named baseline, hardware/meter boundary, duration, repetitions, energy and power units |
| CLM-ASR-BEST | “world's most profound/best ASR” | Author ambition or a narrowly defined benchmark result | Representative baselines, reproducible WER/latency/energy frontier, uncertainty and independent replication |
| CLM-VOICE-REALTIME | End-to-end ASR → reasoning → TTS in real time | Component architecture or scoped tested flow | End-to-end p50/p95 latency, interruption behavior, task correctness, acoustic conditions and resource measurements |
| CLM-DOPE-BEST | Best real-to-synthetic downstream conversion | Explain mechanism and exact measured slices | Leakage-free dataset/task holdouts, strong baselines, compute/byte accounting, downstream quality and privacy evaluation |
| CLM-AUTORESEARCH | Agents autonomously invent useful algorithms | Taxonomy, published system results and explicit replication limits | Objective definition, held-out tasks, evaluator integrity, search budget, novelty and independent usefulness checks |
| CLM-ONESHOT | Foundation models solve problems in one shot | A defined single-proposal regime for a bounded domain | Separate proposals, tool calls, retries, training/search costs and post-generation verification; report distributions and failures |
| CLM-DYNAMIC-IP | Dynamic IP is necessary | Clearly defined strategic/architectural argument | Operational examples and dated jurisdiction-specific legal sources; no assumption that generated output automatically grants enforceable rights |
| CLM-AUTONOMY-100 | 100% autonomous programming | Engineering goal with a declared boundary | Complete intake-to-operation workload, exception/intervention taxonomy, safety controls, parent outcomes and longitudinal evidence |

The phrase “human entropy” names avoidable variation in conventions, structure and implicit knowledge. It must not be presented as a measured Shannon entropy unless a random variable, probability distribution and estimator are specified. Standardization is not evidence that human judgment has no value.

## 8. Comparison rules

Compare systems on the same outcome, not on a convenient proxy. A lower token count can accompany more failed requests. A shorter response latency can accompany greater total energy. A high static score can accompany incomplete functionality. A high task pass rate can coexist with failed integration.

Use matched inputs, versions, environment and acceptance conditions wherever possible. Record equivalence limits. Separate train-time expense from serving cost; dense total parameters from MoE active parameters; power from energy; compression ratio from downstream utility; and successful examples from a fixed population.

Do not depict GitHub/GitLab as lacking a capability merely because a proposed replacement treats it differently. Inspect the current official documentation for the feature being compared. The durable thesis concerns agent workload, throughput, evidence, authority and coordination. Product rhetoric should not substitute for a compatibility specification.

## 9. Benchmark quality and chronological evidence

Public benchmark results are useful historical records, but a familiar benchmark name is not a permanent guarantee of validity. The primary sources reviewed here include an earlier OpenAI critique of SWE-bench Verified and its later July 8, 2026 audit of SWE-bench Pro. The later analysis retracts the earlier recommendation to adopt Pro. The book should teach readers to check task/oracle alignment and contamination in any benchmark, including its own. It should not present Pro as an unqualified repair for Verified. [Sources: Verified analysis][eval-verified]; [later Pro analysis][eval-pro].

When a paper reports a score, retain the authors' version, harness, benchmark and date. State whether the book reproduced it. Do not carry historical “state of the art” language into the present. Author-produced benchmarks and evaluations remain attributed reports until independently reproduced.

## 10. Evidence packets for authoring

Each drafting packet must contain a claim list, immutable source locators, read coverage, relevant negative evidence, permitted wording, unresolved questions and figure-ready data. It must separate supplied founder statements, repository observations, paper results, the writer's interpretation and proposed work.

Each figure packet must include the input table, transformation recipe, units, metric definition, population, missingness and a caption draft. Graphs made from illustrative data must say **illustrative** in the caption and source metadata. Never make up a WER curve, cost-saving chart, failure count or production chronology to improve the story.

Each case-study packet must include a bounded incident, protagonist role, decision, competing options, evidence observed at the time, outcome and residual uncertainty. If the incident is invented to teach an idea, label it as a fictional worked example at its first appearance and maintain that label in the continuity register.

## 11. Evidence refresh and correction

Recheck when a source revision changes, a claim becomes more general, a figure adds another cohort, a product comparison moves to a new version, or a source is retracted/corrected. Do not refresh unrelated chapters merely because time passed. Use one dated evidence cutoff for each manuscript release and identify explicitly retained historical examples.

If a mirror moves, retain the old pin for the historical case and record the new identity separately. If a result changes, preserve the earlier claim and correction lineage. Do not overwrite the ledger to make an old statement seem to have always been accurate.

An unavailable source can be downgraded to attributed-only, replaced by a reproducible illustration, or removed. It must not be filled with a plausible invented value. Evidence collection should proceed independently of prose drafting so that a missing benchmark does not freeze the whole book.

## 12. Chapter acceptance checks

A technical reviewer should be able to select every factual sentence, table cell and numeric axis and reach its support without guessing. Reviewers check that the cited artifact has the same subject, revision, metric and population as the sentence. They verify that a source-inspected implementation is not called tested, that tests are not called production results, and that the conclusion does not outrun the evidence.

CH03 needs policy-versus-measurement discipline. CH05 needs traceable parent outcomes and decomposition assumptions. CH07–CH09 need actual enforcement and acceptance boundaries. CH10 needs feature-level compatibility. CH12 needs downstream and leakage discipline. CH13–CH15 need train/eval separation. CH16–CH18 need search and evaluation budgets. CH19 needs a stable definition of dynamic IP and dated legal support. CH20–CH21 need complete audio-system measurements. The concluding chapters may synthesize these findings but may not silently promote proposals into achieved capabilities.

The final editor blocks publication only of the unsupported claim or affected result. The rest of the manuscript continues through the production process. Human reviewers receive a concrete evidence packet and a clear decision, not a request to approve an undefined future claim.

## Source links used in this file

[jan-readme]: https://github.com/neverhuman/jankurai-audit/blob/b9d5e05d34b87c491941f309d42b0099b32d32ff/README.md
[jan-architecture]: https://github.com/neverhuman/jankurai-audit/blob/b9d5e05d34b87c491941f309d42b0099b32d32ff/docs/architecture.md
[jan-lock]: https://github.com/neverhuman/jankurai-audit/blob/b9d5e05d34b87c491941f309d42b0099b32d32ff/family.lock
[jan-standard]: https://github.com/neverhuman/jankurai-audit-standard/blob/9b0ff5d4845e76dd483d2aeae4614357b9fd337b/docs/agent-native-standard.md
[jan-gate]: https://github.com/neverhuman/jankurai-audit-core/blob/1d301d234f4ffa8c3f6f1374cb45c6f0cd66d6b3/crates/jankurai/src/commands/gate.rs
[adm-lint]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/crates/admiralty-core/src/harness/lint.rs
[adm-verifier]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/crates/admiralty-harness/src/verifier.rs
[adm-release]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/docs/operators/release-status.md
[adm-harness]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/docs/operators/harness.md
[adm-seeded-test]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/tests/integration/harness_seeded_benchmark.rs
[adm-seeded-manifest]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/benchmarks/seeded/manifest.json
[adm-ledger]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/data/history/ledger/model_usage_2026-10-18.jsonl
[adm-dictionary]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/docs/architecture/legacy-metric-dictionary.md
[adm-source-manifest]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/tests/fixtures/legacy/source-manifest.json
[adm-history]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/data/history/README.md
[eval-verified]: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
[eval-pro]: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
