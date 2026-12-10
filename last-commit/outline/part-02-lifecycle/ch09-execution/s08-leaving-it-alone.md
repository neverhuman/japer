---
chapter: 9
section: "9.8"
slug: leaving-it-alone
words: 400
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 9.8 Leaving It Alone

## Job

Teach these beats, in order, and nothing beyond them: Why long-running is a different problem; Durable execution; Self-verification in the inner loop; Knowing when to stop, and saying so truthfully.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 400 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 9.8.1 Why long-running is a different problem

- words: 100
- teach: Why long-running is a different problem
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.8.2 Durable execution

- words: 100
- teach: Durable execution
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.8.3 Self-verification in the inner loop

- words: 100
- teach: Self-verification in the inner loop
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.8.4 Knowing when to stop, and saying so truthfully

- words: 100
- teach: Knowing when to stop, and saying so truthfully
- example: constructed Lab, minute nine reports done and the sealed prediction was premature done; S-10 states a pass condition and no breach is printed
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

Long-running work is a different problem from a short loop. The process can die, the window can fill, and the worker can say done before the contract is met. Durable execution means the task can resume from a record, not from the model's memory of what it was doing.

Self-verification inside the loop is the worker checking its own visible tests. That check is useful and it is weak. The worker can see those tests. Chapter 11 says a test the worker wrote can encode the bug. Leaving a worker alone does not promote that check into an independent one.

Knowing when to stop, and saying so truthfully, is the hard part. In the Lab the worker reports done at minute nine. The visible tests pass. The sealed prediction from Chapter 4 was premature done. The report matched the prediction, which means the stop was early. The Lab is constructed. It is not a count of early stops in a fleet.

S-10 is the failure-file slot for an idle fleet. The test passes only if the fleet launches no model at all for 30 simulated minutes. The ledger states that pass condition. It does not print a breach of it. Do not narrate one. GAP-05 stays open beside this section: there is still no qualified production path for native coding execution.
