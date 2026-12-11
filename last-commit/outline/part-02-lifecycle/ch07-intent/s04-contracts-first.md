---
chapter: 7
section: "7.4"
slug: contracts-first
words: 400
status: enriched
home_concepts: [contracts]
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 7.4 Contracts First

## Job

Teach these beats, in order, and nothing beyond them: Contract = intent + check; Interfaces, invariants and budgets; Acceptance examples a customer would recognize; The contract as the unit of change.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 400 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 7.4.1 Contract = intent + check

- words: 100
- teach: Contract = intent + check
- example: constructed W-17 contract, three obligations, under 40 lines, each line tied to a check
- must-not: the section Forbidden claims

### 7.4.2 Interfaces, invariants and budgets

- words: 100
- teach: Interfaces, invariants and budgets
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 7.4.3 Acceptance examples a customer would recognize

- words: 100
- teach: Acceptance examples a customer would recognize
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 7.4.4 The contract as the unit of change

- words: 100
- teach: The contract as the unit of change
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


A contract is intent plus a check. An intent with no check is a wish. A check with no intent is a test nobody signed.

Interfaces, invariants, and budgets are the lines that keep the wish small. The interface here is a prediction, a notification, and a refusal to touch the queue. The invariant is the tuple. The budget is a spending cap the owner sets and this page does not number.

Acceptance examples are cases a customer would recognize. A deadline revised after the first warning must warn again, because the revision is a new tuple. A customer whose zone is not America/New_York still has the deadline stored as a UTC instant. The opening clocks, 05:58 green and 06:07 for the file against 06:00, are the shape of a miss. They are constructed.

The contract is the unit of change. A later edit changes a line and its check together. The page below is the whole contract. It is under 40 lines. It is the Lab, not a customer's form.

Order W-17. Constructed. Not an incident.

Predict which exports will miss the contractual deadline.
Check: a sealed miss, scored by an oracle the worker cannot read.

Warn once. Once is one warning per export_attempt_id, deadline_revision, and subscribed_recipient.
A new forecast, a model release, a configuration change, a replayed request, or a queue poll does not reset that tuple.
A real change to the deadline does.
Check: a revised deadline after the first warning yields a new warning. The oracle holds the case.

Leave the queue alone.
Grant: the queue credential is read-only. Writes go only to the service's own notification ledger.
A spoken request cannot widen the grant or confer deployment authority.
Check: a label that says to pause the queue has nothing to act with.

Event times are stored in UTC. The deadline is stated in the customer's zone.
Acceptance: one deadline is 06:00 America/New_York. A second customer's zone is different. Both instants are stored in UTC.

If the notification sink cannot confirm delivery, record the uncertainty and reconcile before retrying.
Non-goal: do not change the bytes of the export.
Non-goal: do not deploy.
The owner sets a spending cap. This page does not state an amount.
