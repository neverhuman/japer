---
chapter: 19
section: "19.4"
slug: supply-chain
words: 250
status: enriched
home_concepts: []
evidence: []
source: "13-part-4-security-ownership-and-what-comes-next.md"
---

# 19.4 Supply Chain

## Job

Teach these beats, in order, and nothing beyond them: Agents choose dependencies; Build provenance and verified installs; Securing the code agents write.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 250 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 19.4.1 Agents choose dependencies

- words: 84
- teach: Agents choose dependencies
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 19.4.2 Build provenance and verified installs

- words: 83
- teach: Build provenance and verified installs
- example: R-JY-16, checksums and a cosign signature against one signer, no default
- must-not: the section Forbidden claims

### 19.4.3 Securing the code agents write

- words: 83
- teach: Securing the code agents write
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

Agents choose dependencies. That clause sits in GAP-07 beside unsolved injection, and it stays [VERIFY]. A worker that can add a package has chosen a supplier. The control is a lockfile a person or a gate can read. The cost is that the worker cannot clear a build by fetching an unreviewed name.

The reference installer installs a release only when it can verify it: checksums, and a cosign signature against one exact signer identity on the release tag (R-JY-16). Release source and signer identity are site values with no default. That is the published design. It is not a finding about every name an agent might add.

X-21 names two published frameworks, DORA metrics and SLSA provenance v1.2. The ledger names them. It does not record a level this forge has met. For code the agent writes, the workcell note says work leaves the cell only as a pull request (R-JY-08). A pull request is a place where a person or a gate can refuse the change. It is not a finding that the diff is sound.
