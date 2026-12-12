# Appendix E: The Lab Dossier {#app-e}

> **The Lab (constructed).** Contract W-17 and its twenty-one stations are a constructed running example. Nothing in this dossier is observed data from a live fleet, and nothing here establishes a performance or reliability claim.

This appendix gathers the operator's request, the fixed facts, the two timelines, and all twenty-one station artifacts for order W-17 in one place. It serves as a standalone reference for the running example carried across Chapters 1 through 21.

## E.1 The Operator's Request {#app-e-1}

A company runs a nightly export service. Each customer has a contractual delivery deadline. On the service date, July 15, 2026, the export job turns green at 05:58. The file reaches the customer at 06:07. The contract said 06:00, America/New_York. Both clocks are honest.

In Chapter 1, the operator states the request in three sentences:

1. "Tell me which exports will miss their deadline."
2. "Warn me once."
3. "Leave the queue alone."

Station 1 annotates those three sentences into three testable obligations: a prediction, a notification, and a limit on authority. Later chapters expand the contract and checks without rewriting the operator's words.

## E.2 Fixed Facts and Boundaries {#app-e-2}

Every chapter inherits the same clocks, tuple rule, write boundary, and observation window for order W-17. Table E-1 preserves all fixed facts and standing limits from the Lab specification.

Table: Table E-1. Fixed facts and standing boundaries for constructed Lab order W-17.

| Fact | Fixed value or boundary |
| -------- | -------- |
| Order | The order is **W-17**. |
| Setting | A company runs a nightly export service. Each customer has a contractual delivery deadline. |
| Opening (local) | On the service date, July 15, 2026, the export job turns green at 05:58. The file reaches the customer at 06:07. The contract said 06:00, America/New_York. Both clocks are honest. |
| Useful lead | A confirmed warning must precede cutoff by at least 30 minutes. For a 06:00 cutoff, 05:30 qualifies and 05:30:01 fails. A late warning still goes out. |
| Second shift | On July 15, 2027, a 05:20 warning precedes an authorized intervention. The supplied 05:52 receipt establishes arrival. The untreated delivery time is unknown. |
| Opening (UTC) | Warning decision at queue entry 09:40, job green 09:58, deadline 10:00, customer arrival 10:07. |
| Meaning of "once" | "Once" means once per tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`. A revision is a real change to the export's deadline. A new forecast, a model release, a configuration change, a replayed spoken request, or a queue poll does not reset the tuple. |
| Clocks and zones | Event times are stored in UTC. The contractual deadline is stated in the customer's zone. |
| Queue and writes | The queue is read-only to everything built under W-17. The service may write only to its own notification ledger. A spoken request cannot widen that permission or confer deployment authority. |
| Notification sink | One notification sink. When the notification sink cannot confirm a delivery, the service records the uncertainty and reconciles before retrying. |
| Legacy CSV bytes | The bytes of the legacy CSV export do not change. |
| Observation window | The observation window after release is fourteen nightly cycles. |
| Two timelines | There are two timelines: the engineering history of W-17, and the operator's use of the running service. They are joined by the digest of the deployed release. |

No later chapter changes these fixed facts. The Lab never establishes an empirical claim. It names no real company, product, or model. People hold roles rather than names, and every number is illustrative. One station appears per chapter, and the Lab is never closed by evidence because it is not evidence.

## E.3 The Two Timelines {#app-e-3}

Order W-17 spans two separate histories that share no time scale and carry different verdicts. Figure 2-4 in Chapter 2 draws these two timelines generically with a single vertical connector for the digest of the running release. Figure 7-2 in Chapter 7 places constructed Contract W-17 on one page with each line tied to its check and named holder, keeping the build-time authority grant separate from runtime delivery events.

Table: Table E-2. The two timelines of order W-17 and the release digest joining them.

| Timeline | Marks (in order) | Verdict mark | What it judges |
| -------- | -------- | -------- | -------- |
| Upper line: building the service | contract, workplan, change, receipt, merge, release | receipt | Judges a revision (engineering history of W-17) |
| Single connector | Vertical link from release to starts running | None | The digest of the running release (only join between the two lines) |
| Lower line: running the service (Figure 2-4 label: "using the service") | starts running, requests served, observation record, incident, operator's action | observation record | Judges a release in use (operator's running service) |

A revision passes or fails on the upper line through its receipt. A deployed release passes or fails on the lower line through its fourteen-night observation record. No spoken request on the lower line widens a credential grant or deploys a revision from the upper line.

## E.4 Twenty-One Station Artifacts (Chapters 1 to 21) {#app-e-4}

Each chapter visits order W-17 once, starting where the prior station stopped and closing on its named artifact. All counts inside the stations (including the seven workplan leaves, the fourteen nightly cycles, and the fourteen eval cases) are constructed and illustrative.

Table: Table E-3. All twenty-one constructed Lab stations and their primary artifacts across Chapters 1 through 21.

| Ch | Stage / Chapter | What happens to W-17 | Primary artifact |
| -----: | -------- | -------- | -------- |
| 1 | The Last Commit | Green at 05:58, delivered 06:07, due 06:00. Three sentences from the operator. | Annotated request: three obligations |
| 2 | The Agentic Engineering Lifecycle | Walked once around the lifecycle on paper. The product owner fixes one meaning of once. | Contract W-17 |
| 3 | Autonomy and Leverage | The team defines completeness for orders like this one. Most cells read unknown. | Autonomy scorecard |
| 4 | Trained on the Wrong Thing | The team predicts how each tier will fail on each obligation and seals the predictions. | Sealed failure-prediction matrix |
| 5 | Designing Good Agentic Architecture | The proposed design fails two principles. Language, predictor placement, and notification sink are chosen. | Principle review sheet, decision record |
| 6 | Substrate / The Canonical Codebase | Owner map, test map, generated zones. A second-language helper is ported. | Repository map, entropy inventory, one dated exception |
| 7 | Intent | Acceptance examples, a protected oracle, a read-only grant. | Executable contract, oracle, authority grant |
| 8 | Planning | Lint rejects the plan twice. A reviewer catches a time-zone assumption. Seven leaves. | Linted workplan |
| 9 | Execution | One worker on the predictor leaf. Premature done, as predicted in Chapter 4. A restart recovered. | Trace, context manifest, handoff note |
| 10 | Execution / Orchestration | Seven leaves: five pass at the cheapest tier, one escalates, one is declined. | Cohort record, cost-per-outcome sheet |
| 11 | Verification | All green. The oracle fails on a revised deadline. The gate is tested with seeded faults. | Merge witness, gate fault result |
| 12 | Integration | Merged at the gated head. Released with a digest. Observed fourteen nights. Rollback rehearsed. | Release record |
| 13 | Learning | The trace becomes fourteen eval cases. A compiled data artifact is tried and held. | Eval pack, data decision record |
| 14 | Learning / Specialization | A tuned specialist shadows the cheapest tier. Promotion held. | Model card, promotion record |
| 15 | Invention | The predictor's rule is opened to search with an equal-budget control. One candidate games the evaluator. | Search record |
| 16 | Field Notes | The search is written up as a campaign card. | Campaign card W-17 |
| 17 | The Single Shot | A single-shot solver's first artifact is tested against the search. | First-artifact test record |
| 18 | Voice | The operator speaks, hears a read-back, and interrupts. A read-only action is dispatched. | One turn of the record, latency waterfall |
| 19 | Security, Accountability, and Responsibility | A customer's label carries an injected instruction. It has nothing to act with. | Threat model, ledger entry, incident review |
| 20 | Dynamic IP | Everything the order produced is inventoried. A second team regenerates the service after a change and a withdrawn grant. | Asset and rights inventory, lineage graph, drill report |
| 21 | Initial Commit | A pilot agreement. Then a second team, the same dashboard, 05:52, an empty repository. | Pilot agreement, second scorecard, the initial commit |

## E.5 Station Notes and Executable Reference Lab {#app-e-5}

Chapters 11, 18, 20, and 21 carry the book's three recurring Lab set pieces, each built strictly from the fixed facts in Section E.2:

1. **The green failure (Chapter 11).** Every check on W-17 passes. The protected oracle fails: a revised deadline produced no new warning. The visible tests passed because the worker wrote them.
2. **The interruption (Chapter 18).** The operator interrupts a read-back. The record shows what was heard, what was said, and what was left unspoken, and confirms that nothing touched the queue.
3. **The second team (Chapters 20 and 21).** A team that did not build the service regenerates it after a requirement changes and a grant is withdrawn, then makes the initial commit of the next system.

**Executable companion reference lab (`companion/w17-lab/`).** Alongside this printed dossier, the companion repository ships a runnable Python reference implementation of the Six O'Clock Export Service (`companion/w17-lab/`, with a regression suite including a strict fault-attribution gate and negative control). It implements `contract-w17.yaml`, `workplan-w17.yaml` with the `PL001–PL013` static plan linter, the deterministic export service with `zone_resolver` isolated behind `grant-tz-helper-v1`, the execution harness and secret-redacting trace log, the 4-field HMAC receipt and closed 5-value merge witness with a 5-mutant seeded-fault gate, the release digest and 14-night observation and rollback simulator, and the hash-chained accountability ledger, 5-layer rights ledger, and lineage taint propagator. Readers can run `make test`, `make lint-plan`, `make witness`, and `make drill` locally. The executable lab remains a constructed teaching artifact and never supplies production fleet evidence.


## E.6 Commissioning the assistant {#app-e-6}

Start with a typed request, one worker and an empty ledger. Add voice after the interrupted request behaves correctly. Give the next shift only the contract, event log and approved procedures. Ask them to reconstruct every effect.

**The record.** Keep a parent order, owner, contract revision, budget and clock. Each proposal names its base revision, input digest and intended effect. Each decision records the actor, grant, observation time and reason. Each external effect carries a stable request key. Link the receipt to the deployed artifact and configuration. Preserve unknowns.

**The rehearsal.** Run `python3 audit-v5/rehearsal.py` from the archive root. The service processes both July mornings. The simulated sink confirms immediately. The exercise checks the lead separately and reads the customer receipt afterward. It also pairs a timely warning with a late arrival, and a late warning with an early arrival. Either requirement can fail on its own.

**The interruptions.** A stale confirmation must fail after correction. A read request made under a revoked grant must fail again. A new authorized read can proceed once. The console demonstrates these decisions in memory. For a durable controller, test a restart after dispatch but before acknowledgment. Reconcile with the receiver before retrying. If the outcome cannot be established, hold for review.

**The change.** In the lab directory run `python factory.py`. Restore the missing dependency and compare the ownership map. Exhaust the review budget. Move the base while a verdict is waiting. Each time, identify which proposal can still advance and what evidence it needs.

**The invention.** From the archive root, run `python3 audit-v5/campaign.py`. Decide when to withdraw the winning policy before reading the renamed-key results. A learner may propose a new policy. It cannot change its own acceptance test or approve its own promotion.

**The handoff.** In a separate exercise, cancel a running worker and check that its late result cannot ship. Change a deadline and check the new warning key. Remove an observation and make sure the missing night stays unknown. Rehearse rollback with a second operator. An unauthorized effect, a lost order or a silent duplicate blocks wider delegation. These are commissioning requirements for the integrated system. Passing the local examples leaves live qualification open.
