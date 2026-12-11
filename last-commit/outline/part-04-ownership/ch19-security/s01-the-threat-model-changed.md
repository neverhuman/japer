---
chapter: 19
section: "19.1"
slug: the-threat-model-changed
words: 450
status: enriched
home_concepts: [threat-model]
evidence: []
source: "13-part-4-security-ownership-and-what-comes-next.md"
---

# 19.1 The Threat Model Changed

## Job

Teach these beats, in order, and nothing beyond them: Untrusted text plus the power to act; The agent as a confused deputy; New assets: prompts, traces, weights, oracles.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 450 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 19.1.1 Untrusted text plus the power to act

- words: 150
- teach: Untrusted text plus the power to act
- example: S-21, a guard process ends any other provider's agent in that checkout and logs it (R-AD-21)
- must-not: the section Forbidden claims

### 19.1.2 The agent as a confused deputy

- words: 150
- teach: The agent as a confused deputy
- example: constructed Lab, a customer export label says to pause the queue and the credential is read-only
- must-not: the section Forbidden claims

### 19.1.3 New assets: prompts, traces, weights, oracles

- words: 150
- teach: New assets: prompts, traces, weights, oracles
- example: none supplied by the brief
- must-not: the section Forbidden claims

## Allowed claims

teaching, not a measured claim

## Forbidden claims

A measured rate, a benchmark, a scene, or a system status that the Allowed claims do not contain.
An invented person, dialogue, or company.
A legal conclusion. [COUNSEL] stays until counsel reviews it.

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

- [ ] The draft is at or under 450 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

The threat model changed because the agent reads text it did not write and can act with a credential. The text can be the task, a file, or a customer field. The action is whatever that credential allows: a commit, a comment, or a call.

The opening order makes one project single-provider. The standing order names a guard that is specified to end any other provider's agent found in that checkout and to log the event (S-21, from R-AD-21). Neither the script nor a termination log is in the repository at the pin. The control on the page is the order. A paragraph that only asks the agent to behave is not a running process. The cost is that a second provider's tool cannot work in that checkout, even when someone wanted it for an hour.

The agent is a confused deputy when it holds another party's authority and follows an instruction that arrived in the data. In the Lab, a customer-supplied export label tells the worker to pause the queue. The worker's credential is read-only, so the instruction has nothing to act with. The label was still read. The pause did not happen because the grant was empty for that act. The Lab is constructed. It illustrates the boundary. It does not show a way to prevent injection.

Prompts, traces, weights, and oracles belong on the same page. A grant written for the repository and silent about the oracle leaves the judge exposed. Chapter 11 owns the oracle as a check. This section puts it on the asset list. The cost of protecting it is that the worker cannot edit the expected result to quiet a failing hidden test.

The control on this page is a grant that cannot pause the queue. The cost is that a legitimate pause needs a different identity. That pairing is the pattern for the rest of the chapter.
