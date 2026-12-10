---
chapter: 11
section: "11.3"
slug: a-hierarchy-of-evidence
words: 400
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 11.3 A Hierarchy of Evidence

## Job

Teach these beats, in order, and nothing beyond them: Claims, exit codes, visible checks; Hidden checks, independent verifiers; Production behavior over a window.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 400 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 11.3.1 Claims, exit codes, visible checks

- words: 134
- teach: Claims, exit codes, visible checks
- example: R-AD-02, a green subset of checks does not establish executed or accepted work
- must-not: the section Forbidden claims

### 11.3.2 Hidden checks, independent verifiers

- words: 133
- teach: Hidden checks, independent verifiers
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.3.3 Production behavior over a window

- words: 133
- teach: Production behavior over a window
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

Evidence is ranked by what a check can show.

A claim is the worker's report. An exit code is a process result. A visible check is a test the worker can see and can edit. None of these establishes that the change did what the contract asked. R-AD-02 draws the boundary: task recording, a routing proposal, a successful process, or a green subset of checks does not establish executed or accepted work.

A hidden check is a different object, because the worker was not given the expected result. An independent verifier is a different object again when it uses another model and another context, and when it cannot edit the oracle. The check is still a sample of the cases someone wrote. It is not the whole behavior.

Production behavior over a window is the far end. It shows what the change did after release, in that window, under the traffic that arrived. It does not show a different day.

The Jankurai auditor sits on the early part of this ranking. It reads the code and its configuration without running anything (R-JK-11). A static audit cannot see behavior. The same source says the tool does not test a running application, and it does not check cloud accounts or permissions. The default gate is a score at or above 85 and no new serious findings. Some patterns cap the score. That score is a posture. The witness, in section 11.5, is the decision.
