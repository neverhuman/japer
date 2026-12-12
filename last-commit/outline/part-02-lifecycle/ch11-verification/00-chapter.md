---
chapter: 11
title: "Verification: Who Tests the Test?"
part: "part-02-lifecycle"
words_ceiling: 6800
pages: 20
budget_opening: 250
budget_sections: 5300
budget_lab: 250
budget_boxes: 650
budget_closing: 350
status: split
source: "11-part-2-the-lifecycle-in-depth.md"
---

# Chapter 11. Verification: Who Tests the Test?

Split verbatim from `11-part-2-the-lifecycle-in-depth.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Verification · rung: 10,000x · depends on: 6, 7 · evidence: R-JK-03, R-JK-11, R-JK-12, R-AD-02, R-AD-05, R-AD-14, R-JY-02, R-JY-12, S-08, S-22 · author inputs: none · draft: S

## Promise

You will be able to build a gate that catches a change whose every check is green and whose behavior is wrong, and to decide what no longer needs to be read by a person.

## The month test

Readers review agent diffs until they stop reading them. This chapter gives them something better than reading: a hierarchy of evidence, receipts, and a way to test the gate itself.

## Story beat

The fourth zero. Human review of every change ends only where independent verification can take its place.

## Agent goals

1. The reader can rank evidence and say what each kind does and does not show.
2. A receipt and a merge witness are concrete enough to implement.
3. The reader can test a gate with seeded faults.
4. "Verification without reading" is examined, with what is lost.
5. Risk tiers decide where a person still reads.

## Agent instructions

- This chapter owns "Score is posture. Witness is decision." (R-JK-03). Use it exactly.
- The auditor is static: it reads code and configuration without running anything (R-JK-11). A static audit cannot see behavior. Say so.
- The seeded-fault suite is offline (R-AD-05). Do not describe it as a production result.
- Section 11.10 gives the case for unattended delivery and the case against at equal length.
- Section 11.11 is about comprehension debt. Treat it as a cost, not a moral failing.
- S-22 is told with its lesson: a control that cannot be met honestly should be removed in the open, not faked.

## Opening

S-22. An approval removed, not faked.

## Signature exhibit

The hierarchy of evidence, from "the worker says so" to "it stayed in production", beside the anatomy of one receipt.

## Exhibits

Hierarchy of evidence · anatomy of a receipt · a merge witness · catalog of green failures · risk tiers for review.

## The Lab

Every check on W-17 is green. The protected oracle fails. The worker deduplicated warnings on the export attempt alone, so a revised deadline produced no new warning. The visible tests passed because the worker wrote them. The gate is then tested: eight seeded faults, and it must reject all eight. **Artifact:** the merge witness for W-17 with one failed receipt, and the gate's seeded-fault result.

## Budget

Ceiling 6800 words: opening 250 · sections 5300 · the Lab 250 · other boxes 650 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-the-review-bottleneck.md](s01-the-review-bottleneck.md) | 11.1 The Review Bottleneck | 400 |
| [s02-key-engineering-considerations-for-verification.md](s02-key-engineering-considerations-for-verification.md) | 11.2 Key Engineering Considerations for Verification | 300 |
| [s03-a-hierarchy-of-evidence.md](s03-a-hierarchy-of-evidence.md) | 11.3 A Hierarchy of Evidence | 400 |
| [s04-receipts.md](s04-receipts.md) | 11.4 Receipts | 400 |
| [s05-the-merge-witness.md](s05-the-merge-witness.md) | 11.5 The Merge Witness | 400 |
| [s06-false-green.md](s06-false-green.md) | 11.6 False Green | 500 |
| [s07-who-tests-the-test.md](s07-who-tests-the-test.md) | 11.7 Who Tests the Test? | 800 |
| [s08-simulation-and-digital-twins.md](s08-simulation-and-digital-twins.md) | 11.8 Simulation and Digital Twins | 350 |
| [s09-risk-tiered-review.md](s09-risk-tiered-review.md) | 11.9 Risk-Tiered Review | 400 |
| [s10-verification-without-reading-examined.md](s10-verification-without-reading-examined.md) | 11.10 Verification Without Reading, Examined | 400 |
| [s11-comprehension-as-an-asset.md](s11-comprehension-as-an-asset.md) | 11.11 Comprehension as an Asset | 350 |
| [s12-whom-you-ll-work-with.md](s12-whom-you-ll-work-with.md) | 11.12 Whom You'll Work With | 200 |
| [s13-undercurrents-and-their-impact-on-verification.md](s13-undercurrents-and-their-impact-on-verification.md) | 11.13 Undercurrents and Their Impact on Verification | 400 |

## Devices

Engine Room: the auditor and the fleet's verification rules, wins and gaps from G-JK and G-AD, blocker B-01 · Questions to Ask of any green build · Failure File: "Never invent hashes" (S-08) · Run the Numbers: reviewer-hours against changes per day at each rung · Asset Note: the oracle and the gate are the part of the generator that says no.

## Try it

Seed three faults into a branch: a wrong boundary, a deleted assertion, a check that never runs. See which your pipeline catches.

## Human review

A test engineer reads 11.6 and 11.7. The author confirms the stance in 11.10.

## Where the human stays

Owning the oracle and the risk tiers.

## Open problems

GAP-02, GAP-03, GAP-14. Behavioral acceptance independent of the fleet (B-01). Judgment-heavy work has no oracle.

## Half-life

*Durable:* the hierarchy of evidence; receipts; doer and judge apart; testing the gate. *Perishable:* specific verifiers and thresholds.

## Handoff

A change has earned a witness. Chapter 12 carries it to production and back.

## V4 decision

Inject a fault the worker cannot certify away.

Cross-check these additional sources against the claims in this chapter before approval. L-71, L-72, L-73, L-74, L-75, L-76, L-77, R-AD-01, R-AD-04, R-AD-22, R-JK-01, R-JK-02, X-01, X-06.

Check the original results and limitations for E-1.

V5 review source for the running exercise — R-JK-31. Preserve the limits of the observation.
