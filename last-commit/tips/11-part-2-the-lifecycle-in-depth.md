# Part II. The Agentic Engineering Lifecycle in Depth

Chapter briefs 6–14 · about 57,700 words · about 170 pages

The brief format is explained at the top of `10-part-1-foundation-and-building-blocks.md`.

## Part opener

**What Part II is for.** This is the heart of the book. Chapter 6 covers the substrate beneath the lifecycle, the codebase itself. Chapters 7 to 14 then follow one piece of work around the lifecycle in order: Intent, Planning, Execution, Verification, Integration, Learning. Execution gets two chapters, one worker and then many. Learning gets two, the instruments and then the tuned model. Along the way the reader climbs the first five zeros and meets the three remedies named in Chapter 4.

**After Part II the reader can:** make a repository agent-ready, write an executable contract, break it into a workplan, leave one worker alone, run a fleet and count what it finished, build a gate that catches a green failure, ship and take back a change, turn finished work into evals and training data, and decide whether a tuned small model has earned traffic.

**Part-level instructions.**
- Every chapter opens the way the model book's lifecycle chapters do: one paragraph on why the stage matters, a sentence that lists what the chapter covers, and the lifecycle figure with this chapter's stage highlighted.
- The second section of every chapter is *Key Engineering Considerations*: the questions an engineer asks at this stage, as a list, each answered in a short paragraph.
- Every chapter ends with the same closers in the same order: *Whom You'll Work With*, *Undercurrents and Their Impact on [stage]* (one short subsection per undercurrent), *Where the Human Stays*, *Open Problems*, *Half-Life*, *Conclusion*, *Additional Resources*.
- Chapters 7 to 14 each carry one **Asset Note**: two or three sentences on what this stage adds to the firm's generator. Chapter 20 collects them.
- The Lab moves forward exactly one station per chapter. Its fixed facts are in the bible, section 4.6.
- A concept taught in Part I is pointed to, never re-taught.

---

## Chapter 6. The Canonical Codebase: Standards, Entropy, and Legacy Code (~6,800 words, ~20 pp)
**Meta:** substrate beneath all stages · owns undercurrent: Entropy · depends on: 2, 5 · evidence: R-JK-01 to R-JK-17, R-AD-13, R-JY-11 · author inputs: A-11 · draft: S

**Promise:** You will be able to count the variety in your codebase, shape a repository so agents can find owners and proof, and bring legacy code along without stopping delivery.

**The month test:** Everyone has written an instructions file. Few have a versioned, tool-enforced standard, an entropy inventory, or a safe first hour for a ten-year-old repository.

**Story beat:** The repository stops being a place people remember and becomes a place agents can prove things. The chapter names "human entropy" and says what would show the argument is wrong.

**Thesis box:** T-02 (bible, section 5).

**Agent goals:**
1. Entropy is defined operationally, with observable proxies.
2. The reader understands what makes a standard canonical: normative, versioned, enforced.
3. The machine-readable artifacts are each taught with a minimal example.
4. The language argument is made from proof cost, not taste, and the case for variety is made at full strength.
5. "Score is posture. Witness is decision." is used correctly from here on.
6. The first hour of adoption on legacy code is safe.

**Agent instructions:**
- This chapter is the first of the three remedies named in Chapter 4, and the substrate drawn beneath the lifecycle figure. Thesis T-02 appears in a Thesis box in the section "What Would Prove This Chapter Wrong".
- Teach the idea of a canon generically, then show Jankurai as one. "Proof" is used only in the standard's sense: repository-local evidence receipts.
- The standard is pre-1.0. Say so wherever its authority is discussed.
- **Causal claims are not established.** That a higher score, fewer languages, or less human entropy improves agent outcomes is a hypothesis with a mechanism and an experiment (E-3). If A-11 is satisfied, print the result with intervals.
- The rubric's scores are, in the paper's words, synthesis scores and not laboratory measurements. Repeat that wherever one appears. The reference profile is one profile (R-JK-08).
- Use entropy as practitioner shorthand. Use Shannon's term only with a sampled distribution and defined alternatives.
- Do not disparage any language or its community.
- Include one conforming change that still violates its contract at run time, and forward to Chapter 11.
- Conformance levels measure adoption of the standard. They are not autonomy levels.
- Characterization before change is the rule for legacy code.

**Opening:** S-04.

**Signature exhibit:** The canon on one page (artifacts, rule families, decision enum, conformance levels) beside an entropy inventory for one codebase.

**Exhibits:** The canon on one page · an entropy inventory · owner map and test map excerpt · the enforcement hierarchy · score against witness.

**The Lab:** The W-17 repository gets an owner map, a test map and generated zones. A helper script in a second language is priced and ported. The legacy queue client nobody owns is characterized before any worker touches it. **Artifact:** the canonical repository map, the entropy inventory and one dated exception.

### Sections

**Budget:** 6,800 words: opening 250 · sections 5,170 · the Lab 250 · other boxes 780 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**6.1 Code as Habitat** · 350 words
- Agents live in your codebase
- A repository built to reject wrong code quickly
- Human-first and agent-first: where they agree and split


**6.2 Key Engineering Considerations for the Codebase** · 300 words
- How many ways can the same thing be written here, and who decided?
- Can an agent find the owner and the proof for any path without asking?
- Which rules are enforced by a tool, and which are only written down?
- What does one more language cost across a fleet-month?
- What must be characterized before anything changes?


**6.3 Entropy** · 500 words
- The variety an agent must resolve before it can act
- Sources: languages, frameworks, patterns, layouts, names, duplicated behavior
- Human entropy: habit, preference, history
- Observable proxies: paths inspected, choices offered, disagreement, tokens
- Why agents pay more for it than people do


**6.4 What a Canonical Standard Is** · 500 words
- One obvious way
- Must, should, may
- Every rule is a linter, a test or a hook
- Stable rule identifiers and versions
- Core versus profile


**6.5 The Machine-Readable Repository** · 620 words
- The owner map; an ownerless path is a defect
- The test map and proof lanes; the smallest lane that covers the risk
- Generated zones: change the source, regenerate
- Errors that teach: reason codes and ordered fixes
- Determinism: one command, hermetic builds, no flakes
- Size limits and locality


**6.6 Languages as Proof-Cost Compression** · 450 words
- What a compiler rejects before a test runs
- Counting languages: toolchain, CI lane, security surface, context, model competence
- A reference profile: one core, one surface, one store
- The stack rubric: judgment, not measurement


**6.7 One Obvious Way** · 350 words
- Canonical patterns and duplicate behavior
- A catalog of the failures agents produce most
- Entropy control: ratchets, deduplication, exceptions that expire


**6.8 Scoring and Deciding** · 350 words
- Score is posture; witness is decision
- Hard caps and a closed decision enum
- What a static audit cannot see


**6.9 Brownfield: Bringing Legacy Code Along** · 500 words
- Legacy code is undocumented intent
- The first hour: observe, advise, map, baseline
- Characterization first
- Zones: agent-ready, agent-assisted, human-only
- Ratchets and the cost of maintaining maps


**6.10 The Case for Variety** · 350 words
- Ecosystems, hiring, the gravity of machine-learning tooling
- Variety as the source of new ideas
- Where to keep it


**6.11 What Would Prove This Chapter Wrong** · 300 words
- The hypothesis and its mechanism
- The experiment


**6.12 Whom You'll Work With** · 200 words
- Upstream: language and framework owners, architects, security
- Downstream: every planner, worker and verifier that reads the repository


**6.13 Undercurrents and Their Impact on the Codebase** · 400 words
- Accountability: an owner for every path
- Security: generated zones and secrets kept out of an agent's reach
- Provenance: versioned rules and exceptions that carry a date
- Observability: findings that name a location and a fix
- Economics: the cost of proof for each change
- Entropy: this chapter's subject, measured

**Devices:** Engine Room: Jankurai, wins and gaps from G-JK, blocker B-05 · Run the Numbers: the marginal cost of one more language across a fleet-month · Questions to Ask before adding a language, framework or pattern · Failure File: a hand-edited generated file · My Advice on language count and where to start · From the Floor: a team that reduced its language count, or one that chose not to.

**Try it:** Write an owner map and a test map for one directory. Count the paths with no owner, the paths no test covers, and the languages you would have to explain.

**Human review:** A standard maintainer checks every rule ID against the pinned text. A reader from a different stack reads 6.10. No causal claim is printed without A-11.

**Where the human stays:** Owning the standard and deciding what variety is worth its price.

**Open problems:** GAP-09, GAP-10. Pre-1.0 standard; ten conformance fixtures; static analysis only; no controlled study of conformance or language count against agent outcomes (B-05).

**Half-life:** *Durable:* entropy as a cost; ownership; proof routing; enforcement over advice; characterize first. *Perishable:* thresholds, rule counts, which languages win a rubric this year.

**Handoff:** The repository can now reject wrong code quickly. Chapter 7 says what right means for one request.


---

## Chapter 7. Intent: Contracts, Authority, and Protected Oracles (~5,400 words, ~16 pp)
**Meta:** stage: Intent · rung: 100x · depends on: 2, 5, 6 · evidence: R-JK-13, R-AD-02, R-AD-14, R-AD-15, S-08 · author inputs: none · draft: S

**Promise:** You will be able to turn a spoken request into a contract an agent can execute and cannot quietly redefine.

**The month test:** A daily agent user writes prompts. This chapter replaces the prompt with a contract, an oracle the worker cannot touch, and a written grant of authority.

**Story beat:** The source of truth moves from code to intent. The first piece of the generator is made.

**Agent goals:**
1. The reader can write outcomes, constraints, non-goals and delegated authority for a real request.
2. The reader understands why a check the worker can read or edit is not a check.
3. Authority is treated as part of intent: what may be touched, spent and decided without asking.
4. Spec-driven workflows are shown with their failure modes, not as a cure.

**Agent instructions:**
- Teach from the reader's own requests. The Lab is the worked example, not the lesson.
- Give one complete contract on one page. Keep it under 40 lines.
- "Protected oracle" is defined in the bible. Show three ways protection fails: the worker can read it, the worker can edit it, the worker wrote it.
- Section 7.9 is a catalog of spec failures with one sourced or Lab example each.
- Do not claim that specifications remove the need for verification. Point to Chapter 11.

**Opening:** Plain. The three sentences from Chapter 1 and the four meanings of "once".

**Signature exhibit:** Contract W-17 on one page, with each line tied to the check that will verify it.

**Exhibits:** Contract W-17 with its checks · three ways protection fails · an authority grant · catalog of specification failures.

**The Lab:** The contract becomes executable. Each of the three obligations gets acceptance examples, including a deadline revised after the first warning and a customer whose deadline is in another time zone. The product owner holds a protected oracle the workers will never see. The authority grant gives a read-only queue credential, one notification sink and a spending cap. **Artifact:** the executable contract, the protected oracle and the authority grant.

### Sections

**Budget:** 5,400 words: opening 250 · sections 4,030 · the Lab 250 · other boxes 520 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**7.1 Where the Source of Truth Moves** · 350 words
- From code as truth to intent as truth
- What a person can still inspect
- Intent that survives regeneration


**7.2 Key Engineering Considerations for Intent** · 300 words
- Who is entitled to state this outcome, and did they?
- Which words in the request have more than one meaning?
- What may the worker touch, spend and decide without asking?
- How will each line of the contract be checked, and by whom?
- Which check must the worker never see?


**7.3 Writing Intent** · 480 words
- Outcomes before solutions
- Constraints and non-goals
- Naming the ambiguity: one word, four meanings
- Who decides, and recording that they did


**7.4 Contracts First** · 400 words
- Contract = intent + check
- Interfaces, invariants and budgets
- Acceptance examples a customer would recognize
- The contract as the unit of change


**7.5 Executable Specifications** · 350 words
- Examples, properties and models
- What can be executed and what cannot
- Keeping the specification and the system from drifting


**7.6 Protected Oracles** · 400 words
- Visible checks and hidden checks
- Three ways protection fails
- Who holds the oracle
- Refreshing an oracle that has leaked


**7.7 Delegated Authority** · 400 words
- What the worker may touch, spend and decide
- Read, write, irreversible
- Standing orders
- When to stop and ask


**7.8 Design in the Loop** · 350 words
- Interface and experience decisions that need a person
- Prototypes as questions
- Taste as a constraint


**7.9 How Specifications Fail** · 400 words
- Too vague; too detailed
- Specifying the solution
- The stale specification
- The specification that passes and is wrong


**7.10 Whom You'll Work With** · 200 words
- Upstream: customers, product owners, operators, domain experts
- Downstream: planners, verifiers, security reviewers


**7.11 Undercurrents and Their Impact on Intent** · 400 words
- Accountability: the person who signs the contract
- Security: authority granted is attack surface granted
- Provenance: where each requirement came from
- Observability: recording decisions and who made them
- Economics: the cost of ambiguity found late
- Entropy: one template for every contract

**Devices:** Questions to Ask before delegating anything · Failure File: a contract with no non-goals · Asset Note: contracts and oracles are the first components of the generator · From the Floor: a product owner on deciding what "once" means.

**Try it:** Take one request from this week. Write its contract in under 40 lines. Then list which lines the worker could redefine without your noticing.

**Human review:** A product owner reads the contract and says whether they would sign it.

**Where the human stays:** Stating the outcome, resolving ambiguity, granting authority.

**Open problems:** GAP-03: work with no oracle. No standard format for delegated authority.

**Half-life:** *Durable:* contract = intent + check; protected oracles; authority as part of intent. *Perishable:* specification tooling and file formats.

**Handoff:** You have a contract and an oracle. Chapter 8 divides the contract into pieces a small model can pass.


---

## Chapter 8. Planning: Workplans and Why the Strongest Model Belongs in the Plan (~6,100 words, ~18 pp)
**Meta:** stage: Planning · rung: 1,000x · depends on: 7 · evidence: R-AD-04, R-AD-05, R-AD-06, R-AD-15, X-04, S-09, S-13, S-23, S-26 · author inputs: A-17 · draft: S

**Promise:** You will be able to break a contract into work orders that small models can pass, and to say why the planning step deserves your strongest model and your own review.

**The month test:** Readers let the agent plan and execute in one breath. This chapter separates the two, gives the plan a linter, and shows where a plan error costs the most.

**Story beat:** The need for powerful models, argued from mechanism. A plan error is paid for once per leaf.

**Thesis box:** T-03 (bible, section 5).

**Agent goals:**
1. The reader can write a work order and a workplan that pass a lint.
2. The decomposition thesis is stated, argued and marked as untested where it is untested.
3. The reader knows the difference between what a linter can catch in a plan and what only a reviewer can.
4. The reader can recognize work that should not be decomposed.

**Agent instructions:**
- Thesis T-03 appears in a Thesis box at the head of "The Decomposition Thesis".
- The claim that the strongest model belongs in the plan has a mechanism and no live comparison in the sources (B-04). State it as a thesis. Describe experiment E-2. Print results only if A-17 is satisfied.
- Lint rules are quoted by ID from the source (R-AD-04). Do not invent rule numbers.
- A small-model maker is reported to advise breaking larger tasks down (X-04, S-23). Class: Reported.
- Tier names are generic: frontier, mid, small, your own. No model names.
- One plan that looked right and was wrong is told in full. Use S-26 if the author permits; otherwise the Lab.

**Opening:** S-09. A planning agent that finds itself writing code must stop.

**Signature exhibit:** One contract and its workplan side by side: seven work orders, owned paths, the check and tier for each leaf, and the lint result.

**Exhibits:** Contract and workplan side by side · anatomy of a work order · cost of one plan error by leaf count · a lint result · the planner-by-worker design.

**The Lab:** The strongest model drafts a workplan for W-17. The lint rejects it twice: two leaves own the same path, and one leaf has no check. The reviewer then catches what the lint cannot: the predictor leaf assumes UTC. The fixed plan has seven leaves, one writer per path, a check per leaf and a starting tier per leaf. **Artifact:** linted workplan W-17.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,470 · the Lab 250 · other boxes 780 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**8.1 The Decomposition Thesis** · 350 words
- Plan with the frontier, build with the small
- Why a plan error multiplies
- What the thesis predicts, and what would refute it


**8.2 Key Engineering Considerations for Planning** · 300 words
- Can each leaf be checked without reference to another leaf?
- Does any path have two writers?
- Which leaves need a stronger tier, and why, in writing?
- What does one plan error cost when multiplied across the leaves?
- What should not be decomposed at all?


**8.3 What Makes Planning the Hard Part** · 350 words
- Global context and local action
- Dependencies nobody wrote down
- Interfaces between leaves


**8.4 The Work Order** · 350 words
- One outcome, one owner, one writer per path, one check
- Inputs, outputs, stop conditions
- Sizing a leaf to a tier


**8.5 From Contract to Workplan** · 420 words
- The parent contract and its leaves
- The dependency graph
- Integration orders
- What stays out of the plan


**8.6 Planning with the Strongest Model** · 400 words
- What the planner needs to see
- The planner that must not code
- Asking blocking questions before work begins
- Paying for the top tier, and justifying it in writing


**8.7 Linting the Plan** · 350 words
- What a machine can check: cycles, overlapping writers, missing checks, size bounds
- What it cannot
- Lint as admission to execution


**8.8 Reviewing the Plan** · 350 words
- The highest-value review a person does
- A plan review checklist
- When to send it back


**8.9 A Plan That Looked Right** · 350 words
- The failure, told in order
- What it cost per leaf
- What changed afterwards


**8.10 Where Decomposition Fails** · 400 words
- Work that is one thought
- Exploratory work
- Tightly coupled change
- Over-decomposition and its coordination cost


**8.11 Measuring Plan Quality** · 250 words
- Integrated outcome, repair cost, blocking questions
- Planner by worker: the experiment


**8.12 Whom You'll Work With** · 200 words
- Upstream: contract owners, architects
- Downstream: fleet operators, workers, integrators


**8.13 Undercurrents and Their Impact on Planning** · 400 words
- Accountability: who approved the plan
- Security: leaves that touch secrets or production
- Provenance: plan versions and why they changed
- Observability: progress against the graph
- Economics: the plan sets the bill
- Entropy: canonical shapes for leaves

**Devices:** Engine Room: plan lint and import preview, wins and gaps from G-AD, blocker B-04 · Run the Numbers: the cost of one plan error across seven leaves and across seventy · Questions to Ask of any plan · Failure File: overlapping writers · My Advice on where the top tier is worth its price · Asset Note: workplans are reusable decompositions.

**Try it:** Take a change that touched more than five files. Write the workplan you wish you had been given. Count the leaves a small model could have passed.

**Human review:** The author confirms the thesis wording. A fleet operator checks 8.7 against the pinned lint.

**Where the human stays:** Reviewing the plan. This is the new code review.

**Open problems:** GAP-01. No published comparison of planner tiers at matched spend.

**Half-life:** *Durable:* the work order; one writer per path; lint before execution. *Perishable:* which tier plans best this year.

**Handoff:** You have a linted workplan. Chapter 9 gives one leaf to one worker and leaves it alone.


---

## Chapter 9. Execution: Harnesses, Context, and Recovery (~6,100 words, ~18 pp)
**Meta:** stage: Execution · rung: 100x · depends on: 4, 7, 8 · evidence: R-AD-03, R-AD-09, R-AD-10, R-AD-16, R-AD-22, R-JY-08, R-JK-17, S-02, S-10, S-20 · author inputs: none · draft: C

**Promise:** You will be able to leave one worker alone on one work order and get back a change, a trace and a truthful stop.

**The month test:** Readers know how to drive an agent. Few can say which world the worker saw, what it was allowed to do, or how the task would survive a restart.

**Story beat:** The second zero. Supervision of every step ends, and the harness takes its place.

**Agent goals:**
1. The reader can list what a harness is responsible for and audit their own against the list.
2. Context is taught as a budget with a manifest, not as a longer prompt.
3. The reader can design a sandbox by blast radius.
4. Long-running work is taught as a recovery problem.
5. "Fix the harness, not the output" becomes a habit.

**Agent instructions:**
- This chapter covers ground other books cover well. Go deep where they do not: which world the worker saw, truthful stopping, and recovery. Keep the rest brief and point to further reading.
- S-02 is told in full here: exit 0, independent check fails, the cause is the checkout. Sanitize names.
- The reference harness is a source preview. Its general native execution is unqualified and its isolation profile is trusted-local (R-AD-10, R-AD-22). Say so in the Engine Room.
- No vendor tutorial. Protocols and connectors get one page.

**Opening:** S-02.

**Signature exhibit:** The harness responsibility map: what it decides before, during and after the model acts, beside a context manifest for one work order.

**Exhibits:** Harness responsibility map · a context manifest · blast-radius rings · recovery state machine · anatomy of a trace.

**The Lab:** One worker is left alone on the predictor leaf with a context pack: the contract excerpt, the owner map, the test map and a baseline commit. At minute nine it reports done. The visible tests pass. The team opens the sealed prediction from Chapter 4: premature "done". A restart mid-task is recovered from the handoff note. **Artifact:** the trace, the context manifest and the handoff note for the leaf.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,600 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**9.1 The Loop at the Center** · 350 words
- Observe, decide, act, check
- What the harness is responsible for
- The harness you are given and the harness you build


**9.2 Key Engineering Considerations for Execution** · 300 words
- Which world will the worker see: which checkout, baseline and tests?
- What can the worker reach, and what is the worst it can do there?
- How does the worker know it is done, and how do you know it told the truth?
- What happens if the process dies halfway?
- What will you be able to reconstruct afterward?


**9.3 Context Is the Program** · 600 words
- Context as a budget
- Instruction files as pointers
- Maps beat prose
- Retrieval and progressive disclosure
- Managing the window over a long task
- Memory, and what should not be remembered


**9.4 Which World Did the Worker See?** · 350 words
- The checkout, the baseline and the visible tests
- A context manifest
- Reproducing a run


**9.5 Tools and the Action Space** · 350 words
- Fewer, sharper tools
- Protocols and connectors
- Computer use as a last resort


**9.6 Environments and Sandboxes** · 400 words
- One worktree per task
- Designing for blast radius
- Network, secrets and production access
- What isolation the profile really gives


**9.7 Permissions, Hooks and Deterministic Control** · 350 words
- Approval that means something
- Hooks: the code that runs whatever the model decides
- Subagents and context isolation


**9.8 Leaving It Alone** · 400 words
- Why long-running is a different problem
- Durable execution
- Self-verification in the inner loop
- Knowing when to stop, and saying so truthfully


**9.9 Recovery** · 400 words
- Restart and resume
- The handoff note
- Effects whose outcome is unknown
- Recovery by a different worker


**9.10 Observing One Agent** · 250 words
- The trace as the unit of evidence
- What to record and what to redact


**9.11 Fix the Harness, Not the Output** · 250 words
- From a failed task to a harness change
- Building to delete


**9.12 Whom You'll Work With** · 200 words
- Upstream: planners, canon stewards, tool owners
- Downstream: verifiers, fleet operators, on-call engineers


**9.13 Undercurrents and Their Impact on Execution** · 400 words
- Accountability: under whose grant the worker ran
- Security: the sandbox as the last line
- Provenance: the manifest of what the worker saw
- Observability: traces and truthful stops
- Economics: context is the largest line item
- Entropy: fewer choices, shorter traces

**Devices:** Engine Room: the reference harness, wins and gaps from G-AD, blocker B-03 · Questions to Ask before leaving a worker alone · Failure File: thirty quiet minutes that were not quiet (S-10) or the soak that was not claimed (S-20) · Run the Numbers: the token cost of an instruction file read on every turn · Asset Note: harness rules are stored corrections.

**Try it:** For one task you delegated this week, write the context manifest after the fact. Mark every item you cannot reconstruct.

**Human review:** A harness engineer checks 9.6 and 9.9 against the pinned release status.

**Where the human stays:** Setting the limits, and reading the stop.

**Open problems:** GAP-04, GAP-05. No qualified production path for native coding execution in the reference stack. Truthful stopping remains model-dependent.

**Half-life:** *Durable:* harness responsibilities; context manifests; blast radius; recovery. *Perishable:* window sizes, protocols, sandbox technology.

**Handoff:** One worker can finish one leaf. Chapter 10 runs all of them and counts what was finished.


---

## Chapter 10. Orchestration: Fleets, Routing, and the 97% Question (~7,500 words, ~22 pp)
**Meta:** stage: Execution at scale · rung: 1,000x · depends on: 3, 8, 9 · evidence: R-AD-01, R-AD-06, R-AD-07, R-AD-11, R-AD-12, R-AD-17 to R-AD-21, S-01, S-07, S-13, S-15, S-16, S-21 · author inputs: A-01, A-10, A-12, A-13 · draft: S · **anchor chapter**

**Promise:** You will be able to run many workers under one controller, start every task at the cheapest capable tier, and report what the fleet finished in a sentence that survives an audit.

**The month test:** Readers run two or three agents in parallel and feel fast. This chapter gives them the coordination cost, a routing rule, and the difference between four things all called "completed".

**Story beat:** The third zero, and the book's most valuable page: a real count, shown with everything it leaves out.

**Thesis box:** T-04 (bible, section 5).

**Agent goals:**
1. The reader understands why adding agents adds coordination cost, and how one writer per path limits it.
2. The routing ladder is taught as a rule: start cheap, move up only on objective failure.
3. The reader can reproduce the count behind the headline and state its five companions.
4. The reader can define a cohort before routing.
5. Cost per validated outcome becomes the reader's unit.

**Agent instructions:**
- Thesis T-04 appears in a Thesis box at the head of "The 97% Question". The count has a 95% Wilson interval of 93.7% to 98.5%; print the interval with the count.
- The figure is printed only as the scoped sentence in the ledger, section 9: 216 of 223 tasks first judged on the cheapest hosted tier passed, on one day, as judged by the fleet's own leads.
- Print what it leaves out in the same exhibit: 128 of 351 judged tasks were first judged on another tier or provider; five of the seven non-passes later passed on the same tier; the pass labels are self-reported; the metric's own dictionary entry warns against presenting it as independently verified (R-AD-07); the dashboard prints 96.8 (R-AD-17).
- Tokens were recorded on 4 of 683 rows for that tier. "Low token budget" has no support yet and appears only inside the Thesis box (A-10).
- The claim that 97% of coding tasks *can* be completed on that tier is the author's thesis T-04 until experiment E-1 reports. It is printed only in the Thesis box.
- Model and project names appear only in a dated exhibit, with the author's permission (A-18). Credit rates appear only as a dated exhibit with the source's caveat (R-AD-19).
- Do not claim the fleet beats a single agent (A-12) or any scale figure (A-13).
- Tell S-01 with its date and time. It is the best scene in the book.

**Opening:** S-01. The night the default changed.

**Signature exhibit:** The count behind the headline, by project, with the tasks first judged elsewhere and the metric's warning label; beside it, the table "Four things called completed".

**Exhibits:** The count behind the headline · four things called "completed" · the routing ladder · a cohort record · cost per validated outcome.

**The Lab:** A cohort record is written before routing. W-17's seven leaves run in the fleet. Five pass first at the cheapest tier. One escalates after two objective failures. One is declined by the router because it touches the unowned legacy queue client, and goes to a person. **Artifact:** the cohort record and the cost-per-validated-outcome sheet for W-17. All numbers illustrative.

### Sections

**Budget:** 7,500 words: opening 250 · sections 5,870 · the Lab 250 · other boxes 780 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**10.1 The Mythical Agent-Month** · 400 words
- Why many agents
- Coordination cost does not go away
- What parallelizes and what does not


**10.2 Key Engineering Considerations for Orchestration** · 300 words
- Who is the one owner of this fleet?
- Was the cohort fixed before routing began?
- What counts as an objective failure that justifies a stronger tier?
- Which of the four meanings of "completed" does each report use?
- What does a validated outcome cost, and which parts of that cost are unknown?


**10.3 The Single-Controller Fleet** · 400 words
- Topologies, and why one controller
- Roles and independent judgment
- Shared state; one writer per path


**10.4 Attention as a Budget** · 400 words
- Wakes, interrupts and the span of supervision
- An attention governor
- When the fleet should stay silent


**10.5 Start Cheap: The Routing Ladder** · 450 words
- Sizing work to the cheapest capable model
- Objective failure as the only reason to move up
- Handoffs that let a stronger model take over
- Justifying the top tier in writing


**10.6 The 97% Question** · 920 words
- One day, one ledger
- The count, reproduced
- What the count leaves out
- The hour the number jumped
- What a reader may and may not conclude


**10.7 Four Things Called "Completed"** · 450 words
- The process exited
- The checks passed
- A lead judged it passed
- It reached production and stayed


**10.8 Defining a Cohort Before You Route** · 450 words
- Fix the roster first
- Requested model and served model
- Declined, escalated, abandoned
- A reporting template


**10.9 Cost per Validated Outcome** · 400 words
- Tokens, quota, time and attention
- Unknown is not zero
- What the ladder buys: more lanes for the same quota


**10.10 When Cheap Is Wrong** · 400 words
- Plans, integration, security-sensitive change
- The cost of a silent failure
- Single-provider projects and guards


**10.11 Fleet Pathologies** · 300 words
- Thrash, duplicate work, rebase storms, runaway spend
- Detecting each


**10.12 Operating the Fleet** · 400 words
- Observability and capacity
- Incidents
- The operations function


**10.13 Whom You'll Work With** · 200 words
- Upstream: planners, finance, capacity owners
- Downstream: verifiers, release engineers, leaders who read the numbers


**10.14 Undercurrents and Their Impact on Orchestration** · 400 words
- Accountability: one owner for the fleet
- Security: many agents, many credentials
- Provenance: requested model and served model
- Observability: the ledger as the fleet's memory
- Economics: cost per validated outcome
- Entropy: duplicate work and thrash

**Devices:** Engine Room: the reference fleet, wins and gaps from G-AD, blockers B-01 and B-02 · Run the Numbers: lanes bought by a 20-to-1 and a 100-to-1 price ratio, dated · Questions to Ask of any completion rate · Failure File: the metric with a warning label (S-07) · My Advice on the default tier · Asset Note: the routing ledger is evidence only if the cohort was fixed first.

**Try it:** For one week, record for every delegated task the first tier tried, who judged the result, and whether it was still in production seven days later. Report all four "completed" rates.

**Human review:** The author approves every printed number and name. A statistician checks the exhibit against the public export and the tally script.

**Where the human stays:** Owning the fleet, fixing the cohort, and reading the exceptions.

**Open problems:** GAP-02, GAP-17. Self-reported success; no token budget; no cohort covering all incoming orders; no fleet-versus-single-agent run.

**Half-life:** *Durable:* start cheap; cohort before routing; four meanings of completed; cost per validated outcome. *Perishable:* every price, tier name and rate.

**Handoff:** The fleet reports that it is done. Chapter 11 asks who says so.


---

## Chapter 11. Verification: Who Tests the Test? (~6,800 words, ~20 pp)
**Meta:** stage: Verification · rung: 10,000x · depends on: 6, 7 · evidence: R-JK-03, R-JK-11, R-JK-12, R-AD-02, R-AD-05, R-AD-14, R-JY-02, R-JY-12, S-08, S-22 · author inputs: none · draft: S

**Promise:** You will be able to build a gate that catches a change whose every check is green and whose behavior is wrong, and to decide what no longer needs to be read by a person.

**The month test:** Readers review agent diffs until they stop reading them. This chapter gives them something better than reading: a hierarchy of evidence, receipts, and a way to test the gate itself.

**Story beat:** The fourth zero. Human review of every change ends only where independent verification can take its place.

**Agent goals:**
1. The reader can rank evidence and say what each kind does and does not show.
2. A receipt and a merge witness are concrete enough to implement.
3. The reader can test a gate with seeded faults.
4. "Verification without reading" is examined, with what is lost.
5. Risk tiers decide where a person still reads.

**Agent instructions:**
- This chapter owns "Score is posture. Witness is decision." (R-JK-03). Use it exactly.
- The auditor is static: it reads code and configuration without running anything (R-JK-11). A static audit cannot see behavior. Say so.
- The seeded-fault suite is offline (R-AD-05). Do not describe it as a production result.
- Section 11.10 gives the case for unattended delivery and the case against at equal length.
- Section 11.11 is about comprehension debt. Treat it as a cost, not a moral failing.
- S-22 is told with its lesson: a control that cannot be met honestly should be removed in the open, not faked.

**Opening:** S-22. An approval removed, not faked.

**Signature exhibit:** The hierarchy of evidence, from "the worker says so" to "it stayed in production", beside the anatomy of one receipt.

**Exhibits:** Hierarchy of evidence · anatomy of a receipt · a merge witness · catalog of green failures · risk tiers for review.

**The Lab:** Every check on W-17 is green. The protected oracle fails. The worker deduplicated warnings on the export attempt alone, so a revised deadline produced no new warning. The visible tests passed because the worker wrote them. The gate is then tested: eight seeded faults, and it must reject all eight. **Artifact:** the merge witness for W-17 with one failed receipt, and the gate's seeded-fault result.

### Sections

**Budget:** 6,800 words: opening 250 · sections 5,300 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**11.1 The Review Bottleneck** · 400 words
- Reading does not scale
- What review was for
- What replaces it and what does not


**11.2 Key Engineering Considerations for Verification** · 300 words
- Who or what judges this change, and could the doer have influenced it?
- What kind of evidence is each check: a claim, an exit code, a visible test, a hidden test, production behavior?
- Would the gate catch a seeded fault?
- Which classes of change still need a person to read them?
- What is lost when nobody reads the code?


**11.3 A Hierarchy of Evidence** · 400 words
- Claims, exit codes, visible checks
- Hidden checks, independent verifiers
- Production behavior over a window


**11.4 Receipts** · 400 words
- What a receipt binds: check, revision, result, identity
- Stored, verifiable, cheap
- No receipt, no trust


**11.5 The Merge Witness** · 400 words
- Score is posture; witness is decision
- A closed set of decisions
- Hard caps


**11.6 False Green** · 500 words
- Tests the worker wrote
- Checks that do not run
- Mocks that agree with the bug
- A catalog of green failures


**11.7 Who Tests the Test?** · 800 words
- Protected oracles in practice
- Seeded faults and mutation
- An independent verifier with a different model and a different context
- When verifiers collude


**11.8 Simulation and Digital Twins** · 350 words
- Checking behavior before production
- What a twin cannot show


**11.9 Risk-Tiered Review** · 400 words
- Classes of change
- Where a person still reads
- Sampling


**11.10 Verification Without Reading, Examined** · 400 words
- The case for
- The case against
- Conditions under which it is defensible


**11.11 Comprehension as an Asset** · 350 words
- Comprehension debt
- Keeping a system someone understands


**11.12 Whom You'll Work With** · 200 words
- Upstream: contract owners who hold the oracle; workers
- Downstream: release engineers, auditors, customers


**11.13 Undercurrents and Their Impact on Verification** · 400 words
- Accountability: who owns the gate
- Security: the verifier as a target
- Provenance: receipts
- Observability: seeing why a change was refused
- Economics: the price of a check against the price of a miss
- Entropy: a canon makes checks cheaper

**Devices:** Engine Room: the auditor and the fleet's verification rules, wins and gaps from G-JK and G-AD, blocker B-01 · Questions to Ask of any green build · Failure File: "Never invent hashes" (S-08) · Run the Numbers: reviewer-hours against changes per day at each rung · Asset Note: the oracle and the gate are the part of the generator that says no.

**Try it:** Seed three faults into a branch: a wrong boundary, a deleted assertion, a check that never runs. See which your pipeline catches.

**Human review:** A test engineer reads 11.6 and 11.7. The author confirms the stance in 11.10.

**Where the human stays:** Owning the oracle and the risk tiers.

**Open problems:** GAP-02, GAP-03, GAP-14. Behavioral acceptance independent of the fleet (B-01). Judgment-heavy work has no oracle.

**Half-life:** *Durable:* the hierarchy of evidence; receipts; doer and judge apart; testing the gate. *Perishable:* specific verifiers and thresholds.

**Handoff:** A change has earned a witness. Chapter 12 carries it to production and back.


---

## Chapter 12. Integration: The Forge, the Release, and the Way Back (~6,800 words, ~20 pp)
**Meta:** stage: Integration · rung: 10,000x · depends on: 5, 11 · evidence: R-JY-01 to R-JY-16, X-23, S-03, S-06, S-17 · author inputs: A-04 · draft: S

**Promise:** You will be able to say what a code platform must do when most changes come from agents, and to ship an agent-made change in a way another operator could take back.

**The month test:** Readers merge agent pull requests on the platform they have always used. This chapter shows what breaks at agent volume and what to demand, whichever platform they keep.

**Story beat:** The fourth zero completed. A merged change is not a shipped change, and a shipped change is not a validated outcome.

**Thesis box:** T-05 (bible, section 5).

**Agent goals:**
1. The reader can name what breaks first at agent scale: review queues, rebase storms, gate capacity, identity.
2. Gating at the exact head and the merge queue are taught as mechanisms.
3. Release, rollout, observation and rollback are one path with one digest.
4. The reader can build a compatibility matrix before any migration.
5. The case for staying on an incumbent platform is made at full strength.

**Agent instructions:**
- This chapter is the second of the three remedies named in Chapter 4. Thesis T-05 appears in a Thesis box at the head of "A Thesis You Can Test".
- The author's position is that incumbent platforms were built for human-paced change. Argue it from mechanisms and state it as a thesis that can be tested. The word "legacy" appears once, attributed to the author, in a dated My Advice (D-08).
- Incumbents are described only by what their own documentation says (X-23).
- The reference forge is described by what its sources say: it speaks the incumbent's REST dialect for one tested client version; GraphQL is a small read-only subset; hosted release creation returns 501; the merge queue is a design document; mirroring is marked "not yet working"; agent identity is one shared service account (R-JY-04, 05, 06, 09, 13, 14).
- "100% parity" and "drop-in replacement" are not printed as fact. The parity matrix is experiment E-5 (A-04).
- "100% Rust" is not printed unqualified: one repository in the family is a TypeScript web app (R-JY-11).
- Tell S-17 as the chapter's Failure File: an honest 501.

**Opening:** S-03. Rebase day.

**Signature exhibit:** The path of one change, from admission to the end of its observation window, with the digest that follows it; beside it, a blank compatibility matrix.

**Exhibits:** Path of one change · re-gates against open changes · a blank compatibility matrix · a release record · the observation window.

**The Lab:** W-17 merges at the exact head that was gated. The release carries a digest. Rollout goes to a small share of customers. The observation window is fourteen nightly cycles, the window the reference forge's scorecard uses. An operator who did not build the change rehearses the rollback. The digest joins the engineering timeline to the operator's. **Artifact:** the release record: digest, rollout plan, observation result, rollback rehearsal.

### Sections

**Budget:** 6,800 words: opening 250 · sections 5,170 · the Lab 250 · other boxes 780 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**12.1 What the Platform Is For** · 300 words
- System of record for change
- What it must prove afterwards


**12.2 Key Engineering Considerations for Integration** · 300 words
- Is what merged exactly what was gated?
- What breaks first as open changes grow tenfold?
- Does every agent act under its own identity?
- How long is the observation window, and what ends it early?
- Could an operator who did not build the change take it back?


**12.3 What Breaks at Agent Scale** · 470 words
- Review queues
- Rebase storms
- Gate capacity and cost
- Shared identities


**12.4 Admission** · 300 words
- Deciding what may enter
- Rate, size and ownership


**12.5 Gating at the Exact Head** · 300 words
- What was tested is what merges
- Dedicated gate capacity


**12.6 The Merge Queue** · 400 words
- Why every merge invalidates every other
- Batching and speculation
- Failure isolation


**12.7 Agents as First-Class Users** · 400 words
- One identity per agent
- Workcells
- Two routes to the same gate: fleet and person


**12.8 A Merged Change Is Not a Shipped Change** · 400 words
- The release as an object
- Signing and provenance
- The digest


**12.9 Progressive Delivery for Agent-Made Changes** · 300 words
- Small exposure first
- Automatic holds


**12.10 The Observation Window** · 300 words
- How long, and watching what
- When an outcome becomes validated


**12.11 Taking It Back** · 400 words
- Rollback as a rehearsed path
- Recovery by another operator
- Data that cannot be rolled back


**12.12 Compatibility and Migration** · 400 words
- Parity as a matrix: surface by client version
- Migration and restore rehearsal
- The case for staying


**12.13 A Thesis You Can Test** · 300 words
- What an agent-native forge should do better
- The measurements that would show it


**12.14 Whom You'll Work With** · 200 words
- Upstream: verifiers, fleet operators
- Downstream: operators, customers, incident responders


**12.15 Undercurrents and Their Impact on Integration** · 400 words
- Accountability: who approved the release
- Security: signing, verified installs, agent identities
- Provenance: one digest from gate to production
- Observability: the observation window
- Economics: gate capacity and re-gates
- Entropy: one path to production

**Devices:** Engine Room: the reference forge, wins and gaps from G-JY, blocker B-06 · Questions to Ask of any forge · Failure File: 501 Not Implemented (S-17), with "not yet working" (S-06) · Run the Numbers: re-gates per day as open changes grow · My Advice on incumbents, dated · Asset Note: release records are proof of what ran.

**Try it:** Pick one client your team depends on. Write the ten platform operations it performs most. That is the first column of your matrix.

**Human review:** The author signs the My Advice. A release engineer checks 12.8 to 12.11. Nothing about parity is printed without the matrix.

**Where the human stays:** Release approval and deployment activation, by design.

**Open problems:** GAP-06, GAP-08, GAP-15. Restricted API surface; no implemented queue; no working mirror; shared agent identity.

**Half-life:** *Durable:* gate at the exact head; the digest; observation windows; rehearsed rollback; parity as a matrix. *Perishable:* every platform feature list.

**Handoff:** The change is in production and observed. Chapter 13 turns what happened into something the system can learn from.


---

## Chapter 13. Learning: Evals, Traces, and Data (~6,100 words, ~18 pp)
**Meta:** stage: Learning · rung: 100,000x · depends on: 10, 11, 12 · evidence: R-AD-05, R-AD-07, R-DP-01 to R-DP-08, X-06, S-05, S-07, S-24 · author inputs: A-15 · draft: C

**Promise:** You will be able to turn finished work into an eval suite and a teachable record, report a result with its uncertainty, and choose where a lesson should be kept.

**The month test:** Readers judge agents by feel and by public leaderboards. This chapter gives them their own instrument panel and enough statistics not to fool themselves.

**Story beat:** The fifth zero begins. A system that does not get better is the next bottleneck.

**Agent goals:**
1. The reader can build an eval suite from their own completed work.
2. The reader can report a comparison with an interval and say when it includes zero.
3. The reader evaluates the harness, not only the model.
4. A trace is made teachable, with rights and privacy handled first.
5. The six places to keep a lesson are taught as a ladder from cheapest to most expensive.
6. Data that cannot leave its owner is treated as an engineering problem with stated limits.

**Agent instructions:**
- Statistics are taught by example. Every formula has a worked case.
- The data compiler's results are development-panel results, labeled by the project itself as selection-exposed (R-DP-07). Its headline paired difference has an interval that includes zero (R-DP-03). Print both facts wherever a number appears. No privacy guarantee is claimed; the project claims none.
- The chapter's hero is the labeling, not the number. S-24 and S-05 are examples of how to report.
- Time-horizon measures are explained before any figure (X-06).
- The phrase about real data being better than synthetic is an Author thesis until E-8 reports.

**Opening:** S-24. A status file that labels every one of its own results as selection-exposed.

**Signature exhibit:** The tuning ladder: six places to keep a lesson, with cost, speed, reversibility and rights needed for each.

**Exhibits:** Six places to keep a lesson · an eval suite built from finished work · an interval that includes zero · a teachable episode · data that cannot move.

**The Lab:** W-17's trace becomes fourteen eval cases, including the deadline-revision failure. The customer's delivery history cannot leave their boundary, so a compiled artifact is tried for the predictor. Its interval includes zero. The decision is HOLD. **Artifact:** eval pack W-17 and a data decision record.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,600 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**13.1 You Cannot Improve What You Cannot Score** · 300 words
- Evals as the instrument panel
- What a team without evals is doing


**13.2 Key Engineering Considerations for Learning** · 300 words
- Which finished work can become eval cases, and who holds the hidden split?
- Is the difference you are reporting larger than its uncertainty?
- Where is the cheapest place this lesson can live?
- Do you have the right to learn from this trace or table?
- Who owns each evaluator?


**13.3 Building an Eval Suite from Your Own Work** · 350 words
- Completed orders as cases
- Hidden and visible splits
- Keeping it from leaking


**13.4 Graders** · 300 words
- Executable, model-based, human
- Grading the grader


**13.5 Statistics for Engineers** · 450 words
- Rates and intervals
- Paired comparisons
- Selection exposure and sealed splits
- When the interval includes zero
- Reporting like you mean it


**13.6 Evaluating the Harness, Not Only the Model** · 300 words
- Same model, different harness
- Seeded faults as an eval


**13.7 Public Benchmarks and How to Read Them** · 350 words
- What a time horizon measures
- Contamination and saturation
- Your suite outranks theirs


**13.8 Traces: Making an Episode Teachable** · 350 words
- What an episode must contain
- Curation: accepted, rejected, repaired
- Rights and privacy before reuse


**13.9 Six Places to Keep a Lesson** · 500 words
- Memory, skills, the harness
- The canon
- The weights
- The solver
- Choosing the cheapest place that works


**13.10 Data That Cannot Move** · 500 words
- The firewall problem
- Compiling a table into a small program
- Measuring transfer
- Privacy, stated honestly
- Limits


**13.11 Eval Operations** · 300 words
- Cadence, owners, budgets
- Retiring a case


**13.12 Whom You'll Work With** · 200 words
- Upstream: everyone who produces traces; data owners; counsel
- Downstream: harness engineers, model trainers, leadership


**13.13 Undercurrents and Their Impact on Learning** · 400 words
- Accountability: who owns each evaluator
- Security: leaked oracles and poisoned traces
- Provenance: rights to every trace and table
- Observability: results over time, not one run
- Economics: the cheapest place a lesson can live
- Entropy: what the evals say about variety

**Devices:** Engine Room: the data compiler, wins and gaps from G-DP, blocker B-08 · Questions to Ask of any benchmark claim · Failure File: the interval that includes zero (S-05) · Run the Numbers: how many cases it takes to see a five-point difference · Asset Note: the eval suite is the firm's definition of "better".

**Try it:** Turn your last ten completed agent tasks into eval cases. Run today's setup against them twice. Report the rate and its interval.

**Human review:** A statistician reads 13.5. The data project's maintainer checks every figure.

**Where the human stays:** Deciding what "better" means and owning the evaluators.

**Open problems:** GAP-12, GAP-13. Rights in traces. Evaluators that stronger systems learn to game. No sealed confirmation for compiled data.

**Half-life:** *Durable:* own-work evals; intervals; sealed splits; the ladder of places to keep a lesson. *Perishable:* benchmark names and scores.

**Handoff:** You have evals and teachable episodes. Chapter 14 asks whether the lesson belongs in the weights.


---

## Chapter 14. Specialization: Training the 30–100B Coder on Canonical Code (~6,100 words, ~18 pp)
**Meta:** stage: Learning · rung: 100,000x · depends on: 6, 10, 13 · evidence: R-AD-08, R-AD-09, X-02, X-03, X-04, X-12, X-13, X-14, X-20, X-24 · author inputs: A-05 · draft: S

**Promise:** You will be able to decide whether tuning a small open-weight coding model on your own canonical code is worth doing, how to do it, and what result would let it take traffic.

**The month test:** Readers assume fine-tuning is for labs. This chapter shows when a team should consider it, what it costs, and the experiment that decides.

**Story beat:** The fifth zero's boldest bet, presented as a hypothesis with its mechanism and its test.

**Thesis box:** T-06 (bible, section 5).

**Agent goals:**
1. The claim is stated precisely: a canon shrinks the space a model must learn, so a smaller model can be good enough on it.
2. The reader can choose among context, harness change and tuning.
3. Base model choice, data, methods and serving are taught at decision level.
4. The proof design is concrete: canon by tuning, on held-out repository families.
5. Promotion is earned: shadow, canary, traffic.

**Agent instructions:**
- This chapter is the third of the three remedies named in Chapter 4. Thesis T-06 appears in a Thesis box at the head of "The Claim".
- The author considers this a major win. In print it is a hypothesis: no training run, dataset or evaluation is in the sources (A-05, B-09). Say what is in the sources: a tier slot and a qualification procedure (R-AD-08, R-AD-09).
- External work on small repository specialists and reinforcement tuning is cited from primary sources with each paper's own boundary (X-12, X-13, X-14, X-20). Do not generalize from them.
- A 40-billion-parameter laptop coding model is Reported, with the vendor's claims attributed (X-02, X-03).
- Parameter counts are a range, not a recommendation. Explain total against active parameters.
- Never claim parity with a hosted tier.
- Experiment E-4 is described in full.

**Opening:** Plain, or the dated release of a laptop-class coding model (X-02), as Reported.

**Signature exhibit:** The two-by-two that would prove it: canonical against legacy code, base against tuned model, with the outcome measures and what each cell would mean.

**Exhibits:** The two-by-two that would prove it · context, harness or weights: a decision tree · the curriculum pipeline · shadow, canary, traffic · break-even volume.

**The Lab:** A specialist tuned on canonical episodes shadows the cheapest hosted tier on leaves like W-17's. It passes fewer leaves and costs less per attempt. Promotion is held; it keeps shadow traffic. **Artifact:** a model card and a promotion record. All numbers illustrative.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,470 · the Lab 250 · other boxes 780 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**14.1 The Claim** · 270 words
- Smaller model, narrower world
- What would make it true
- What would make it false


**14.2 Key Engineering Considerations for Specialization** · 300 words
- Have context and harness changes been exhausted first?
- Is there enough accepted, rights-cleared work to train on?
- Which base model, at what size and license, can the team actually run?
- What result, fixed in advance, would let the model take traffic?
- What happens when the base model is withdrawn?


**14.3 When Tuning Wins** · 350 words
- Context first, harness second, weights third
- Volume, stability and privacy as reasons
- The half-life of a tune


**14.4 Why a Canon Shrinks the Problem** · 350 words
- One obvious way as a training signal
- Fewer languages, fewer patterns
- Errors that teach as labels


**14.5 Choosing a Base** · 350 words
- The 30 to 100 billion range
- Dense and mixture-of-experts; total and active parameters
- License, context length, hardware


**14.6 The Curriculum Is the Standard** · 350 words
- Canonical repositories
- Accepted trajectories
- Rights, deduplication, leakage


**14.7 Methods** · 350 words
- Supervised tuning on trajectories
- Parameter-efficient methods
- Reinforcement tuning


**14.8 Rewards You Can Verify** · 250 words
- Receipts as rewards
- Reward hacking


**14.9 Serving the Own-Model Tier** · 350 words
- Qualification before traffic
- Cost, latency, capacity
- A slot at the bottom of the ladder


**14.10 Proving It** · 350 words
- Canon by tuning
- Held-out families and time splits
- Amortizing training cost


**14.11 Let a Better Model Earn Traffic** · 350 words
- Shadow, canary, promotion
- Drift and regression
- Rolling back a model


**14.12 Supply Risk and Building to Delete** · 250 words
- When the base model is withdrawn
- The bitter lesson for harness builders


**14.13 Whom You'll Work With** · 200 words
- Upstream: canon stewards, eval owners, counsel
- Downstream: fleet operators, finance, capacity owners


**14.14 Undercurrents and Their Impact on Specialization** · 400 words
- Accountability: who promotes a model
- Security: weights as an asset to protect
- Provenance: lineage of base, data and method
- Observability: drift
- Economics: break-even volume
- Entropy: a narrower world to learn

**Devices:** Engine Room: the own-model tier, from G-TN, blocker B-09 · Questions to Ask before tuning anything · Failure File: exit 0, verification 1, from the qualification side (points to Chapter 9) · Run the Numbers: break-even volume for a tuned tier · My Advice on when to start, dated · Asset Note: weights tuned on your canon are the generator's most valuable and most perishable part.

**Try it:** Count last month's accepted agent trajectories that you have the right to train on. If the answer is unknown, that is the finding.

**Human review:** An ML engineer who has run tuning in production reads the whole chapter. The author approves the claim's wording.

**Where the human stays:** Owning the evaluators, the rights and the promotion decision.

**Open problems:** GAP-11, GAP-12. No published evidence that a canon-tuned small coder matches a hosted tier.

**Half-life:** *Durable:* cheapest place first; prove before promoting; rights before training. *Perishable:* parameter counts, base models, methods.

**Handoff:** The system improves on work it was given. Part III turns to work nobody specified.

