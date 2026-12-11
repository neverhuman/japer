---
chapter: 9
section: "9.6"
slug: environments-and-sandboxes
words: 400
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 9.6 Environments and Sandboxes

## Job

Teach these beats, in order, and nothing beyond them: One worktree per task; Designing for blast radius; Network, secrets and production access; What isolation the profile gives.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 400 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 9.6.1 One worktree per task

- words: 100
- teach: One worktree per task
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.6.2 Designing for blast radius

- words: 100
- teach: Designing for blast radius
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.6.3 Network, secrets and production access

- words: 100
- teach: Network, secrets and production access
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 9.6.4 What isolation the profile really gives

- words: 100
- teach: What isolation the profile really gives
- example: trusted_local as R-AD-03 states it; general native execution unqualified (R-AD-10, R-AD-22)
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

One worktree per task is the first isolation the trusted_local row lists: one isolated Git worktree, commit trailers, a detached verification lane, a serialized merge train, and per-run tools revoked on exit (R-AD-03). The profile is opt-in. Design the sandbox from the blast radius. Ask what a confused instruction could reach, and remove that reach, as Chapter 19 does with a read-only credential.

Network, secrets, and production access are separate decisions. A worktree does not, by the words of the row, close the network. The forge workcell note describes a tighter cell: folder jail, no Docker, no sudo, fail closed, and work leaves only as a pull request (R-JY-08). That row is a dagger. This book did not re-inspect it. A later read of the same file reports a further limit: managed execution requires a verified Firecracker runner, explicit native, Docker, or auto selectors return host_launch_denied, and earlier execution is suspended until reviewed runner dispatch is connected. Landlock and seccomp-bpf are the design described in the body, not the admission path that read reports as in force. The cost of the tighter cell is that a useful action outside it does not run.

What the profile gives, and what it does not, should be said together. It gives a trusted-local loop. R-AD-10 says production startup leaves general native execution unqualified, and it lists the open gates: production model admission, settlement, restart recovery, distribution, the isolated container runner, and the remote fleet. R-AD-22 says the harness is implemented and verified offline. Phase 3, still to implement and qualify, is the container runner, remote fleet execution, and opt-in live-provider runs of the 12-order benchmark. Offline verification is not that phase. A hostile host is outside the row's claim.
