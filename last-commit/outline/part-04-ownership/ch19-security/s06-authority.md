---
chapter: 19
section: "19.6"
slug: authority
words: 250
status: enriched
home_concepts: []
evidence: []
source: "13-part-4-security-ownership-and-what-comes-next.md"
---

# 19.6 Authority

## Job

Teach these beats, in order, and nothing beyond them: Grants with scope and expiry; Revocation and the stop control; Separation of duties among agents.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 250 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 19.6.1 Grants with scope and expiry

- words: 84
- teach: Grants with scope and expiry
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 19.6.2 Revocation and the stop control

- words: 83
- teach: Revocation and the stop control
- example: R-AD-03, per-run tools revoked on exit; B-03 closure test not met
- must-not: the section Forbidden claims

### 19.6.3 Separation of duties among agents

- words: 83
- teach: Separation of duties among agents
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

- [ ] The draft is at or under 250 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

A grant has a scope and an expiry. Scope is the list of actions. Expiry is when the list ends. The ledger does not give a duration to copy. A grant without an end is a standing credential. GAP-06 is what a shared standing credential already is.

Revocation is the other part of the grant. The trusted_local row says per-run worker tools are revoked on exit (R-AD-03). Revocation on exit is not a stop. A stop has to halt a run that is still inside its window. B-03's closure test says a stopped worker cannot start new effects, and that a resumed run reconciles uncertain receipts. The card says that test has not been met.

Separation of duties uses a sentence the forge document already prints: agents never submit approvals or switch identity to approve (R-JY-09). The worker does not approve the worker. S-22, told in Chapter 11, is the human form of that rule. An approval that cannot be met honestly is removed, not faked. The cost is another identity to provision and to revoke.
