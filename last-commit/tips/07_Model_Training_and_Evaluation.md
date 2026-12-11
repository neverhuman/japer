# Training specialist coding models and measuring the complete system

**Role:** the prospective engineering and research protocol behind CH03, CH05, CH08 and CH13–CH15.

**Status:** proposed experiment and implementation specification. No fine-tuning, new provider experiment, hardware benchmark or production comparison was performed to create this package. Numerical settings marked “proposed” are starting policies to freeze before a run; they are not measured results.

**Core proposition:** powerful models can turn large requests into precise work; a canonical repository and high-quality execution records may then allow a 30–100B specialist to complete a greater share of that work economically. The program must measure how much each part contributes, where it fails, and whether the complete parent request is accepted after integration.

Read [04_Evidence_and_Claims.md](04_Evidence_and_Claims.md) before citing the Luna result, and [06_Experiments_and_Fieldbook.md](06_Experiments_and_Fieldbook.md) for the reader-facing experiment catalog. This file specifies the research mechanics. The chapter briefs specify how to teach them without turning the book into a training manual.

## 1. What the research must establish

The primary outcome is **accepted parent requests within a declared total budget**, with no unrecorded human implementation help. Child-task passes, commits, generated tokens and static scores are diagnostic variables. The parent request is the denominator because decomposition can otherwise improve the apparent success rate simply by creating easier or smaller tasks.

The following hypotheses must remain separate.

| ID | Hypothesis | A result that would weaken it |
| --- | --- | --- |
| H1 | Canonical organization and contracts reduce avoidable interpretation and repair work | No quality/cost improvement after behavior-preserving migration and equal information access; migration cost never recovers |
| H2 | A stronger planner improves decomposition enough to repay its additional cost | Better-looking plans without better parent acceptance, or planning cost greater than avoided retries/integration work |
| H3 | Specialization on canonical trajectories improves a given base model | Generic SFT with equal training tokens performs as well, or improvements disappear on new repositories/time periods |
| H4 | A smaller specialist can handle a substantial portion of production work | Gains confined to short repair tasks, fragile behavior on interfaces/concurrency, or high escalation/reopen costs |
| H5 | Verified repair and failure records improve robustness | More imitation of unproductive loops, leakage of evaluator artifacts or no held-out recovery improvement |
| H6 | A router can allocate strong models selectively | Lower apparent spend caused by more incomplete work, poor calibration, or failure under new task distributions |

The user’s 97% observation is a motivating source cohort, not the target label for training and not a success threshold to reproduce by selecting data. Section 6 of the evidence file explains the public 216/223 reconstruction and missing-token limitations.

## 2. Primary research basis and its limits

Historical work provides credible building blocks. Qwen2.5-Coder includes a 32B code-focused base; it is a useful reproducible historical example, not a claim about today's strongest open model. SWE-smith demonstrates task generation, executable environments and trajectory training. Its authors report training a 32B coding model on 5,000 teacher trajectories. The result supports feasibility; it does not establish transfer to Rust, canonical programming or a particular organization's task distribution. [Sources: Qwen report][qwen]; [SWE-smith assets][swesmith]; [model card][swesmith-model].

LoRA adapts a frozen base through trainable low-rank matrices. QLoRA combines low-rank adaptation with a quantized frozen base. These are candidate training methods; the memory and quality of the actual model/context must be measured. [Sources: LoRA][lora]; [QLoRA][qlora].

RouteLLM is evidence that learned routing can trade cost against response quality in its evaluated setting. SWE-agent studies how a purpose-built interface changes software-agent behavior. Neither validates this book's strong-planner/cheap-executor architecture by itself. They justify treating routing, tools and representation as experimental variables. [Sources: RouteLLM][routellm]; [SWE-agent][sweagent].

External benchmarks need their own audits. OpenAI's later analysis of SWE-bench Pro retracts its earlier recommendation to use Pro following the Verified critique. Use public scores as dated context and use reviewed, withheld tasks for the decisive internal trial. [Sources: earlier analysis][verified-audit]; [later analysis][pro-audit].

## 3. Model identity, size and operating envelope

### 3.1 Candidate registry

Create a model registry before generating training data or running the benchmark. Each entry records:

- Provider, public model identifier, checkpoint/revision digest, model-card date and weight/tokenizer license.
- Architecture, total parameters, active parameters per token if applicable, precision, quantization recipe, context length and tool format.
- Requested model/effort separately from observed provider-reported identity; preserve `unknown` when identity cannot be independently established.
- Tokenizer revision, chat template, stop tokens, role masking, system prompt, inference runtime, kernels, device topology and serving configuration.
- Whether training, commercial use, redistribution and use of teacher outputs are permitted for the intended work. Record the actual terms rather than inferring rights from “open weights.”
- Baseline accuracy, latency, throughput, cost and energy under this task protocol, including variance and missingness.

“30–100B” describes a candidate capacity range. It is not a precise compute or memory class. A dense 32B model and a mixture-of-experts model with 32B total but fewer active parameters have different activation, memory, routing and communication behavior. Report total and active parameters together. Weights usually need storage for the full model unless the deployment uses a measured offload or expert-placement design; active parameters alone do not determine memory needs.

Do not infer a model's parameter count from a commercial route name such as Luna. Do not infer that a model is frontier-level from its parameter count. Define “powerful planner” by a frozen workplan-quality evaluation and parent-request results.

### 3.2 Capacity tiers for the trial

Begin with one trainable model in the 30–40B total-parameter range to isolate the methodology. Add a roughly 60–80B candidate only when the first trial provides useful learning and resources permit. An 80–100B candidate is optional, selected from real available checkpoints at experiment freeze. If a tier has no suitable license, runtime or model, mark it unavailable rather than inventing a substitute.

Compare dense and MoE candidates as separate architectural strata. Match outcome budgets and report actual usage; equal parameter count is not a fair cost normalization. Include a strong general model as an incumbent/control even if its parameter count is undisclosed.

## 4. The strong planner's contract

A large workplan needs more than a list of small tasks. The planner must preserve the requested behavior through decomposition and expose uncertainties before workers begin. Its output is a versioned intermediate representation with these elements:

| Element | Required content | Check |
| --- | --- | --- |
| Parent outcomes | User-visible behaviors, constraints and non-goals, each with stable IDs | Every required outcome has acceptance coverage |
| Assumptions and questions | Explicit uncertainty, dependencies on external decisions, blocking/nonblocking classification | Unresolved blocking questions prevent execution |
| Architecture | Existing authoritative interfaces, proposed changes and migration boundaries | Does not create competing sources of truth |
| Task DAG | Task IDs, dependencies, predecessor artifacts and integration order | Acyclic; required inputs have producers |
| Scope | Owned paths, protected paths, generated zones and allowed operations | Concurrent tasks have compatible ownership |
| Contracts | Inputs, outputs, error semantics and version compatibility | Cross-task signatures and schemas agree |
| Proof plan | Public checks, independent acceptance criteria and negative controls | Worker cannot redefine success or modify hidden oracle |
| Resource plan | Per-task and parent budgets, concurrency caps, retry/escalation rules | All budgets sum into a bounded parent envelope |
| Integration/recovery | Merge order, migration safety, rollback, restart and partial-delivery behavior | Parent remains coherent when a child fails |

The planner may inspect the same public repository information available to other arms. It must not see hidden final tests, reference patches or evaluation labels. Its plan may define testable outcomes, but independent reviewers own whether those tests fairly express the request.

Use deterministic plan linting before model review. Admiralty's current lint implementation is a concrete source example for DAG, scope and outcome checks; do not assume that these syntactic checks prove a plan is complete. [Source: pinned plan lint][adm-lint].

### 4.1 Planning failure taxonomy

Tag omissions, contradictions, unrealizable dependencies, incorrect interface assumptions, circular tasks, overlapping authority, underspecified acceptance, needless decomposition, hidden integration work and budget underestimation. A plan that sends every difficult decision to a low-cost worker has not removed the need for reasoning.

Measure plan coverage, clarification rate, contract churn, tasks replanned after execution starts, dependency-blocked time and integration defects. The decisive question remains whether better planning improves the parent outcome at a lower complete cost or acceptable additional cost.

### 4.2 A useful break-even expression

For a fixed parent cohort, additional planning pays economically when its added cost is smaller than the avoided execution, retry, verification, integration and reopen costs, while quality satisfies the acceptance constraint. Measure all terms. Do not estimate the saving by multiplying a worker token price by a speculative number of avoided attempts.

## 5. Define canonicalization as an experimental intervention

Canonicalization should reduce ambiguity while preserving behavior. It may standardize module layout, ownership maps, schema generation, error conventions, validation entry points and task contracts. A language migration, dependency replacement or architectural rewrite changes more variables; study those separately or declare the composite intervention.

For each conventional/canonical repository pair preserve an immutable semantic mapping: original path/symbol → canonical path/symbol, required behavior, public interfaces, environment and test correspondence. Demonstrate pre-task behavioral equivalence on representative fixtures and interfaces. A canonical branch that fixes the benchmark's bugs during migration invalidates the pair.

Both representations receive equivalent substantive instructions. The conventional arm should receive the same requirements and access to meaningful tests, expressed in its existing structure. Withholding documentation or deliberately damaging the control would make the experiment trivial and misleading.

Measure representation variables rather than declaring “entropy fell” without an estimator: number of competing conventions, unresolved owner routes, duplicated contract definitions, setup failures, context needed to localize changes, check-selection errors and variation in correct implementations. These proxies should be prespecified and separately reported. Do not claim they constitute information-theoretic entropy.

Record the one-time migration cost and operational maintenance cost. Report both steady-state execution and payback at several workload volumes. Canonicalization that helps a high-volume service may be uneconomical for a rarely changed legacy system.

## 6. Experimental design

### 6.1 Unit, assignment and paired inputs

The unit is an immutable parent request with a frozen starting repository/environment and independent acceptance specification. Each arm receives an isolated clean copy. Pair the same semantic request across arms, randomize run order, and block by repository family, task category and difficulty assessed before seeing arm outcomes.

Repeated seeds measure stochastic variation; they are nested within the same request and are not new independent tasks. Report the number of parent requests, repositories, runs and accepted outcomes separately. Reset caches, workspace state and agent memory according to the declared cold/warm protocol. Never let one arm observe another arm's diff or test results.

### 6.2 Stage A: diagnose the system at one fixed model size

Use a factorial comparison at one base checkpoint:

| Factor | Values | Purpose |
| --- | --- | --- |
| Repository representation | Existing/conventional; canonical | Isolate structural intervention |
| Planning | Executor plans its own work; stronger external planner | Isolate decomposition contribution |
| Executor training | Unmodified base; generic trajectory SFT; canonical trajectory SFT | Separate training benefit from canonical specificity |

This produces twelve cells. If resources require a staged design, begin with the eight base/canonical-SFT cells, then add the generic-SFT control before claiming a canonical-specific training advantage. The absence of that control is an explicit limitation, not an acceptable shortcut to the desired conclusion.

Generic and canonical SFT controls use matched data rights, example quality, training-token budget and optimization budget. Use paired task families where possible. Their representations may differ as intended; their acceptance standards must remain equivalent. An unrelated, lower-quality generic dataset is a weak control.

The planner's prompt and budget remain fixed across executor-training conditions. If reusing a frozen plan to isolate executor differences, charge its full realistic generation cost to every evaluated deployment scenario; do not make the shared research artifact appear free. In a separate end-to-end experiment allow independent planning and count plan variability.

### 6.3 Stage B: capacity and compression

After choosing the method on development data, compare the selected recipe across available size/architecture tiers. Compare base versus specialist at each tier. Evaluate quantized and reference-precision variants of the same checkpoint under identical held-out requests. Quantization is a new treatment, not a bookkeeping change.

Measure quality, context capacity, concurrency, p95 time to accepted result, joules and total cost. A quantized model that saves memory but increases retries may lose economically. A MoE model with low active compute may incur substantial expert-memory and communication costs.

### 6.4 Stage C: routing and complete workplans

Use a new held-out cohort to compare the operational policies:

1. Strong general model throughout, with the same verification and authority boundaries.
2. Strong planner plus unmodified smaller executor with bounded escalation.
3. Strong planner plus canonical specialist with the same escalation policy.
4. The selected specialist system with a learned router, compared with a transparent fixed routing rule.

Keep request intake, final acceptance, recovery and integration policy comparable. Route high-risk or uncertain work by a policy frozen on validation data. Evaluate the router's abstentions and calibration. Never let a router win simply by dropping hard requests from its denominator.

### 6.5 Proposed scale and budget procedure

Begin with a **proposed 24-parent calibration pilot** across several task types. Use it to find environment/oracle faults and estimate runtime variance, not to publish efficacy claims. Exclude pilot requests from the sealed confirmatory cohort.

A **proposed planning target** is at least 240 parent requests across at least eight independently maintained repository families, with a predeclared representation of maintenance, features, concurrency, migrations, UI, security-sensitive boundaries and multi-module integration. This is an operational starting point, not a statistical guarantee. A statistician or experiment owner must estimate the sample needed for the intended quality margin using pilot variance and within-repository correlation.

At twelve cells and two seeds, 240 parents imply 5,760 parent runs before additional routing or size studies. Put that arithmetic in the budget before launch. Use staged qualification to avoid funding a full grid with broken environments. If the available budget cannot support a decisive trial, publish a pilot with its uncertainty rather than claim a definitive win.

Before execution freeze maximum currency or internal credits, wall time, device hours, retries, concurrency and external-service spend. Exact values come from available resources and approved research scope. Nothing in this authoring specification authorizes paid runs.

## 7. Cohorts, splits and leakage controls

Partition by repository family and provenance before generating tasks or trajectories. A fork, renamed repository, extracted component, synthetic mutation and canonical rewrite of the same underlying code belong to the same leakage group. Randomly splitting rows from related projects is insufficient.

Use four distinct sets: training, development, validation for configuration selection, and a sealed final test. Add a later prospective time window after the final checkpoint is frozen. Retain an out-of-distribution set for unfamiliar project structures, tools and domain concepts. Do not tune on its failures after claiming it is held out.

Prevent leakage through prompts, issue text, commit messages, reference patches, hidden tests, generated documentation, retrieval indices, caches and model memory. Search for exact and normalized code duplicates and near-duplicate task narratives. Record unavoidable pretraining exposure uncertainty for public repositories; do not call them uncontaminated merely because the fine-tuning dataset excluded them.

Author new evaluation tasks with experienced engineers where possible. Test authors should validate that visible requirements support hidden checks, that multiple correct implementations can pass, and that missing functionality cannot pass through shortcuts. Maintain examples that break the oracle itself: over-specific symbol names, unmentioned behavior, flaky timing, environment dependence and tests that fail for infrastructure reasons.

Once final evaluation begins, an oracle correction requires a versioned amendment, blinded independent review and consistent rerunning across affected arms. Never remove only the failures of the favored model. Report both the original and corrected analysis when the correction changes the conclusion.

## 8. Data contracts

The schemas below are design examples. Runtime validators must reject unknown required identities, invalid units, contradictory outcomes and unbound receipts. Immutable fields are content-addressed; corrections create new versions with lineage.

### 8.1 Parent request and public task contract

```json
{
  "schema": "book.parent-request.v1",
  "request_id": "REQ-000184",
  "request_revision": 1,
  "repository_family_id": "FAMILY-07",
  "base_commit": "<full immutable commit>",
  "environment_digest": "sha256:<image-and-toolchain-manifest>",
  "requirements_digest": "sha256:<visible-request>",
  "canonical_policy_revision": "<version or conventional-control>",
  "split": "sealed_test",
  "acceptance_spec_digest": "sha256:<independently-held-spec>",
  "outcomes": [
    {"id": "O1", "behavior": "Duplicate command delivery has one durable effect"},
    {"id": "O2", "behavior": "The original receipt survives process restart"}
  ],
  "public_contract": {
    "task_id": "REQ-000184:T01",
    "depends_on": [],
    "covers": ["O1", "O2"],
    "owned_paths": ["crates/orders/src/commands/", "crates/orders/tests/"],
    "protected_paths": ["evaluation/", "agent/policy/", "release/"],
    "generated_paths": [],
    "allowed_operations": ["read_repo", "edit_owned", "run_public_check"],
    "check_ids": ["orders-unit", "orders-restart-public"],
    "network_policy": "deny_by_default",
    "budget_policy_id": "BUDGET-RESEARCH-03",
    "retry_policy_id": "RETRY-02",
    "delivery_kind": "candidate_commit"
  }
}
```

A worker sees the visible behaviors and public checks, not hidden acceptance-test contents or reference patches. A digest proves identity, not authority or confidentiality. Protected data and verifier credentials must be outside the worker's readable/writable environment; hiding a path name is not access control.

### 8.2 Attempt event

```json
{
  "schema": "book.attempt-event.v1",
  "event_id": "<unique event id>",
  "request_id": "REQ-000184",
  "task_id": "REQ-000184:T01",
  "attempt_id": "ATT-000312",
  "event_type": "verification_finished",
  "sequence": 17,
  "request_revision": 1,
  "candidate_commit": "<full immutable commit>",
  "candidate_tree_digest": "sha256:<tree-manifest>",
  "requested_model": "<registry model id>",
  "observed_model": null,
  "identity_evidence": "unavailable",
  "training_checkpoint_digest": "sha256:<checkpoint>",
  "policy_digest": "sha256:<authority-and-budget-policy>",
  "verifier_id": "<independent verifier identity>",
  "result": "rejected",
  "failure_class": "behavior_mismatch",
  "usage": {
    "uncached_input_tokens": null,
    "cached_input_tokens": null,
    "output_tokens": null,
    "reasoning_tokens_subset": null,
    "currency_cost": null,
    "cost_currency": null,
    "wall_seconds": null,
    "host_joules": null,
    "coverage": "unknown"
  },
  "receipt_digest": "sha256:<captured-results>",
  "previous_event_digest": "sha256:<prior-event>"
}
```

Separate status transitions from usage samples and acceptance decisions. Hash chains improve tamper evidence but require a trusted root and access policy; they do not make self-reported outcomes true. Identify monotonic versus wall clocks and record clock synchronization uncertainty when comparing hosts.

### 8.3 Training example

```yaml
example_id: EX-003817
source_request_id: REQ-TRAIN-0083
repository_family_id: FAMILY-TRAIN-12
split: train
base_commit: "<immutable commit>"
candidate_commit: "<accepted commit>"
environment_digest: "sha256:<manifest>"
standard_revision: "<canonical standard revision>"
teacher_registry_id: TEACHER-02
teacher_run_digest: "sha256:<run metadata>"
data_rights_record: RIGHTS-018
secret_scan_receipt: "sha256:<scan result>"
acceptance_receipt: "sha256:<independent acceptance>"
example_kind: repair_trajectory
messages_artifact: "sha256:<role-tagged observable messages>"
tool_artifacts: ["sha256:<public test output>"]
training_target_roles: [assistant_action, assistant_handoff]
includes_hidden_eval_material: false
parent_request_accepted: true
reopened_during_followup: false
token_count: "<measured with frozen tokenizer>"
```

Do not fabricate a successful trajectory by removing a failed check or a human repair. Keep observable actions, tool results, concise decision rationales and handoffs. Do not depend on inaccessible private model reasoning. Record whether a teacher or human supplied the decisive fix.

## 9. Executable task lifecycle: reference pseudocode

This is deliberately Rust-like pseudocode. It specifies state transitions and assertions; it is not presented as a compilable crate or an existing Admiralty API. Implementation agents must bind it to actual types, persisted events and independently tested boundaries.

```rust
fn execute_parent(request: FrozenRequest, policy: FrozenPolicy) -> ParentResult {
    validate_request_identity(&request)?;
    let baseline = verify_clean_base(&request.environment, &request.base_commit)?;
    let plan = planner.propose(public_view(&request), &baseline, policy.planner_budget)?;
    lint_plan(&plan, &request.outcomes, &policy)?;
    independently_review_plan_if_required(&plan, &policy)?;

    for ready_task in scheduler.ready_tasks(&plan) {
        let lease = store.claim_once(ready_task.id, policy.fencing_generation)?;
        let budget = budget_ledger.reserve(ready_task.id, request.parent_budget)?;
        let lane = runner.create_worker(ready_task, lease, policy.worker_isolation)?;
        let attempt = worker.run(public_capsule(ready_task), lane, budget)?;
        persist_observed_usage_and_status(&attempt)?;

        if attempt.usage_unknown() { preserve_unknown_usage(); }
        let candidate = seal_candidate(attempt, ready_task.owned_paths)?;
        reject_protected_or_generated_zone_mutation(&candidate, &policy)?;
        let check = verifier.run_in_clean_environment(
            candidate.digest, request.acceptance_spec_digest, policy.verifier_policy
        )?;
        assert_receipt_binds(check, candidate, request, policy)?;

        match check.typed_outcome {
            BehaviorPass => merge_train.enqueue(candidate, check)?,
            BehaviorFail => route_repair_or_escalation_within_budget(ready_task, check)?,
            InfraFailure => preserve_candidate_and_recover(check)?,
            Unknown => require_reconciliation_without_assuming_success(check)?,
        }
        store.settle_and_release_idempotently(lease, budget)?;
    }

    let integrated = merge_train.integrate_with_current_head_checks()?;
    let parent_check = independent_parent_verifier.run(request, integrated)?;
    let delivery = policy.deliver_only_if_authorized(parent_check)?;
    record_followup_window_and_reopen_events(delivery)?;
    return complete_parent_result_including_all_failures_and_costs();
}
```

A real implementation must persist state before external effects, use fencing for stale workers, reconcile uncertain starts/finishes, and prevent double charging or double releasing. Verify atomicity of claim/budget reservation and define cancellation at each state. Unknown external effects require reconciliation; a timeout is not proof that no work occurred.

The book's reader should see one concrete failure trace through this lifecycle, such as a valid child patch rejected because the merged tree violates a parent invariant. Avoid repeating the full pseudocode in several chapters.

## 10. Build the trajectory corpus

### 10.1 Sources and curriculum

Use rights-cleared internal accepted work, appropriately licensed public tasks, purpose-authored tasks and synthetic mutations with real executable oracles. Keep source classes labeled. Synthetic mutations are valuable for coverage, but they can be easier or less realistic than maintenance work; measure transfer separately.

Cover localization, API contracts, parser boundaries, state-machine transitions, concurrency, persistence/restart, migrations, resource constraints, UI behavior, accessibility, performance and integration. Include tasks requiring a justified abstention or a clarifying question. The model should not learn that every request must produce an edit.

Train progressively on localized edits, multi-file contracts, recovery, then integrated requests. Record task difficulty before results. Preserve successful short solutions and useful long repairs; do not reward verbosity or a particular narrative style as a proxy for correctness.

### 10.2 Verification before admission

Admit an example only after independently checking the final artifact under the correct environment and request version. Verify that tests were not weakened, protected policy was not changed and unrelated behavior still holds. Hold back security-sensitive and anomalous cases for additional review. A successful teacher message alone cannot create a positive label.

Quarantine unclear rights, secret-bearing traces, ambiguous acceptance, unstable environments and tasks whose hidden evaluation leaked into the prompt. Keep quarantine counts and reasons. Review a stratified sample manually, including failures, very short fixes, unusually large patches and suspiciously high-scoring families.

### 10.3 Learning from failures

Raw failures are not positive imitation targets. Store their state/action/result sequences so the model can learn detection, diagnosis, repair and escalation. Train the corrected action after an observed error or a separate outcome/routing head. If using preference learning, pairs must share a comparable initial state and independent outcome assessment. A larger patch is not automatically better and a judge's stylistic preference is not acceptance.

Do not train on hidden final-test results from sealed evaluation. Development failures can become training data only after the development partition is permanently retired from evaluation and the lineage records that change.

## 11. Training procedure and reproducibility

### 11.1 Start with the simplest decisive baseline

Freeze the base checkpoint, tokenizer, tool format and serving harness. Establish its performance before training. Run SFT first. Compare LoRA/QLoRA and full fine-tuning only when the methodological or deployment question justifies the additional cost.

The trainer must record data manifest/digest, example and token counts, sampling weights, optimizer, precision, adapter placement/rank, learning rate schedule, batch size, gradient accumulation, sequence packing, context limit, dropout, clipping, seed, checkpoint frequency and hardware. No setting may be described as optimal merely because it produced a usable run.

### 11.2 Proposed pilot configuration policy

Use two or three deliberately different adapter capacities on the development set, not an uncontrolled search. Choose sequence length from actual trajectory lengths and measured memory. If long traces must be segmented, cut at explicit state boundaries with verifiable context; never silently truncate the failure evidence or required handoff.

Use a small prespecified learning-rate search and a bounded number of checkpoints. Keep equal optimization budgets for generic and canonical SFT. Choose the final configuration on validation data, freeze it and evaluate once on the sealed set. Record unsuccessful trials and compute; training expense includes the search that selected the winner.

Mask system instructions and tool outputs out of the assistant-action loss unless a separate, explicit objective requires otherwise. Preserve tool messages as context with their trust level. Train accurate tool invocation, concise state summaries and handoffs; do not teach the model to imitate tool output as its own observation.

Monitor validation behavior, not only loss. Track tool-format validity, ignored policy, ineffective repeated actions, over-editing, uncertainty reporting, stop behavior and completion correctness. Add general coding and instruction-following sentinels to detect specialization damage. A lower training loss with worse held-out recovery is a failed configuration.

### 11.3 Optional later objectives

Preference optimization, outcome rewards, process rewards and reinforcement learning are separate experiments. Their reward model/oracle must be independently checked for exploits. Never let an agent improve reward by editing the checker, deleting hard tests, changing the workload or suppressing failure records. Keep a held-out evaluator and retain negative results. These techniques belong after a credible SFT baseline, not as a presumed prerequisite for quality.

## 12. Evaluation and analysis

### 12.1 Outcome hierarchy

| Metric | Denominator | Use |
| --- | --- | --- |
| Accepted parent-request rate | Every assigned parent request in the frozen cohort | Primary quality endpoint |
| Accepted without implementation intervention | Every assigned parent request | Autonomy endpoint; clarify allowed intake/approval interaction |
| First-attempt acceptance | Initial attempts on fixed task contracts | Diagnostic; keep separate from first recorded judgment |
| Parent reopen rate | Accepted parents within a fixed follow-up window | Durability of correctness |
| False acceptance | Candidates accepted by the system and independently audited | Oracle failure; report detection coverage |
| Total cost per accepted parent | Total cohort cost divided by accepted parents | Includes failed requests and all roles |
| Time to acceptance | All assigned requests with censoring reported | p50/p95 and unfinished-work fraction |
| Energy per accepted parent | Total metered cohort energy divided by accepted parents | Report measurement boundary and missing coverage |
| Escalation/abstention rate | Every assigned parent or task, stated explicitly | Router diagnostic |
| Human intervention time | Every assigned parent | Includes review, debugging and environment repair categories |

Count timeout, cancellation, budget exhaustion, abandoned tasks and unresolved work in the primary assigned population. An infrastructure failure may be excluded from a secondary model-only analysis only under a prespecified rule applied symmetrically. It remains in the operational result because users experienced it.

### 12.2 Independent acceptance

Run acceptance against the sealed candidate and integrated tree in a clean environment. Verify behavior, negative cases, public interfaces and relevant operational conditions. Bind the result to request revision, base/candidate commit, environment, checker version and authority policy. A check against a prior branch head cannot authorize the current merged artifact.

Use human review where behavior is inherently judgment-dependent, such as product usability. Reviewers should be blinded to model and arm labels when practical and should apply a written rubric. Model-as-judge scores can prioritize review but cannot silently replace the independent acceptance standard.

Include seeded fault controls for weakened tests, out-of-scope edits, stale receipts, wrong identities, duplicated effects, tree-mutating verification, restart ambiguity and unsafe integration. These controls qualify specific boundaries. Zero failures on a finite suite is not proof of zero production risk.

### 12.3 Statistical plan

Prespecify a primary endpoint, quality margin, cost objective and analysis method. Use paired comparisons at the parent level and cluster uncertainty by repository family; repeated seeds remain nested. Report per-category results and distribution tails, not just a pooled mean. Retain full counts so the reader can see small subgroups.

For pass-rate differences, use a paired model or resampling procedure appropriate to the clustering. For cost, compare total cost divided by total accepted parents and also report per-parent distributions. Avoid the mean of per-run cost/success ratios. If no parent is accepted, the ratio is undefined/infinite, not zero.

Show sensitivity to unresolved outcomes, oracle amendments, missing costs and alternative follow-up windows. Multiple arm searches require a prespecified selection and confirmation procedure. Do not choose the best random seed or a convenient task slice as the headline.

Rare harmful failures require separate assurance. A small quality trial cannot establish an extremely low incident rate. If using a binomial bound such as the approximate `3/n` upper bound after zero independent events, state its assumptions; it does not apply unchanged to correlated attempts or adaptive sampling.

## 13. Full cost, energy and hardware accounting

### 13.1 Complete cost

For a cohort, compute:

`total_cost = intake + planning + execution + retries + escalation + verification + integration + recovery + follow_up + attributable infrastructure`.

Add human time as a separate measured quantity and, if monetized, show the explicit rate assumption. Keep currency, provider credits and plan-quota percentages separate. Price input/cache/output categories according to their actual definitions; reasoning tokens that are a subset of output must not be charged twice.

Training cost includes dataset preparation, teacher generation, failed training runs, hyperparameter search, validation and artifact production. Report amortized cost at several future volumes, with the useful lifetime of the checkpoint stated. Do not hide training cost by calling it a one-time expense while assuming infinite reuse.

### 13.2 Memory planning

First-order weight memory is `P_total × weight_bits / 8`. The following table is arithmetic only, in decimal GB, excluding quantization scales, runtime buffers, KV cache and replicas.

| Total parameters | BF16 weights at 2 bytes | Idealized 4-bit weights |
| --- | ---: | ---: |
| 32B | 64 GB | 16 GB |
| 70B | 140 GB | 35 GB |
| 100B | 200 GB | 50 GB |

A useful inference estimate is:

`M = weights + KV_cache + activations/workspaces + runtime_reserve`.

For a conventional decoder, a first-order KV estimate is:

`KV_bytes ≈ 2 × layers × batch × cached_tokens × kv_heads × head_dimension × bytes_per_KV_element`.

Document attention architecture, sharding, paging and cache precision before using this estimate. It is not universal. MoE offload changes latency and memory placement; active parameters do not replace total weight storage in this equation.

Full Adam-style training may require separate weights, gradients, master weights and optimizer moments. One illustrative BF16-plus-FP32 accounting is roughly 16 bytes per trainable parameter before activations and temporary buffers; actual frameworks and sharding change it. LoRA reduces trainable state but still needs the base and training activations. QLoRA's published demonstration is a starting reference, not a guarantee that a chosen 65B or 100B coding run fits a particular GPU. [Sources: LoRA][lora]; [QLoRA][qlora].

Measure peak allocated/reserved memory, OOM frequency, context length, batch size, host RAM, offload traffic and useful throughput. Capacity qualification must use real traces, not only a short synthetic prompt.

### 13.3 Energy and power

Energy is the integral of power over time. Report average/peak watts separately from joules per request and joules per accepted parent. A hypothetical system using half the power for twice the time consumes the same energy over that operation; mark such examples illustrative.

State whether measurement covers GPU board power, CPU package, complete host, network/storage or facility energy. Record meter, sampling rate, synchronization, idle treatment, warm-up and repeated runs. Report both raw and idle-adjusted values if subtracting idle, with the subtraction method. Do not claim whole-system savings from GPU telemetry alone.

Match task quality, latency constraints and concurrency when comparing energy. If one arm rejects more work or silently escalates to an unmetered service, its lower local energy does not establish a lower system cost. For remote APIs without energy telemetry, mark energy unknown and compare the observable metrics.

## 14. Stopping, promotion and rollback

### 14.1 Stop conditions

Stop the affected run on budget exhaustion, attempted modification of protected evaluation/policy state, credential boundary failure, data leakage, unbounded effects, repeated infrastructure corruption or evidence that the oracle is invalid. Preserve artifacts and classify the failure. Do not relabel the failure as successful completion because useful partial code exists.

Stop training configurations that diverge, repeatedly exceed capacity, or degrade required validation behavior beyond a prespecified margin. Early stopping uses development/validation results only. Sealed-test performance cannot select a new checkpoint.

### 14.2 Proposed promotion policy

These are **proposed defaults for preregistration**, not demonstrated performance or universal thresholds:

- Accepted-parent quality is noninferior to the incumbent within a one-percentage-point absolute margin, using a prespecified one-sided confidence procedure at the parent/repository level.
- Complete cost per accepted parent improves by at least 15% on the confirmatory cohort, with uncertainty reported; if quality improves instead, use a predeclared cost/quality tradeoff rather than changing the objective after seeing results.
- No critical false acceptance appears in the fixed fault suite; this is a qualification gate for those cases, not a zero-risk claim.
- Latency, memory, energy where observable, and reopen/intervention rates satisfy the product's frozen operating budgets.
- Data rights, reproducibility, artifact integrity and rollback are complete. Every accepted result has a candidate-bound independent receipt.

If a confidence interval is too wide, the outcome is inconclusive. Report it as such. Do not widen the allowable degradation, weaken the confidence requirement, or revise the quality floor after observing results. A useful specialist can be promoted only for the task categories supported by the evidence while keeping strong-model escalation elsewhere.

### 14.3 Operational rollout

Use shadow evaluation before giving a new checkpoint authority. Then canary a bounded workload with the incumbent available, compare matched outcomes, and monitor drift/reopens. Pin model, tokenizer, prompt, tool schema, standard version and verifier together as a release bundle.

Rollback returns the complete bundle, not just the weights. Preserve earlier training and evaluation lineage. A model update cannot silently change authority or bypass independent checks. New task distributions trigger reevaluation or narrower routing rather than an assumed continuation of prior performance.

## 15. Agent work packages and acceptance artifacts

| Work package | Owner role | Concrete output | Acceptance |
| --- | --- | --- | --- |
| M01 Candidate registry | Model researcher | Versioned candidate cards, rights and capacity matrix | Real checkpoints; total/active counts and runtime requirements explicit |
| M02 Cohort design | Evaluation engineer | Parent requests, strata, split/provenance graph | No family leakage; outcomes and exclusions frozen |
| M03 Repository pairs | Canonicalization engineer | Conventional/canonical snapshots and semantic maps | Behavior equivalent before tasks; migration cost recorded |
| M04 Oracle qualification | Independent reviewer | Public/hidden checks, fault cases and audit receipts | Visible requirements match hidden checks; shortcut and over-specific tests repaired |
| M05 Planner qualification | Planning researcher | Frozen planner configs, typed DAGs and failure taxonomy | Every required outcome covered; no hidden-oracle access |
| M06 Corpus production | Data engineer | Rights-cleared, redacted, independently accepted trajectories | Dedup, lineage, splits and quarantine counts reproducible |
| M07 Training baseline | Training engineer | Base/SFT checkpoints and complete run manifests | Configuration and data immutable; development-only selection |
| M08 Factorial trial | Experiment operator | Assigned-run ledger, receipts and failures | All assigned parents accounted for across arms |
| M09 Economics/energy | Measurement engineer | Full lifecycle cost and power/energy tables | Units, coverage, pricing, boundaries and amortization explicit |
| M10 Independent analysis | Research reviewer | Paired/clustered analysis, sensitivity checks, counterexamples | No selective exclusions or best-seed reporting |
| M11 Deployment qualification | Platform engineer | Shadow/canary/rollback bundle | Model, policy, tokenizer, tools and verifier versioned together |
| M12 Book evidence | Technical author | Reproducible tables, figure packets and claim records | Language matches outcome; negative and inconclusive findings retained |

The book-writing agents do not need to execute this entire research program to complete a coherent manuscript. They need to distinguish available results from this prospective program, include concrete examples, and give teams enough detail to run it themselves. If evidence later arrives, it enters through the claim register and replaces the corresponding proposal box with a dated result.

## 16. Chapter authoring instructions

CH03 explains how canonical representation reduces ambiguity and where rigid uniformity can harm. Show a before/after ownership or contract example and identify the causal claim as H1.

CH05 follows a broad request through strong-model planning into a DAG, including one omitted interface and its repair. Explain why smaller tasks do not eliminate integration reasoning.

CH08 uses the scoped Luna cohort to motivate cheaper execution and honest routing. Show complete costs and unfinished work, not a token-price leaderboard.

CH13 follows one accepted trajectory into a rights-cleared dataset, then a near-duplicate into quarantine. Teach that “generated” and “verified” are different properties.

CH14 explains base versus specialist, dense versus MoE, adapter versus full training, and representation/training interactions. Give one measured capacity example if available, otherwise a clearly labeled arithmetic illustration. Do not invent learning curves.

CH15 stages a promotion decision with the fixed quality margin, uncertainty, cost and failure evidence. A result that blocks promotion can be an excellent ending if it teaches a concrete next action. Connect the decision to the broader research and dynamic-IP chapters through versioned useful capability, not through an unsupported promise of unlimited self-improvement.

## Primary sources and pinned implementation references

[qwen]: https://arxiv.org/abs/2409.12186v3
[swesmith]: https://swesmith.com/getting_started/assets/
[swesmith-model]: https://huggingface.co/SWE-bench/SWE-agent-LM-32B
[lora]: https://arxiv.org/abs/2106.09685v2
[qlora]: https://arxiv.org/abs/2305.14314
[routellm]: https://arxiv.org/abs/2406.18665v4
[sweagent]: https://arxiv.org/abs/2405.15793
[verified-audit]: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
[pro-audit]: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
[adm-lint]: https://github.com/neverhuman/admiralty/blob/56e97250b487a1a22d4764412cc297446b4f5c9d/crates/admiralty-core/src/harness/lint.rs
