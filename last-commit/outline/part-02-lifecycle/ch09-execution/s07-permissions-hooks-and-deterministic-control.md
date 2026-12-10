---
chapter: 9
section: "9.7"
slug: permissions-hooks-and-deterministic-control
words: 350
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 9.7 Permissions, Hooks and Deterministic Control

## Job

Teach these beats, in order, and nothing beyond them: Approval that means something; Hooks: the code that runs whatever the model decides; Subagents and context isolation.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 350 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 9.7.1 Approval that means something

- words: 117
- teach: Approval that means something
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.7.2 Hooks: the code that runs whatever the model decides

- words: 117
- teach: Hooks: the code that runs whatever the model decides
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.7.3 Subagents and context isolation

- words: 116
- teach: Subagents and context isolation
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

An approval means something when a different identity can refuse, and when the worker cannot mint the approval. Chapter 11's S-22 is the human form: a control that cannot be met honestly is removed, not faked. A hook that auto-approves the worker's own request is not an approval. It is a bypass with a button.

Hooks are the code that runs whatever the model decides. A hook can block a push, redact a secret, or stop a tool. Because it runs on the action, it does not depend on the model noticing. The cost is that a bad hook blocks the good action too, and a silent hook is a control nobody can see. Put the hook's refusal in the trace.

Subagents need a context of their own. A child that inherits the parent's window, tools, and grant is the same worker with a second name. Context isolation means a manifest for the child, a grant for the child, and a trace that shows which one acted. The ledger does not report a measured gain from splitting agents. The split is a way to keep worlds apart, not a rate.
