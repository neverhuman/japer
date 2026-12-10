# The Last Commit: Book Bible

Final edition · December 10, 2026 · Author: Jepson Taylor

This file fixes what the book is. Every agent and every reviewer loads it before any other file. When another file disagrees with this one, this one wins. When the author disagrees with this one, the author wins and this file is changed first.

---

## 1. The book on one page

| | |
|---|---|
| **Working title** | *The Last Commit* |
| **Subtitle** | Open decision D-26. Default for drafting: *Agentic Engineering from the First Agent to the Autonomous Fleet*. The author's earlier subtitle, *Agentic Engineering and the Path to the 1Mx Engineer*, remains available. |
| **Mission** | Give every engineering team that is fighting for autonomous programming one durable lifecycle, one honest way to count, and one public ledger of what is still broken, so that they know what to build next and what not to claim yet. |
| **Primary reader** | A senior or staff engineer, or a platform lead, who already uses coding agents every day and now has to make them work for a whole team. |
| **Secondary reader** | The engineering leader who signs for the result. |
| **The big idea** | The agentic engineering lifecycle: Intent, Planning, Execution, Verification, Integration, Learning. It rests on a substrate, the canonical codebase, and six undercurrents run beneath it. |
| **The thesis** | Leverage is bounded by the cost of validation. Every tenfold gain comes from moving the human one level up the validation stack. |
| **The diagnosis** | Models, codebases and platforms were all shaped for human hands. There is one diagnosis and three remedies: reshape the code, rebuild the platform, retrain the model. |
| **The one stance** | Verification first. Autonomy is granted only as far as independent checks can carry it. |
| **The promise** | After this book you can place any agent failure on the lifecycle, count a whole job, name your rung on the ladder, and name the one bottleneck between you and the next tenfold gain. |
| **Shape** | Four parts, 21 chapters. Part II follows the lifecycle in order. |
| **Length** | About 125,000 words in the chapters; 368 body pages; about 400 pages bound. |
| **Model** | *Fundamentals of Data Engineering* (Reis and Housley, 2022) for teaching technique, format and flow. The ideas, the evidence and the voice are this book's own. |
| **What only this book has** | A count method for "100%", a ranked Gap Ledger, a reference stack shown with its failures, ten bold theses each printed with its evidence and its test, eight real invention campaigns with their nulls, and Dynamic IP. |

---

## 2. Mission, vision and spirit

### 2.1 Mission

Stated in section 1. Three tests follow from it. A chapter that fails all three does not belong in the book.

1. **Durable.** Would this still be true if every tool named in it were replaced?
2. **Countable.** Does it give the reader something to measure on their own team?
3. **Honest about the gap.** Does it say what does not work yet, who owns closing it, and what evidence would close it?

### 2.2 Vision

In ten years a team opens this book to settle an argument about how agent work should be organized, the way teams open the model book to settle arguments about data pipelines. The tools named in it are gone. The lifecycle, the count and the principles still hold. The Gap Ledger at the back is mostly closed, and the reader can see which of the author's theses were right.

### 2.3 Spirit

The book is ambitious and it is honest, and it never trades one for the other. The author believes large things: that hand-written commits are ending, that a million-fold peak is reachable, that small models on canonical code will do most of the work, that the platforms teams use today are legacy. The book says so in the author's voice. Then it shows the evidence as it stands and the experiment that would settle the matter. A reader should finish both more ambitious and harder to fool.

### 2.4 Overall goals

1. **Be the reference.** A reader can open any chapter cold, find the stage, the questions to ask and the failure signatures, and use them that day.
2. **Give the field its vocabulary.** Lifecycle, substrate, undercurrents, leverage per attention-hour, whole-job counting, the validation stack, Dynamic IP. Each is defined once and used unchanged.
3. **Print the gaps.** Every chapter ends with open problems. The Gap Ledger ranks them. Wins and gaps for the author's own systems appear side by side.
4. **Earn every number.** No figure appears without its numerator, denominator, date and who judged it.
5. **Teach judgment, not tools.** Tools appear as dated examples in boxes.
6. **Pass the month test.** Every section gives something to a reader who has already used a coding agent daily for a month.
7. **Read as one book.** One voice, one running case, one figure, no repetition, a handoff at the end of every chapter.

### 2.5 Seven commitments

1. A claim has a class (section 3.3) and a source in the ledger, or it is cut.
2. The author's systems get the same scrutiny as anyone's.
3. The case against is made at full strength before it is answered.
4. A hypothesis is called a hypothesis and comes with the experiment that would settle it.
5. No scene is invented. The Lab is constructed and always labeled.
6. Nothing is repeated. A concept is taught once, in its home chapter, and pointed to afterward.
7. The book says how it was written, including how much of it agents drafted and what people changed.

---

## 3. Definitions the whole book uses

### 3.1 Core terms

| Term | Definition (use verbatim) |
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

### 3.2 The headline phrases

**"100% autonomous programming."** It never means zero human accountability. It means no hand-typed code and no line-by-line reading on a declared class of work over a declared window, from intake to operation, while people keep authority over what to build, the limits, release activation and the stop control. The book never prints a bare percentage. A 100% claim carries five companions: coverage, declined orders, excluded risk classes, operating labor and later failures. Chapter 3 teaches the count.

**"1Mx."** A peak on searchable, machine-checkable work, never an average across a job. It is the top of a model, the Six Zeros ladder. Each rung is marked as evidence or projection.

**The validation bound.** If a fraction *h* of each unit of work needs a person's attention, leverage cannot exceed 1/*h*. This is arithmetic. At a million-fold, one hour of attention stands for about 500 person-years of baseline work, which is only credible where a machine can check the result.

**The multiplier rule.** Every multiplier states its numerator, its denominator, its baseline, its window and who judged the outcomes. Overlapping gains are not multiplied together.

### 3.3 Claim classes

| Class | Meaning | How it reads in print |
|---|---|---|
| **Measured** | Reproduced for this book from primary data | Stated plainly with its boundary |
| **Project-reported** | A project's own repository says it | "The project reports…" |
| **Reported** | A third party says it; method not published | "…is reported to…" |
| **Author thesis** | The author asserts it; the receipt is pending | Printed only in a Thesis box, with evidence today and the test |
| **Projection** | A model or forecast | "If… then…", with assumptions |
| **Lab** | The constructed case | Always inside a labeled Lab box |

---

## 4. The spine

### 4.1 The agentic engineering lifecycle

Six stages. Each has a question, a product a person can inspect, and a failure signature.

| Stage | Question | Product | Typical failure | Home chapters |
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

The figure is specified in `03-format-spec.md`, section 6. It first appears in Chapter 2 and heads every chapter from 6 to 18 with that chapter's stage highlighted.

### 4.2 Six undercurrents

| Undercurrent | Standing question | Deep treatment |
|---|---|---|
| **Accountability** | Which person answers for this change? | 19 |
| **Security** | What can this agent reach, and what can reach it? | 19 |
| **Provenance** | Can we show where every part came from and what we may do with it? | 19, 20 |
| **Observability** | Could someone else reconstruct what happened and recover it? | 9, 12 |
| **Economics** | What did a validated outcome cost in attention, time, tokens, compute and energy? | 3, 10, 21 |
| **Entropy** | How much variety did the agent have to resolve first? | 6 |

### 4.3 Six Zeros: the leverage ladder

A model, not a measurement. Each zero removes one bottleneck and moves the person one level up the validation stack.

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

### 4.4 The Gap Ledger

Twenty gaps, GAP-01 to GAP-20, each with a stage, evidence, the blocker it belongs to and its home chapters. The seed is in `04-master-outline.md`. Every chapter's Open Problems closer names its gaps by ID. A gap closes on evidence, never on announcement. Appendix D prints the ledger; the companion site keeps it current.

### 4.5 Twelve principles of good agentic architecture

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

Chapter 5 teaches them. Later chapters cite them by number.

### 4.6 The Lab: one request followed through the whole book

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

**Rules.** The Lab never proves a claim. It names no real company, product or model. People have roles, not names. Its numbers are illustrative and say so. A Lab box is at most 250 words. The full arc, one station per chapter, is in `04-master-outline.md`.

### 4.7 Three set pieces

Three Lab stations are written as scenes and carry the book's story. They get the strongest model and the author's review.

1. **The green failure (Chapter 11).** Every check on W-17 passes. The protected oracle fails: a revised deadline produced no new warning. The visible tests passed because the worker wrote them.
2. **The interruption (Chapter 18).** The operator interrupts a read-back. The record shows what was heard, what was said and what was left unspoken, and that nothing touched the queue.
3. **The second team (Chapters 20 and 21).** A team that did not build the service regenerates it after a requirement changes and a grant is withdrawn, then makes the first commit of the next system.

---

## 5. The author's ten theses

The author's boldest claims. Each is printed in a Thesis box in its chapter: the thesis in the author's first person, the evidence as it stands, and the test that would settle it. This is how the book stays ambitious and honest at once. Outside its box, a thesis is not stated as fact.

| ID | Thesis (author's position) | Evidence today | Test | Ch |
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

---

## 6. The reference stack

The author's systems are the book's worked example. Each appears in Engine Room boxes with wins, gaps, the blocker and how it closes. A reader must be able to apply every chapter without adopting any of them.

| System | Role | What the sources support today | Largest open item | Chapters |
|---|---|---|---|---|
| **Jankurai** | Canon: agent-first coding standard and auditor | Standard 0.9.0, pre-1.0; 48 rule IDs; static audit; "Score is posture. Witness is decision." | No study relating conformance to agent outcomes (B-05) | 6, 11 |
| **Admiralty** | Harness and fleet controller | 0.1.0 source preview; plan lint; routing playbook; the one-day ledger behind T-04 | General native execution is unqualified; pass labels are the fleet's own (B-01, B-02, B-03) | 8, 9, 10 |
| **Jeryu** | Forge | Rust core; speaks the incumbent's REST dialect for a tested client; gate at the exact head; 14-day outcome scorecard | See T-05 (B-06) | 12, 19 |
| **DOPE** | Data compiler for tables that cannot leave | A development-panel transfer result whose interval includes zero; all results labeled selection-exposed; status HOLD at v4 | A sealed downstream confirmation (B-08) | 13, 16 |
| **JSR, XSR, ISR** | Speech recognition, synthesis and a full-duplex runtime | See T-08; a six-lane record; next-version proposals in which nothing has yet been run | Whole-device power; acoustic end-to-end measurement; a listening panel (B-11, B-12) | 18 |
| **Own-model tier** | A tuned small coder | A tier slot and a qualification procedure | No training run in the sources (B-09) | 14 |
| **Invention campaigns** | Evolved designs, data and model search, learned solvers | Eight campaigns carried from supplied files (†), with nulls and holds | Independent replay; physical tests; public clearance (B-10, B-13) | 15, 16, 17 |

The phrases "100% parity", "drop-in replacement", "100% Rust" and "half the power" appear only inside a Thesis box or with their receipts. The sentences a technical editor can defend today are in the ledger, section 9.

---

## 7. Narrative design and flow

### 7.1 The arc

Part I gives the reader a map, a ruler and a diagnosis. Part II walks one piece of work around the lifecycle and climbs the first five zeros while applying the three remedies. Part III reaches past the lifecycle to machines that produce ideas and to an interface that spends less attention. Part IV asks what a firm must do to keep what it has built.

### 7.2 Seven movements

| Movement | Chapters | The reader's question |
|---|---|---|
| A map, a ruler, a diagnosis | 1–5 | What is this practice, how do I measure it, and why does it fail? |
| Prepare the ground | 6 | Can an agent even work here? |
| Say what you want | 7–8 | How do I hand over work without losing it? |
| Let it work | 9–10 | Can I stop watching? |
| Refuse wrong work | 11–12 | Can I stop reading every change? |
| Get better | 13–14 | Does it improve by itself? |
| Reach further, then keep it | 15–21 | Can it think of what I did not, and what do we own? |

### 7.3 Two tracks in every chapter

The **teaching track** is general and tool-neutral. The **evidence track** is specific: Engine Room boxes, Thesis boxes, sourced scenes, the Lab. A reader who skips every box still gets a complete textbook. A reader who reads only the boxes gets an honest case study.

### 7.4 Where the story comes from

The model book tells almost no stories; it stays readable through a steady stream of examples, plain talk and things the authors have seen. This book has more to work with, and uses four sources, in this order of preference.

1. **Sourced scenes** from the ledger's scene bank: dated moments from the repositories. A night the default model changed. A run that exited zero and left the stub. A README that says "not yet working".
2. **The Lab**: one request the reader follows for 21 chapters, with three set pieces.
3. **Campaigns**: eight real invention efforts told from their cards.
4. **From the Floor**: practitioners in their own words, from recorded interviews.

No scene is invented. A chapter with no sourced scene opens plainly, as the model book does.

### 7.5 Bookends and handoffs

Chapter 1 opens with a commit and a late file. Chapter 21 closes with a second team, an on-time file and an initial commit. "Commit" keeps both meanings throughout: a change, and a person binding the organization. Every chapter ends with a handoff sentence that names what the next chapter takes up; the briefs give it.

---

## 8. What the model book teaches

Measured from the supplied PDF of *Fundamentals of Data Engineering* (ledger M-01). The style guide turns these into rules.

| What the model book does | Measure | What this book does |
|---|---|---|
| One big idea, drawn once, heading every lifecycle chapter | The lifecycle figure | Same |
| A layer beneath the stages, and undercurrents beneath that | Storage; six undercurrents | The canonical codebase; six undercurrents of this book's own |
| A foundations part, the lifecycle in order, a short closing part | 4 + 5 + 2 chapters | 5 + 9 + 4 + 3 chapters |
| Plain openings: why it matters, what the chapter covers, the figure | Every chapter | Default; a sourced scene may come first |
| "Key engineering considerations" as a list of questions | Every lifecycle chapter | Second section of every Part II chapter |
| Closers: whom you'll work with; undercurrents; conclusion; additional resources | Every lifecycle chapter | Same, plus Where the Human Stays, Open Problems and Half-Life |
| Conversational sentences of moderate length | Mean 19 words; a quarter are 12 words or fewer; one in nine is 30 or more | Same targets |
| Direct address | "you" and "your" about 8.5 times per 1,000 words; "we" about 4.6 | "you" at the same rate; "I" for the author's judgment |
| Examples everywhere | "For example" about once a page | At least one concrete example per 400 words |
| Many figures, few tables | About 112 figures and 24 tables; 10 figures a chapter | 4 to 6 figures and 1 to 3 tables a chapter at this length |
| Experience offered plainly | "We've seen…" about twice a chapter | Sourced scenes, campaigns and My Advice boxes |
| One unapologetic stance | Cloud first | Verification first |
| "What this book isn't" before what it is | Preface | Same |
| Tool-agnostic, written to last | Stated aim | Same; Half-Life marks what will not last |

**What this book does not copy.** The lifecycle, the count, the diagnosis, the ladder, the Gap Ledger and Dynamic IP are original. "Undercurrents" is kept as an acknowledged debt.

**What readers criticized in the model book.** Repetition, too high a level for practitioners, and material experts already knew (M-02, M-03). This book answers with the no-repetition rule, a worked artifact in every chapter, and the month test.

---

## 9. Readers and reading paths

**Primary reader.** Senior or staff engineer, or platform lead. Uses a coding agent every day. Has seen it work on small tasks and fail on large ones. Has been asked to make it work for a team. Prerequisites: has shipped production software; has used a coding agent for a month.

**Secondary reader.** The engineering leader who must decide budgets, set policy and answer for outcomes.

**Also served.** ML engineers (Chapters 4, 13, 14). Researchers and R&D leads (15, 16, 17). Voice and product engineers (18). Security, legal and finance partners (19, 20).

| Path | Chapters |
|---|---|
| The whole argument in seven chapters | 1, 2, 3, 4, 10, 11, 20 |
| Engineer starting Monday | 2, 3, 6, 7, 8, 9, 11 |
| Platform lead | 2, 5, 6, 10, 11, 12, 19 |
| Engineering leader | 1, 3, 4, 10, 20, 21 |
| ML engineer | 2, 4, 13, 14, 15, 17 |
| By rung | Find your rung in Chapter 3, then read the chapters the ladder lists for the next one |

---

## 10. Positioning

| Title | What it owns | What it leaves open |
|---|---|---|
| *Vibe Coding* (Kim and Yegge, 2025) | The on-ramp and the cultural moment | Experienced users report learning little (M-04) |
| *AI Engineering* (Huyen, 2025) | Building applications on foundation models | Software engineering with agents is out of scope (M-05) |
| *Agentic Engineering* (Osmani, early release, listed for 2027) | The term; individual to software-factory patterns | No count method, gap ledger, learning loop, invention, voice or ownership model (M-07) |
| *Agentic Engineering at Scale* (Ford, early release, listed for 2027) | Enterprise adoption, legacy code, harness engineering | The same omissions (M-08) |

**Positioning statement.** For engineers and leaders who already run coding agents and need them to work for a team, *The Last Commit* is the reference that organizes the whole practice into one lifecycle, shows how to count what agents really finish, and prints what still does not work. Other books teach a workflow or a tool. This one teaches the discipline and keeps a ledger of its gaps.

---

## 11. What this book is not

- Not a tutorial for any tool, model or product.
- Not a prompt collection.
- Not an introduction to coding with AI. The reader has already started.
- Not a forecast of job losses, and not a manifesto.
- Not a product manual for the author's systems.
- Not legal advice. Chapters 19 and 20 are reviewed by counsel and say so.
- Not finished when printed. The Gap Ledger continues on the companion site.
