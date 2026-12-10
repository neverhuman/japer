---
chapter: 5
section: "5.2"
slug: principles-of-good-agentic-architecture
words: 1500
status: enriched
home_concepts: [twelve-principles]
evidence: []
source: "10-part-1-foundation-and-building-blocks.md"
---

# 5.2 Principles of Good Agentic Architecture

## Job

Teach these beats, in order, and nothing beyond them: Principle 1: Autonomy follows verification; Principle 2: Make intent executable; Principle 3: Decompose until the cheapest capable model can pass the check; Principle 4: Treat context as a budget; Principle 5: Constrain the action space; Principle 6: Design for blast radius; Principle 7: Separate the doer from the judge; Principle 8: One accountable human per change; Principle 9: Reduce variety; Principle 10: Trace everything; Principle 11: Fix the harness, not the output; Principle 12: Price every loop.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 1500 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 5.2.1 Principle 1: Autonomy follows verification

- words: 125
- teach: Principle 1: Autonomy follows verification
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.2 Principle 2: Make intent executable

- words: 125
- teach: Principle 2: Make intent executable
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.3 Principle 3: Decompose until the cheapest capable model can pass the check

- words: 125
- teach: Principle 3: Decompose until the cheapest capable model can pass the check
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.4 Principle 4: Treat context as a budget

- words: 125
- teach: Principle 4: Treat context as a budget
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.5 Principle 5: Constrain the action space

- words: 125
- teach: Principle 5: Constrain the action space
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.6 Principle 6: Design for blast radius

- words: 125
- teach: Principle 6: Design for blast radius
- example: constructed Lab, the queue credential is broader than read-only
- must-not: the section Forbidden claims

### 5.2.7 Principle 7: Separate the doer from the judge

- words: 125
- teach: Principle 7: Separate the doer from the judge
- example: constructed Lab, the doer and the judge share a test file
- must-not: the section Forbidden claims

### 5.2.8 Principle 8: One accountable human per change

- words: 125
- teach: Principle 8: One accountable human per change
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.9 Principle 9: Reduce variety

- words: 125
- teach: Principle 9: Reduce variety
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.10 Principle 10: Trace everything

- words: 125
- teach: Principle 10: Trace everything
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.11 Principle 11: Fix the harness, not the output

- words: 125
- teach: Principle 11: Fix the harness, not the output
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.2.12 Principle 12: Price every loop

- words: 125
- teach: Principle 12: Price every loop
- example: none supplied by the brief
- must-not: the section Forbidden claims

## Allowed claims

teaching, not a measured claim

## Forbidden claims

A measured rate, a benchmark, a scene, or a system status that the Allowed claims do not contain.
An invented person, dialogue, or company.

## Evidence to load

NONE. This section teaches its job. It does not add a measured claim.

## Lab

NONE

The Lab station stays on the chapter file. This section does not repeat it.

## Depends on

The previous section in this chapter, when there is one. A concept owned by an earlier chapter is pointed to, not retaught. See docs/11-continuity.md.

## Handoff

The next section may assume this section's job, and no measured claim beyond the Allowed claims.

## Done when

- [ ] The draft is at or under 1500 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

The form of this section is a debt to the architecture chapter of Fundamentals of Data Engineering. The twelve principles are this book's own. The wording below does not change. Each paragraph says why the principle holds and what the violation smells like. The Lab is constructed. It fails two of them on purpose: a shared test file, and a queue credential broader than read-only.

1. Autonomy follows verification. A worker may be left alone only on work a check can refuse. The check has to be able to fail, and the worker must not be the one who can quiet it. The Lab's proposed design fails this when the doer and the judge share a test file: autonomy arrived before a judge. The smell is a green board on a change nobody independent has scored. Chapter 11 owns the witness. This principle does not license unattended delivery on work with no oracle (GAP-03).

2. Make intent executable. An outcome that cannot be checked will be redefined by whoever runs next. W-17 becomes executable when each of the three sentences has a check: a prediction, a warning tuple, and a queue credential that cannot write. The smell is a prompt with no non-goals and no oracle. Chapter 7 holds the page. A specification that runs is still not a substitute for the witness.

3. Decompose until the cheapest capable model can pass the check. Split the work until the check is small enough that a cheaper model can pass it, and stop splitting when a further split would hide the outcome. The smell is a leaf with no check, or a leaf that still needs the strongest model because the task was not decomposed. Chapter 8 owns the plan and Chapter 10 owns the cohort count. This paragraph does not restate that count. No live comparison of planner against worker is in the ledger (E-2).

4. Treat context as a budget. Every turn pays to reread what you placed in the window. Maps and short pointers spend less than prose that repeats a path (R-JK-17, a dagger). The smell is a window that holds the repository, the chat, and the oracle the worker should not see. Chapter 9 owns the manifest. No share of spend is printed here.

5. Constrain the action space. A tool should do one kind of action on one kind of object. A screen-wide tool is a last resort because the reach becomes the session. The smell is a menu no one can name the worst action for. On W-17 the allowed actions are a read of the queue and a write to the notification ledger. Anything else is a different grant.

6. Design for blast radius. Assume the instruction is hostile and ask what it can reach. The Lab's second failure is a queue credential broader than read-only. The cost of narrowing it is that a legitimate pause needs another identity. The smell is a token that can deploy, comment, and merge because one credential was convenient. Chapter 19 pairs each reach with a control. Trusted-local isolation does not, by its own row, put a hostile host in scope (R-AD-03).

7. Separate the doer from the judge. The worker that wrote the change does not write the expected result, does not hold the only copy of the test, and does not approve the merge. The Lab fails this principle when both sides share a test file. The smell is a visible test the author of the patch also authored. Three failures follow: the worker can read the oracle, edit it, or be the one who wrote it. Chapter 11 says a score is not the decision.

8. One accountable human per change. A name, with the power to revoke the grant, sits on every accepted change. The smell is a shared service account and no person who can say why the grant existed. Phase 0 of the reference forge is that shape (R-JY-09). GAP-06 stays open. A witness without a person is a log. Chapter 19 keeps the person separate from the identity and from the authority.

9. Reduce variety. Each extra language, tool, and path is a choice the worker must resolve before it can be right. The smell is a new helper for every task and no map of who owns the old one. Chapter 6 owns the canon. No experiment in the ledger shows that a higher score, or a lower language count, predicts first-pass rate or cost (B-05). E-3 has not been run. The principle is a constraint, not that result.

10. Trace everything. A later reader needs the manifest, the grant, the commands, and the stop. The smell is a sentence that says done and a tree nobody can rebuild. S-02 is the case where the helper's exit hid a stub checkout. Provider identity stays unknown unless it was observed (R-AD-22). A trace that cannot be shown to a second person is not yet evidence.

11. Fix the harness, not the output. When a run fails, change the checkout, the check, or the hook before you ask for another sample. S-02 moved because a baseline commit, visible tests, and a contract were added. The smell is a second sample from the same stub. A paragraph that says to be careful is not a harness change. A hook that refuses the bad action is.

12. Price every loop. A loop that is not priced will grow. Attention, time, tokens, compute, and energy are the columns. The smell is a fleet with no meter and a definition of done that changes between reports. Chapter 3 owns the arithmetic bound. Chapter 10 owns the one printed cohort. This principle does not state a multiplier. Unknown cost is recorded as unknown, not as zero.
