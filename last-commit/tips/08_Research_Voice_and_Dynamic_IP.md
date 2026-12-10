# Research, voice, and dynamic IP: advanced technical commissions

This document supplies the depth behind Chapters 16–21 and the final regeneration drill. Its protocols are proposed engineering designs unless a result is explicitly identified as source-observed or author-reported in the evidence register. It does not report new product experiments.

## 1. A common architecture with different evaluators

Coding, computational research, and voice actions share a useful structure: a problem specification, candidate action, observable execution, evaluation, and retained learning. The similarity does not make their evidence interchangeable. A compiler can reject malformed code; it cannot determine customer intent. A benchmark can score a kernel; it cannot establish a physical invention works. An ASR transcript can identify words; it cannot authorize a side effect.

The writer should progressively show where this common structure holds and where it must acquire a new boundary. This is the bridge from ordinary software automation to innovation. Present enough concrete work that the reader can build a narrow research engine before discussing broad scientific ambition.

## 2. Map autonomous research accurately

| System / idea | What the writer should explain | Evidence boundary / useful contrast |
| --- | --- | --- |
| Karpathy's autoresearch | A constrained program-editing loop with a fixed experiment budget and a readable agent instruction file | A deliberately narrow training experiment; do not generalize its published configuration to all AI R&D |
| FunSearch | A program proposal/search process coupled to a systematic evaluator | A useful example of discoveries in evaluator-rich domains; the public repository is not every part of the original distributed system |
| AlphaEvolve | Evolutionary coding with automated evaluation and retained promising programs | Distinguish a tested computational result, a report of operational savings, and a broadly general research capability |
| AI Scientist / AI Scientist-v2 | Experiment generation, search, analysis, and scientific write-up | A paper-like output and its acceptance are distinct from independent reproduction and broad scientific validity |
| Recursive's Eureka Machine | Automated ideation, implementation, evaluation, and parallel exploration across AI R&D | Use Recursive's actual description, name Richard Socher correctly, and distinguish reported demonstrations from independent evidence |
| Flint | A publicly reported example of a model-development process shaped by automated research | Total versus active MoE parameters, hardware and context conditions, and the attributed nature of performance claims matter |
| Learned solution producer | Training across problem instances so a model proposes a useful algorithm or fitted artifact earlier | A research direction with a precise output contract; prediction, selection, fitted state, and emitted source are separate capabilities |

Primary sources: [autoresearch](https://github.com/karpathy/autoresearch), [FunSearch paper](https://www.nature.com/articles/s41586-023-06924-6), [AlphaEvolve repository/paper entry](https://github.com/google-deepmind/alphaevolve), [AI Scientist-v2](https://github.com/SakanaAI/AI-Scientist-v2), [Recursive](https://recursive.com/), [Flint announcement](https://recursive.com/updates/introducing-recursive-flint). These sources establish what their authors describe and release. They do not establish a common benchmark ranking. Refresh their current state at manuscript freeze.

Do not confuse the Eureka Machine with NVIDIA's different project named Eureka, the author's EurekaZero manuscripts, a generic “eureka” discovery metaphor, or a claim that every named system uses the same architecture.

### 2.1 The research engine's minimum working contract

Specify a problem family, admissible inputs, output type, frozen evaluator interface, training/development/protected-test partitions, resource budget, candidate lineage, crash/timeout handling, and promotion rule. Give every run a campaign ID and every candidate an immutable digest. Record invalid candidates and failed experiments in the denominator.

The example campaign improves a deadline-risk predictor or a narrow compute kernel. It has a measurable objective, constraints, and a domain-appropriate baseline. The same process can later support noisier experiments, but a writer must explain added controls, sample size, measurement noise, and physical validation rather than claim an automatic transfer.

Proposed campaign record:

```yaml
campaign_id: export-risk-v1
problem_family: deadline_prediction
contract_revision: outcome-v3
input_cutoff: decision_time
training_partition_digest: sha256-of-split-manifest
development_evaluator_digest: sha256-of-dev-evaluator
protected_test_owner: independent-evaluator
candidate_type: bounded_program
objective: declared_utility_with_constraints
resource_limits:
  total_compute: fixed_before_start
  per_candidate_runtime: fixed_before_start
  memory: fixed_before_start
baselines: [current_production, random_search, fixed_search_policy]
selection_rule: development_only
commit_rule: one_immutable_final_candidate
negative_results: retain
promotion: independent_test_then_operational_qualification
```

The record is illustrative, not a CLI accepted by an existing product. The eventual companion must choose a real schema and validate it. Do not paste illustrative YAML into a product instruction without verifying the parser.

### 2.2 Separate four claims

1. **Search efficiency:** better development candidates per unit resource under fixed controls.
2. **Generalization:** a selected program works on protected cases not used to guide the search.
3. **Novelty:** the result differs meaningfully from accessible prior methods under a documented comparison; lack of a search match is not proof of novelty.
4. **Real utility:** the result matters under deployment or physical conditions, not only a proxy score.

A program can satisfy any subset. Record which. A high-quality book should show a useful non-novel improvement and an interesting novel failure, so readers do not collapse novelty and value.

## 3. From search to learned solution producers

The core idea is to spend work across past problems so a future problem needs less online search. The book can express this with a simple contract:

\[
P = G_\theta(D_{\mathrm{available}}, C, B),\qquad
U = E(P, D_{\mathrm{protected}}, C).
\]

Here the producer receives only data available under the declared protocol, a contract or problem description, and an inference budget. It emits a program or another explicitly typed artifact. An independent evaluator later measures utility. Protect the distinction between what the producer knows and what is used to grade it.

### 3.1 Taxonomy the writer must preserve

| Output | What it demonstrates | What it does not demonstrate by itself |
| --- | --- | --- |
| Predictions for rows | A trained or in-context predictor maps inputs to outputs | Production of a new algorithm implementation |
| Fitted weights/state | A task-specific model or parameterization can be instantiated | A novel source-level method or absence of hidden fitting |
| Selected known algorithm | A policy chooses from a library | Synthesis beyond the library |
| Emitted source or IR | The producer returns a program that can be inspected and executed | Correctness, novelty, generalization, or economic advantage |
| One API response wrapping search | A convenient service interface | One inference or one candidate internally |

TabPFN is an instructive primary-source case of learning across synthetic prediction tasks for tabular inference. It should not be used as evidence that a system emits new executable algorithms. See the [Nature paper](https://www.nature.com/articles/s41586-024-08328-6). Treat paper-era limits and current product limits separately.

### 3.2 The author's invention work

The supplied outlines mention Move42, InnovationZero, EurekaZero, JopeDime, and other campaigns. The current attachment is a collection of plans and descriptions, not a complete new reproduction bundle for all those results. Use them as author-reported examples or proposed studies until a source owner provides the precise paper revision, program artifact, split manifest, evaluator, run lineage, baseline budget, and permission to publish. Never inherit a performance number because two old outlines repeat it.

The fallback chapter is still substantive: explain the producer contract, show an explicitly constructed example program and test protocol, and state what result would establish the stronger claim. If a primary bundle arrives, the fact checker updates the claim register and writer adds the result without changing the surrounding conceptual architecture.

### 3.3 Training loop to explain

Describe a corpus of problem instances and candidate/evaluation histories. Partition by problem family and source lineage before producing variants. Distinguish supervised imitation of selected programs, preference learning from valid comparisons, and policy optimization using a protected development evaluator. Keep hidden final-test outcomes outside the training loop. Account for teacher search cost and failed experiments.

A producer can learn shortcuts from the corpus. Include a deliberately deceptive example: an instance identifier accidentally predicts the winning algorithm or a fitted transform contains labels from the test partition. Show the split and data-provenance change that removes the shortcut. Retest on a genuinely different family before discussing generality.

## 4. A first-solution protocol that survives scrutiny

The chapter should define “single shot” before reporting performance. A useful publication has three separate latency and cost views: artifact emission, executable readiness, and independently accepted outcome. Compilation and verification remain visible even if they occur after the candidate is committed.

### 4.1 Four comparison arms

| Arm | Permitted before commitment | Required accounting |
| --- | --- | --- |
| One producer emission | Declared prompt/context/retrieval and one committed candidate; no outcome-informed repair | All inference tokens, context preparation, retrieval, preprocessing, queueing, and any other precommit work |
| Retrieval baseline | Search/select an existing solution under a frozen library and protocol | Index construction/amortization, query work, adaptation, and selection |
| Best-of-k | k proposals with declared development selection | All proposals, evaluator calls, failures, and selection costs |
| Agent research loop | Iterative proposals, tools, execution, and repairs within a declared budget | Full trajectory and total budget, including failed candidates |

Add the existing production method and a meaningful human-assisted baseline where practical. Fairness is a declared comparison dimension: same money, energy, latency, or compute may yield different winners. Do not pretend these budgets are interchangeable.

### 4.2 Commitment and observation

The test owner issues a problem instance and allowed context. The producer emits bytes. The runner records digest, timestamp, policy version, all precommit work, and whether any feedback was consumed. Only then does the protected evaluator run. If the producer repairs the output, that artifact moves to a repair or search arm; it does not replace the failed first candidate in the first-emission result.

Report invalid-output rate, compile success, semantic/constraint success, utility distribution, lower-tail behavior, p50/p95 latency, energy if measured, and total accepted-outcome cost. State the denominator for each. Never average runtime only over successes without separately reporting failures and their cost.

### 4.3 Disconfirming outcomes

The experiment must be able to find that retrieval is enough, that search pays only on hard problems, that a producer works only on familiar task families, or that compilation overwhelms emission speed. These are useful results. A book that only teaches how to celebrate a win fails its research audience.

## 5. Dynamic IP as an engineering capability

### 5.1 Operational definition

Dynamic IP is the organization's maintained ability to regenerate and improve a valuable capability as inputs, requirements, constraints, or dependencies change. Its components can include code, models, data, evaluators, contracts, architecture, build environments, execution systems, research histories, rights, and tacit knowledge converted into usable instructions.

This concept does not erase the value of source code or static assets. It explains why a snapshot may be insufficient to reproduce the outcome. A system whose only working model is an unavailable remote API may have excellent present capability and weak regeneration capability. A thoroughly documented artifact with no useful evaluator may be reproducible yet difficult to improve.

### 5.2 Capability inventory

| Element | Testable question | Retained evidence |
| --- | --- | --- |
| Outcome and evaluator | Can another team tell if the customer problem was solved? | Contract, independent tests, examples, measurement rationale |
| Inputs and data | Can the team lawfully obtain equivalent usable inputs? | Source/lineage, permissions, transformation recipe, deletion rules |
| Producer and runtime | Can it create or serve a solution on available infrastructure? | Source/weights, dependency locks, tools, hardware requirements, fallback |
| Research knowledge | Can it avoid repeating failed work and adapt under a new constraint? | Candidate lineage, negative results, rationale, known failure regions |
| Rights and obligations | Can it train, retain, transfer, modify, and distribute each relevant component? | Actual grants/licenses/contracts and scope, not a digest alone |
| Human judgment | Can a successor resolve the decisions that remain? | Ownership, escalation rules, expert rationale, reviewed exceptions |
| Operating capability | Can it detect degradation and recover state? | Runbooks, observed recovery, rollback/restore artifacts, failure drills |

### 5.3 Regeneration drill

Give a successor team a sealed, versioned dossier and a changed constraint: the original provider is unavailable, a target device changes, a required data field disappears, or an old dependency cannot be redistributed. Do not give it undisclosed help from the original authors. Record every clarification and newly discovered dependency. The goal is a working customer outcome under the new contract, not byte-identical reproduction when adaptation is required.

Separate **reproduction** (same inputs and intended result), **rebuild** (same capability from retained materials), **adaptation** (changed conditions), and **improvement** (a declared better outcome). Score time, cost, missing dependencies, retained utility, legal usability, and operational recovery independently. A partial result should say which capability was preserved.

The book's final drill uses the export service and its learned predictor. The successor team must regenerate a working release, demonstrate the 06:00 customer contract on the permitted cases, operate a failure/recovery scenario, and account for the substitute dependency. This is a concrete culmination of the whole book.

### 5.4 Legal treatment

Keep patent inventorship, copyright, trade secrets, contracts, licenses, and data rights separate. The U.S. Patent and Trademark Office's November 2025 revised guidance replaced its February 2024 AI inventorship guidance; the current notice emphasizes the existing inventorship standard and natural-person inventors. Use the [official notice](https://www.uspto.gov/subscription-center/2025/revised-inventorship-guidance-ai-assisted-inventions) and have a qualified human reviewer check jurisdiction-specific prose at publication.

The U.S. Copyright Office's [2025 Part 2 notice](https://www.copyright.gov/newsnet/2025/1060.html) distinguishes human expressive contributions from AI output generated merely by prompting. Do not claim that provenance establishes copyright, that an AI system can hold every asserted right, or that “dynamic IP” itself creates a legal protection. Keep this legal discussion brief and connected to the artifact inventory; the chapter is primarily an engineering framework.

## 6. Efficient perception without collapsing the units

### 6.1 The operating point is the result

An ASR comparison must name device, software/weights, precision, source audio, speaker/device split, sample rate, streaming chunks, lookahead, endpointing, concurrency, warm/cold state, and quality metric. Report the live result separately from a later refinement pass. The same system can have several valid speed/accuracy/energy operating points.

Use WER = (substitutions + deletions + insertions) / reference words, with the text-normalization policy and raw error counts. Also measure names/numbers and task-relevant semantic mistakes, speaker/device transfer, and correction latency. Lower aggregate WER does not guarantee the right action for a critical noun.

Distinguish:

- **Average power:** joules divided by wall-clock seconds, reported in watts within the measured device/domain.
- **Energy per source audio second:** joules divided by source-audio duration, a workload-normalized efficiency measure.
- **Real-time factor:** processing time divided by source-audio duration; reciprocal throughput is not end-to-end conversational latency.
- **First partial, stable text, and final text latency:** separate points measured from explicit acoustic events.
- **Whole-device versus CPU-domain energy:** different boundaries; idle subtraction does not turn one into the other.

The present JSR case is valuable precisely because its release documents distinguish these measures. Use the pinned case dossier in [05_Systems_and_Blockers.md](05_Systems_and_Blockers.md); do not rewrite the live 57%-of-baseline energy report as a universal 50% power reduction or merge it with final-pass quality.

### 6.2 Proposed paired protocol

Use the same audio, machine, thermal state, thread allocation, wall-clock measurement interval, and concurrency policy. Randomize run order; include warm-up and sustained measurement; retain a trace of system state. Measure raw and idle-adjusted energy when available, documenting instrument accuracy and counter domain. Measure at matched quality/latency points or show a Pareto curve when matching is impossible.

Split by speaker and device before tuning. Include unseen microphones and acoustic conditions; a personal-model lane may have a separate familiar-speaker goal. Compare against a relevant baseline under its own competent configuration. Freeze transforms before the protected test. Report distributions and uncertainty, not a single best run.

### 6.3 Phonemes, front ends, and quantization

The supplied speech documents propose advanced CPU features, dual text/phoneme outputs, alignment processes, resident model paths, quantization, and inference changes. These are rich research inputs. A writer must label whether each mechanism is proposed, implemented, or measured in the inspected release.

A compact chapter can explain three high-value experiments: a cheap acoustically motivated feature branch, an auxiliary phoneme target with alignment confidence and pronunciation variation, and a quantization-aware deployment path that measures real hardware behavior. Put detailed recipes in the companion. Require a controlled ablation, the same training/evaluation splits, and joint quality/energy/latency reporting. Do not assume an auxiliary target helps, a named low-bit format runs efficiently on the target CPU, or a zero WER result on practiced phrases establishes open-ended recognition.

## 7. Conversational engineering as a causal state machine

The user can interrupt while the system is perceiving, reasoning, calling tools, or speaking. A credible architecture must track those activities separately. A transcript is evidence about speech; it is not the tool state, the user's authority, or the result of a cancellation.

Minimum event identity:

```yaml
session_id: conversation-42
turn_id: turn-7
event_id: event-118
parent_event_ids: [event-114]
monotonic_time_ns: 123456789
wall_time_utc: recorded_timestamp
component_digest: exact_component_revision
event_type: tool_result_observed
action_id: retry-request-8
authorization_ref: authorization-3
state_revision: state-19
observed_outcome: cancellation_too_late
privacy_class: private_operational
```

Define equivalent events for audio received, partial transcript, committed transcript, intent interpretation, authorization, action requested, action acknowledged, action observed, speech planned, speech emitted, interruption, and cancellation. The companion may choose different names, but the causal distinctions must survive.

### 7.1 Cancellation and truthful speech

A cancellation request may arrive before an action is dispatched, after dispatch but before effect, or after a non-reversible effect. “Stop” is not a distributed transaction. A cancellation token can prevent future work; it cannot guarantee reversal of an already committed operation. Design tool-specific reconciliation and compensation where appropriate.

In the teaching case the operator says, “Cancel the retry, keep the original delivery.” The system identifies the intended retry, requests cancellation, observes whether it succeeded, and then reports that state. If the retry has already begun, the spoken answer must explain the observed outcome and remaining choices. Do not let TTS narrate the planner's intended success as an accomplished fact.

### 7.2 Confidence and authority

An authenticated actor may already have standing authority for a bounded action. Preserve that authorization and request additional interactive approval only when the current policy requires it. Distinguish authorization from a fresh approval event, and bind any required approval to the exact action and current preconditions.

Show how acoustic uncertainty and ambiguous entities trigger clarification or a lower-authority action. Avoid a single confidence value that silently replaces calibrated component evidence. Trace real ASR confidence and taint/trust metadata into the policy evaluator; test the integrated path. The current ISR source review found integration points that need qualification, documented in the systems dossier. A unit test of a policy function cannot establish that production passes the actual values to it.

### 7.3 Learning from interaction

Separate “more human-like” from “more useful.” A polished response that misstates an action is worse under the utility contract. Maintain a rubric with correctness, usefulness, calibration, timing, clarity, and appropriate interruption handling. Use stronger models to propose critiques and alternatives, but keep their judgments as fallible labels with provenance.

Admit data only under the required permissions and privacy treatment. Exclude or separately route private/tombstoned, rejected, skip, invalid, or contaminated episodes according to a defined admission rule. Preserve session and speaker/device separation in train/test splits. Treat positive and negative preferences carefully: an unobserved outcome is not automatically a rejected response. Bind promotion receipts to the exact model/adapter, dataset, evaluator, tool versions, and target deployment.

### 7.4 Version compatibility

The inspected speech projects evolve independently. The systems dossier records XSR v6 alongside an ISR stack that still refers to a prior XSR revision/weights. Teach a compatibility manifest and end-to-end acoustic test rather than treating “latest” components as a qualified combination. Measure the loop from sound input through observed action to emitted sound, including barge-in, simultaneous speakers where in scope, disconnects, stale state, and downstream tool failure.

## 8. Required exhibits and review questions

Commission an original diagram of the research loop with development selection and a separate protected evaluation branch; a five-row learned-output taxonomy; a first-candidate timeline; a regeneration dependency graph; a matched ASR Pareto plot; and a conversational event trace with interruption. Use real data only where supplied and qualified. Clearly mark illustrative plots and preferably use exact pedagogical tables until actual experiment data exists.

The technical reviewer must ask: What can feed back before commitment? What does the chosen score omit? Which artifact is actually being claimed as new? Who can reproduce the result? What input or right can disappear? At what physical point is voice latency measured? What happened before the system said it happened? A chapter is complete only when its worked example answers the relevant questions.
