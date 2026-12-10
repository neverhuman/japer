# Part I. Foundation and Building Blocks

Chapter briefs 1–5 · about 29,800 words · about 88 pages

## How to read a brief

Every chapter brief has the same fields in the same order. An agent drafting a chapter needs the brief, the bible, the style guide, the format specification and the ledger entries the brief names. Nothing else.

| Field | What it holds |
|---|---|
| **Heading** | Chapter number and title; the word ceiling and page target |
| **Meta** | Lifecycle stage; ladder rung; chapters it depends on; ledger entries it may draw on; author inputs that gate stronger claims; drafting tier (S strongest model, C cheapest capable) |
| **Promise** | The one sentence the chapter must keep. It becomes the chapter's second paragraph. |
| **The month test** | What the chapter gives a reader who has already used a coding agent daily for a month. A section that cannot pass this test is cut. |
| **Story beat** | What the chapter does for the book's arc |
| **Thesis box** | Where present, the author's bold claim for this chapter, printed as thesis, evidence today and test (bible, section 5) |
| **Agent goals** | What success looks like |
| **Agent instructions** | Chapter-specific rules on top of the runbook, including exactly how each sensitive claim is worded |
| **Opening** | A sourced scene where one exists; otherwise plain. Never an invented scene. |
| **Signature exhibit** | The one figure or table the chapter is remembered for |
| **Exhibits** | The planned figures and tables. The planner may add; it may not drop the signature exhibit. |
| **The Lab** | What happens to order W-17 in this chapter, and the artifact earned |
| **Sections** | A budget line, then numbered sections with a word budget each and subsections as bullets, in order. Section numbers are for planning and records; printed headings carry no numbers. |
| **Devices** | The boxes this chapter uses |
| **Try it** | The exercise. It takes under an hour with what the reader already has. |
| **Human review** | Who must read the draft |
| **Where the human stays / Open problems / Half-life** | The content of the closers that differ by chapter |
| **Handoff** | The last sentence's job: what the next chapter picks up |

## Part opener

**What Part I is for.** Teams run coding agents every day and cannot say what the practice is, how to measure it, why it fails, or what good looks like. Part I gives a definition, a lifecycle, a way to count, a diagnosis, and a set of principles.

**After Part I the reader can:** define agentic engineering, place any piece of work on the lifecycle, count a whole job, name their own rung, explain why a capable model still fails in a real repository, and judge an architecture and a technology choice.

**Part-level instructions.**
- Part I teaches no tool. Every term defined here is used unchanged for the rest of the book.
- Chapter 2 is written first. It freezes the vocabulary and the lifecycle figure.
- Chapters 2, 3 and 4 hold the book's three original ideas: the lifecycle, the count and the diagnosis. They get the strongest model and the most review.
- The Lab begins in Chapter 1. Its contract is frozen at the end of Chapter 2.
- Part I chapters open plainly and end with a Conclusion and Additional Resources. The lifecycle figure first appears in Chapter 2.

---

## Chapter 1. The Last Commit: Agentic Engineering Described (~5,400 words, ~16 pp)
**Meta:** stage: all · rung: baseline · depends on: none (write late) · evidence: R-JK-15, X-06, X-01, M-04, M-05 · author inputs: A-14 · draft: S

**Promise:** You will be able to define the discipline in one sentence, place yourself in it, and state the strongest case against it.

**The month test:** A daily agent user has habits. This chapter gives them a definition, a boundary and the counter-arguments they have not had to answer.

**Story beat:** The moment nobody noticed. The book opens small and personal, shows two honest clocks disagreeing about success, then widens to a field.

**Agent goals:**
1. The reader can repeat the definitions of the last commit, agentic engineering and the agentic engineer.
2. "Last" reads as a graduation, and "commit" keeps its second meaning: a person still commits the organization to what the software does.
3. A skeptical senior engineer feels their objections were stated better than they would have stated them.
4. The Lab's opening is in the reader's head: a green dashboard and a late file.

**Agent instructions:**
- Open with the author's own last hand-written commit (A-14). Do not invent it. If it is not yet supplied, open plainly on what the chapter covers.
- Use the bible's definitions verbatim.
- Introduce the Lab exactly as the bible gives it and label it as constructed. Do not resolve "once" here.
- Keep the history short and dated.
- Section 1.8 uses the strongest evidence against the book's position, including weaker results on judgment-heavy work (X-06). No rebuttal in the same paragraph.
- No multiplier claims here. Point to Chapter 3.

**Opening:** S-14 (author's last commit), or plain.

**Signature exhibit:** "What ended / What did not" beside the one-sentence definition.

**Exhibits:** Timeline from autocomplete to fleets · "What ended / what did not" · taxonomy of practices · skills that appreciate and depreciate · the two clocks.

**The Lab:** At 05:58 the export job turns green. At 06:07 the file reaches the customer. The contract said 06:00. The operator says three sentences: "Tell me which exports will miss their deadline. Warn me once. Leave the queue alone." **Artifact:** the annotated request with three testable obligations: a prediction, a notification, a limit on authority.

### Sections

**Budget:** 5,400 words: opening 250 · sections 4,290 · the Lab 250 · other boxes 260 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**1.1 The Last Commit** · 550 words
- The last change typed by hand, and why nobody noticed
- What ended and what did not: commits multiply, authorship moves
- The second meaning: who commits the organization
- A graduation, not an obituary


**1.2 Two Honest Clocks** · 550 words
- A green job and a late file
- Three sentences, three obligations
- Why a script written in an afternoon is not the test
- The order that runs through this book


**1.3 What Is Agentic Engineering?** · 540 words
- Agentic engineering defined
- Agent = model + harness
- The agentic engineering lifecycle, in one paragraph
- A taxonomy: autocomplete, assisted coding, vibe coding, agentic engineering, AI engineering
- What it is not


**1.4 Evolution of the Engineer** · 450 words
- Every abstraction was called the end of programming
- From autocomplete to agents to fleets
- What is new: the tool acts, observes and closes its own loop


**1.5 When Generation Becomes Cheap** · 550 words
- Validation becomes the constraint
- Rejection as the scarce resource
- From technical debt to evidence debt
- Verifiable work versus judgment work


**1.6 Agentic Engineering Skills and Activities** · 600 words
- Maturity and the engineer (forward to Chapter 3)
- Skills that appreciate: specification, decomposition, verification, systems thinking, taste
- Skills that depreciate
- Business responsibilities; technical responsibilities
- A continuum of roles: operators who run the machine, toolmakers who build it


**1.7 Agentic Engineers Inside an Organization** · 450 words
- Internal-facing (platform, harness, forge) and external-facing (product)
- Working with product, security, legal and ML teams
- Agentic engineers and business leadership: what to promise and what to refuse


**1.8 The Case Against, Taken Seriously** · 600 words
- Productivity evidence that cuts both ways
- Deskilling and comprehension debt
- The early-career pipeline
- Hype cycles and survivor stories
- Why this book still argues for going forward, and under what conditions

**Devices:** Questions to Ask: "Is your team practicing agentic engineering or using agents?" · Failure File: a claimed productivity gain that did not survive measurement (sourced, or omitted).

**Try it:** Write the last change you made by hand and why typing it was faster. Then write the three obligations hidden in one request you received this week.

**Human review:** The author confirms every first-person statement. A known skeptic reads 1.8 and says whether it is their case.

**Where the human stays:** Deciding what is worth building, and answering for what ships.

**Open problems:** No shared measure of leverage (GAP-17). Productivity studies conflict.

**Half-life:** *Durable:* the definitions; the shift from generation to validation. *Perishable:* tool names and the timeline's detail.

**Handoff:** You have a definition and its strongest objections. Chapter 2 draws the map the rest of the book uses.


---

## Chapter 2. The Agentic Engineering Lifecycle (~6,100 words, ~18 pp)
**Meta:** stage: all six · rung: all · depends on: bible §4 · evidence: R-JK-13, R-AD-03, R-AD-09, R-JY-02, R-JY-07 · author inputs: none · draft: S · **anchor chapter**

**Promise:** You will be able to take any piece of agent work, at any scale, and say which stage is failing.

**The month test:** Practitioners debug agents by changing the prompt or the model. This chapter gives them a map that locates the failure before they touch either.

**Story beat:** The big idea of the book, drawn once. By the end the Lab's contract is frozen.

**Agent goals:**
1. The lifecycle figure is introduced once, completely, with its return paths, and never redefined.
2. Each stage gets a question, a product a person can inspect, and a failure signature.
3. Each undercurrent gets one standing question.
4. The reader sees the same stages inside three independently built systems.
5. Every later chapter is located on the figure.

**Agent instructions:**
- This chapter fixes vocabulary. Write it first.
- For each stage use the same four subsections in the same order.
- The figure must show failure and repetition: a failed check returns to execution; an impossible objective returns to intent; an escaped defect reopens an earlier decision.
- Section 2.10 presents three systems' own words exactly (R-JK-13; R-AD-03; R-JY-02). Do not claim they were designed together.
- The Lab box ends with the product owner's decision on "once". Copy the tuple from the bible. No later chapter reopens it.

**Opening:** One failed task read three ways: blamed on the model, then the prompt, then located at a stage (S-02 in brief; Chapter 9 tells it in full).

**Signature exhibit:** The lifecycle figure with its six undercurrents and return paths. It heads every later chapter with one stage highlighted.

**Exhibits:** The lifecycle with its substrate, undercurrents and return paths (the master figure) · stage table: question, product, failure · six places to keep a lesson · two timelines joined by a digest · one lifecycle in three vocabularies.

**The Lab:** W-17 is walked once around the lifecycle on paper. At Intent, "once" has at least four meanings. The product owner fixes one. **Artifact:** contract W-17: outcomes, constraints, non-goals, delegated authority, and "once" as the tuple of export attempt, deadline revision and subscribed recipient.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,990 · the Lab 250 · other boxes 260 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**2.1 What Is the Agentic Engineering Lifecycle?** · 650 words
- The software lifecycle versus the agentic engineering lifecycle
- One lifecycle at every scale: a tool call, a work order, a project, a company
- Guides and sensors: steering before the action, checking after it
- Return paths: where failed work goes
- Reading a failure as a stage failure


**2.2 Intent** · 500 words
- The question; what it produces; how it fails
- Outcomes, constraints, non-goals, delegated authority
- A contract is intent plus a check


**2.3 Planning** · 500 words
- The question; what it produces; how it fails
- From one contract to many work orders; one writer per path
- Why this stage sets the cost of all the others


**2.4 Execution** · 400 words
- The question; what it produces; how it fails
- Context, action, stopping


**2.5 Verification** · 500 words
- The question; what it produces; how it fails
- Oracles, evidence, receipts
- Why the doer cannot be the judge


**2.6 Integration** · 500 words
- The question; what it produces; how it fails
- Admission, gate, merge, release, deploy
- The observation window and the way back


**2.7 Learning** · 500 words
- The question; what it produces; how it fails
- Six places a system can keep a lesson: memory, skills, the harness, the canon, the weights, the solver
- Compounding, and how it fails


**2.8 Major Undercurrents Across the Lifecycle** · 640 words
- Accountability
- Security
- Provenance
- Observability
- Economics: attention, time, tokens, compute, energy
- Entropy


**2.9 Two Timelines** · 400 words
- Building a service and using it
- The running release as the join


**2.10 One Lifecycle, Three Vocabularies** · 400 words
- A standard's loop; a harness's loop; a forge's stations
- What the agreement suggests

**Devices:** Questions to Ask per stage, collected on one page · Failure File: a stage misdiagnosis.

**Try it:** Take the last agent task that failed on your team. Write one line per stage saying what that stage produced. Circle the first stage whose product was missing.

**Human review:** The author freezes the stage names, the undercurrents and the Lab's contract. Nothing downstream is drafted until this is signed.

**Where the human stays:** At both ends. People state intent and people admit the result.

**Open problems:** The weakest joints today are planning (GAP-01) and evidence quality (GAP-02).

**Half-life:** *Durable:* six stages, six undercurrents. *Perishable:* the examples.

**Handoff:** You can locate a failure. Chapter 3 gives you the ruler: how to count what agents finish.


---

## Chapter 3. Autonomy and Leverage: Counting the Whole Job (~6,100 words, ~18 pp)
**Meta:** stage: all · rung: all · depends on: 2 · evidence: X-06, R-JY-07, R-AD-12, R-AD-07, R-AD-18, R-JY-04, M-06 · author inputs: A-01 · draft: S

**Promise:** You will be able to count a whole job, measure your own leverage, name your rung, and identify the one bottleneck between you and the next tenfold gain.

**The month test:** Everyone has a number for how much faster agents made them. Almost nobody can state its numerator, denominator and baseline. This chapter makes that the reader's first reflex.

**Story beat:** The ambition gets its arithmetic before a reviewer asks for it.

**Thesis box:** T-10 (bible, section 5).

**Agent goals:**
1. Leverage is defined so it can be measured, and the wrong numerators are retired.
2. The reader can write what "100%" would mean for one class of their own work, with its five companions.
3. Each rung of the ladder is understood as a different bottleneck.
4. The million-fold figure is stated as a peak with its conditions.
5. The Gap Ledger is opened and the reader knows how to use it.
6. A skeptic finishes the chapter trusting the author more.

**Agent instructions:**
- Thesis T-10 appears in a Thesis box at the head of "Six Zeros: The Leverage Ladder". The bound itself is arithmetic: if a fraction h of each unit of work needs a person, leverage cannot exceed 1/h.
- State on the first page that the ladder's exponents are a model, not a measurement. Label every rung as evidence or projection in the table itself.
- Do the arithmetic in the text: 1/*h*; 500 person-years.
- Apply the multiplier rule to every multiplier. Do not multiply overlapping gains.
- A validated outcome is the forge's successful change (R-JY-07).
- The fleet figure appears only as the scoped sentence from the ledger, section 9. Chapter 10 owns it.
- The published hype in this field is a reason for care: a competing preface that turned "10x" into "100x" drew cynical reviews (M-06). Keep the tone arithmetic, not promotional.
- Section 3.9 explains why a book prints its gaps (S-06).

**Opening:** S-06, or plain.

**Signature exhibit:** The ladder table: zero, unlock, bottleneck removed, what the human still validates, evidence or projection.

**Exhibits:** The ladder table · the validation stack · leverage against the human fraction h · the autonomy scorecard · five companions of a completion claim.

**The Lab:** The team defines what 100% would mean for "export-tooling orders like W-17" and fills in an autonomy scorecard. Most cells read unknown. **Artifact:** the intake-to-operation autonomy scorecard.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,860 · the Lab 250 · other boxes 390 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**3.1 Measuring Leverage** · 700 words
- Leverage defined: validated outcomes per hour of human attention
- Why lines of code, pull requests and tokens are the wrong numerators
- The multiplier rule
- Peak versus average
- The arithmetic of a million


**3.2 Count the Whole Job** · 760 words
- From intake to operation
- A declared class of work and a declared window
- What counts as a human intervention
- The observation window
- Five companions of any 100% claim: coverage, declined orders, excluded risk classes, operating labor, later failures
- Leaf throughput versus whole orders


**3.3 Amdahl's Law for Attention** · 500 words
- The human-serial fraction
- The span of supervision
- Coordination as a tax on every rung


**3.4 Six Zeros: The Leverage Ladder** · 500 words
- Craft; assistance; delegation; parallelism; self-verification; self-improvement; invention
- One bottleneck per zero
- Why voice protects the denominator and is not a zero


**3.5 Moving Up the Validation Stack** · 500 words
- From characters to diffs to task results
- To plans and merges; to checks; to evaluators
- Objectives and taste


**3.6 Where the Ladder Breaks** · 500 words
- Work that will not parallelize; work with no oracle; regulated work
- Where six zeros are real today
- Evidence and projection, rung by rung


**3.7 Maturity: Diagnosing Your Rung** · 500 words
- Assisting, delegating, manufacturing, compounding
- Why skipping a rung fails
- The worksheet


**3.8 The Road to 100%** · 500 words
- The Gap Ledger and the ranked blockers
- How a gap closes: evidence, not announcement
- Why print what does not work


**3.9 Other Maps and How They Relate** · 400 words
- Autonomy levels; delivery metrics
- Why this book ladders by bottleneck

**Devices:** Run the Numbers: one team's leverage computed three ways · Questions to Ask: "Which rung are you on?" · Failure File: a skipped rung.

**Try it:** Fill in the autonomy scorecard for one class of your work over the last 30 days. Count the cells you had to mark unknown.

**Human review:** The author confirms that 1Mx is a peak and invention is the sixth zero (D-02, D-03). A statistician checks every multiplier against the rule.

**Where the human stays:** One level higher at every rung.

**Open problems:** The whole Gap Ledger. The fifth and sixth zeros lack published measurements.

**Half-life:** *Durable:* leverage per attention-hour; counting the whole job; one bottleneck per zero. *Perishable:* where the frontier sits.

**Handoff:** You can count. Chapter 4 asks why capable models still fail inside real repositories.


---

## Chapter 4. Trained on the Wrong Thing: Why Models, Code, and Platforms Resist Autonomy (~6,100 words, ~18 pp)
**Meta:** stage: all · rung: all · depends on: 2, 3 · evidence: X-06, R-AD-06, R-AD-08, R-AD-09, R-AD-19, R-JK-09, S-02, X-02, X-04 · author inputs: A-19 · draft: S

**Promise:** You will be able to explain why a capable model still fails inside a real repository, predict how a given tier will fail before you run it, and name the three places where the failure can be fixed.

**The month test:** Readers blame the model or the prompt. This chapter gives them a structural diagnosis they can test, and a failure-mode table to predict from.

**Story beat:** The book's diagnosis. One cause, three remedies. The next ten chapters are the remedies.

**Thesis box:** T-01 (bible, section 5).

**Agent goals:**
1. A systems engineer gets just enough about models: what the training signal rewards, why capability is a distribution, what a tier is.
2. Each of the five mismatches is stated as a mechanism, a symptom the reader can observe, and a result that would show it is wrong.
3. The three remedies are mapped to the chapters that teach them.
4. The opposing case, that scale will make all of this unnecessary, is made at full strength.
5. Failure modes are taught as classes, each with a countermeasure in the harness.

**Agent instructions:**
- This is the author's thesis T-01. It appears in a Thesis box at the head of section 4.3 and is argued from mechanism. The evidence is thin; say so in the box.
- Do not state how any named lab trains its models beyond what that lab has published. "Trained on" refers to the public record: very large corpora of human-written code and text, followed by post-training whose details are mostly unpublished. Anything else is Reported or omitted.
- Each mismatch gets the same four parts in the same order: the mismatch, the symptom in a repository, the remedy, the test.
- Section 4.6 gives the case that general methods and scale win and that canon and harness work gets deleted. No rebuttal in that section. Chapter 14 returns to it under "building to delete".
- Explain a time-horizon measure before printing any number from one (X-06).
- Model names, prices and context sizes appear only in dated boxes. Price ratios appear only as a dated exhibit with the source's caveat (R-AD-19).
- S-02 is told in full in Chapter 9. Here it gets two sentences.
- The author reviews the five mismatches before drafting (A-19).

**Opening:** Plain. Two sentences of S-02 may come first: a run that exited zero and left the stub in place.

**Signature exhibit:** The five mismatches on one page: what the model learned from, what engineering needs, the symptom, the remedy and its chapter.

**Exhibits:** Five mismatches on one page · training signal against engineering outcome · model failure-mode table · one diagnosis, three remedies · tier map.

**The Lab:** The team writes down how each model tier is likely to fail on each of W-17's three obligations, then seals the predictions. **Artifact:** the sealed failure-prediction matrix.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,600 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**4.1 Just Enough About Models** · 650 words
- What a coding model is rewarded for during training
- Capability is a distribution: horizons, reliability, jagged frontiers
- Tiers: frontier, mid, small, your own
- What a model cannot supply: intent, context, memory, accountability


**4.2 How Models Fail in a Repository** · 750 words
- False confidence and premature "done"
- Context rot
- Gaming the check
- Injected instructions
- Drift between versions


**4.3 Five Mismatches** · 1,100 words
- Wrong distribution: every language and habit at once
- Wrong unit: snapshots of code, not verified changes
- Wrong label: plausible, not accepted
- Wrong habitat: repositories and platforms shaped for people
- Wrong economics: broad and costly where narrow and reliable would do


**4.4 One Diagnosis, Three Remedies** · 650 words
- Reshape the code: the canon (Chapter 6)
- Rebuild the platform: the forge (Chapter 12)
- Retrain the model: evals, traces and a specialist (Chapters 13 and 14)
- Why the order is code first


**4.5 What a Harness Can and Cannot Fix** · 450 words
- A countermeasure for each failure mode
- Where harness work stops paying


**4.6 The Case That Scale Solves It** · 550 words
- General methods and compute have won before
- What better models have already made unnecessary
- What would make this chapter obsolete


**4.7 Reading Capability Claims** · 450 words
- What a benchmark measures
- Your own work as the benchmark that counts

**Devices:** Thesis box T-01 · Questions to Ask of any model before giving it work · Failure File: exit zero, stub intact (S-02, two sentences) · Run the Numbers: reliability compounding over a twenty-step task · My Advice on the default tier, dated.

**Try it:** Take three failed agent tasks from your team. Assign each to one of the five mismatches, or to none. If most fit none, write down what this chapter is missing.

**Human review:** An ML engineer checks 4.1 and 4.2. The author approves the wording of the five mismatches. A skeptic reads 4.6 and says whether it is their case.

**Where the human stays:** Deciding which remedy to fund first.

**Open problems:** GAP-10, GAP-11. No controlled result yet shows that any of the three remedies raises agent success (B-05, B-09).

**Half-life:** *Durable:* failure modes as classes; capability as a distribution; fix the habitat as well as the model. *Perishable:* every statement about what current models can do.

**Handoff:** You have a diagnosis and three remedies. Chapter 5 turns them into principles and choices.


---

## Chapter 5. Designing Good Agentic Architecture (~6,100 words, ~18 pp)
**Meta:** stage: all · rung: all · depends on: 2, 3, 4 · evidence: bible sections 4.5 and 6; R-AD-01, R-JK-13, R-JY-01, R-JY-02, R-JY-05, R-JY-13, R-VX-07, X-23, M-07, M-08 · author inputs: A-04 · draft: C

**Promise:** You will be able to review an agentic architecture against twelve principles, and choose models, tools and platforms by asking what makes wrong code cheapest to reject.

**The month test:** Readers have opinions about tools. Few have a test for an architecture that survives a change of tool, or a way to tell a durable choice from a perishable one.

**Story beat:** Principles before parts, then one question for every choice.

**Agent goals:**
1. Each principle is one sentence, one paragraph of reasoning and one violation smell.
2. The reader can sketch seven architectures and say when each fits.
3. One question organizes every technology choice.
4. The reference stack appears once, as one example, with its missing pieces marked.

**Agent instructions:**
- One paragraph per principle, about 120 words: the principle, why it holds, and its violation smell. The wording of the twelve principles is in the bible and does not change.
- The form of section 5.2 is an acknowledged debt to the model book's architecture chapter. The principles are this book's own.
- Each contested choice ends with a My Advice box: first person, dated, after the alternative's best case.
- Platform choice here is a checklist of what to demand. Chapter 12 is the deep treatment. Incumbent platforms are described only by what their own documentation says (X-23). No parity statement about any forge without a matrix (A-04).
- Section 5.7 gives each reference system one paragraph with its status as in the bible, section 6. No selling.
- Two other books cover harness engineering and enterprise adoption (M-07, M-08). Name them as further reading. Do not criticize them.

**Opening:** Plain. An architecture review in which every component worked and the system did not may come first if the author supplies it (`[SCENE]`).

**Signature exhibit:** Twelve principles on one page, each with its violation smell.

**Exhibits:** Twelve principles with violation smells · control plane and data plane · seven architecture types · durable versus perishable by layer · the reference stack with its gaps.

**The Lab:** W-17's proposed design fails two principles: the doer and the judge share a test file, and the queue credential is broader than read-only. The team then makes three choices: a language for the service, where the predictor runs, and a notification sink. Two sinks are rejected because they can neither deduplicate nor reconcile an uncertain delivery. **Artifact:** the twelve-principle review sheet and a decision record with review horizons.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,600 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**5.1 What Is Agentic Architecture?** · 350 words
- Decisions that are expensive to change
- Deterministic scaffolds around probabilistic engines
- "Good" agentic architecture defined


**5.2 Principles of Good Agentic Architecture** · 1,500 words
- Principle 1: Autonomy follows verification
- Principle 2: Make intent executable
- Principle 3: Decompose until the cheapest capable model can pass the check
- Principle 4: Treat context as a budget
- Principle 5: Constrain the action space
- Principle 6: Design for blast radius
- Principle 7: Separate the doer from the judge
- Principle 8: One accountable human per change
- Principle 9: Reduce variety
- Principle 10: Trace everything
- Principle 11: Fix the harness, not the output
- Principle 12: Price every loop


**5.3 Major Architecture Concepts** · 550 words
- Inner loops and outer loops
- Control plane and data plane for agents
- Trust boundaries and blast radius
- The system of record for evidence
- Reversible and irreversible decisions
- Brownfield versus greenfield


**5.4 Types of Agentic Architecture** · 500 words
- The pair and the background worker
- Planner, workers, judge
- The single-controller fleet
- The software factory, lights on and lights off
- The search loop and the voice-fronted system


**5.5 Choosing Technologies: The One Question** · 400 words
- Which choice makes wrong code cheapest to reject?
- Durable versus perishable, and re-evaluation horizons
- Build versus buy
- Cost: total, opportunity, per validated outcome


**5.6 Choosing Models and Platforms** · 400 words
- A portfolio by tier: hosted, open-weight, your own
- What to demand of any forge
- Compatibility as a matrix
- Open standards and lock-in


**5.7 A Reference Stack, with Its Gaps** · 300 words
- A standard, a harness, a forge, a data compiler, a speech spine
- What each owns, and what none does yet


**5.8 Who's Involved with Designing an Agentic Architecture?** · 200 words
- The agentic engineer and the platform lead
- Security, product and operations
- The accountable owner of each one-way-door decision


**5.9 Undercurrents and Their Impact on Architecture and Technology Choice** · 400 words
- Accountability: who signs a choice that is expensive to reverse
- Security: what a vendor or tool can reach
- Provenance: license and terms for models, tools and data
- Observability: whether you can trace through the tool
- Economics: total cost, and the cost of leaving
- Entropy: every new tool is variety an agent must resolve

**Devices:** Questions to Ask: a twelve-question review · Failure File: a principle violated in production · Engine Room: the reference stack on one page, from the G-registers · My Advice on durable versus perishable, and on platforms, both dated · Run the Numbers: the opportunity cost of a framework migration.

**Try it:** Run the twelve-question review on one agent system you operate and record the first principle it breaks. Then list each layer of your stack, mark it durable or perishable, and write the date you will next re-evaluate it.

**Human review:** The author confirms the wording of the twelve principles and signs each My Advice with its date.

**Where the human stays:** Every one-way-door decision.

**Open problems:** No single open reference implementation covers all six stages. No neutral benchmark exists for whole harnesses. Parity between forges is asserted more often than tabulated.

**Half-life:** *Durable:* the principles, the concepts, the one question. *Perishable:* the tooling behind each architecture type, every My Advice verdict, every price and model name.

**Handoff:** You can judge an architecture. Part II builds one, starting beneath the lifecycle with the codebase.

