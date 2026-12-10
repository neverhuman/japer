---
chapter: 15
section: "15.3"
slug: problems-that-fit
words: 500
status: enriched
home_concepts: []
evidence: []
source: "12-part-3-beyond-the-lifecycle.md"
---

# 15.3 Problems That Fit

## Job

Teach these beats, in order, and nothing beyond them: A machine-checkable objective; Cheap evaluation; A large space and a tolerable cost of failure; Problems that do not fit.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 500 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 15.3.1 A machine-checkable objective

- words: 125
- teach: A machine-checkable objective
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 15.3.2 Cheap evaluation

- words: 125
- teach: Cheap evaluation
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 15.3.3 A large space and a tolerable cost of failure

- words: 125
- teach: A large space and a tolerable cost of failure
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 15.3.4 Problems that do not fit

- words: 125
- teach: Problems that do not fit
- example: constructed Lab, illustrative forty, a field that exists only after the export; R-OT-04 computational only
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

- [ ] The draft is at or under 500 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

A problem fits a search when four things are true. The objective is machine-checkable. An evaluation is cheap enough to repeat. The space is large enough that a person will not walk it. The cost of a bad candidate is tolerable, because most candidates will be bad.

Machine-checkable means a protected oracle can score the candidate, and the generator cannot edit the score. Chapter 11 owns the oracle. Cheap means the budget can buy a control as well as the method under test. A large space is not, by itself, a reason to search. If a wrong candidate can spend money, touch a customer, or move a gate, the cost of failure is not tolerable and the candidate stays off the live path. Design for blast radius. A search record is not a deployment.

The deadline predictor in the Lab is the kind of rule that looks searchable. A person tuned it by hand, and a later night can score a candidate. It fits only after the evaluator is held out. The constructed run is why that sentence exists. Forty candidates are generated. The best-scoring one reads a field that exists only after the export finishes. That candidate is not a winner. The evaluator is repaired, and whatever wins afterward goes through the same gate as any other change. The forty is illustrative. It is not a count from a repository.

Problems that do not fit are the ones with no oracle, the ones whose honest test is too expensive to repeat, and the ones whose failures are not tolerable. GAP-03 is the first: judgment-heavy tasks lag verifiable ones. A search does not create an oracle by proposing more candidates. R-OT-04 is a dagger and was not re-read here. The ledger's boundary on that design search is computational only: not printed, not tested. The campaign's other figures wait for Chapter 16.
