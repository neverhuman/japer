---
chapter: 7
section: "7.3"
slug: writing-intent
words: 480
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 7.3 Writing Intent

## Job

Teach these beats, in order, and nothing beyond them: Outcomes before solutions; Constraints and non-goals; Naming the ambiguity: one word, four meanings; Who decides, and recording that they did.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 480 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 7.3.1 Outcomes before solutions

- words: 120
- teach: Outcomes before solutions
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 7.3.2 Constraints and non-goals

- words: 120
- teach: Constraints and non-goals
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 7.3.3 Naming the ambiguity: one word, four meanings

- words: 120
- teach: Naming the ambiguity: one word, four meanings
- example: four meanings of once (per export, per night, per recipient, once ever); the spine fixes the tuple
- must-not: the section Forbidden claims

### 7.3.4 Who decides, and recording that they did

- words: 120
- teach: Who decides, and recording that they did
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

- [ ] The draft is at or under 480 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

Write the outcome before the solution. "Tell me which exports will miss their deadline" is an outcome. A choice of model, a table layout, or a dedup function is a solution. The solution can change. The outcome is what the signer meant.

Constraints and non-goals close the space. The bytes of the export do not change. The worker does not deploy. Event times are stored in UTC, and the contractual deadline is stated in the customer's zone. A non-goal that is missing will be filled by the worker. The failure-file slot for this chapter is a contract with no non-goals. W-17 has them. A request you bring from your own week may not.

"Warn me once" has four meanings. Once per export, once per night, once per recipient, once ever. The worker will pick one and will not tell you which. The spine fixes one meaning for this book: once per tuple of export_attempt_id, deadline_revision, and subscribed_recipient. A revision is a real change to the deadline. A new forecast, a model release, a configuration change, a replayed spoken request, or a queue poll does not reset the tuple.

The product owner decides, and the contract records the decision. No floor interview was supplied for that conversation. Do not invent one. The record is the tuple, not a scene. Chapter 1 left "once" unresolved on purpose. Chapter 2's Lab is where the product owner fixes one meaning, on contract W-17. This section teaches why a contract must name which meaning, and it points back there. The Lab stays constructed.
