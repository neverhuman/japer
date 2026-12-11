---
chapter: 19
section: "19.3"
slug: containment
words: 250
status: enriched
home_concepts: [containment]
evidence: []
source: "13-part-4-security-ownership-and-what-comes-next.md"
---

# 19.3 Containment

## Job

Teach these beats, in order, and nothing beyond them: Least privilege for a non-human; Network, file system, secrets; Limits that hold whatever the model decides.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 250 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 19.3.1 Least privilege for a non-human

- words: 84
- teach: Least privilege for a non-human
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 19.3.2 Network, file system, secrets

- words: 83
- teach: Network, file system, secrets
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 19.3.3 Limits that hold whatever the model decides

- words: 83
- teach: Limits that hold whatever the model decides
- example: trusted_local as R-AD-03 states it, including what the row does not claim; workcell note R-JY-08 is a dagger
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

Least privilege for a non-human is a grant that names actions and then stops. The Lab's read-only credential is the small case. A customer label says to pause the queue. The pause is not in the grant. The cost is that a legitimate pause needs another identity.

Network, file system, and secrets are the reaches to list. The forge deploy note, as the ledger copies it, describes a workcell: folder-jailed editing with Landlock, seccomp-bpf, no_new_privs, and cgroups v2; no Docker and no sudo; jobs fail closed; work leaves the cell only as a pull request (R-JY-08). The row carries a dagger and was not re-inspected here. A later read reports that managed execution requires a verified Firecracker runner, that native, Docker, or auto selectors return host_launch_denied, and that earlier execution stays suspended until reviewed dispatch is connected. That jail is the design in the body, not the admission path in force at the pin. An action outside the cell does not run.

The harness profile is trusted_local, and it is opt-in (R-AD-03). The row lists one Git worktree per task, commit trailers, a detached verification lane, a serialized merge train, adapters for several provider CLIs and a fake agent, and per-run tools revoked on exit. It does not describe a separate machine. It does not put a hostile host in scope. Revoking a tool on exit does not undo an effect the tool already committed. The row is a dagger, not a fresh test of the profile.
