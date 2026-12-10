---
chapter: 9
section: "9.10"
slug: observing-one-agent
words: 250
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 9.10 Observing One Agent

## Job

Teach these beats, in order, and nothing beyond them: The trace as the unit of evidence; What to record and what to redact.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 250 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 9.10.1 The trace as the unit of evidence

- words: 125
- teach: The trace as the unit of evidence
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.10.2 What to record and what to redact

- words: 125
- teach: What to record and what to redact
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

- [ ] The draft is at or under 250 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

The trace is the unit of evidence for one worker. A summary the worker writes at the end is a claim about the trace. Keep the trace.

Record the manifest, the tools that ran, the last failing command, the stop the worker declared, and the check that did or did not agree. R-AD-22 adds a fact the trace often lacks: provider identity remains unknown unless it is observed, and a requested name is not that observation. Write the name you observed, or write that you did not observe one.

Redact secrets, tokens, and the body of untrusted customer text. The Lab's incident shape in Chapter 19 can show that a label was read without storing the label. The same cut belongs on an execution trace. A trace that cannot be shown to a second person is not yet evidence.
