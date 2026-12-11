# Spine

The words every chapter has to agree with. Definitions, the Lab's fixed facts, and the ten theses are copied from the 10 December 2026 bible (`tips/01-book-bible.md`). The movements, threads, and Gap Ledger are copied from `tips/04-master-outline.md`. Changing a definition here is a change to the book. Do it in this file before changing a chapter.

Stage names are Intent, Planning, Execution, Verification, Integration, and Learning. The substrate sits under them. Do not rename Planning to Decomposition.

## Definitions

Use these verbatim.

| Term | Definition |
|---|---|
| **The last commit** | The last change an engineer types by hand because typing it was the fastest way to get it right. After it, commits multiply and authorship moves. |
| **Agentic engineering** | The discipline of producing validated software outcomes by directing, constraining and verifying machine agents across a lifecycle, with a person accountable for every change. |
| **Agentic engineer** | An engineer whose main products are intent, plans, checks and decisions, and who answers for what ships. |
| **Agent** | A model plus a harness. |
| **Harness** | Everything around the model that decides what it sees, what it may do, when it stops and what counts as done. |
| **Substrate** | The codebase the lifecycle runs on. A canonical codebase is one an agent can navigate and a tool can check. |
| **Canon** | A normative, versioned, tool-enforced standard for how code in a repository is shaped. |
| **Entropy** | The variety an agent must resolve before it can act. Human entropy is the part that comes from habit, preference and history. |
| **Contract** | Intent plus a check: outcomes, constraints, non-goals, delegated authority and how each will be verified. |
| **Oracle** | Whatever decides whether an outcome is correct. A protected oracle cannot be read or changed by the worker it judges. |
| **Work order** | The smallest unit of delegated work: one outcome, one owner, one writer per path, one check. |
| **Workplan** | A dependency graph of work orders derived from one contract. |
| **Receipt** | A stored, checkable record that a named check ran on a named revision with a named result. |
| **Forge** | The system of record for changes: where they are admitted, gated, merged, released and traced. |
| **Fleet** | Many agents under one controller with shared state and a single accountable owner. |
| **Tier** | A class of model by capability and cost: frontier, mid, small, your own. |
| **Validated outcome** | A change that reached production, met its contract, and was not reverted or reworked inside its observation window. |
| **Leverage** | Validated outcomes per hour of human attention, against a stated baseline. |
| **Validation stack** | What a person inspects, from lowest to highest: characters, diffs, task results, plans and merges, checks, evaluators, objectives. |
| **Campaign** | One bounded run of an invention loop: an objective, an evaluator, a budget, a control and a result. |
| **Dynamic IP** | A firm's maintained, provable and lawful ability to regenerate a valuable solution when requirements, data or constraints change. The asset is the generator, the rights to each component, and the rate at which it improves. *Working definition; the author's own replaces it (A-06).* |
| **Regeneration drill** | A second team rebuilds a capability from its generator after one requirement changes and one input grant is withdrawn, with every right accounted for. |

### Headline phrases

**"100% autonomous programming."** It never means zero human accountability. It means no hand-typed code and no line-by-line reading on a declared class of work over a declared window, from intake to operation, while people keep authority over what to build, the limits, release activation and the stop control. The book never prints a bare percentage. A 100% claim carries five companions: coverage, declined orders, excluded risk classes, operating labor and later failures. Chapter 3 teaches the count.

**"1Mx."** A peak on searchable, machine-checkable work, never an average across a job. It is the top of a model, the Six Zeros ladder. Each rung is marked as evidence or projection.

**The validation bound.** If a fraction *h* of each unit of work needs a person's attention, leverage cannot exceed 1/*h*. This is arithmetic. At a million-fold, one hour of attention stands for about 500 person-years of baseline work, which is only credible where a machine can check the result.

**The multiplier rule.** Every multiplier states its numerator, its denominator, its baseline, its window and who judged the outcomes. Overlapping gains are not multiplied together.

**The parent-order rule.** A parent order is counted once, with one disposition, which may be pending. Leaves, attempts, and orders are separate records. Splitting a parent into leaves can raise an apparent pass rate. The pass rate on the leaves is not the pass rate on the order.

### Claim classes

| Class | Meaning | How it reads in print |
|---|---|---|
| **Measured** | Reproduced for this book from primary data | Stated plainly with its boundary |
| **Project-reported** | A project's own repository says it | "The project reports…" |
| **Reported** | A third party says it; method not published | "…is reported to…" |
| **Author thesis** | The author asserts it; the receipt is pending | Printed only in a Thesis box, with evidence today and the test |
| **Projection** | A model or forecast | "If… then…", with assumptions |
| **Lab** | The constructed case | Always inside a labeled Lab box |

Outside its box, a thesis is not stated as fact.

## Lifecycle

Six stages. Each has a question, a product a person can inspect, and a failure signature.

| Stage | Question | Product | Typical failure | Home |
|---|---|---|---|---|
| **Intent** | What outcome, under what limits, on whose authority? | A contract | Ambiguity found after the work is done | 7 |
| **Planning** | How is it divided so that each piece can be checked? | A workplan | Overlapping writers; a leaf with no check | 8 |
| **Execution** | Did a worker with the right context do the piece and stop? | A change and a trace | Premature "done"; wrong world; no recovery | 9, 10 |
| **Verification** | Is it correct, according to someone other than the doer? | Receipts and a decision | False green; a check the worker could edit | 11 |
| **Integration** | Did it reach users, and can it be taken back? | A release and an observation record | Merged but not shipped; no way back | 12 |
| **Learning** | What does the system keep from this? | Eval cases, traces, a better harness, canon, model or solver | Lessons kept nowhere, or kept without rights | 13, 14 |

**The substrate.** Beneath the six stages is the codebase. It is drawn as a band under the stages and above the undercurrents, as storage is in the model book's figure. Chapter 6 teaches it.

**Return paths.** A failed check returns to Execution. An impossible objective returns to Intent. An escaped defect reopens the stage that let it through.

**Scale.** The same lifecycle applies to a tool call, a work order, a project and a company.

**Extensions.** Chapters 15 to 18 add no stages. Invention is Execution and Learning with a search inside. The single shot moves that search into the weights. Voice changes how Intent enters and how results return.

The figure is specified in `docs/04-format.md`, in the lifecycle-figure paragraph. It first appears in Chapter 2 and heads every chapter from 6 to 18 with that chapter's stage highlighted.

### Undercurrents

| Undercurrent | Standing question | Deep treatment |
|---|---|---|
| **Accountability** | Which person answers for this change? | 19 |
| **Security** | What can this agent reach, and what can reach it? | 19 |
| **Provenance** | Can we show where every part came from and what we may do with it? | 19, 20 |
| **Observability** | Could someone else reconstruct what happened and recover it? | 9, 12 |
| **Economics** | What did a validated outcome cost in attention, time, tokens, compute and energy? | 3, 10, 21 |
| **Entropy** | How much variety did the agent have to resolve first? | 6 |

### Six Zeros

A model, not a measurement. Each zero removes one bottleneck and moves the person one level up the validation stack. State on the first page of Chapter 3 that the exponents are a model. Label every rung as evidence or projection in the table itself.

| Zero | Unlock | Bottleneck removed | The person now validates | Taught in | Status |
|---|---|---|---|---|---|
| 1x | Craft | none | Characters | 1 | Baseline |
| 10x | Assistance | Typing | Diffs | 1, 4 | Evidence, mixed |
| 100x | Delegation: one agent in a harness, left alone | Step-by-step supervision | Task results | 7, 9 | Evidence on verifiable work |
| 1,000x | Parallelism: a fleet under a plan | One thing at a time | Plans and merges | 8, 10 | Partial evidence |
| 10,000x | Self-verification: canon, gate, forge | Human review of every change | Checks | 6, 11, 12 | Mechanisms exist; outcome evidence thin |
| 100,000x | Self-improvement: evals, traces, tuning | A system that does not get better | Evaluators | 13, 14 | Projection |
| 1,000,000x | Invention: search and the single shot | Human ideas as the only source | Objectives and taste | 15, 16, 17 | Projection; peak cases only |

Voice (Chapter 18) is not a zero. It protects the denominator, the hour of attention. Part IV is about keeping what the ladder builds.

### Twelve principles

Chapter 5 teaches them. Later chapters cite them by number.

1. Autonomy follows verification.
2. Make intent executable.
3. Decompose until the cheapest capable model can pass the check.
4. Treat context as a budget.
5. Constrain the action space.
6. Design for blast radius.
7. Separate the doer from the judge.
8. One accountable human per change.
9. Reduce variety.
10. Trace everything.
11. Fix the harness, not the output.
12. Price every loop.

## The Lab

A constructed running case. It is always inside a labeled box, never presented as something that happened, and never used as evidence.

**The setting.** A company runs a nightly export service. Each customer has a contractual delivery deadline.

**The opening.** On the service date, July 15, 2026, the export job turns green at 05:58. The file reaches the customer at 06:07. The contract said 06:00, America/New_York. Both clocks are honest.

**The request.** The operator says three sentences: "Tell me which exports will miss their deadline. Warn me once. Leave the queue alone."

**The fixed facts.** No later chapter changes these.

- The order is **W-17**.
- In UTC the opening incident runs: warning decision at queue entry 09:40; job green 09:58; deadline 10:00; customer arrival 10:07.
- "Once" means once per tuple of `export_attempt_id`, `deadline_revision` and `subscribed_recipient`. A revision is a real change to the export's deadline. A new forecast, a model release, a configuration change, a replayed spoken request or a queue poll does not reset the tuple.
- Event times are stored in UTC. The contractual deadline is stated in the customer's zone.
- The queue is read-only to everything built under W-17. The service may write only to its own notification ledger. A spoken request cannot widen that permission or confer deployment authority.
- When the notification sink cannot confirm a delivery, the service records the uncertainty and reconciles before retrying.
- The bytes of the legacy CSV export do not change.
- The observation window after release is fourteen nightly cycles.
- There are two timelines: the engineering history of W-17, and the operator's use of the running service. They are joined by the digest of the deployed release.

**Rules.** The Lab never proves a claim. It names no real company, product or model. People have roles, not names. Its numbers are illustrative and say so. A Lab box is at most 250 words. One station per chapter. The station list is in `outline/00-book-map.md`.

### Three set pieces

1. **The green failure (Chapter 11).** Every check on W-17 passes. The protected oracle fails: a revised deadline produced no new warning. The visible tests passed because the worker wrote them.
2. **The interruption (Chapter 18).** The operator interrupts a read-back. The record shows what was heard, what was said and what was left unspoken, and that nothing touched the queue.
3. **The second team (Chapters 20 and 21).** A team that did not build the service regenerates it after a requirement changes and a grant is withdrawn, then makes the first commit of the next system.

## Ten theses

Each is printed in a Thesis box in its home chapter: the thesis in the author's first person, the evidence as it stands, and the test that would settle it. These rows are the evidence as recorded on 10 December 2026. Enrichment may not strengthen them.

| ID | Thesis | Evidence today | Test | Home |
|---|---|---|---|---|
| **T-01** | Frontier coding models are trained on the wrong thing for autonomous engineering. The fix is in three places: the code, the platform and the weights. | A mechanism. The public record of what such models learn from. One field scan of 30 public repositories that averaged 33 of 100 on the canon's audit. No controlled result. | E-3, E-4 | 4 |
| **T-02** | A canonical, low-entropy codebase with fewer languages makes agents succeed more often and at lower cost. | A mechanism. A pre-1.0 standard and a static auditor. Stack scores that the project calls synthesis scores, not measurements. | E-3 | 6 |
| **T-03** | The strongest model belongs in the plan. Small models belong in the patch. | A routing rule, a plan linter and a benchmark design. No live comparison. | E-2 | 8 |
| **T-04** | Nearly all well-planned coding tasks can be completed by the cheapest tier on a low token budget. | On one day, 216 of 223 tasks first judged on the cheapest hosted tier passed (96.9%; 95% interval 93.7% to 98.5%), as judged by the fleet's own leads. In the same hours 128 of 351 judged tasks were first judged elsewhere. Tokens were recorded on 4 of 683 rows. | E-1 | 10 |
| **T-05** | The incumbent code platforms were built for human-paced change, and an agent-native forge can replace them with full compatibility. | A gate at the exact head. One tested client version against a REST dialect. A restricted GraphQL subset, a 501 on hosted releases, a merge queue at design stage, mirroring marked not yet working, one web repository in TypeScript. | E-5, E-10 | 12 |
| **T-06** | Fine-tuning a 30–100B coding model on canonical code is a large win. | A tier slot and a qualification procedure. External results near 32B parameters. No training run in the sources. | E-4 | 14 |
| **T-07** | Foundation models are arriving that go from a problem to an executable solution in one pass. | Author manuscripts: fitted source in a median of about 13 ms on ten synthetic tasks, ten of ten built; a separately designed utility pilot; 353 wins on 1,649 matched tasks in a related manuscript. No joint measurement on one artifact. No independent replay. | E-7 | 17 |
| **T-08** | Speech recognition can run at half the power, and a real-time loop of recognition, reasoning and speech can carry intent. | In live mode on one desktop core, 57% of one comparator's CPU energy per audio-second at 2.2 times its throughput; the accuracy difference is inconclusive; the final pass uses more energy than the comparator. Component latencies. A software-only end-to-end milestone. | E-6 | 18 |
| **T-09** | When code can be regenerated on demand, the durable asset is the generator: Dynamic IP. | An operating concept with a working definition. No published regeneration drill. The legal position is unsettled. | E-9, counsel | 20 |
| **T-10** | A million-fold peak in leverage is reachable on searchable, machine-checkable work. | The bound is arithmetic. Rungs two to four have partial evidence. Rungs five and six are projections. One computational search ran 296,400 evaluations. | Leverage measured per rung under the multiplier rule; E-1, E-7 | 3 |

The manuscript prints "216 of 223 is 96.9%" only in section 10.6, directly under the T-04 box, and only with the count, the day, the judge, the other 128 of 351, and the token gap. No other chapter prints that sentence. The phrases "100% parity", "drop-in replacement", "100% Rust", and "half the power" appear only inside a Thesis box or with their receipts. "Half the power" is T-08's claim. The number the evidence currently supports is the 57% row above.

## Reference stack

The author's systems are the worked example. A reader must be able to apply every chapter without adopting any of them. Wins and gaps sit side by side. Repository identity was not re-pinned for this file. Do not draft a parity or benchmark sentence until the systems card names the snapshot.

The commission names both `jeryu` and `jeryu-forge`. This table keeps the bible's name, Jeryu, and does not decide which tree a later card must cite.

| System | Role | What the sources support today | Largest open item | Chapters |
|---|---|---|---|---|
| **Jankurai** | Canon: agent-first coding standard and auditor | Standard 0.9.0, pre-1.0; 48 rule IDs; static audit; "Score is posture. Witness is decision." | No study relating conformance to agent outcomes (B-05) | 6, 11 |
| **Admiralty** | Harness and fleet controller | 0.1.0 source preview; plan lint; routing playbook; the one-day ledger behind T-04 | General native execution is unqualified; pass labels are the fleet's own (B-01, B-02, B-03) | 8, 9, 10 |
| **Jeryu** | Forge | Rust core; speaks the incumbent's REST dialect for a tested client; gate at the exact head; 14-day outcome scorecard | See T-05 (B-06) | 12, 19 |
| **DOPE** | Data compiler for tables that cannot leave | A development-panel transfer result whose interval includes zero; all results labeled selection-exposed; status HOLD at v4 | A sealed downstream confirmation (B-08) | 13, 16 |
| **JSR, XSR, ISR** | Speech recognition, synthesis and a full-duplex runtime | See T-08; a six-lane record; next-version proposals in which nothing has yet been run | Whole-device power; acoustic end-to-end measurement; a listening panel (B-11, B-12) | 18 |
| **Own-model tier** | A tuned small coder | A tier slot and a qualification procedure | No training run in the sources (B-09) | 14 |
| **Invention campaigns** | Evolved designs, data and model search, learned solvers | Eight campaigns carried from supplied files (†), with nulls and holds | Independent replay; physical tests; public clearance (B-10, B-13) | 15, 16, 17 |

## One home per concept

Teach it in the home chapter. Later chapters point.

| Concept | Home |
|---|---|
| The last commit, the discipline, the case against | 1 |
| Lifecycle figure, stage names, return paths, three vocabularies | 2 |
| Leverage, whole-job counting, the ladder, T-10 | 3 |
| The diagnosis, five mismatches, three remedies, T-01 | 4 |
| Twelve principles, architecture and technology choice | 5 |
| Canon, entropy, language count, T-02 | 6 |
| Contracts, protected oracles, delegated authority | 7 |
| Workplans, the strongest model in the plan, T-03 | 8 |
| One worker, context, recovery | 9 |
| Fleets, routing, the cohort count, T-04 | 10 |
| Receipts, the merge witness, false green | 11 |
| The forge, release, the way back, T-05 | 12 |
| Evals, traces, compiled data | 13 |
| The 30–100B canonical specialist, T-06 | 14 |
| Search, auto research, the Eureka Machine | 15 |
| The eight campaign cards | 16 |
| The single shot, T-07 | 17 |
| Speech and the real-time loop, T-08 | 18 |
| Threat model, accountability, containment | 19 |
| Dynamic IP, the regeneration drill, T-09 | 20 |
| The organization, adoption, the initial commit | 21 |

## How the story moves

The bible's section 7.2 joins the last two rows into one movement. The part files follow this split.

| Movement | Chapters | The reader's question | What changes |
|---|---|---|---|
| A map, a ruler, a diagnosis | 1–5 | What is this practice, how do I measure it, why does it fail? | Habits become a discipline |
| Prepare the ground | 6 | Can an agent even work here? | The repository starts rejecting wrong code |
| Say what you want | 7–8 | How do I hand over work without losing it? | Prompts become contracts and plans |
| Let it work | 9–10 | Can I stop watching? | One worker, then a fleet, and an honest count |
| Refuse wrong work | 11–12 | Can I stop reading every change? | Review becomes verification; merging becomes shipping |
| Get better | 13–14 | Does it improve by itself? | Finished work becomes evals, data and a tuned model |
| Reach further | 15–18 | Can it think of what I did not, for less of my attention? | Search, campaigns, the single shot, voice |
| Keep it | 19–21 | What do we own, and who answers for it? | A capability becomes an asset and an organization |

### Threads

| Thread | Introduced | Developed | Paid off |
|---|---|---|---|
| "Commit" in both senses | 1 | 7, 12, 19 | 21 |
| Validation is the constraint | 1 | 3, 11 | 20 |
| One diagnosis, three remedies | 4 | 6, 12, 14 | 21 |
| Plan with the frontier, build with the small | 4 | 8, 10 | 14, 17 |
| Count the whole job | 3 | 10, 12 | 21 |
| Entropy | 2 | 6 | 14 |
| The evaluator is the hard part | 7 | 11, 13 | 15, 16, 17 |
| The generator is the asset | 7 | 8–18 | 20, 21 |
| The gaps are printed | 3 | every closer | 21 |

Two tracks run in every chapter. The teaching track is general. The evidence track is boxes: Engine Room, Thesis, sourced scenes, the Lab. A reader who skips every box still gets a complete chapter.

## Gap Ledger

Twenty gaps. A chapter's Open Problems closer names its gaps by ID. A gap closes on evidence, never on announcement.

| ID | Gap | Stage | Evidence | Blocker | Home chapters |
|---|---|---|---|---|---|
| GAP-01 | Plans still need the strongest model and a human review; a plan error is the most expensive error | PLN | R-AD-04, R-AD-06 | B-04 | 8, 10 |
| GAP-02 | Success is often self-reported; passing checks do not always prove the changed behavior | VER | R-AD-02, R-AD-07, R-AD-18 | B-01, B-02 | 10, 11 |
| GAP-03 | Work with no oracle: judgment-heavy tasks lag verifiable ones | VER | X-06 | | 3, 7, 11, 15 |
| GAP-04 | Long-horizon recovery: restart, settlement, effects whose outcome is unknown | EXE | R-AD-10, R-AD-22 | B-03 | 9, 12 |
| GAP-05 | Harness components exist; a composed, qualified production path for native coding execution does not | EXE | R-AD-10 | B-03 | 9, 10 |
| GAP-06 | Agents work under shared or borrowed credentials | ITG | R-JY-09 | B-03 | 12, 19 |
| GAP-07 | Prompt injection is unsolved; agents choose their own dependencies | ITG | carried sources `[VERIFY]` | | 19 |
| GAP-08 | Integration throughput: rebase storms, review queues, gate capacity | ITG | R-JY-06, R-JY-16 | B-06 | 12 |
| GAP-09 | Most existing code is not agent-ready | SUB | R-JK-09 | | 6 |
| GAP-10 | No published evidence that canon conformance predicts agent success | SUB | G-JK | B-05 | 4, 6 |
| GAP-11 | No published evidence that a canon-tuned small coder matches a hosted tier | LRN | G-TN | B-09 | 4, 14 |
| GAP-12 | Rights and privacy in traces; the short half-life of a tune | LRN | | B-07 | 13, 14, 20 |
| GAP-13 | Evaluators get gamed by stronger search | LRN | X-03 | | 13, 15, 16 |
| GAP-14 | Span of supervision and comprehension debt | attention | X-01 | | 3, 11, 21 |
| GAP-15 | Release approval and deployment activation stay human by design | ITG | R-JY-03 | | 12, 21 |
| GAP-16 | Protectability of machine-written code; inventorship; liability | firm | X-22 `[COUNSEL]` | B-07 | 19, 20 |
| GAP-17 | No shared measure of leverage; most teams do not know their cost per validated outcome | all | R-AD-12, R-AD-18, R-JY-07 | B-02 | 3, 10, 21 |
| GAP-18 | Voice: whole-device power, acoustic turn-taking, interruption and action correctness are not measured end to end | INT | G-VX | B-11, B-12 | 18 |
| GAP-19 | Single-shot solvers have no independent measurement of first commitment, novelty and held-out utility on one artifact | EXE | A-07, X-19 | B-10 | 16, 17 |
| GAP-20 | No published regeneration drill | firm | A-06 | B-07 | 20, 21 |
