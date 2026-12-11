---
chapter: 9
section: "9.9"
slug: recovery
words: 400
status: enriched
home_concepts: [recovery]
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 9.9 Recovery

## Job

Teach these beats, in order, and nothing beyond them: Restart and resume; The handoff note; Effects whose outcome is unknown; Recovery by a different worker.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 400 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 9.9.1 Restart and resume

- words: 100
- teach: Restart and resume
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.9.2 The handoff note

- words: 100
- teach: The handoff note
- example: R-AD-16, last failing command, output tail, and one model-usage line per attempt
- must-not: the section Forbidden claims

### 9.9.3 Effects whose outcome is unknown

- words: 100
- teach: Effects whose outcome is unknown
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.9.4 Recovery by a different worker

- words: 100
- teach: Recovery by a different worker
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

Restart and resume are not the same as running the task again from an empty tree. A resume has to know what already happened, including effects the log cannot confirm. GAP-04 names restart, settlement, and those unknown outcomes. The closure is the B-03 test: a stopped worker cannot start new effects, a resumed run reconciles uncertain receipts, and rollback preserves accepted state. The card says that test has not been met.

The handoff note is the record a resume reads. R-AD-16 asks for a per-task note with the last failing command and the output tail, a per-lane changelog, and one model-usage line per attempt. Escalated models read that note first. The row is a dagger. The fields are the requirement, not a measured recovery rate.

An effect whose outcome is unknown stays unknown until something other than the worker confirms it. Starting a second copy of the effect, because the first might have failed, is how a queue gets paused twice or a comment gets posted twice. The rule is to reconcile, not to repeat.

A different worker can recover the task when the note and the manifest are enough, and when the grant is issued again rather than copied from a dead process. The Lab recovers a restart on the predictor leaf from the handoff note. That recovery is constructed. It is not the B-03 test, and it does not close GAP-04.
