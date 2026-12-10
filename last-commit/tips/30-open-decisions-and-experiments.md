# The Last Commit: Open Decisions and Experiments

Final edition · December 10, 2026

What only the author can decide, the experiments that would turn the book's theses into findings, and the queue of author inputs. Every decision has a default so that agents can draft the whole book without waiting. A default is not a ruling: the author can change any of them, and the bible is changed first when that happens.

---

## 1. Decisions, with defaults locked for drafting

### 1.1 Decide first

| ID | Decision | Default | Why it matters |
|---|---|---|---|
| **D-26** | The subtitle | *Agentic Engineering from the First Agent to the Autonomous Fleet*. "Six Zeros" names the ladder; "1Mx" stays in talks and in thesis T-10. | Reviews of comparable titles were cynical about large multipliers on a cover. Test the options with real readers before the cover is set. |
| **D-33** | Length | About 400 pages bound: 21 chapters, 124,900 words. | Set by the author's request. The cut and growth rules are in the master outline, section 7. |
| **D-34** | The ten theses | Wording as in the bible, section 5. | They are the author's voice at its boldest. The author should rewrite each "I believe" sentence in their own words. |
| **D-28** | The primary reader | A senior or staff engineer, or platform lead, who already uses coding agents daily and must make them work for a team. | One reader sets tone, prerequisites and what counts as new. |
| **D-01** | What Dynamic IP means | The working definition in the bible, until the author writes a page with two examples (A-06). | Chapter 20 is the most original chapter and cannot be finished without it. |
| **D-35** | Which campaigns may be named | All eight are drafted from their cards with † marks; any uncleared card prints blank. | Three rest on unpublished manuscripts or private data (A-08, A-20, A-21). |
| **D-27** | The route to publication | Outside this package. The three human holds in the runbook keep the book open to an editor's changes whichever route is taken. | A finished manuscript that nobody outside has read is the hardest kind to place. |

### 1.2 Carried, with current defaults

| ID | Decision | Default |
|---|---|---|
| **D-02** | The sixth zero | Invention (Chapters 15 to 17). Voice protects attention. |
| **D-03** | What 1Mx claims | A peak on machine-checkable work, never an average. |
| **D-04** | Names for the voice systems | As their repositories name them: JSR (Isosyll), XSR, ISR. No borrowed fictional names. |
| **D-06** | How much of the author's stack appears | Principle first. Each system in one Engine Room box per chapter at most, with gaps given equal space. Under 5% of the body. |
| **D-07** | How the 97% figure is printed | As a count with its interval and what it leaves out, and as thesis T-04. |
| **D-08** | Stance toward incumbent platforms | Argued from mechanisms as thesis T-05. "Legacy" appears once, attributed to the author, in a dated My Advice. The case for staying is made in full. |
| **D-09** | The reference language profile | One profile with a rubric the reader can rerun. The case for variety gets a full section. |
| **D-11** | License and steward for the canon | Open license, version number, conformance levels; offered to a neutral steward. |
| **D-12** | "Undercurrents" | Kept, as an acknowledged debt to the model book. |
| **D-13** | Role names from the fleet | Only inside Engine Room boxes. The text says owner, controller, workers. |
| **D-14** | The voice latency target | "The conversational budget", with a number the author sets. Earlier outlines gave two different numbers. |
| **D-15** | Expert review | Counsel in three jurisdictions for Chapters 19 and 20; a speech engineer for 18; a statistician for 3, 10, 13, 14 and 16; an independent researcher for 15 to 17; a security engineer for 19; an ML engineer for 4 and 14; a skeptic for the opposing-case sections. |
| **D-16** | Disclose how the book was written | Yes, in the preface and colophon, generated from the chapter records. |
| **D-17** | Voice | First person singular, with dated My Advice boxes. |
| **D-18** | Title | *The Last Commit*. Have a formal title check run before print. |
| **D-19** | Outside systems | From primary sources; "reported" where methods are unpublished; nothing beyond the source. Offer the named lab a fact-check of Chapter 15. |
| **D-20** | Chapter 10's title | "Orchestration: Fleets, Routing, and the 97% Question". The number appears as a question. |
| **D-21** | The Lab | One constructed request, order W-17, through all 21 chapters, with three set pieces. |
| **D-22** | How the author's research is named | As the sources name it, attributed, gated on evidence. |
| **D-23** | The power heading in Chapter 18 | "Speech Recognition on a Power Budget". "Half the power" appears in thesis T-08 only. |
| **D-24** | Model and project names from logs | Not in running text. Dated exhibits only, with permission (A-18). |
| **D-25** | Two chapters for the central claim | Chapter 8 for planning with the strongest model. Chapter 10 for routing and the count. |
| **D-30** | Chapter openings | Plain by default. A sourced scene where one exists. |
| **D-31** | What is published ahead of the book | The lifecycle figure, the scorecard, the Gap Ledger, and Chapters 2, 3 and 10. |

---

## 2. Ten experiments

Each closes a ranked blocker and lets a thesis be restated as a finding. Protocol cards are printed in Appendix C. Results are published when they land, including nulls. Every experiment fixes its cohort, measures and decision rule before it runs.

| ID | Experiment | Thesis | Unlocks | Design in brief | Ch |
|---|---|---|---|---|---|
| **E-1** | The cheapest-tier cohort | T-04 | A-01, A-10; B-01, B-02 | Fix a roster of incoming orders before routing, across task classes, for a stated window. Start every eligible order at the cheapest tier. Record requested and served model, a hard token budget, measured tokens, escalations and declined orders. An independent verifier judges a sample. Follow each change through a 14-day window. Report coverage, first-pass rate with its interval by class, and tokens per validated outcome. | 3, 10 |
| **E-2** | Planner by worker, and fleet against single agent | T-03 | A-12, A-17; B-04 | Freeze unseen parent orders of three kinds. Cross two planner tiers with two worker tiers at matched spend, and add a single-agent arm. Measure the integrated outcome, repair cost and blocking questions asked. | 8, 10 |
| **E-3** | Does the canon predict outcomes? | T-01, T-02 | A-11; B-05 | Matched tasks across repository families at different conformance levels, or the same repositories before and after adoption. Hold model, context, hidden tests and budget fixed. Measure localization, first-pass acceptance and cost. Include a language-count arm. | 4, 6 |
| **E-4** | A canon-tuned coder | T-01, T-06 | A-05; B-09 | Tune one open-weight coder in the 30 to 100 billion class on licensed, deduplicated canonical repositories and accepted trajectories. Run canonical against legacy code by base against tuned model, split by repository family and by time. Amortize training cost into cost per validated outcome. | 4, 14 |
| **E-5** | The forge parity matrix | T-05 | A-04; B-06 | Freeze a consumer workload and a client-version matrix. Generate a table by surface and client version from the capabilities endpoint and a conformance suite. Implement the costliest missing operation. Rehearse migration and restore. | 5, 12 |
| **E-6** | Voice: whole-device power and an acoustic waterfall | T-08 | A-02, A-03; B-11, B-12 | (a) Pin device, mode, comparator, duty cycle and thermal state; measure paired whole-device power over equal elapsed audio with accuracy and latency limits set beforehand. (b) Run the Lab's read-only scenario with hardware loopback, overlapping speech and an interruption after dispatch; report median and tail latency per stage and whether the action was correct. | 18 |
| **E-7** | The first-artifact test | T-07, T-10 | A-07, A-08; B-10, B-13 | Unseen task families and a forbidden-feedback boundary. Compare a single emission with retrieval, best-of-many, an agent loop and a person under declared budgets. Measure delivery, novelty and held-out utility on the same artifact. An independent party replays it. | 16, 17 |
| **E-8** | Compiled data: a sealed confirmation | none | A-15; B-08 | Open a sealed, family-disjoint panel. Compare real data only, matched-byte real rows and compiled samples at matched fit budgets against a utility target set beforehand. | 13 |
| **E-9** | The regeneration drill | T-09 | A-06; B-07 | Choose one shipped capability. Build its asset and rights inventory and lineage graph. Change one interface and withdraw one input grant. A second team regenerates it. Counsel reviews what could and could not lawfully be rebuilt. | 20 |
| **E-10** | One day on an incumbent platform | T-05 | B-06 | For one day of agent-heavy work on an incumbent platform, count rebases, re-run gates, queue time and human review time per merged change. Run the same workload through the reference forge. | 12 |

**Order.** E-1 first: it is cheapest, it serves an anchor chapter, and it is the best story at launch. E-10, E-5 and E-9 next; they are mostly counting and inventory. E-2 and E-3 need the most engineering time. E-4, E-6 and E-7 need hardware or outside reviewers; arrange those now.

**When an experiment returns a null.** Print it. The Thesis box already says what result would overturn the thesis. A book that reports that its own author's hypothesis did not hold will be believed on everything else.

---

## 3. The author queue

What only the author can supply, in order of what each unlocks. The lead maintains the live version in `records/author-queue.md`.

| Input | Unlocks | Form |
|---|---|---|
| A-06 Dynamic IP | Chapter 20 | A page of definition; two or three worked examples |
| A-19 The five mismatches | Chapter 4 | A read and a rewrite of thesis T-01 in the author's words |
| A-14 Scenes and interviews | Chapters 1 and 21; From the Floor boxes | The author's last hand-written commit; ten to fifteen recorded interviews |
| A-20, A-08, A-21 Campaign status and clearances | Chapter 16 | Current status of eight campaigns; what may be named; an ethics check on one data set |
| A-07 Single shot | Chapter 17 | The manuscript, a task manifest, an independent replay, what may be named |
| A-01, A-10 The cohort and cost by tier | Chapters 3, 10 | Experiment E-1 |
| A-17, A-12 Planning and the fleet | Chapters 8, 10 | Experiment E-2 |
| A-11 Canon and entropy | Chapter 6 | Experiment E-3 |
| A-05 The tuned coder | Chapter 14 | Experiment E-4 |
| A-04 Forge parity | Chapters 5, 12 | Experiments E-5 and E-10 |
| A-02, A-03 Voice | Chapter 18 | Experiment E-6; the latency target |
| A-09 The evolved design | Chapters 15, 16 | Its present status; whether anything has been built |
| A-15 The data compiler's role | Chapter 13 | Intended uses inside the fleet; experiment E-8 |
| A-13 Fleet scale | Chapter 10 | Tokens per day, lanes, hosts, cost |
| A-16, A-18 Names and permissions | Throughout | What may be printed |

---

## 4. The first thirty days

| Who | What |
|---|---|
| Author | Decide D-26, D-34 and D-35. Write the page on Dynamic IP (A-06). Read and rewrite the five mismatches (A-19). Commission E-1 and E-10. Name the interviewees. |
| Agents | Wave 0, then Wave 1: Chapters 2 and 10, complete with figures and records. |
| Author | Read both anchor chapters. Change the bible if the voice or the handling of evidence is wrong. |
| Agents | Wave 2. |

Risks and their safeguards are in `06-pitfalls-and-safeguards.md`.
