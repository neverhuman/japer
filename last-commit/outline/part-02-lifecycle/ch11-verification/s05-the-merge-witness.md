---
chapter: 11
section: "11.5"
slug: the-merge-witness
words: 400
status: enriched
home_concepts: [merge-witness]
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 11.5 The Merge Witness

## Job

Teach these beats, in order, and nothing beyond them: Score is posture; witness is decision; A closed set of decisions; Hard caps.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 400 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 11.5.1 Score is posture; witness is decision

- words: 134
- teach: Score is posture; witness is decision
- example: "Score is posture. Witness is decision." (R-JK-03)
- must-not: the section Forbidden claims

### 11.5.2 A closed set of decisions

- words: 133
- teach: A closed set of decisions
- example: closed set pass, review, block, ratchet_fail, release_fail (R-JK-03)
- must-not: the section Forbidden claims

### 11.5.3 Hard caps

- words: 133
- teach: Hard caps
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

- [ ] The draft is at or under 400 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

Score is posture. Witness is decision.

This section owns that sentence. It is R-JK-03. The same row says conformance is pass or fail. The closed decision set is pass, review, block, ratchet_fail, and release_fail. The set has no extra member for a soft yes. In that standard, "proof" means a repository-local evidence receipt, not formal proof of full program semantics.

A merge witness is the decision record for one revision. It names the receipts it used, the decision from the closed set, and the identity allowed to decide. Jeryu's problem-and-answer table describes a gated merge at the exact head, on a dedicated gate host (R-JY-02). The same table says the useful measure is verified changes that reach production per unit of time, not agents running or lines written. This chapter does not print that measure. Chapter 10 owns the fleet count. Chapter 12 carries a witnessed change outward.

Hard caps sit beside the witness. A score can be high and the decision can still be block. Some patterns cap the score. A failed receipt is not averaged into a pass. The Lab asks for a W-17 witness that includes one failed receipt. The protected oracle fails while other checks are green. The witness records the failure. It does not recode the failure as a pass.
