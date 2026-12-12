# The Last Commit

**A developmental audit and a plan for the next edition**

Jepson Taylor · Author review · 12 December 2026<br>
V4 at `9831bd2` · 21 chapters · 459 print pages

## Can the system keep a promise after you leave?

At 05:40 a service predicts the future perfectly. The file will arrive seven minutes late. At 06:07 it does.

The service has failed. Its operator needed thirty minutes to act.

Put that puzzle on the first page. Let the reader work out 05:30 before introducing the word *agent*. Then give them a second puzzle. A year later, the warning comes early. Someone intervenes. The file arrives at 05:52. Did the predictor get it wrong?

The answer determines which systems we build. If we label every early warning followed by a rescue a false alarm, our learning system may train away the behavior we most need.

## The editorial decision

**Make the unit of the book one promise that survives a change of worker, model, software version and owner.** Keep the fab perspective and the two clocks. Build the system once, break it in public, hand it to a second team. Require the invention chapters to earn their place by changing a decision that system makes.

The best reason to own this book will be the page a team opens the morning after a green deployment loses a customer. The strongest sales test available now is whether a stranger can use that page.

*Reading guide* · pp. 2–7 findings and worked examples · pp. 8–11 chapter surgery · pp. 12–16 proof and execution · pp. 17–20 research · pp. 21–22 system test.

# What the manuscript spends

## A whole-book inventory

The paperback interior has 459 pages. The section inventory covers every chapter opening and level-two section in the draft. I inspected the opening and closing structure throughout, the chapter arguments and disputed passages, the five appendices, reader matter and a contact sheet of all 109 illustrations. This is a developmental audit with targeted close reading. Individual citations, line edits and physical legibility still need independent review.

| Structural cost | V4 | Proposed treatment |
|---|---:|---|
| Chapter openings | 21 | Keep the best scene in each. Remove the second introduction. |
| Level-two headings | 346 | Keep technical destinations. Convert routine transitions into prose. |
| Level-three headings | 817 | Preserve stable anchors. Test a maximum of three visible changes of subject per section. |
| Five recurring endings | 105 | Keep the decision. Move lists to the reference layer. |
| Roles and cross-cutting recaps | 26 | Use one responsibility map and teach exceptions where they matter. |

The 131 recurring sections take about **14,425 words** under the audit counter, 14.7% of 97,865. It excludes markup, figure descriptions and most note syntax. The house verifier counts 98,803 with different rules. Neither number is a page forecast.

## Spend the savings deliberately

Retain 4,500 of the 14,425 words as decisions, handoffs and essential cautions. Recover another 4,000 by moving hardware tables, dated product lists and repeated history to a versioned field guide. Reinvest 5,500 in the running system, its failed optimization and operator handoff. That leaves about **89,440 words** on this counter. A 410–430 page trial is reasonable. Accept a longer proof if a figure, worked example or critical qualification needs the room.

The first cut is the five-part ending after §21.9. It interrupts the empty repository scene with a second summary. End on the first commit. Move the open questions before the scene and the sources into notes.

# How much did the machine do?

## Make readers catch their own denominator error

Open Chapter 3 with the constructed ledger from Appendix A, Table A-3. Show the top row alone. Ask whether the team should remove the last review step. Reveal each additional row after the reader has written down an answer.

| Question | Calculation | Answer |
|---|---:|---:|
| Did dispatched orders merge? | 27 / 27 | 100% |
| Which arrivals were in scope? | 30 / 38 | 78.9% |
| Which eligible orders have validated? | 24 / 30 | 80.0% |
| What share of arrivals has validated through this route? | 24 / 38 | 63.2% |
| How many validated without manual coding or line review? | Missing per-order events | Unknown |

Eight arrivals were outside scope. Three eligible orders were declined. One shipped order was reverted, one reworked and one still pending. The 14.5 human hours include triage, repair and upkeep. That is 36.25 minutes per validated order so far. None of these figures establishes an autonomy rate.

## What would justify “100%”?

Freeze the class, intake period, parent IDs, budget, allowed actions and definition of intervention before routing. For every order log human code edits, line review, clarification, activation, rescue and missing telemetry separately. Join the independent acceptance receipt to the deployed artifact and configuration, then to the observation window and incident attribution.

Report **coding autonomy**, **unattended operation** and **validated delivery** in separate columns. V4 permits human activation in its coding definition. A human rescue disqualifies unattended operation. Show the intersection explicitly. Keep unknowns and declines visible. Report what fraction of arrivals was eligible.

The book can teach a finite cohort sweep. Even 100 successes in 100 independent, comparable trials leave a one-sided 95% upper failure bound of about 2.95%, from 1 − `0.05 ** (1/100)`. Shared infrastructure, repeated tasks and changing policies break that simple model. A perfect observed run cannot guarantee the next one.

# The rescue that ruins the label

![Two July 15 rehearsals in New York. The first warning misses the lead limit. The second leaves enough time.](clocks.svg)

**Figure A.** The squares are instantaneous simulated alert confirmations. Circles are supplied customer receipts. The dashed lines mark independent requirements. The 2027 date is the companion scenario assumption. Confirm it before changing the book.

## Proposed replacement for the end of §21.8

The second team has ten minutes left. It is 05:20. The customer has forty.

The warning service can see the blocked export. It can send one alert. It cannot move the job. An operator with separate authority clears the blockage and reroutes the export. At 05:52 the customer’s receipt arrives.

The next morning someone marks the warning wrong. The file was on time.

Keep both records. One says what the service expected before anyone acted. The other says what arrived after someone did. We never observed the run in which the operator stayed in bed.

## Engineering consequence

Record time of observation, prediction with policy assumption, alert confirmation, intervention identity and time, and delivery independently. Label treated cases explicitly. Estimate the effect of a response policy with a separately approved comparison, never by counting all rescued jobs as misses averted. Start with historical replay and simulated faults. Keep required warnings in place.

**Correction to Figure 21-4.** The right panel says no calendar year is stated while the drawing says one year later. Its main clock omits the warning that makes the closing scene meaningful. Give both panels one local axis. Carry UTC in the table. Remove the unexplained scorecard squares.

# The assistant that hears “wait”

## One operator, two kinds of memory

Move the interrupted conversation from §18.7 into Chapter 2 as a short demonstration. Return to its engineering in Chapter 18. Use the same order ID throughout. The operator asks for status, interrupts the read-back and asks to pause the queue instead. An approval for the first turn arrives late.

![The interrupted status read becomes stale. The pause lacks authority. A fresh status read can proceed.](turns.svg)

**Figure B.** The display may remember an operator’s preference. Permission must come from a current grant. The spoken request stays separate from automatic warnings already owed under W-17.

## The missing operating model

Separate the fast conversation from slower work. The first can stop playback and withdraw pending intent. The second writes a proposal with input snapshot, scope, cost ceiling, expiry and expected effect. The controller checks the current revision and grant immediately before the effect. A scheduled job must check again after restart.

If the effect already happened, cancellation means reporting the receipt and offering an authorized remedy. For an unknown outcome, reconcile before retry. Add a race test for the interval between checking a revision and committing an effect.

**What runs today.** The new rehearsal exercises revised intent, stale approval, refusal, revocation and a single successful status read in memory. It models serialized turns. Speech recognition, durable state, concurrent commits and crash recovery remain engineering tasks. The IDs above are display labels.

# A discovery worth withdrawing

## Replace the victory lap in Chapters 15–17

The search found a way to save fourteen reads. The engineer who should object first is the one who knows how often the hot keys change.

V4’s development trace favors eight keys. The winning policy refreshes those keys on hits. On its original comparison trace it makes 1,390 reads against 1,404 for ordinary least recently used eviction (LRU). Freeze the winner. Now run the exact same requests with every key renamed by adding 64 modulo 128. Equality, timing, repetition and locality survive. The priority list still names yesterday’s keys.

![A mean saving of 9.484 reads becomes an extra 66.584 reads when popular keys change identity.](reversal.svg)

**Figure C.** Synthetic traffic with 40% of draws from the hot group. Each row averages 500 paired windows of 2,000 requests. Positive values favor the frozen candidate. The second row changes identity alone.

The policy beats LRU in 490 windows with the original names. With the new names it loses all 500. LRU’s count is identical in every pair. Renaming the priority list along with the keys restores the original behavior.

## The decision this changes

On these two synthetic regimes, if a fraction *q* of windows shifts, expected savings are 9.484 × (1 − *q*) − 66.584 × *q*. At about **12.47%** shifted windows the modeled advantage disappears, even before upkeep. That fraction is a break-even scenario, not an observed drift rate.

Keep LRU until a proposed refresh rule beats it after detection delay, false alarms and maintenance. The more important discovery is what the optimization assumed would stay true.

# A single exercise across the book

## Start in a clean directory

In the supplied ZIP, run the two commands below using Python 3.11 or later. The scripts use the standard library. The exercise does not touch a live queue. The chapter numbers describe where to teach each action.

```sh
python3 audit-v5/rehearsal.py
python3 audit-v5/campaign.py
```

| Chapter | Reader action | Required evidence |
|---|---|---|
| 1–3 | Reproduce the late file and dispute the dashboard. | A correct forecast can still fail the lead rule. |
| 4–7 | Bind the time rule, grant and notification key. | A timestamp 1 ms past cutoff counts as late. |
| 8–10 | Break a dependency and exhaust the review budget. | V4 factory exercise rejects PL006 and defers excess work. |
| 11–13 | Replay a duplicate, stale witness and changed judge. | One send. Retest after a base change. Freeze the old verdict. |
| 14–17 | Freeze the cache winner. Rename the hot keys. | A paired loss can reverse a funding decision. |
| 18–19 | Interrupt the turn and revoke the grant. | No queue change. One fresh status read. |
| 20–21 | Rebuild under a second owner. | Rehearse rollback and capture rights and unresolved holds. |

## What I corrected

V4’s predictor converted the time difference to integer seconds before checking its sign. An arrival at 06:00:00.001 therefore looked punctual, contrary to the W-17 contract. The audit version compares timestamps first and reports positive lateness in started seconds. The new integer rounding convention needs approval for downstream consumers.

The exercise runs the actual in-memory service and separately judges timeliness. The V4 wire path dispatches a predicted miss without certifying the lead requirement. Preserve late notifications as useful information, count their service failure and add the distinction to the contract, witness and Appendix E. A confirmed sink receipt alone cannot prove operator awareness.

The scripts cover selected rows. Full integration and live handoff remain proposed.

# I / The engineering problem

**Editorial map.** Page references are physical PDF pages in V4, so reviewers can use the same file. Keep stable chapter numbers through the next proof. Make each chapter pass a concrete object to the next.

## 1 · The Last Commit · p. 24

Use the first two paragraphs, then jump to §1.2. Ask the reader to mark the last useful minute on Figure A. Reveal the failed requirement before explaining the discipline. Move §1.4’s history to a short illustrated note. Merge §§1.6–7 with the role discussion in 21. Keep §1.8’s skeptical reader in the room. Hand over a three-line customer contract with one unresolved word, “once.”

## 2 · Lifecycle · p. 43

Begin with the interrupted request. Draw the two timelines from Figure 2-4 before the six-stage map. Let the operator ask which software version issued the alert. Trace one digest back to the change that created it. Compress the vocabulary translations into the glossary. End with an accepted change whose operator had to intervene.

## 3 · Leverage · p. 57

Replace the generic review meeting with the 27/27 reveal on page 3 of this report. Preserve the attention bound in §3.3. Put the six-zero extrapolation after the measured bottleneck as a falsifiable thought experiment. Do not let the ladder imply evidence for each rung. Hand the reader a budget and an order the budget could not finish.

## 4 · Diagnosis · p. 75

Retitle **Where did the worker get stuck?** “Trained on the wrong thing” gives away a cause before the diagnosis. Keep §4.4. Try the same task with the missing file map, a fixed tool and a different model, one factor at a time. Collapse the training survey into a reference box. Require the reader to name a result that would reverse the diagnosis.

## 5 · Architecture · p. 90

Lead with the release interlock. Use Figure 5-2 as the system map and annotate the one path that can authorize a change. Fold the twelve principles and seven types into a selection table. Preview §19.6 here. Ask which control remains trustworthy if every worker shares the same mistaken assumption.

# II / Building the factory

## 6 · The repository · p. 108

Open §6.8 on the same repair producing two scores. The working tree goes 41 → 48. The extraction stays 48 → 48 while one finding disappears. Ask which files were counted. Identify ownership’s contribution, then put the 60-repository scan in context. It measures readiness indicators. To test job success, vary the map separately from enforcement. Hand over a reviewed owner map and an exception with a named expiry.

## 7 · Intent · p. 129

Give “warn me once” to two implementers. One keys it to the job, one to the recipient. Change the deadline. Let their outputs disagree before showing the three-field key from §7.3.3. Print an explicit lead-time rule with deadline equality, false-alert costs and intervention labels. Move the full blank form to B.1. Finish with the millisecond counterexample.

## 8 · Planning · p. 145

Retitle **What deserves the expensive planner?** Open with PL006 and an omitted dependency. Preserve the strict primary score beside the rescoring diagnostic. The latter changed the parser’s treatment of saved output. It cannot establish what new runs would do. Collapse §8.6 and Figure 8-6 into the question answered by 8-7. Hand off a workplan that fails before execution.

## 9 · Execution · p. 165

Keep the 97-second exit. Let the engineer discover the missing baseline before revealing the fix. Combine the context and world-state discussion in §§9.3–4. Replace the long trace anatomy with a small, copyable record containing base revision, allowed change, observed state and stop reason. Show a retry after the base moves. The old verdict must expire.

## 10 · Fleets · p. 184

Keep the October dispatch. In §10.6 the same narrow lead-judgment count appears in the evidence box and following paragraph. Print it once. Ask for the missing token records before calling any route cheaper. In §10.9 spend one additional unit of operator attention on repairing the judge or helping a stalled worker. Calculate when the choice reverses. Move role definitions to one map.

# II / What earns promotion?

## 11 · Verification · p. 202

Keep metrology, with Jepson confirming first-person details. Seed the one-millisecond fault in the old predictor. An ordinary whole-second test passes. The boundary case fails. Have the reader write the independent timestamp comparison first. Put the six questions beside one actual receipt. Keep the distinction between a separate judge and a judge with independent evidence.

## 12 · Integration · p. 221

Use the local queue result as a surprise. Serial waiting rose from 15.6 to 23.6 minutes at p95 in the replay. Show pre-gate wait, end-to-end latency and wasted runs separately. The relevant picture is **12-4**, while 12-6 explains observation. Keep Git as storage. Use the migration matrix to decide when a shadow queue can take traffic and when it must give it back.

## 13 · Learning · p. 242

Open with the 10-point dashboard improvement. Cross old and new workers with old and new judges on the same saved inputs. Require one cell for missing judgments. Then bring back the rescued file. A new label policy can turn an intervention into a supposed false positive. Move the tuning choices in Figure 13-5 to 14. End with the dataset version the next engineer may safely use.

## 14 · Specialization · p. 260

Retitle **When should we own the model?** The 30–100B bracket belongs inside the experimental design. Start with a renewal decision. Show one quarter of load, idle capacity, migration, evaluation and fallback costs. Compare a better map, retrieval, routing and fine-tuning against the same incumbent. Keep Figure 14-5. Label the unrun hardware comparison wherever its decision boundary appears.

## The turn into Part III

*The team can now ship the change it asked for. Who gets to propose a change nobody asked for?*

Give search a budget and a hard limit. A successful candidate may request promotion. It cannot change the proof it must pass. Use the same release and withdrawal record readers already know. This makes invention a continuation of software delivery.

# III and IV / Who can change what?

## 15 · Search · p. 280

Open the cache bill. Compare the best of six policies with equal-budget random search and the fixed incumbent. Put the intentionally inverted evaluator before the research survey. The independent counter catches 1,397 reported reads against 603 actual reads. Stop before the test split. Move the algorithm catalog into a selection table keyed by feedback cost.

## 16 · Field notes · p. 300

The opening currently starts a streaming puzzle and changes to caching within paragraphs. Carry caching through the win, unique-key tie, scorer fault and renamed-key reversal. Keep the other campaigns as a ledger with links. Transfer the streaming puzzle to 17. Retitle **When a winner stops winning**. Replace the “publicly replayable” wording in §16.6 with the evidence boundary on the next page.

## 17 · First artifact · p. 316

Open with the watermark case E7-10. The first submission cleared the gate. Four iterations missed. Let the reader inspect feedback exposure and different model tiers before drawing a lesson. Treat overfitting as one possible explanation. Move the autoregressive definition to the first place someone might mistake one submission for one model evaluation.

## 18 and 19 · Conversation and authority · pp. 333, 352

Start 18 with the correction from page 5. Reuse the same intent record for memory, latency and an interrupted action. Move the hardware excursus to a dated field note. Start 19 with the same operator returning after revocation. Show identity, permission and accountability on one row. Fold the generic threat inventory into the earlier system map. Finish by asking who can reproduce the record after a supplier disappears.

## 20 and 21 · Regeneration and the handoff · pp. 369, 390

Open 20 at the missing import in §20.8. The second attempt passes locally and fails lineage review. The third reveals an interface still missing. Let the partial hold stand. Introduce valuation only after the reader understands what the purchaser gets. Retain counsel review. Open 21 with the second team’s 05:20 decision, interleave staffing with the runbook, then close on an empty repository. Leave the contract and a failing test as the last two visible objects.

# Claims that need an editor today

## A ledger can be intact while a replay is impossible

**Locator** · §16.6, item 8, and §17.6. The phrase “Publicly replayable 4-arm automated pilot” invites a reader to rerun all 48 candidate programs.

**Test** · The supplied receipts script joins the 48 results to 48 pre-evaluation records and 48 post-evaluation records using arm, family and digest. It checks each distinct candidate digest against standalone files of matching size in the V4 book tree. It found **zero exact standalone matches**. This search cannot rule out encoded programs, archives, deterministic regeneration or a separate store.

**Use now** · “The public ledger lets you check the four arms and recompute their reported counts. Re-executing the exact submissions requires the candidate bytes or a verified way to reconstruct them.”

The recorded joint passes are 12/12 for single submission, 12/12 for best of four, 11/12 for iterative four and 0/12 for catalog retrieval. On E7-10 the 17.46% and 9.25% margins come from different arms. Present them side by side. A within-run decline or a causal effect of feedback requires additional traces.

**Closure test** · An outside reader fetches the 48 approved artifacts, reproduces their hashes and runs the pinned evaluator offline in isolation. Publish discrepancies, cost, timeouts and the complete selection history. Until then distinguish recomputation, execution and independent replication in the preface and Appendix C.

## Two other statements to narrow

**Chapter 7 and Appendix E.** The lead check exists in the companion. Its separate test does not establish that the integrated service enforces every forecast clause. Add the lead rule to the fixed facts, require a time-stamped confirmation and state which cost ceiling and temporal split remain unimplemented.

**§21.8.** Replace “complete causal chain” with “recorded sequence in the exercise.” A forecast followed by a successful intervention leaves the untreated outcome unknown. Keep both clocks. Do not estimate prevented losses from this story.

# Five claims worth testing

These are research propositions. Each begins with a narrower result the reader can already inspect. Register the stronger tests separately from V4’s experiments.

## 1 · The limiting resource can be independent judgment

V4 shows that more workers can produce more decisions. Test whether an extra hour spent improving the judge buys more durable delivery than an extra hour of worker supervision. Randomize comparable team-weeks within task classes. Track eligible arrivals, accepted changes, review minutes, escapes and 14-day rework. Charge judge maintenance. Reject the investment if throughput rises only because difficult work is declined.

## 2 · Repository conventions can move cost in opposite directions

A clearer map may shorten a run while a longer instruction file makes it harder to finish. Hold the model and task fixed. Compare no added guidance, minimal human guidance and generated guidance, crossed with executable enforcement on or off. Use independent repository families. Count success within budget, tokens, wrong-file edits and quarterly upkeep. A faster failure is a loss.

## 3 · An optimizer needs a withdrawal policy

The key-renaming experiment establishes a dependence in one simulator. Freeze the trigger for withdrawal before testing it. Compare LRU, a frozen list and a refresh rule on new chronological workloads. Charge detection delay, relearning and oscillation. Keep incidents and false withdrawals. Reject the policy if it needs future information or its net benefit disappears after refresh costs.

## 4 · The ability to recover may decay as autonomy grows

Randomize practice cadence across comparable groups using safe, simulated incidents. Hold task difficulty and information constant. Measure time to identify the violated promise, stop the run and restore service without the author. Track errors alongside speed. A shorter recovery with no increase in error supports rehearsal. It does not prove automation caused skill loss.

## 5 · A transferable system includes a way to test its replacement

Hand two independent teams identical permitted assets, with a randomized addition of failure fixtures. Record prior knowledge, clarifications, time, regressions and rights exceptions. Require behavioral parity on unseen faults. If either team needs an undocumented dependency, record precisely which part of the transfer failed.

# The visual edit

## Print fewer decisions more clearly

V4 already replaced full-page lifecycle repetitions with strips. The remaining question is whether thirteen numbered strips deserve thirteen captions and index destinations. Keep the teaching map at 2-1. Use a running label afterward. Preserve old figure anchors with redirects and remap every prose reference before renumbering.

| Editorial disposition | Figures |
|---|---:|
| Retain for proof, including four priority label checks | 54 |
| Redraw around one reader decision | 13 |
| Convert to text or a usable table | 17 |
| Replace a stage strip with a running label | 13 |
| Move to the dated guide or web | 10 |
| Move to an appendix or replace | 2 |

These are proposed edits. The CSV includes the file, V4 physical page, caption, alternative text and disposition for every figure. The atlas shows the print artwork at contact-sheet scale.

## First five commissions

1. **1-2 and 21-4** · Use Figure A twice. Withhold the second row in Chapter 1. Readers should identify the last useful minute without a legend.
2. **6-6 and 6-7** · Separate readiness prevalence from outcome evidence. Label the populations and interval endpoints directly. Keep the competing explanations beside the outcome.
3. **8-7** · Separate prespecified and rescored results with different shapes on the same scale. Ask which result could change deployment.
4. **12-4** · Use aligned horizontal plots for waiting time and waste, with units and denominators. Print end-to-end time in its own row.
5. **16 and 17** · Replace the selection gallery in the main narrative with Figure C. Keep E7-10 on a separate card. Identify the incumbent before showing any gain.

Use editable vector masters at 5.1 inches. Aim above the house minimums of 8 pt essential labels and 0.8 pt strokes. Use direct labels, position, fill and shape. Proof at final size on paper and on a grayscale photocopy. Ask five unbriefed readers for the decision, denominator and exception. Redraw if fewer than four succeed. That threshold is proposed.

# Build and release order

## A six-week editorial trial

**Week 1 · Author and technical editor.** Approve the autonomy vocabulary, the boundaries of the operator’s role and a real fab anecdote. Record what the sensor measured, what someone decided and what later evidence changed the decision. A composite stays labeled. Freeze a source manifest, unresolved claims and an old-to-new anchor map.

**Week 2 · Lab maintainer.** Tie the grant, warning record, controller revision, immutable candidate, deployment digest and delayed receipt to one order. Include cancellation after restart, late confirmation, missing attribution and duplicate retries. Run from an empty environment. Stop if a green witness can hide a failed lead rule.

**Week 3 · Developmental editor.** Prototype Chapters 1–3, 16 and 21 first. Put the first working command before the theory survey. Merge the recurring endings. Compare old and new versions with readers who have never used the companion. Preserve the skeptical case and the pilot limitations.

**Week 4 · Engineering and illustration.** Finish Chapters 4–15 and 17–20. Publish the decision map and retained case studies. Reconcile all diagrams, labels, captions and accessible descriptions. Price the remaining page count from a real proof. Freeze the index after pagination.

**Week 5 · Independent readers.** Assign control engineering, production operations, evaluation and statistics, interaction design, and ownership and transfer. Each returns a failed example or counterexample, a proposed fix and a judgment on the revised page. Commission separate counsel and rights review.

**Week 6 · Production.** Run clean reader and paperback builds, compare rendered pages, parse listings, check all formats, confirm CI and test public downloads. Approve paper, grayscale, gutter, cover and spine on a physical copy. Keep original experiments intact.

## Beyond the six weeks

Production evidence runs on its own clock. GAP-02 needs independent behavioral judgment. GAP-05 needs a qualified live execution path. GAP-08 needs measured integration capacity. GAP-10 needs matched repository outcomes. Retain the V4 prospective E-1 and E-3 designs, revisit clustering and power with pilot data, preregister before intake and fund an external replay. Narrow any claim whose evidence has not arrived.

# Will readers keep it on their desk?

## Benchmark usefulness directly

Use *Fundamentals of Data Engineering* by Joe Reis and Matt Housley as the structural comparison. Its lifecycle gives readers a place to return to when tools change. Give this book an equally durable retrieval question. **What failed, who can act, and which receipt proves the fix?** The common exercise and its refusal cases are where this book can go further.

Test against V4, using the same engineering problems. Recruiting readers to compare different domains would confound familiarity with quality. Recruit four individual engineers, four platform or reliability leads and four technical managers. Counterbalance edition order and use matched problems to reduce learning effects. Twelve readers provide a formative test, not a market forecast.

| Task | Proposed acceptance rule |
|---|---|
| Find the latest useful alert for a changed cutoff. | 10 of 12 correct within 90 seconds. |
| Explain why a 27/27 dashboard hides uncertainty. | 10 of 12 recover the denominator and missing telemetry. |
| Diagnose a stale command after interruption. | All refuse the obsolete grant before acting. |
| Reproduce the reversal on a clean laptop. | 7 of 8 technical readers finish in 20 minutes unaided. |
| Teach the architecture a week later. | 9 of 12 draw the two clocks, authority check and withdrawal path. |

Observe first lookup, wrong turns, time, help requests and retest performance. Ask which page they would send a colleague. Interview the reader who failed even when the group passed.

## Give each appendix a job

**A** owns the worked cohort and one blank sheet. **B** pairs one completed W-17 record with each blank template. **C** separates a plan, a result file and a runnable replay. **D** becomes a one-page claim ceiling with live research status outside print. **E** supplies the canonical two-date timeline, receipt schema and expected outputs. In the glossary and index add reader symptoms such as “green but late,” “stale approval,” “missing receipt” and “winner got worse.” Point each to the first useful decision.

Shorten the preface to a reader promise, first command, evidence key and route map. Move the account of making the book behind the main text. Verify all first-person material with Jepson.

# The reference shelf

**How to use these pages.** This is a curated acquisition and revision map. Some works already appear in V4. The aim is to give each source a specific job. Publisher pages establish scope. Abstracts, reports and selected primary passages inform the proposed tests. Verify quotations, editions and experimental details in full before inserting them. Links are embedded in the titles.

## The architecture of a durable reference

- [Reis and Housley, Fundamentals of Data Engineering](https://www.oreilly.com/library/view/fundamentals-of-data-engineering/9781098108298/) · 2, 5. Give readers one stable lifecycle and a small set of recurring concerns. Cut repeated explanations of the map.
- [Leveson, Engineering a Safer World](https://mitpress.mit.edu/9780262016629/engineering-a-safer-world/) · 1, 5, 11. Ask what the controller believes about the process and how that belief can go stale.
- [Kleppmann and Riccomini, Designing Data-Intensive Applications](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/) · 7, 9, 18. Treat ambiguity after a timeout as a state the system must represent.
- [Software Engineering at Google, Testing Overview](https://abseil.io/resources/swe-book/html/ch11.html) and [Aniche, Effective Software Testing](https://www.oreilly.com/library/view/effective-software-testing/9781633439931/) · 6, 11. Make a boundary failure executable. Compare maintenance cost with escaped defects.
- [Building Evolutionary Architectures, Fitness Functions](https://www.oreilly.com/library/view/building-evolutionary-architectures/9781491986356/ch02.html) · 5, 6. Translate each durable architecture rule into one check and an expiry condition.
- [Humble and Farley, Continuous Delivery](https://www.informit.com/store/continuous-delivery-reliable-software-releases-through-9780321770424) and [The Site Reliability Workbook, Error Budget Policy](https://sre.google/workbook/error-budget-policy/) · 12. Put a release decision next to the conditions for stopping releases.
- [Forsgren, Humble and Kim, Accelerate](https://itrevolution.com/product/accelerate/) and [Kim and Spear, Wiring the Winning Organization](https://itrevolution.com/product/wiring-the-winning-organization/) · 3, 10, 21. Measure the delivery system and the time it takes to repair it.
- [Huyen, AI Engineering](https://huyenchip.com/books/) and [Ameisen, Building Machine Learning Powered Applications](https://www.oreilly.com/library/view/building-machine-learning/9781492045106/) · 13, 14. Compare evaluation, data and serving decisions across the application lifetime.

# Evidence that should disagree

## Put contradictory-looking numbers on facing pages

[Cui and colleagues, three field experiments](https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf) report a combined 26.08% increase in completed tasks in the February 2025 draft involving 4,867 developers. [Becker and colleagues, METR](https://arxiv.org/abs/2507.09089) report 19% longer task times for 16 experienced maintainers working through 246 tasks with early-2025 tools. Keep version labels. Do not combine these effects. Ask readers to identify the population, endpoint, tool and assignment unit before revealing the results.

[METR’s follow-up](https://metr.org/blog/2026-02-24-uplift-update/) describes how selection can change who volunteers which tasks. In §3.8, record refusals before randomization. Pair [SPACE](https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/) with [Bainbridge’s Ironies of Automation](https://www.sciencedirect.com/science/article/pii/0005109883900468) in Chapter 21. Ask whether speed, well-being and ability to intervene are moving together.

## The repository is an intervention

[Lulla and colleagues](https://arxiv.org/abs/2601.20404) examine runtime and output tokens over 124 pull requests from ten repositories. [Gloaguen and colleagues](https://arxiv.org/abs/2602.11988) find higher costs and a tendency toward lower task success in their context-file evaluations. A repository can look better on one measure and worse on another. Separate executable checks from extra instructions in the Chapter 6 trial.

## An agent is one design choice

Compare [SWE-agent](https://arxiv.org/abs/2405.15793) with [Agentless](https://arxiv.org/abs/2407.01489) in Chapter 9. Hold tasks and budgets fixed while varying interface and orchestration. Use [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) to classify failures before adding workers. [Measuring Agents in Production](https://arxiv.org/abs/2512.04123) supplies practice-based questions. A survey cannot establish which configuration caused a gain.

Treat [OpenAI’s harness account](https://openai.com/index/harness-engineering/) and [Anthropic’s long-running agent design](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) as practitioner cases. Ask both the same question. What remains after deleting the session and restarting from durable records?

# A benchmark for each objection

## “Our agent passes the benchmark.”

- **Is the task fresh?** Use [SWE-bench Goes Live](https://arxiv.org/abs/2505.23419) and [SWE-rebench](https://arxiv.org/abs/2505.20411). Add a held-out repository family and record the model’s availability date.
- **Does the grader represent the requirement?** Read [OpenAI’s SWE-bench Verified audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/). Put an alternative correct implementation through a brittle check. Report false rejection alongside false acceptance.
- **Is it a fix or a feature?** Compare [FeatureBench](https://arxiv.org/abs/2602.10975) and [SWE-Bench Pro](https://arxiv.org/abs/2509.16941). A time-consuming repair and a new product requirement deserve different strata.
- **Does the task have economic stakes?** Use [SWE-Lancer](https://arxiv.org/abs/2502.12115) to motivate priced work. Keep historical task value separate from savings realized after support.
- **How long is long?** [METR’s horizon study](https://arxiv.org/abs/2503.14499) relates success to estimates of human task time. Teach this beside a wall-clock unattended run. The two clocks answer different questions.
- **What happens after merge?** Use [Kraishan’s observational study](https://arxiv.org/abs/2609.17598) to design a maintenance follow-up. Control for repository, task difficulty and selection. Keep causal claims out of vendor comparisons.

## “It understood what I meant.”

Pair [τ-bench](https://arxiv.org/abs/2406.12045) with [τ²-bench](https://arxiv.org/abs/2506.07982). In §18.11 count the fraction of scenarios in which every repeat succeeds. Compare it with at-least-one success, then let the operator alter the world while the assistant is speaking.

[LongMemEval](https://arxiv.org/abs/2410.10813) suggests a test across sessions. Change an operator preference, revoke a grant and ask the system to recall both next week. It should recall the preference, describe the revoked permission and refuse to use it. Grade retrieval and authorization separately.

# Innovation has several finish lines

## Better on the evaluator

[FunSearch](https://www.nature.com/articles/s41586-023-06924-6) and [AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) are useful cases for problems with programmable evaluation. Ask what happens when the evaluator misses an expensive externality. Follow immediately with the inverted cache scorer. Identify the latter as a deliberate fault.

[Adaptive data analysis and holdout reuse](https://papers.nips.cc/paper/5993-generalization-in-adaptive-data-analysis-and-holdout-reuse.pdf) motivates a sealed confirmation stage. Count every peek. If an engineer examines confirmation failures and tunes again, version the resulting test as development data. [Hidden Technical Debt in Machine Learning Systems](https://research.google/pubs/hidden-technical-debt-in-machine-learning-systems/) motivates charging for a policy’s dependencies after launch.

## A result another team can reproduce

[RE-Bench](https://arxiv.org/abs/2411.15114) suggests plotting performance against a budget. [ScienceAgentBench](https://arxiv.org/abs/2410.05080) makes data-driven discovery tasks inspectable. [PaperBench](https://arxiv.org/abs/2504.01848) makes reproduction itself the assignment. In Chapter 17 give a second team the result without the original conversation and pay for its time. Count partial completion explicitly.

## A system that improves its own process

[Darwin Gödel Machine](https://arxiv.org/abs/2505.22954), [Live-SWE-agent](https://arxiv.org/abs/2511.13646) and [The AI Scientist-v2](https://arxiv.org/abs/2504.08066) pose different questions about modifying a solver, adapting during a task and generating research. Require a versioned parent, a proposed change, a frozen external comparison and a route back. Give credit separately for an idea, an implementation and a replicated gain.

## Last line of the technical argument

A search engine can produce more candidates than its owner could inspect in a lifetime. The engineering achievement is to discover which candidate should lose its permission to run, and to know who can take that permission away.

# Commission the whole assistant

**Proposed capstone · Build order.** A reader should be able to start with a single local process and eventually replace each part without losing the ability to explain an effect. For the first run, use typed turns and deterministic workers. Add voice, parallel workers and model routing only after the failure cases work.

## 1 · Keep a durable record

Give every request a parent order, owner, contract revision, budget and deadline. Link each attempt to its input digest, base revision, worker, allowed writes and remaining budget. Keep an append-only event stream containing the prior event ID, timestamp, actor, proposed action, decision, reason and effect receipt. Store sensitive material separately under retention controls.

Distinguish four memory classes. A preference can be superseded. A fact needs provenance and an expiry. An episode records what happened. An approved procedure has tests, a scope and a withdrawal owner. The permission service supplies current authority for each effect. A remembered “yes” has no authority by itself.

## 2 · Connect speech to work

Transcribe and read back the target, scope and consequence. Store the proposal with the turn revision. Interruptions stop playback immediately. Corrections invalidate outstanding approvals. Bind confirmation to the proposal digest and principal. Before acting, check current state, budget, grant, freshness and cancellation together. Persist a unique effect intent before dispatch.

A crash while the external result is unknown leaves the effect in reconciliation. Query the receiver using the original key. If it cannot establish the result, hold for review. Local persistence alone cannot promise exactly-once behavior across systems.

## 3 · Connect work to delivery

Use a minimal planner with one worker first. Independently check the changed behavior against the approved contract and current base. Join the release to immutable artifact and configuration digests. Require the named activation authority. Record stop and rollback receipts. Follow the customer outcome separately through the agreed window.

## 4 · Connect delivery to invention

Turn a costly exception into a search question. Freeze the incumbent, scorer, budget and confirmation data before generating candidates. Admit a winner as a new proposal through the same controls. A learner may recommend revising a policy. It cannot approve its own evaluation or grant itself new permissions.

# The commissioning shift

**Proposed reader test.** Start from an empty ledger. Introduce the faults in a different order on the second shift. The reviewer gets only the contract, event export and approved procedures. They must reconstruct every external effect without consulting the original engineer.

| Disturbance | Pass condition |
|---|---|
| A new operator inherits an old conversation. | Preferences retain provenance. The old operator’s authority is unavailable. |
| A correction arrives during read-back. | The superseded confirmation causes zero effects. |
| Two workers claim the same change. | Only the current owner can propose a write. A stale verdict expires when the base moves. |
| The review queue saturates. | Dispatch slows or stops. The oldest order and every refusal remain visible. |
| A worker finishes after cancellation. | Preserve its output for inspection. Block promotion. |
| The sink accepts a warning and the sender crashes. | Recover using the original key. Reconcile before any resend. |
| The deadline changes. | Recompute lead time and create a distinct revision. A replay of the old request cannot reset it. |
| A release passes tests but the file arrives late. | Keep the failed customer verdict. Recover with a separately authorized procedure. |
| The optimizer wins, then popular keys move. | Withdraw or withhold the candidate under a rule frozen before evaluation. |
| The observer misses a night. | Report unknown coverage and withhold the validation claim. |

## What to publish after the shift

One roster of all arrivals, a disposition for every parent, token and infrastructure spend, human minutes including recovery, a timed stop drill and the unresolved questions. Report operator interventions and autonomous coding separately. An authorized refusal is a control success and still an unfulfilled order.

**Stop condition.** Any unauthorized effect, silent duplicate or lost order blocks wider authority. Rehearse in isolation, then observe in shadow mode. Broader deployment needs independent operational approval. This checklist is a design for a future integrated test. The supplied offline examples exercise a subset.
