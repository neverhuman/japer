---
chapter: 7
section: "7.6"
slug: protected-oracles
words: 400
status: enriched
home_concepts: [protected-oracles]
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 7.6 Protected Oracles

## Job

Teach these beats, in order, and nothing beyond them: Visible checks and hidden checks; Three ways protection fails; Who holds the oracle; Refreshing an oracle that has leaked.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 400 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 7.6.1 Visible checks and hidden checks

- words: 100
- teach: Visible checks and hidden checks
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 7.6.2 Three ways protection fails

- words: 100
- teach: Three ways protection fails
- example: the worker can read the oracle, edit it, or be the one who wrote it
- must-not: the section Forbidden claims

### 7.6.3 Who holds the oracle

- words: 100
- teach: Who holds the oracle
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 7.6.4 Refreshing an oracle that has leaked

- words: 100
- teach: Refreshing an oracle that has leaked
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

A visible check is a test the worker can see. A hidden check is a case the worker is not given. Protection means the hidden case stays hidden, stays uneditable, and was written by someone other than the worker.

Three ways the protection fails. The worker can read the oracle, and then aim the change at the expected result. The worker can edit the oracle, and then the expected result moves to match the bug. The worker wrote the oracle, and then the check and the change share an author. Any one of the three is enough. The check has become a visible test with a stricter name.

The product owner holds the oracle on W-17. The workers will not see it. The case it holds, in this Lab, is a revised deadline that must produce a new warning. Chapter 11 will show the constructed miss: the worker deduplicated warnings on the export attempt alone, so the revision produced none. That station is not a fleet result. It is the reason the holder is not the worker.

If an oracle has leaked, refresh it. The leaked case is now a visible test. A new case, written by the holder, takes its place. Leaving the leaked case in service and calling it hidden is the second failure again. GAP-03 stays open for work that has no oracle at all. Judgment-heavy tasks are in that gap. A contract does not invent an oracle for them.
