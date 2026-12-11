---
chapter: 11
section: "11.13"
slug: undercurrents-and-their-impact-on-verification
words: 400
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 11.13 Undercurrents and Their Impact on Verification

## Job

Teach these beats, in order, and nothing beyond them: Accountability: who owns the gate; Security: the verifier as a target; Provenance: receipts; Observability: seeing why a change was refused; Economics: the price of a check against the price of a miss; Entropy: a canon makes checks cheaper.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 400 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 11.13.1 Accountability: who owns the gate

- words: 67
- teach: Accountability: who owns the gate
- example: S-22, remove a control in the open rather than fake it (R-AD-21)
- must-not: the section Forbidden claims

### 11.13.2 Security: the verifier as a target

- words: 67
- teach: Security: the verifier as a target
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.13.3 Provenance: receipts

- words: 67
- teach: Provenance: receipts
- example: S-08, "Never invent hashes" (R-AD-14)
- must-not: the section Forbidden claims

### 11.13.4 Observability: seeing why a change was refused

- words: 67
- teach: Observability: seeing why a change was refused
- example: constructed W-17 witness with one failed receipt
- must-not: the section Forbidden claims

### 11.13.5 Economics: the price of a check against the price of a miss

- words: 66
- teach: Economics: the price of a check against the price of a miss
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.13.6 Entropy: a canon makes checks cheaper

- words: 66
- teach: Entropy: a canon makes checks cheaper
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

Accountability. A named person owns the gate, the oracle, and the risk list. The witness names a decision. The owner names the rules that made the decision possible. When a control cannot be met honestly, that owner removes it in the open (S-22). The removal is the record. A manufactured approval is not a record.

Security. The verifier is a target. A worker that can edit the oracle, or switch identities to manufacture an approval, can grade its own change. The order in R-AD-21 forbids that switch. Chapter 19 treats the threat. This section marks the pair: the control, and the cost of keeping the identities apart.

Provenance. Receipts bind check, revision, result, and identity. A decision without those four cannot be audited later. S-08 forbids inventing the hash that would make the binding look finished.

Observability. A refusal has to be readable. The failed receipt on the constructed W-17 witness says which check failed. A block with no receipt is a queue nobody can explain. The Lab artifact exists so a person can see the refusal without asking the worker to narrate it.

Economics. The price of a check is set beside the price of a miss. This book does not print either price. The comparison is how a team chooses a tier. A cheap check the worker can edit is not cheap once the miss is counted. No number in this section is a measured saving.

Entropy. A canon makes the static checks cheaper to repeat, because the same patterns recur and the auditor can read them without running the program (R-JK-11). That mechanism stays in the static lane. It does not extend to behavior. B-01 remains the gap between a conforming diff and an accepted behavior.
