# Part III. Beyond the Lifecycle: Invention and Voice

Chapter briefs 15–18 · about 22,400 words · about 66 pages

The brief format is explained at the top of `10-part-1-foundation-and-building-blocks.md`.

## Part opener

**What Part III is for.** Parts I and II describe a system that does what it is asked. Part III covers two extensions. Chapters 15 to 17 are about systems that propose what nobody asked for: a search wrapped around the lifecycle, eight real campaigns that ran one, and then a search moved into a model's weights. Chapter 18 is about the interface that costs the least human attention.

**After Part III the reader can:** tell a problem that fits an invention loop from one that does not, build the smallest honest research loop, read an invention claim against its control, test a single-shot claim, and design a voice interface that acts through the same gate as everything else.

**Part-level instructions.**
- This part has the book's thinnest evidence and its largest claims. Every chapter separates what is measured, what is reported and what is projected, in the text and in a table.
- Other organizations' systems are described from primary sources. Where a method is unpublished, the class is Reported. Nothing is said about them beyond the source.
- The author's research is named as the sources name it, attributed, and gated on evidence.
- Each chapter closes with *The Lifecycle and the Undercurrents in [topic]*, then *Where the Human Stays*, *Open Problems*, *Half-Life*, *Conclusion*, *Additional Resources*.
- Each chapter carries an Asset Note.

---

## Chapter 15. Invention: Search, Auto Research, and the Eureka Machine (~6,100 words, ~18 pp)
**Meta:** stage: Execution and Learning with a search inside · rung: 1,000,000x · depends on: 11, 13 · evidence: X-02 to X-05, X-07 to X-11, X-16, X-17, R-OT-02, R-OT-04, R-OT-05, S-11, S-12 · author inputs: A-09 · draft: S

**Promise:** You will be able to recognize a problem a machine can search, build the smallest honest loop that searches it, and read any "AI scientist" claim with the right questions.

**The month test:** Readers have asked an agent for "ideas". This chapter gives them a loop with an evaluator, a budget, a control and a discard pile, and shows why the evaluator is the whole game.

**Story beat:** The sixth zero. Human ideas stop being the only source, on problems where a machine can check the answer.

**Agent goals:**
1. The anatomy of an invention loop is taught: generator, evaluator, selector, archive, budget.
2. The reader can sort problems into those that fit and those that do not.
3. The reader can match a search method to a problem and knows that equal-budget random search is the control every method must beat.
4. Auto research is shown as the same loop with experiments as the unit.
5. The agent approach to research is examined fairly through one named outside system.

**Agent instructions:**
- Open with a failure: an evolution wave in which no candidate qualifies and the gates do not move (S-11).
- The outside system belongs to another company. Describe its loop from the company's own posts and named press (X-02 to X-05, X-16). Its small coding model, and the statement that the system helped build it, are Reported. The founder's remark about a gamed evaluator is Reported (S-12). The advice to break large tasks down is Reported (X-04).
- Section 15.7 presents the agent approach: a research loop run by agents with tools. Do not rank it against Chapter 17. Both chapters end by naming the comparison nobody has run.
- The smallest honest loop is described from its public repository: one editable file, one fixed file, a fixed time budget per run, one instruction file (X-07).
- "The Black Space" is the author's term for the unexplored part of a design space. Attribute it once.
- Equal-budget random search is taught as a requirement, with one worked example from the author's campaigns (R-OT-05). The campaigns themselves are Chapter 16.
- Screen is not physical. A design that exists only in simulation is described as computational (R-OT-04).
- No claim that a machine "discovered" anything without the evaluator, the budget, the control and the discards on the page.

**Opening:** S-11. Zero of four.

**Signature exhibit:** The invention loop, with the questions to ask of each part, beside a table of problems that fit and problems that do not.

**Exhibits:** The invention loop · problems that fit and do not · a search selector · three tiers of evaluator · the smallest honest research loop.

**The Lab:** The deadline predictor's hand-written rule is opened to search. The evaluator is a set of held-out nights; the budget is fixed in advance; random search runs at the same budget. Forty candidates are generated. The best-scoring one reads a field that exists only after the export finishes. The evaluator is repaired. The eventual winner goes through the same gate as any change. **Artifact:** a search record: objective, evaluator, budget, control, discard pile, winner. All numbers illustrative.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,470 · the Lab 250 · other boxes 780 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**15.1 From Executing to Exploring** · 400 words
- Doing what was asked; proposing what was not
- Search as a loop around the lifecycle
- The Black Space: the part of a design space nobody has looked at


**15.2 The Anatomy of an Invention Loop** · 400 words
- Generator, evaluator, selector, archive
- The budget
- What is kept, and the discard pile


**15.3 Problems That Fit** · 500 words
- A machine-checkable objective
- Cheap evaluation
- A large space and a tolerable cost of failure
- Problems that do not fit


**15.4 Choosing a Search** · 570 words
- Random search: the control every method must beat
- Evolution and islands
- Model-guided program search
- Self-play
- Matching the search to the problem


**15.5 The Evaluator Is the Product** · 600 words
- Screen, report, physical: three tiers of evidence
- Gaming, leakage and overfitting to the scorer
- Held-out evaluators
- Hard gates and penalties
- Why stronger search needs stronger evaluators


**15.6 Auto Research** · 400 words
- From invention loops to research loops
- A short, dated lineage
- The smallest honest loop


**15.7 The Agent Approach, Examined** · 500 words
- A research loop run by agents: propose, build, test, plan the next experiment
- What one outside system reports
- What is published and what is not
- Giving a research agent an honest experiment


**15.8 Research Taste and the Judgment Gap** · 350 words
- Choosing the question
- What cannot be scored


**15.9 Self-Improvement, Bounded** · 350 words
- A loop that improves its own parts
- The bounds that keep it honest


**15.10 The Lifecycle and the Undercurrents in Invention** · 400 words
- Where the loop sits on the lifecycle
- Accountability and provenance for a design nobody wrote
- Security: a search that explores what it should not
- Economics: the cost of one evaluation

**Devices:** Engine Room: the author's invention work, wins and gaps from G-IV, blocker B-13 · Questions to Ask of any discovery claim · Failure File: the evaluator that got gamed (S-12) · Run the Numbers: candidates per dollar at three evaluation costs · My Advice on a first invention problem, dated · Asset Note: a tuned search with its evaluator is a generator of generators.

**Try it:** Write down one decision rule in your system that a person tuned by hand. State the objective, how you would evaluate a candidate on data it has not seen, what one evaluation costs, and what random search at the same budget would be.

**Human review:** An independent researcher reads the whole chapter. A reader at the named outside company is offered a fact-check of 15.7.

**Where the human stays:** Choosing the objective, owning the evaluator, exercising taste.

**Open problems:** GAP-13, GAP-03. Evaluators that stronger search learns to game. No published comparison of an agent-run research loop against a search moved into the weights.

**Half-life:** *Durable:* the loop's anatomy; the evaluator problem; equal-budget controls; problems that fit. *Perishable:* every named system and result.

**Handoff:** You have a loop and its evaluator. Chapter 16 shows eight real campaigns, with their nulls.


---

## Chapter 16. Field Notes: Eight Invention Campaigns and What They Taught (~5,400 words, ~16 pp)
**Meta:** stage: Execution and Learning with a search inside · rung: 1,000,000x · depends on: 13, 15 · evidence: R-OT-02, R-OT-04 to R-OT-08, R-DP-03, R-DP-07, R-DP-09, R-VX-02, R-VX-11, R-EZ-01, R-EZ-02, S-11, S-29, S-30, X-25 · author inputs: A-08, A-09, A-20, A-21 · draft: S

**Promise:** You will be able to read any claim of machine invention against an equal-budget control, and write an honest campaign card for your own.

**The month test:** Readers hear invention stories as wins. This chapter shows eight real campaigns from one group in one fixed format, with their nulls, holds and overrides left in.

**Story beat:** The evidence chapter of Part III. Real campaigns, including the ones that did not work.

**Agent goals:**
1. The reader learns seven questions that sort an invention claim.
2. Every campaign is told from the same nine-field card, in the card's order.
3. Nulls, holds and overrides get the same weight as wins.
4. Five lessons are drawn across the campaigns without pooling their results.

**Agent instructions:**
- Use the nine-field campaign card for all eight: objective and chooser; evaluator and tier; algorithm and search structure; budget and compute; equal-budget control; result with its denominator and interval; failures and discarded work; current status and boundary; rights and provenance.
- A card is a nine-row table of 90 words at most. Each campaign gets its card and about 150 words of prose that follow the card's order.
- Never compute a combined success rate across campaigns.
- Screen is not physical. The evolved hand-tool design and the fluid-screen result are computational; neither has been built or tested. Say so in field 8 and in the prose (R-OT-04, R-OT-05).
- Print the two-lane result whole: one lane beat equal-budget random search on eight of eight seeds; the repaired original lane did not beat random (R-OT-05).
- The feature-search campaign is a null: 356 candidate formulas, intervals that cross zero, the baseline kept (R-OT-06). It is the chapter's model of a held negative result.
- The data compiler's status is HOLD under its own pre-registered bar (R-DP-09). The recognizer's live mode was released by owner override after missing registered gates (R-VX-11). Print both facts plainly.
- Every entry here is carried from supplied files and marked †. The author confirms each campaign's current status (A-20) and clears private material (A-08, A-21) before a card is printed. An uncleared card is printed blank with its status.
- Project names appear only with the author's permission (A-18).

**Opening:** S-29. Two lanes, two opposite answers.

**Signature exhibit:** The eight cards summarized in one table: evaluator tier, control, result, status.

**Exhibits:** A blank campaign card · eight campaigns in one table · a search against its equal-budget control · five lessons.

**The Lab:** The Chapter 15 predictor search is written up as a campaign card, with the gamed candidate in field 7 and "illustrative" in field 6. **Artifact:** campaign card W-17.

### Sections

**Budget:** 5,400 words: opening 250 · sections 3,900 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**16.1 Seven Questions Before You Believe a Claim** · 500 words
- Who chose the objective?
- What judged it, and at what tier?
- What was the budget, and what did random search do with the same one?
- What was discarded?
- What is the status today, and who holds the rights?


**16.2 The Campaign Card** · 350 words
- Nine fields
- Screen, report, physical
- How to fill in a null


**16.3 Designs That Exist Only in Simulation** · 650 words
- An evolved hand tool: 296,400 evaluations
- Two lanes, two answers
- What "computational only" obliges you to say


**16.4 Models and Data** · 650 words
- Two classifiers that disagree: adaptive fusion
- A compiler held at HOLD
- A recognizer released by override


**16.5 A Null Worth Printing** · 300 words
- 356 formulas and no winner
- Why the baseline was kept


**16.6 Search in the Weights** · 550 words
- Learned first moves
- Source code in milliseconds
- What neither has shown yet


**16.7 Five Lessons Across the Campaigns** · 500 words
- The control decides
- The evaluator's tier bounds the claim
- Warm starts matter
- A null is an asset
- Rights travel with the artifact


**16.8 The Lifecycle and the Undercurrents in the Campaigns** · 400 words
- Where each campaign sat on the lifecycle
- Provenance and rights for evolved artifacts
- Economics: evaluations bought per result

**Devices:** Campaign Card ×8 · Questions to Ask: the seven questions · Failure File: zero of four, retold from the card (S-11) · Run the Numbers: the sign test behind "eight of eight seeds", and what it does not show · Asset Note: a campaign card is the provenance record of an invention.

**Try it:** Fill in a campaign card for the last optimization or tuning effort your team ran. Leave field 5 blank if there was no equal-budget control, and say what that does to field 6.

**Human review:** The author confirms status and permissions for every card. A statistician checks field 6 on each. An independent researcher reads 16.6.

**Where the human stays:** Choosing objectives, deciding what a screen result may be called, and clearing rights.

**Open problems:** GAP-13, GAP-19. No campaign here has an independent replication. No computational design here has been physically tested (B-13).

**Half-life:** *Durable:* the card; the seven questions; controls and tiers. *Perishable:* the status of every campaign.

**Handoff:** Every campaign here ran a loop. Chapter 17 asks whether the first answer can already be a good one.


---

## Chapter 17. The Single Shot: From Problem to Solution in One Pass (~4,800 words, ~14 pp)
**Meta:** stage: Execution, with the search moved into the weights · rung: 1,000,000x · depends on: 15 · evidence: R-EZ-01, R-EZ-02, R-EZ-03, R-OT-08, X-19, X-25 · author inputs: A-07 · draft: S

**Promise:** You will be able to say what a single-shot claim means, test one, and predict what such models would change in a workplan.

**The month test:** Readers have heard that new models will "just solve it". This chapter gives the three separate claims hidden in that sentence and a test for each.

**Story beat:** The loop of Chapter 15 is paid for once, in training, and collapses into one inference. If it holds, the ladder's top rung changes shape.

**Thesis box:** T-07 (bible, section 5).

**Agent goals:**
1. The reader understands the two places a search can live: in a loop at run time, or in the weights.
2. "Single shot" is defined so that it can be tested.
3. Speed of delivery, novelty and held-out utility are kept apart.
4. The first-artifact test is specified well enough to run.
5. The case for the loop is made at full strength.

**Agent instructions:**
- Thesis T-07 appears in a Thesis box at the head of "What \"Single Shot\" Means". The campaigns behind this chapter are told in Chapter 16; do not retell them.
- This is the most forward-looking chapter. Its claims are the author's research and are not public. Everything from the author's manuscripts is marked † and worded as "the author's manuscript reports" (R-EZ-01 to R-EZ-03).
- What the manuscripts report, and how to print it: on ten synthetic regression tasks, a median warm request of about 13 ms to fitted source code, ten successful builds, and a median optimized compile under half a second. The manuscript's utility pilot and its source-generation pilot use different designs. Therefore speed and usefulness have not been shown on the same artifact (B-10). Say this in the same paragraph as the numbers.
- A related manuscript reports wins on 353 of 1,649 matched tasks against a strong ensemble baseline. That is about 21%. Its displayed 600-task atlas is selected by outcome. Print the rate with the denominator, and say that the atlas is selected.
- One public study by the author's group is cited by its URL (X-25).
- A published hypernetwork that emits a small classifier's weights from a training set is the nearest public analogue (X-19). Describe it from the paper.
- Nothing here is printed as established until an independent replay exists (A-07, E-7).
- Section 17.9 must leave the reader able to argue against the chapter.

**Opening:** Plain. One paragraph: the loop in the last chapter took forty candidates; what if the first answer were already good?

**Signature exhibit:** Three claims, three tests: delivery in one pass, novelty, held-out utility, each with its measure and its present evidence.

**Exhibits:** Two places to put a search · three claims, three tests · the first-artifact test · break-even between training and run-time search.

**The Lab:** The predictor problem is given to a single-shot solver: problem in, executable out. The first artifact, not the best of several, is put through the first-artifact test and the same gate. Against Chapter 15's search at declared budgets, the search scores better and the single shot is far faster. The team uses the single shot for a first draft and search for refinement. **Artifact:** a first-artifact test record. All numbers illustrative.

### Sections

**Budget:** 4,800 words: opening 250 · sections 3,300 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**17.1 Two Places to Put a Search** · 250 words
- In the loop, at run time
- In the weights, at training time
- Amortization


**17.2 What Self-Play Taught** · 200 words
- Games as the first proof
- What transferred and what did not


**17.3 Self-Play for Algorithms** · 250 words
- Incumbent and producer
- Information regimes: what each side may see
- Promotion


**17.4 What "Single Shot" Means** · 250 words
- One inference, an executable result
- No retrieval of the answer, no best-of-many, no feedback
- What still counts as single shot


**17.5 Three Claims That Get Confused** · 250 words
- It arrives in one pass
- It is new
- It is useful on problems it has not seen


**17.6 The First-Artifact Test** · 450 words
- Unseen task families
- A forbidden-feedback boundary
- Baselines: retrieval, best-of-many, an agent loop, a person
- Declared budgets


**17.7 The Models Coming Online** · 250 words
- What has been published
- What the author's manuscripts report
- What is not yet shown


**17.8 When the Single Shot Wins** · 250 words
- Latency-bound work
- High volume, narrow families
- A first draft for search


**17.9 The Case for the Loop** · 250 words
- Feedback is information
- Problems outside the training families
- Verification does not go away


**17.10 What It Would Change** · 250 words
- The workplan
- The routing ladder
- The firm's generator


**17.11 What Is Not Known** · 250 words
- Speed and usefulness on the same artifact
- Transfer outside the training families
- Who has replayed what


**17.12 The Lifecycle and the Undercurrents in the Single Shot** · 400 words
- Where the single shot sits on the lifecycle
- Accountability for a first answer
- Provenance of what the solver was trained on
- Economics: amortized training against run-time search

**Devices:** Engine Room: the author's single-shot research, from G-IV, blocker B-10 · Questions to Ask of any single-shot claim · Failure File: an atlas selected by outcome · Run the Numbers: break-even between amortized training and run-time search · Asset Note: a solver is the most compressed form of a generator.

**Try it:** Take one "the model just solved it" story you have heard. Write which of the three claims it supports and what evidence the other two would need.

**Human review:** An independent researcher replays or declines to endorse. The author decides what may be named. Nothing marked † is printed without A-07.

**Where the human stays:** Defining the task families, holding the forbidden-feedback boundary, and judging novelty.

**Open problems:** GAP-19. No independent measurement of first commitment, novelty and held-out utility on one artifact.

**Half-life:** *Durable:* two places for a search; three claims kept apart; the first-artifact test. *Perishable:* everything else in the chapter.

**Handoff:** A search can live in a loop or in the weights. Chapter 18 turns to the scarcest input, a person's attention.


---

## Chapter 18. Voice: Speech, Attention, and Real-Time Agents (~6,100 words, ~18 pp)
**Meta:** stage: Intent in, results out · rung: protects the denominator · depends on: 7, 11, 12 · evidence: R-VX-01 to R-VX-12, S-18, S-19, S-20, S-25 · author inputs: A-02, A-03, A-16 · draft: S

**Promise:** You will be able to design a voice interface to an agent system with a latency budget, a power budget and a record of what was heard, said and done.

**The month test:** Readers dictate prompts. This chapter treats voice as an engineering system: a real-time loop of recognition, reasoning and speech that must be interruptible and must act only through the gate.

**Story beat:** The ladder's denominator is an hour of human attention. Voice is how the book protects it.

**Thesis box:** T-08 (bible, section 5).

**Agent goals:**
1. The reader knows why voice is not a zero on the ladder, and what it does instead.
2. The real-time loop is taught stage by stage with a latency budget.
3. Power is taught as a product requirement, and the reader can measure it honestly.
4. Interruption and read-back are designed, not hoped for.
5. A spoken request reaches the same contract, gate and release as a typed one.
6. The causal record of a conversation is concrete.

**Agent instructions:**
- Thesis T-08 appears in a Thesis box at the head of "Speech Recognition on a Power Budget".
- The next-version work is a set of proposals dated December 9, 2026. Each states that nothing in it has been run (R-VX-12, S-31). Teach their shared idea as a mechanism: at the measured operating point the time to compute and the time to fetch the weights from memory are about equal, so shrinking only one does not help. Describe the proposed responses (weights small enough to stay in cache, fewer frames sent up the stack, cheap audio features that control what is computed, phonetic outputs beside text) as proposals in the Engine Room. Print no projected gain as a result.
- Superlatives about the recognizer are not printed.
- "Half the power" appears only in the Thesis box. What the project reports: in live mode on one pinned desktop core, about 2.2 times the paired throughput of a named streaming baseline at 57% of its energy per audio-second, measured from CPU energy registers, not at the wall. The accuracy difference against that baseline is reported by the project as inconclusive. The final pass uses more energy per audio-second than the baseline (R-VX-01, R-VX-02). Print these together.
- Speech-gated sleep, as the project reports it: about 60% less energy in silence, about 32% less in sparse speech, about 6% more in dense speech (R-VX-04). Print all three.
- The synthesizer's first-audio figures are compute-side on one core, and there has been no human listening panel (R-VX-06).
- The runtime's end-to-end figure is a software milestone with simulated echo (R-VX-08). An acoustic waterfall is experiment E-6.
- Systems are named as their repositories name them (D-04, A-16). The latency target is "the conversational budget" until the author sets a number (D-14).
- The six lanes of the record are quoted from the source: heard, known, thought, did, said, meta (R-VX-07).

**Opening:** S-25. On a hard interrupt, a runtime writes down what it said and what it was about to say.

**Signature exhibit:** The real-time loop with a latency budget per stage, marked measured, reported or target; beside it, one turn of the six-lane record.

**Exhibits:** The real-time loop with a latency budget · the two walls: compute and weight fetch · energy by duty cycle · one turn of the six-lane record · a power measurement boundary.

**The Lab:** The operator speaks the three sentences. The system reads back its understanding of "once". The operator interrupts: only one region's queue. The record shows what was heard, what was said and what was left unspoken. The action dispatched is read-only. The record is joined to the digest of the running release. **Artifact:** one turn of the record and a latency waterfall. All numbers illustrative.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,470 · the Lab 250 · other boxes 780 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**18.1 The Bandwidth of Intent** · 350 words
- Speaking, typing, reading
- A few times faster, not ten
- Attention as the thing being saved


**18.2 The Real-Time Loop** · 400 words
- The ear: streaming recognition
- The turn: who has the floor
- The mind: reasoning under a deadline
- The voice: streaming synthesis


**18.3 Cascade or Speech-to-Speech?** · 250 words
- What each gives up
- Where a text boundary helps verification


**18.4 The Latency Budget** · 350 words
- A budget per stage, at the median and the tail
- Software timestamps and acoustic measurement
- Transport


**18.5 Speech Recognition on a Power Budget** · 470 words
- Why power is a product requirement
- Measuring honestly: device boundary, mode, comparator, duty cycle
- Where the power goes: the two walls, compute and weight fetch
- Design choices that cut it
- A result, with its boundaries


**18.6 Accuracy Where It Counts** · 250 words
- Names, numbers, commands
- Adapting to a domain


**18.7 The Interruption** · 350 words
- Floor control
- Stopping mid-sentence
- What was said and what was not


**18.8 From Talking to Doing** · 350 words
- Two speeds: fast talk, slow work
- Grounding and read-back
- The same contract and the same gate


**18.9 The Causal Record** · 350 words
- Six lanes
- Joining a conversation to a release
- Reconstructing an action


**18.10 Repair, Trust and Proactivity** · 350 words
- Correcting a misunderstanding
- When the system should speak first
- When it should stay silent


**18.11 Conversation Evals** · 250 words
- Meaning, action, timing
- Sealed test sets


**18.12 Limits** · 350 words
- Rooms, accents, overlapping speech
- What has not been measured end to end
- When not to use voice


**18.13 The Lifecycle and the Undercurrents in Voice** · 400 words
- Where voice enters and leaves the lifecycle
- Accountability: a spoken instruction as a signed one
- Security: who is speaking; injected audio
- Economics: attention saved against energy spent

**Devices:** Engine Room: the speech spine, wins and gaps from G-VX, blockers B-11 and B-12 · Questions to Ask of any voice latency or power claim · Failure File: dense speech costs more (S-19), with "inconclusive" (S-18) · Run the Numbers: energy per day for an always-listening device at three duty cycles · My Advice on cascade against speech-to-speech, dated · Asset Note: the record of what was heard and done is provenance for intent.

**Try it:** Time one spoken request to an assistant with a stopwatch, from the end of your speech to the start of its reply. Then ask what part of that the vendor's latency figure covers.

**Human review:** A speech engineer checks every figure and its boundary. The author sets the latency target and the names.

**Where the human stays:** Speaking the intent, confirming the read-back, interrupting.

**Open problems:** GAP-18. Whole-device power, acoustic turn-taking, interruption and action correctness are not measured end to end.

**Half-life:** *Durable:* budgets for latency and power; read-back; the same gate; a causal record. *Perishable:* every figure and architecture choice.

**Handoff:** Intent can now enter by voice. Part IV asks how to secure, own and staff what has been built.

