---
chapter: 11
section: "11.8"
slug: simulation-and-digital-twins
words: 350
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 11.8 Simulation and Digital Twins

## Job

Teach these beats, in order, and nothing beyond them: Checking behavior before production; What a twin cannot show.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 350 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 11.8.1 Checking behavior before production

- words: 175
- teach: Checking behavior before production
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.8.2 What a twin cannot show

- words: 175
- teach: What a twin cannot show
- example: constructed W-17 clocks; a twin of the missing warning is not the file at 06:07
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

- [ ] The draft is at or under 350 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

A simulation checks behavior before production. The team runs the change against a stand-in of the dependency, the clock, or the load, and reads the result while production is still on the previous revision. That check is useful when a fault is expensive, and when the real window has not happened yet.

A twin cannot show what it was not given. It cannot show production traffic it does not replay. It cannot show a dependency whose failure mode was left out of the model. On W-17, a twin of the export can show that a revised deadline emits no new warning after the worker deduplicated warnings on the attempt alone. The twin does not show whether a customer received the file at 06:07. The Lab's clocks are constructed: green at 05:58 America/New_York, file at 06:07, due at 06:00. A twin that agrees with those clocks is still an illustration.

Use a twin as a hidden check when the worker cannot edit the expected trace. Use it as a rehearsal when the question is operational. A twin's pass is not production behavior over a window. Those are different rungs of the ranking in section 11.3.
