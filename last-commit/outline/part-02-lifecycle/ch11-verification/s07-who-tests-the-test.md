---
chapter: 11
section: "11.7"
slug: who-tests-the-test
words: 800
status: enriched
home_concepts: []
evidence: []
source: "11-part-2-the-lifecycle-in-depth.md"
---

# 11.7 Who Tests the Test?

## Job

Teach these beats, in order, and nothing beyond them: Protected oracles in practice; Seeded faults and mutation; An independent verifier with a different model and a different context; When verifiers collude.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 800 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 11.7.1 Protected oracles in practice

- words: 200
- teach: Protected oracles in practice
- example: three failures named with the oracle: the worker can read it, edit it, or wrote it
- must-not: the section Forbidden claims

### 11.7.2 Seeded faults and mutation

- words: 200
- teach: Seeded faults and mutation
- example: offline suite F1 through F8 against named invariants (R-AD-05); the Lab's eight rejections are a constructed requirement
- must-not: the section Forbidden claims

### 11.7.3 An independent verifier with a different model and a different context

- words: 200
- teach: An independent verifier with a different model and a different context
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 11.7.4 When verifiers collude

- words: 200
- teach: When verifiers collude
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

- [ ] The draft is at or under 800 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

A protected oracle is a check the worker cannot read, cannot edit, and did not write. Those are the three ways protection fails. In practice the protection is a permission and a place. The expected result lives where the worker's credential cannot read it. The file mode, or the review rule, stops the worker from editing it. A different person, or a held-out suite, writes it. If any of the three is false, the oracle is a visible test with a serious name.

Seeded faults test the gate rather than the change. You insert a known defect and require the gate to reject it. The Lab uses eight seeded faults and requires the constructed gate to reject all eight. That sentence is a station requirement. It is not a log of a run.

Admiralty keeps an offline suite, F1 through F8, against named invariants (R-AD-05). The named invariants are these. A failed check is never accepted. A scope violation is rejected. A tree-mutating check is rejected. Two writers are prevented. Crash recovery does not burn attempts. 30 idle minutes produce zero model launches. Overlap is serialized. Pool backoff holds. The suite uses real Git and SQLite paths and a fake provider. It is offline. It is not a production result. The 12-order comparative benchmark beside it is opt-in. The release notes list live-provider runs as still to implement, and the pin holds no benchmark result file. A reader who cites that suite as a fleet outcome has left the row.

Mutation is the same idea with the defect chosen by a tool. A mutant that survives is a check that did not look at the changed behavior. This book has no mutation score to print.

An independent verifier uses a different model and a different context from the worker. Difference is the point. A second copy of the same prompt, on the same checkout, with the same tools, can share the same mistake. Jankurai's conformance lane holds 10 fixture directories and 12 historical expected files, and a list of gaps follows that lane (R-JK-12). The count is the size of the fixture set in the standard's mission document. The judge of the count is that document. The boundary is the gap list that follows the fixtures. The count is not a pass rate.

Verifiers collude when they share a context, a tool, or a reason to turn a red check green. A worker that can edit the oracle is grading its own change. Two models that both read the worker's test can agree with the worker. The standing order against invented hashes (S-08) exists because a verifier under pressure may fill a missing receipt rather than fail. The control is separation: a different context, no write access to the oracle, and a decision set that includes block.

GAP-03 stays open. Work with no oracle, including judgment-heavy work, has nothing for this machinery to hide. X-06 is the cited source, not a result of this book. B-01 remains the blocker for behavioral acceptance independent of the fleet.
