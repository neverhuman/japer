---
chapter: 9
section: "9.2"
slug: key-engineering-considerations-for-execution
words: 300
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 9.2 Key Engineering Considerations for Execution

## Job

Teach these beats, in order, and nothing beyond them: Which world will the worker see: which checkout, baseline and tests?; What can the worker reach, and what is the worst it can do there?; How does the worker know it is done, and how do you know it told the truth?; What happens if the process dies halfway?; What will you be able to reconstruct afterward?.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 300 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 9.2.1 Which world will the worker see: which checkout, baseline and tests?

- words: 60
- teach: Which world will the worker see: which checkout, baseline and tests?
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.2.2 What can the worker reach, and what is the worst it can do there?

- words: 60
- teach: What can the worker reach, and what is the worst it can do there?
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.2.3 How does the worker know it is done, and how do you know it told the truth?

- words: 60
- teach: How does the worker know it is done, and how do you know it told the truth?
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.2.4 What happens if the process dies halfway?

- words: 60
- teach: What happens if the process dies halfway?
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.2.5 What will you be able to reconstruct afterward?

- words: 60
- teach: What will you be able to reconstruct afterward?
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

- [ ] The draft is at or under 300 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

Five questions before you leave a worker alone.

Which world will it see? Name the checkout, the baseline, and the tests that are visible. A different checkout is a different run. Section 9.4 is the worked case.

What can it reach, and what is the worst action inside that reach? The grant answers the first. The blast radius answers the second. A read-only tool cannot pause a queue. A tool that can push can push the wrong revision.

How does the worker decide it is done, and how do you know it told the truth? A sentence that says done is a claim. A visible test the worker can see is a weak check. Chapter 11 ranks the stronger ones. This chapter asks you to keep the stop honest.

What if the process dies halfway? Recovery is a note and a rule for effects you cannot confirm. GAP-04 names restart, settlement, and unknown outcomes. The closure test has not been met.

What can you reconstruct afterward? If the manifest, the trace, and the handoff note are missing, the run is a story. Write the list before you delegate, not after.
