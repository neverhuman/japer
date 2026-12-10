---
chapter: 7
section: "7.5"
slug: executable-specifications
words: 350
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 7.5 Executable Specifications

## Job

Teach these beats, in order, and nothing beyond them: Examples, properties and models; What can be executed and what cannot; Keeping the specification and the system from drifting.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 350 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 7.5.1 Examples, properties and models

- words: 117
- teach: Examples, properties and models
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 7.5.2 What can be executed and what cannot

- words: 117
- teach: What can be executed and what cannot
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 7.5.3 Keeping the specification and the system from drifting

- words: 116
- teach: Keeping the specification and the system from drifting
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

- [ ] The draft is at or under 350 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

Some lines of a contract can be executed. An example can be run. A property can be checked on many inputs. A model of the queue can refuse a write. Some lines cannot be executed. "Leave the queue alone" becomes executable only when a credential makes the write impossible. Until then it is a sentence.

What cannot be executed still has to be owned. Taste, a legal limit, and a customer's unstated fear do not become tests by being copied into a file. Section 7.8 keeps the person on the decisions that need one. This section does not turn them into fake checks.

A preview is not the thing it previews. R-AD-15 bounds a workplan import preview to 1 MiB and 1,000 tasks, rejects duplicate IDs and dependency cycles, and requires a deterministic order and content digests. The same row says a preview is not an import transaction. The numbers are limits in that note, not a count of imports that succeeded. The row is a dagger.

The specification and the system drift when one changes and the other does not. A deadline revision that is real in the service and invisible in the contract is drift. Tie the line to the check, and point the check at Chapter 11. A specification does not remove verification.
