---
chapter: 14
title: "Specialization: Training the 30–100B Coder on Canonical Code"
part: "part-02-lifecycle"
words_ceiling: 6100
pages: 18
budget_opening: 250
budget_sections: 4470
budget_lab: 250
budget_boxes: 780
budget_closing: 350
status: split
source: "11-part-2-the-lifecycle-in-depth.md"
---

# Chapter 14. Specialization: Training the 30–100B Coder on Canonical Code

Split verbatim from `11-part-2-the-lifecycle-in-depth.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Learning · rung: 100,000x · depends on: 6, 10, 13 · evidence: R-AD-08, R-AD-09, X-02, X-03, X-04, X-12, X-13, X-14, X-20, X-24 · author inputs: A-05 · draft: S

## Promise

You will be able to decide whether tuning a small open-weight coding model on your own canonical code is worth doing, how to do it, and what result would let it take traffic.

## The month test

Readers assume fine-tuning is for labs. This chapter shows when a team should consider it, what it costs, and the experiment that decides.

## Story beat

The fifth zero's boldest bet, presented as a hypothesis with its mechanism and its test.

## Thesis box

T-06 (bible, section 5).

## Agent goals

1. The claim is stated precisely: a canon shrinks the space a model must learn, so a smaller model can be good enough on it.
2. The reader can choose among context, harness change and tuning.
3. Base model choice, data, methods and serving are taught at decision level.
4. The proof design is concrete: canon by tuning, on held-out repository families.
5. Promotion is earned: shadow, canary, traffic.

## Agent instructions

- This chapter is the third of the three remedies named in Chapter 4. Thesis T-06 appears in a Thesis box at the head of "The Claim".
- The author considers this a major win. In print it is a hypothesis: no training run, dataset or evaluation is in the sources (A-05, B-09). Say what is in the sources: a tier slot and a qualification procedure (R-AD-08, R-AD-09).
- External work on small repository specialists and reinforcement tuning is cited from primary sources with each paper's own boundary (X-12, X-13, X-14, X-20). Do not generalize from them.
- A 40-billion-parameter laptop coding model is Reported, with the vendor's claims attributed (X-02, X-03).
- Parameter counts are a range, not a recommendation. Explain total against active parameters.
- Never claim parity with a hosted tier.
- Experiment E-4 is described in full.

## Opening

Plain, or the dated release of a laptop-class coding model (X-02), as Reported.

## Signature exhibit

The two-by-two that would prove it: canonical against legacy code, base against tuned model, with the outcome measures and what each cell would mean.

## Exhibits

The two-by-two that would prove it · context, harness or weights: a decision tree · the curriculum pipeline · shadow, canary, traffic · break-even volume.

## The Lab

A specialist tuned on canonical episodes shadows the cheapest hosted tier on leaves like W-17's. It passes fewer leaves and costs less per attempt. Promotion is held; it keeps shadow traffic. **Artifact:** a model card and a promotion record. All numbers illustrative.

## Budget

Ceiling 6100 words: opening 250 · sections 4470 · the Lab 250 · other boxes 780 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-the-claim.md](s01-the-claim.md) | 14.1 The Claim | 270 |
| [s02-key-engineering-considerations-for-specialization.md](s02-key-engineering-considerations-for-specialization.md) | 14.2 Key Engineering Considerations for Specialization | 300 |
| [s03-when-tuning-wins.md](s03-when-tuning-wins.md) | 14.3 When Tuning Wins | 350 |
| [s04-why-a-canon-shrinks-the-problem.md](s04-why-a-canon-shrinks-the-problem.md) | 14.4 Why a Canon Shrinks the Problem | 350 |
| [s05-choosing-a-base.md](s05-choosing-a-base.md) | 14.5 Choosing a Base | 350 |
| [s06-the-curriculum-is-the-standard.md](s06-the-curriculum-is-the-standard.md) | 14.6 The Curriculum Is the Standard | 350 |
| [s07-methods.md](s07-methods.md) | 14.7 Methods | 350 |
| [s08-rewards-you-can-verify.md](s08-rewards-you-can-verify.md) | 14.8 Rewards You Can Verify | 250 |
| [s09-serving-the-own-model-tier.md](s09-serving-the-own-model-tier.md) | 14.9 Serving the Own-Model Tier | 350 |
| [s10-proving-it.md](s10-proving-it.md) | 14.10 Proving It | 350 |
| [s11-let-a-better-model-earn-traffic.md](s11-let-a-better-model-earn-traffic.md) | 14.11 Let a Better Model Earn Traffic | 350 |
| [s12-supply-risk-and-building-to-delete.md](s12-supply-risk-and-building-to-delete.md) | 14.12 Supply Risk and Building to Delete | 250 |
| [s13-whom-you-ll-work-with.md](s13-whom-you-ll-work-with.md) | 14.13 Whom You'll Work With | 200 |
| [s14-undercurrents-and-their-impact-on-specialization.md](s14-undercurrents-and-their-impact-on-specialization.md) | 14.14 Undercurrents and Their Impact on Specialization | 400 |

## Devices

Engine Room: the own-model tier, from G-TN, blocker B-09 · Questions to Ask before tuning anything · Failure File: exit 0, verification 1, from the qualification side (points to Chapter 9) · Run the Numbers: break-even volume for a tuned tier · My Advice on when to start, dated · Asset Note: weights tuned on your canon are the generator's most valuable and most perishable part.

## Try it

Count last month's accepted agent trajectories that you have the right to train on. If the answer is unknown, that is the finding.

## Human review

An ML engineer who has run tuning in production reads the whole chapter. The author approves the claim's wording.

## Where the human stays

Owning the evaluators, the rights and the promotion decision.

## Open problems

GAP-11, GAP-12. No published evidence that a canon-tuned small coder matches a hosted tier.

## Half-life

*Durable:* cheapest place first; prove before promoting; rights before training. *Perishable:* parameter counts, base models, methods.

## Handoff

The system improves on work it was given. Part III turns to work nobody specified.

## V4 decision

Price qualification and drift against repeated workload.

Cross-check these additional sources against the claims in this chapter before approval. B-07, L-100, L-101, L-102, L-95, L-96, L-97, L-98, L-99, R-AD-18, X-16.

Check the original results and limitations for E-1, E-3.
