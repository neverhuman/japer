---
chapter: 11
section: "11.6"
slug: false-green
words: 500
status: enriched
home_concepts: [false-green]
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 11.6 False Green

## Job

Teach these beats, in order, and nothing beyond them: Tests the worker wrote; Checks that do not run; Mocks that agree with the bug; A catalog of green failures.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 500 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 11.6.1 Tests the worker wrote

- words: 125
- teach: Tests the worker wrote
- example: Lab W-17, constructed: the visible tests passed because the worker wrote them
- must-not: the section Forbidden claims

### 11.6.2 Checks that do not run

- words: 125
- teach: Checks that do not run
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.6.3 Mocks that agree with the bug

- words: 125
- teach: Mocks that agree with the bug
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.6.4 A catalog of green failures

- words: 125
- teach: A catalog of green failures
- example: Lab W-17, constructed: every check is green and the protected oracle fails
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

A false green is a change whose checks pass and whose behavior is wrong. R-AD-02 is the rule underneath it. Task recording, a successful process, or a green subset of checks does not establish executed or accepted work.

The Lab shows the shape. It is constructed. It names no company, and it establishes no rate.

The visible tests pass because the worker wrote them. A test the doer wrote can store the bug as the expected result. The check and the change share an author, so agreement is cheap.

A check that does not run can still be stored as a pass when the pipeline treats a skip as success. The report then says nothing about the path that did not execute.

A mock that agrees with the bug passes while the real dependency would fail. The test calls a stand-in the worker also wrote. The stand-in carries the same mistake as the change. The brief names this class of failure. It does not name a production incident of it.

On W-17 every check is green and the protected oracle fails. The worker deduplicated warnings on the export attempt alone, so a revised deadline produced no new warning. The clocks are the book's clocks: green at 05:58 America/New_York, the file at 06:07, the contract due at 06:00. The green clock is not the behavior. The oracle is the behavior this order cares about, and the oracle fails. GAP-02 remains open. E-1 has not been run. B-01 says every automation rate inherits the quality of its success label, and the fleet's pass labels are its own.
