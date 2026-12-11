# Experiments, worked artifacts, and the cumulative fieldbook

## 1. What this document commissions

The finished book should leave a team with a small, coherent experimental system. This file specifies **eight cumulative labs and eleven experiments**. They are proposed protocols, not completed results. Each experiment may support, narrow, or reject the book's hypothesis. When a real result is unavailable, the manuscript teaches the protocol and an explicitly constructed example; it must not manufacture a benchmark plot.

The main text contains the decision, mechanism, compact worked artifact, and interpretation. The companion contains runnable code, pinned environments, raw results, machine-readable schemas, and full analysis. These companion artifacts are outputs the writing/engineering agents must create and validate; they are not claimed to be included in this authoring package. Never advertise a missing executable in the final manuscript.

The proposed reference workload is the six o'clock export service in [03_Narrative_and_Continuity.md](03_Narrative_and_Continuity.md). Use a local deterministic service and synthetic operational data for a portable exercise, with no live customer side effects. Introduce real project data only when its permissions, provenance, and scope are established.

## 2. Common experiment contract

Every experiment must record:

1. The engineering decision it informs and a disconfirming outcome.
2. Hypothesis, eligible population, unit of analysis, primary outcome, constraints, and baselines.
3. Versions/digests for source, policy, data, splits, evaluator, toolchain, and configuration.
4. Assignment, pairing, randomization, repetitions, resource budget, and allowed tuning.
5. Failure, timeout, invalid-output, missing-telemetry, cancellation, and escalation treatment.
6. Analysis plan, uncertainty method, multiplicity/early-stopping treatment when applicable, and promotion rule.
7. Raw-record schema, access permissions, reproduction procedure, and known limits.

Freeze the meaningful choices before observing protected outcomes. Do not automatically choose a sample size by convention. Use a pilot or existing variance estimate, desired precision or detectable effect, clustering, and available resources to justify it. A small demonstration remains a demonstration. Report descriptive uncertainty honestly when inferential assumptions are weak.

### Unit of analysis

Use the **parent request** for engineering policy outcomes. Use the problem/dataset family for generalization claims when related tasks are dependent. Use speaker/device/session groups for speech transfer. Repeated attempts on one task do not create independent requests. Generated variants do not erase shared source lineage.

### Resource accounting

Record planner, executor, critic, tool, compilation, evaluation, retry, repair, integration, deployment, recovery, and any human work. Separate known zero from missing. State whether preparation/training is treated as an upfront investment, amortized per task, or both. API billing, tokens, wall time, CPU/GPU time, and measured energy are distinct quantities.

## 3. The eight-lab progression

| Lab | Chapters | Experiments | Artifact gained |
| --- | --- | --- | --- |
| A. Make the outcome legible | 1–4 | EX01 | Scope card, outcome contract, canonical repository profile |
| B. Make work executable | 5–8 | EX02 | Task graph, context packet, planner/worker comparison |
| C. Deliver and recover | 7–11 | EX03–EX04 | Durable attempt, independent acceptance, qualified integration/release |
| D. Preserve useful data | 12 | EX05 | Representation utility/rights contract and comparison |
| E. Learn a better policy | 13–15 | EX06 | Corpus, trained candidates, qualified policy decision |
| F. Produce and test new solutions | 16–18 | EX07–EX08 | Research ledger and committed first-candidate evaluation |
| G. Add a conversational operator | 20–21 | EX09–EX10 | Matched speech measurements and acoustic-to-action trace |
| H. Regenerate and expand | 19, 22–24 | EX11 | Successor-team dossier and scope-expansion decision |

The labs accumulate artifacts but remain independently understandable. Each begins with a supplied baseline state, expected environment, input/output manifest, and explicit completion criterion. A reader should not need to complete expensive model training to learn from the later organizational or voice chapters. Provide recorded example data only when it is clearly labeled and sufficient to reproduce the analysis, not misrepresented as a fresh run.

## 4. Experiment protocols

### EX01 — Does a canonical environment reduce avoidable work?

**Decision:** Which conventions justify migration and enforcement? **Hypothesis:** A coherent canonical profile improves accepted-parent outcomes or total resource efficiency on the chosen tasks, not merely formatting consistency.

Construct matched repository variants with equivalent behavior and comparable task difficulty. The conventional condition should be a competent, realistic repository, not deliberately disorganized. The canonical condition applies a small justified set of rules: ownership, layout, interfaces, error conventions, build/test entry points, and discoverable task context. Keep the task semantics, available tools, model, budget, and acceptance evaluator fixed where possible. Counterbalance order and keep variants from leaking solutions across evaluation.

Measure accepted-parent rate, time/cost to acceptance, context/navigation calls, unnecessary edits, integration failures, and exception burden. Record language and pattern count as descriptors, not a universal entropy score. Use paired analysis and cluster related tasks. Analyze the interaction with task type: a canon may help maintenance and impose unnecessary cost on an exploratory subsystem.

**Failure test:** Include one justified polyglot boundary and a novel domain feature. A canon that forces an inferior rewrite or hides meaningful differences should lose on those cases. **Artifacts:** Both source snapshots, semantic-equivalence checks, task manifest, policy record, raw traces, acceptance decisions, and migration-cost estimate. **Main-text result format:** An effect table and one worked before/after navigation example; no unmeasured “10×” claim.

### EX02 — Does stronger planning make economical execution better?

**Decision:** When is a powerful planner worth its cost? Use the more detailed staged protocol in [07_Model_Training_and_Evaluation.md](07_Model_Training_and_Evaluation.md) as the controlling design.

Compare a cheap policy operating directly, a strong planner with economical workers, and a strong end-to-end policy. Add a simpler planning baseline where it helps isolate whether deep reasoning or merely explicit decomposition creates the gain. Use the same eligible parent requests, outcome contracts, acceptance boundary, tools, and total policy limits. Do not compare a hand-selected cheap leaf-task cohort with an unfiltered strong-model workload.

Measure parent acceptance, coverage, planner revisions, integration defects, escalation, latency, full resource cost, and human intervention. Evaluate task graphs before execution for unsatisfied dependencies, conflicting ownership, missing integration, and unowned decisions. Retain plans that look elegant but perform poorly. The strongest model is a measured role, not a permanent brand assignment.

**Failure test:** Include a parent with an ambiguous customer decision, a cyclic dependency, and a task that is easier to solve directly than to decompose. **Artifact:** A versioned parent contract, alternative workplans, execution traces, and independent parent-level outcomes. **Interpretation:** The experiment may show that powerful planning pays only above a complexity threshold or that canonicalization makes a simpler planner sufficient.

### EX03 — Can the system recover and still establish acceptance?

**Decision:** Which execution and release scope is qualified? Build a deterministic fault-injection suite around the exact state machine and tool semantics.

Inject faults at recorded transitions: before claim, after claim but before execution, after an external request with lost response, before evidence persistence, after evidence but before admission, during integration, and during a mixed-version release. Add stale lease, duplicated message, changed contract, and cancelled task cases where relevant. The expected state and next permitted action must be specified independently of the implementation being tested.

Check candidate and attempt identity, reconciliation, permitted side effects, acceptance evidence, customer-visible outcome, and recovery time. Show a failure that should produce insufficient evidence rather than success. Do not claim universal exactly-once execution from a passing finite suite. If the design guarantees at-most-once dispatch or idempotent effect for a particular tool, describe that precise contract and assumptions.

**Artifact:** Fault schedule, event trace, state assertions, independent acceptance dossier, release/state recovery record. **Closure evidence:** The declared faults are actually run in the named environment; a clean process restart alone is insufficient. **Interpretation:** A trusted local qualification does not automatically establish multi-tenant isolation or hostile-code execution readiness.

### EX04 — Does the forge support the required agent workload?

**Decision:** Stay on the incumbent, extend it, or migrate. Read current GitHub/GitLab capabilities fairly and define the actual workload before the comparison.

Create a compatibility matrix covering repository clone/fetch/push, permissions, branches/tags, pull/merge requests, reviews, required checks, concurrent base movement, merge queue, CI/artifacts, hooks, search, API/client behavior, data migration, and recovery. Only include features in the claim's declared denominator, but do not omit inconvenient workflows that the target users rely on. Mark behavior, API surface, operational quality, and administrative capability separately.

Run representative client journeys against fixed versions/configurations. Include conflicting changes, a stale acceptance receipt, replayed hooks, renamed projects, interrupted migration, and a failed rollout. Measure accepted integrated changes per time/cost with comparable verification and quality constraints. Track unsupported journeys as failures or explicit exclusions, never as implicit parity.

**Artifact:** Frozen parity matrix, journey scripts, raw responses, qualified client versions, concurrency traces, migration rehearsal, and rollback plan. **Interpretation:** A Rust backend can be an implementation advantage, but does not itself prove compatibility, speed, or total cost. Inspect the exact product boundary before saying “100% Rust.”

### EX05 — Which representation preserves downstream utility?

**Decision:** Whether to use raw data, a compact representation, DOPE, or another method for a declared downstream task and budget.

Split real source data before fitting transforms or optimizing representations. Preserve deployment-relevant grouping and temporal boundaries. Compare raw-data baseline, a simple competent compression/synthetic baseline, and the proposed representation under stated storage/transfer/compute limits. Match downstream learners and tuning opportunity where possible; report results across more than one learner if the claimed generality requires it.

Measure artifact bytes, preparation and downstream cost, task metric, calibration/constraint behavior where relevant, and uncertainty across datasets or folds. Separate utility qualification from privacy testing and permission to share. Empirical privacy diagnostics cannot be renamed a formal differential-privacy guarantee. State exactly which attacker or diagnostic was tested.

**Failure test:** Include a rare but important pattern, temporal shift, and a target transformation that could leak protected information. **Artifact:** Split manifest, representation recipe/version, parameter search history, privacy/threat-model note, rights record, and downstream paired results. **Interpretation:** A smaller artifact is useful only in relation to the preserved objective and total lifecycle cost.

### EX06 — Does canonical specialization earn its training cost?

**Decision:** Whether a 30–100B-class specialist is worth developing or operating. The detailed design in [07_Model_Training_and_Evaluation.md](07_Model_Training_and_Evaluation.md) controls this experiment; do not invent a second inconsistent factorial here.

Separate environment effects from training effects. Include base and adapted policies, conventional and canonical repositories, and relevant planner conditions using the staged design. Group split by source repository, parent lineage, task family, and time as appropriate. Keep near-duplicates, repairs, and generated variants together. Record total and active parameters for MoE models, weight precision, context length, serving concurrency, and actual hardware.

Use acceptance-corrected trajectories with role/token masks and valid preferences. Preserve failures with their causal meanings; do not train a model to imitate an invalid action merely because it appears in a trace. Compare quality, generalization, escalation, total cost, and training amortization. Run canaries under the qualified deployment boundary after offline evaluation; a checkpoint does not inherit the previous policy's qualification automatically.

**Failure test:** Include unfamiliar repositories, domain exceptions, longer plans, and tools not seen in the fine-tuning set. **Artifact:** Dataset card, rights/split manifests, reproducible preparation/training configurations, model/policy cards, raw evaluations, promotion decision, and rollback path. **Interpretation:** A specialist may save resources in one scope and lose generality elsewhere; report both.

### EX07 — Does the research loop produce better candidates per budget?

**Decision:** Whether an automated research architecture adds useful search capability. Use the campaign contract in [08_Research_Voice_and_Dynamic_IP.md](08_Research_Voice_and_Dynamic_IP.md).

Compare the current baseline, random or fixed search, and the proposed agent/evolutionary loop under a declared total budget. Keep the protected evaluator independent. Record every candidate, invalid run, timeout, evaluator revision, and human intervention. Give exploration and selection rules enough detail to reproduce the campaign.

**Failure test:** Include a candidate that exploits a development-evaluator shortcut and a campaign where random search is competitive. **Artifact:** Immutable candidate lineage, full resource ledger, fixed final-candidate rule, protected outcome, and novelty/utility assessment. **Interpretation:** Development optimization, scientific novelty, and real utility are separate claims; a report generated by the loop does not close all three.

### EX08 — Does the first committed solution hold up?

**Decision:** When to use a learned producer, retrieval, best-of-k, or an online research loop. Chapter 18 and the advanced protocol document control the commitment rules.

Issue protected problem instances under a fixed allowed-input interface. Record all work before candidate commitment. Hash and timestamp the first artifact before protected evaluation. Keep compile/constraint/utility failures in the first-candidate results even if a repair later succeeds. Count preparation, emission, executable readiness, and accepted-outcome costs separately.

Compare relevant arms under the primary resource constraint and report secondary resource views. Use paired task-family-aware analysis and predeclared criteria. Novelty review must examine substantive algorithmic behavior or mechanism, not simply different text.

**Artifact:** First-candidate deposits, full precommit traces, baseline configurations, raw validity/utility data, uncertainty analysis, and publication wording tied to exact scope. **Interpretation:** Retrieval or iterative search may win. That result guides the architecture rather than invalidating the broader research program.

### EX09 — Does the ASR operating point improve the real tradeoff?

**Decision:** Which speech model/front end/precision/profile should run on the target device? Use one explicitly matched operating point or an honest Pareto comparison.

Freeze audio splits, speaker/device identities, normalization, chunk/lookahead, endpointing, threads, concurrency, hardware, software/weights, and thermal conditions. Randomize repeated run order and preserve instrument/domain metadata. Measure WER with raw edit counts, task-relevant errors, first/stable/final text latency, processing time, and raw/idle-adjusted energy where available.

Separate live and final passes. Report joules per source-audio second separately from watts and from whole-device power. Pair any phoneme-target, feature-processing, or quantization ablation with the same quality and latency requirements. A stored low-bit tensor is not evidence that the target hardware executes useful low-bit operations efficiently.

**Failure test:** Include unfamiliar microphones, accented or noisy speech, names/numbers, endpointing mistakes, and a long sustained run. **Artifact:** Audio/split rights record, operating-point manifest, raw timing/energy traces, edit counts, confidence intervals or descriptive distributions, and comparator configuration. **Interpretation:** Familiar-speaker fine-tuning does not establish general open-ended recognition.

### EX10 — Does the conversational loop report and act truthfully?

**Decision:** Which speech-driven actions can be delegated under live interaction? Test the integrated acoustic-to-tool-to-speech path.

Create timestamped scenarios for status queries, ambiguous entities, low ASR confidence, unauthorized actions, cancellation before dispatch, cancellation after effect, tool timeouts, stale state, interruption during TTS, disconnect/reconnect, and concurrent turns. Keep actual ASR confidence/trust metadata flowing through the runtime policy boundary. Record observed effects separately from intended effects and spoken claims.

Evaluate usefulness, factual/action correctness, clarification behavior, latency, interruption handling, and privacy-aware learning eligibility. Use human listening/judgment where required and document the rubric. A stronger model can propose critiques, but its score is not automatically independent ground truth. Bind any promoted adapter to its exact data/evaluator/receipt identity and reject non-finite metrics.

**Artifact:** Compatible component manifest, causal event traces, acoustic recordings where permitted, authorization/cancellation receipts, response-quality judgments, learning-admission decisions, and promotion record. **Interpretation:** A polished voice demo does not establish a qualified autonomous action loop.

### EX11 — Can a second team regenerate the capability?

**Decision:** Whether the organization retains a usable capability and may expand its scope. Give a successor team a versioned dossier and a realistic changed constraint.

Choose one lost or changed dependency before the drill: provider unavailable, hardware changed, field removed, or a right unavailable for transfer. Declare the outcome and permitted inputs. Log every clarification, intervention, missing dependency, substitute, and cost. Distinguish reproduction, rebuild, adaptation, and improvement.

The final customer contract remains the export deadline and preserved behavior, not a requirement for byte-identical output when adaptation is necessary. Require recovery and operational observation as well as successful construction. A failed drill is a valuable result with a concrete closure list.

**Artifact:** Sealed dossier, access/rights ledger, change contract, successor trace, new release/evidence bundle, cost/time record, and expand/hold/narrow decision. **Interpretation:** A calendar milestone cannot replace a capability gate; the 90-day adoption plan in Chapter 24 advances only when its evidence supports it.

## 5. One worked accounting example

The following numbers are **synthetic teaching values**, not Admiralty or Luna data. Forty eligible parent requests enter a pilot. Thirty are initially routed to the economical policy and ten to the strong policy. The economical policy finishes 24 directly; six escalate, of which four eventually succeed and two remain unfinished. The strong initial policy finishes nine; one remains unfinished. Independent acceptance therefore finds 37 accepted parent outcomes out of 40, while direct economical success is 24/30. Neither percentage describes the other.

Suppose total recorded policy cost is 740 resource units, including planning, all worker attempts, escalation, checking, and integration. Immediate cost per accepted parent is 740/37 = 20 units. During the declared observation window, one accepted parent needs an additional repair costing 40 units and two accepted outcomes are reversed without successful recovery. Retained outcomes are 35 and total cost becomes 780, so cost per retained outcome is 780/35 ≈ 22.29 units. This illustrates why the observation window and all attempted work matter.

The final author must make all categories reconcile and explain how unserved, cancelled, and missing-observation cases are handled. Do not use a synthetic example's clean telemetry to imply that a historical dataset contains those fields. Keep the historical 216/223 Luna calculation separate, with its actual judgment and telemetry limits.

## 6. Chapter artifact handoffs

| Ch. | Required artifact | Consumed by |
| --- | --- | --- |
| 1 | Autonomy scope card | 2, 4, 8, 24 |
| 2 | Architecture and interface map | 3–11, 19 |
| 3 | Canon profile and exception record | 4–7, 14 |
| 4 | Outcome contract and counterexamples | 5, 9, 11 |
| 5 | Typed task graph with integration plan | 6–8 |
| 6 | Context/tool manifest | 7, 13 |
| 7 | Attempt/recovery trace | 8–11, 13 |
| 8 | Routing policy and denominator table | 14–15, 22 |
| 9 | Independent acceptance dossier | 10–11, 15 |
| 10 | Forge journey/compatibility matrix | 11, 24 |
| 11 | Release and recovery dossier | 12–15, 19 |
| 12 | Data representation utility/rights record | 13, 16–18 |
| 13 | Trajectory dataset and split card | 14–15 |
| 14 | Specialist trial report | 15, 22 |
| 15 | Policy promotion decision | 16, 19, 24 |
| 16 | Research campaign and candidate ledger | 17–19 |
| 17 | Problem-to-artifact producer contract | 18 |
| 18 | First-candidate deposit and evaluation | 19, 22 |
| 19 | Capability/rights graph and drill design | 20–24 |
| 20 | ASR operating-point comparison | 21–22 |
| 21 | Causal voice/action trace | 22–24 |
| 22 | Accepted/retained-outcome economics | 23–24 |
| 23 | Decision ownership and exception map | 24 |
| 24 | Regeneration result and scope decision | Next deployment / edition |

## 7. Exhibit program

Each chapter commissions one original figure and one table in its packet. These are starting slots, not a demand for unnecessary diagrams. Consolidate two exhibits if one clear table explains the same decision. Allocate approximately 36 chapter pages to the 48 planned figure/table slots, within the chapter budgets; actual occupancy is calibrated in the layout pilot. Code and worked records also consume budgeted pages.

The signature exhibits are: the customer's deadline timeline; the outcome/control/evidence/learning map; the typed workplan with an integration node; the durable attempt state machine; the parent-denominator and full-cost table; the independent-evidence matrix; the forge admission/revalidation sequence; the canonical-specialist factorial; the research/protected-evaluation boundary; the first-candidate timeline; the speech energy/latency/quality comparison; and the successor-team regeneration graph.

For every figure, create a figure ID, teaching question, source/proposed-data status, exact labels/units, caption, alt text, vector master, print/EPUB renditions, and a test of legibility at final size. Label uncertainty and missing data. Do not create illustrative numerical bars that look like measured product results. Avoid screenshots when a stable original schematic explains the mechanism. No more than five nodes horizontally in a small flow diagram.

## 8. Companion implementation work orders

The writing team must produce a usable, modest companion rather than reimplementing every author project. Start with the export-service fixture and validated schemas, then implement the deterministic traces, contract checks, protected-evaluation wrapper, accounting analysis, and a small reproduction bundle for each chosen lab. Heavy training and speech measurements may be optional lanes with explicit hardware/data requirements.

Every runnable lane needs a lockfile or container specification, a documented entry point, expected input/output artifacts, resource limits, example output marked by provenance, and one meaningful failure case. Read current project documentation before naming commands. Never invent CLI flags from an outline. A mock tool result may teach state transitions but cannot count as a live-provider qualification.

Acceptance of the companion requires that an independent agent or human can start from a clean documented environment, run the declared low-cost lanes, reproduce their analysis, and understand which heavy lanes were not executed. The manuscript references only artifacts that actually exist in the final companion release.

## 9. Fieldbook acceptance

The fieldbook passes when its artifacts form one coherent lineage; its experiments have disconfirming outcomes; its formulas and example counts reconcile; and its source status remains visible. The reviewer should be able to follow a parent request from contract through accepted release, learning, first-solution research, voice interaction, and regeneration without a missing identity or a changed definition of success.
