---
chapter: 9
section: "9.11"
slug: fix-the-harness-not-the-output
words: 250
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 9.11 Fix the Harness, Not the Output

## Job

Teach these beats, in order, and nothing beyond them: From a failed task to a harness change; Building to delete.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 250 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 9.11.1 From a failed task to a harness change

- words: 125
- teach: From a failed task to a harness change
- example: S-02, the next run had a baseline commit, visible tests, and a contract; S-20 is not claimed as a soak pass
- must-not: the section Forbidden claims

### 9.11.2 Building to delete

- words: 125
- teach: Building to delete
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

When a task fails, change the harness before you ask the model for another sample. The first run of S-02 stopped with exit 0 while the implementation was still the stub, inside a blocked checkout and tool workflow. The file does not treat that as proof the model cannot solve the task. The next recorded run added a baseline commit, visible tests, and a contract. The model was not the thing that changed first. That is the habit: from a failed task to a harness change.

Building to delete means a correction should end up as a hook, a map, or a grant, and the prose reminder can come out. A paragraph that says "be careful" does not survive contact with the next worker. A hook that refuses the push does.

The alternative failure file is S-20, and it belongs to a playback test, not to this coding loop. Ten bursts were played. The last five went silent. The release shipped with the test under investigation, and the note does not claim a soak pass. Chapter 18 owns the energy figures from the same release. They are not repeated here. No soak result is invented to fill the silence.
