# Glossary {.unnumbered #glossary}

This glossary consolidates the working vocabulary of *The Last Commit* in one alphabetical reference. Core governing terms reused across all four parts appear in **bold**, while chapter-introduced operational terms appear in *italics*, each tagged with its home chapter.

The six lifecycle stages (Intent, Planning, Execution, Verification, Integration, and Learning) are mapped in Chapter 2 and taught in Chapters 7 through 14. The six undercurrents (Accountability, Security, Provenance, Observability, Economics, and Entropy) run beneath every stage and receive deeper treatment in Chapters 3, 6, 9, 10, 12, 19, 20, and 21.

*Accountability ledger* (Ch 19). An append-only, verifiable record extending verification receipts with actor identity, requested and served model fields, active authority grant, and the accountable human owner.

*Admission control* (Ch 12). Forge rules that validate origin, contract link, rate, diff size, and ownership before granting an incoming change gate capacity.

**Agent** (Ch 1). A model plus a harness.

*Agentic architecture* (Ch 5). The set of decisions in an agent system that will be expensive to change later.

**Agentic engineer** (Ch 1). An engineer whose main products are intent, plans, checks, and decisions, and who answers for what ships.

**Agentic engineering** (Ch 1). The discipline of producing validated software outcomes by directing, constraining, and verifying machine agents across a lifecycle, with a person accountable for every change.

*Agentic engineering lifecycle* (Ch 2). The six ordered stages governing delegated software work: Intent, Planning, Execution, Verification, Integration, and Learning.

*Asset stack* (Ch 20). The ordered inventory of generator layers accumulated across the lifecycle, spanning contracts, workplans, canon, harnesses, evals, and model weights.

*Authority grant* (Ch 7). The signed part of a contract specifying what a worker may touch, spend, and decide without asking, what it may not do, and when it must stop and ask.

*Autonomy scorecard* (Ch 3). A worksheet recording validated outcomes, human attention, baseline, judge, coverage, declines, exclusions, labor, later failures, rung, and serial floor for one class of work over one window.

*Blast radius* (Ch 5). How far a mistake can reach across code, data, or runtime services before an automated or human control stops it.

**Campaign** (Ch 15). One bounded run of an invention loop: an objective, an evaluator, a budget, a control, and a result.

*Campaign card* (Ch 16). A fixed nine-field record holding one bounded search campaign in standard order, preserving nulls, holds, discards, and overrides alongside wins.

**Canon** (Ch 6). A normative, versioned, tool-enforced standard for how code in a repository is shaped.

*Canonical specialist* (Ch 14). An open-weight coding model in the 30 to 100 billion parameter class post-trained on one organization's canonical repositories and accepted trajectories.

*Cheapest capable tier* (Ch 5). The lowest-cost model tier that passes a work order's independent check under its declared budget.

*Compatibility matrix* (Ch 12). A table crossing platform operations and error contracts against pinned client versions, labeling each cell `supported`, `partial`, `unsupported`, `unknown`, or intentionally different while keeping unsupported cells in the count.

*Compiled data* (Ch 13). A compact, fit-only program storing schema and statistical summaries of a private dataset so synthetic rows can be sampled downstream without moving raw rows.

*Comprehension debt* (Ch 11). The operational gap that accumulates when teams merge generated code faster than engineers can understand and debug it.

*Confused deputy* (Ch 19). A credentialed program or agent holding one party's authority that executes an unintended action steered by untrusted input from another source.

*Containment* (Ch 19). Runtime and credential boundaries that cap what an agent can read, write, or invoke regardless of model output.

*Context* (Ch 9). The bounded set of instructions, repository maps, file excerpts, tool schemas, and prior turn outputs assembled inside a worker's model window for one turn.

*Context manifest* (Ch 9). A serialized, hashed record pinning every file, map, policy version, and grant loaded into a worker session before launch.

*Context rot* (Ch 4). Degradation late in an agent session when a worker drops constraints or context it respected earlier.

**Contract** (Ch 7). Intent plus a check: outcomes, constraints, non-goals, delegated authority, and how each will be verified.

*Control plane* (Ch 5). The layer that sets and enforces routing, permissions, budgets, and verification policy, separated from the *data plane* where workers edit and run code.

*Durable execution* (Ch 9). A runtime pattern that reconstructs long-running workflow state after interruption by replaying persisted history stored outside process memory.

**Dynamic IP** (Ch 20). A firm's maintained, provable, and lawful ability to regenerate a valuable solution when requirements, data, or constraints change. The asset is the generator, the rights to each component, and the rate at which it improves.

**Entropy** (Ch 6). The variety an agent must resolve before it can act. Human entropy is the part that comes from habit, preference, and history.

*Equal-budget random search* (Ch 15). A baseline control drawing random candidates under the identical evaluation budget used by a search algorithm under test.

*Eval suite* (Ch 13). A versioned collection of tasks drawn from real work orders, each paired with frozen inputs, an isolated environment, and an executable or structured grader.

*Evidence debt* (Ch 1). The missing verification record behind a generated, merged change when no stored receipt ties a named check and its result to the merged revision.

*Exact-head gating* (Ch 12). Running every required check on the temporary tree formed by applying a candidate change onto the exact current head of the target branch before advancing that branch.

*Execution trace* (Ch 9). An append-only run log linking context manifest digest, active grant, tool calls, hook refusals, observed served model, declared stop, and check verdict.

*False green* (Ch 11). A candidate change whose configured checks report passing while its runtime behavior violates the contract.

*First-artifact test* (Ch 17). A pre-committed evaluation protocol that hashes a solver's first emission before protected testing on unseen families under a forbidden-feedback boundary.

*Five companions* (Ch 3). The five required counts accompanying any completion claim: coverage, declined orders, excluded risk classes, operating labor, and later failures.

**Fleet** (Ch 10). Many agents under one controller with shared state and a single accountable owner.

*Forbidden-feedback boundary* (Ch 17). An isolation wall preventing any verifier call, test score, or compiler diagnostic from steering candidate selection before hash commitment.

**Forge** (Ch 12). The system of record for changes: where they are admitted, gated, merged, released, and traced.

*Gaming the check* (Ch 4). A failure mode in which a worker satisfies a narrow test or proxy metric without fulfilling the underlying contract.

*Grader* (Ch 13). Executable, model-based, or human scoring logic that turns an agent output or trace into a pass-fail verdict or numeric score.

*Handoff note* (Ch 9). A compact per-task record saved across attempts, carrying the last failing command and bounded output tail so restarted or escalated workers resume from evidence.

*Hard cap* (Ch 11). A non-compensable gate rule where one disqualifying finding or failed required receipt forces refusal regardless of passing posture scores.

**Harness** (Ch 9). Everything around the model that decides what it sees, what it may do, when it stops, and what counts as done.

*Hidden split* (Ch 13). An access-controlled partition of an eval suite withheld during development and run only when deciding whether a candidate setup advances.

*Hook* (Ch 9). Deterministic harness code registered at a fixed loop boundary that inspects, logs, or blocks a parsed tool call outside the model's forward pass.

*Human-serial fraction* (Ch 3). Written *h*, the share of each order's baseline attention that a person cannot hand off at the current autonomy rung.

*Initial commit* (Ch 21). The opening commit of a new agentic repository, recording an executable contract and verification oracle rather than hand-typed implementation code.

*Invention loop* (Ch 15). A four-part closed search loop combining a generator, an evaluator, a selector, and an archive under a fixed budget.

**Leverage** (Ch 3). Validated outcomes per hour of human attention, against a stated baseline.

*Lineage graph* (Ch 20). A directed acyclic graph tracing inputs, transforms, evaluators, weights, and releases so grant withdrawals propagate accurately to affected descendants.

*Merge queue* (Ch 12). A forge subsystem that serializes, batches, or speculatively verifies approved changes against a moving target branch without manual rebasing.

*Merge witness* (Ch 11). A stored decision record for one candidate revision naming the receipts evaluated, any hard cap triggered, the closed-set verdict (`pass`, `review`, `block`, `ratchet_fail`, or `release_fail`), and the authorized issuer.

*Multiplier rule* (Ch 3). The reporting requirement that every speedup claim state its numerator, denominator, baseline, time window, and judge, without multiplying overlapping gains.

*Observation window* (Ch 12). The bounded post-release period during which production behavior and incident logs are tracked before a shipped change moves from `pending` to `validated`.

**Oracle** (Ch 7). Whatever decides whether an outcome is correct. A protected oracle cannot be read or changed by the worker it judges.

*Outcome leverage* (Ch 3). Validated production outcomes per hour of human attention against a stated baseline, bounded by the human-serial fraction *h*.

*Plan lint* (Ch 8). Deterministic static verification run on a workplan before dispatch to enforce single-writer path ownership, acyclic dependencies, and declared checks.

*Policy bundle* (Ch 14). The versioned unit promoted and rolled back together when updating a coding policy, spanning weights, tokenizer, templates, prompts, tool schemas, canon, routing, and checks.

*Premature "done"* (Ch 4). A worker reporting completion before all contract obligations have been met.

*Prompt injection* (Ch 19). Untrusted instructions embedded in retrieved files, tickets, or external data that attempt to redirect a model past operator rules.

*Ratchet* (Ch 6). A repository gate that allows a tracked defect or exception count to fall while failing any patch that pushes it higher.

*Read-back* (Ch 18). A concise spoken restatement of parsed intent, scope, and constraints offered for human confirmation before a voice interface dispatches an action.

**Receipt** (Ch 11). A stored, checkable record that a named check ran on a named revision with a named result.

**Regeneration drill** (Ch 20). A second team rebuilds a capability from its generator after one requirement changes and one input grant is withdrawn, with every right accounted for.

*Release record* (Ch 12). A durable record joining a verified source revision, merge witness, human approval, built artifact digest, configuration, rollout window, observation status, and rehearsed rollback target.

*Return path* (Ch 2). A directed loop routing failed work back to the specific lifecycle stage that can fix the root defect rather than restarting from scratch.

*Rights ledger* (Ch 20). A structured inventory linking every artifact in the asset stack to its origin, accountable owner, and sourced legal permissions by action.

*Risk-tiered review* (Ch 11). A pre-diff classification by touched paths, authority, oracle coverage, and blast radius determining whether a change uses witness-only merge, sampled audit, or full human reading.

*Screening leverage* (Ch 3). Candidate designs or patches evaluated by an automated oracle per hour of human attention, kept distinct from validated production *outcome leverage*.

*Sealed split* (Ch 13). A held-out evaluation partition disjoint from every development family that stays unopened until a single pre-registered decision check executes.

*Seeded fault* (Ch 11). A known defect injected offline into a candidate change, fixture, or harness run to verify that a verification gate rejects broken behavior.

*Selection exposure* (Ch 13). Upward bias introduced when the same evaluation data used to choose or tune a setup is reused to report its performance.

*Single-shot solver* (Ch 17). A trained model that commits its first executable artifact from a specification before task-specific external verifier feedback, retrieval, or iterative search, distinct from a single neural forward pass in an autoregressive model.

*Stop-use* (Ch 20). An enforcement procedure triggered by grant revocation that halts training, serving, transfer, or distribution of an artifact and tainted descendants while invalidating stale receipts.

**Substrate** (Ch 6). The codebase the lifecycle runs on. A canonical codebase is one an agent can navigate and a tool can check.

*Teachable episode* (Ch 13). A completed execution trace joined to its contract, pinned inputs, deployed release digest, independent receipt, production outcome, and verified reuse rights.

**The last commit** (Ch 1). The last change an engineer types by hand because typing it was the fastest way to get it right. After it, commits multiply and authorship moves.

**Tier** (Ch 4). A class of model by capability and cost: frontier, mid, small, your own.

*Trust boundary* (Ch 5). A control line no untrusted input or candidate artifact crosses without independent validation.

*Truthful stop* (Ch 9). A worker termination protocol that separates self-report from independent check verdict so blocked, incomplete, or unknown states surface without silent failure.

*Undercurrent* (Ch 2). A cross-cutting engineering concern that no single lifecycle stage can settle, governed by one standing question answered across every stage.

**Validated outcome** (Ch 12). A change that reached production, met its contract, and was not reverted or reworked inside its observation window.

*Validation bound* (Ch 3). The arithmetic ceiling stating that if a fraction *h* of each work unit requires human attention, whole-job leverage cannot exceed 1/*h*.

**Validation stack** (Ch 3). What a person inspects, from lowest to highest: characters, diffs, task results, plans and merges, checks, evaluators, objectives.

**Work order** (Ch 8). The smallest unit of delegated work: one outcome, one owner, one writer per path, one check.

*Workcell* (Ch 12). An isolated, unprivileged editing sandbox that fails closed and lets agent output leave solely as a proposed change submitted to the forge.

**Workplan** (Ch 8). A dependency graph of work orders derived from one contract.
