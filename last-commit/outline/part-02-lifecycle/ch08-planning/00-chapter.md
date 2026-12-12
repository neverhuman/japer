---
chapter: 8
title: "Planning: Workplans and Why the Strongest Model Belongs in the Plan"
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

# Chapter 8. Planning: Workplans and Why the Strongest Model Belongs in the Plan

Split verbatim from `11-part-2-the-lifecycle-in-depth.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Planning · rung: 1,000x · depends on: 7 · evidence: R-AD-04, R-AD-05, R-AD-06, R-AD-15, X-04, S-09, S-13, S-23, S-26 · author inputs: A-17 · draft: S

## Promise

You will be able to break a contract into work orders that small models can pass, and to say why the planning step deserves your strongest model and your own review.

## The month test

Readers let the agent plan and execute in one breath. This chapter separates the two, gives the plan a linter, and shows where a plan error costs the most.

## Story beat

The need for powerful models, argued from mechanism. A plan error is paid for once per leaf.

## Thesis box

T-03 (bible, section 5).

## Agent goals

1. The reader can write a work order and a workplan that pass a lint.
2. The decomposition thesis is stated, argued and marked as untested where it is untested.
3. The reader knows the difference between what a linter can catch in a plan and what only a reviewer can.
4. The reader can recognize work that should not be decomposed.

## Agent instructions

- Thesis T-03 appears in a Thesis box at the head of "The Decomposition Thesis".
- The claim that the strongest model belongs in the plan has a mechanism and no live comparison in the sources (B-04). State it as a thesis. Describe experiment E-2. Print results only if A-17 is satisfied.
- Lint rules are quoted by ID from the source (R-AD-04). Do not invent rule numbers.
- A small-model maker is reported to advise breaking larger tasks down (X-04, S-23). Class: Reported.
- Tier names are generic: frontier, mid, small, your own. No model names.
- One plan that looked right and was wrong is told in full. Use S-26 if the author permits; otherwise the Lab.

## Opening

S-09. A planning agent that finds itself writing code must stop.

## Signature exhibit

One contract and its workplan side by side: seven work orders, owned paths, the check and tier for each leaf, and the lint result.

## Exhibits

Contract and workplan side by side · anatomy of a work order · cost of one plan error by leaf count · a lint result · the planner-by-worker design.

## The Lab

The strongest model drafts a workplan for W-17. The lint rejects it twice: two leaves own the same path, and one leaf has no check. The reviewer then catches what the lint cannot: the predictor leaf assumes UTC. The fixed plan has seven leaves, one writer per path, a check per leaf and a starting tier per leaf. **Artifact:** linted workplan W-17.

## Budget

Ceiling 6100 words: opening 250 · sections 4470 · the Lab 250 · other boxes 780 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-the-decomposition-thesis.md](s01-the-decomposition-thesis.md) | 8.1 The Decomposition Thesis | 350 |
| [s02-key-engineering-considerations-for-planning.md](s02-key-engineering-considerations-for-planning.md) | 8.2 Key Engineering Considerations for Planning | 300 |
| [s03-what-makes-planning-the-hard-part.md](s03-what-makes-planning-the-hard-part.md) | 8.3 What Makes Planning the Hard Part | 350 |
| [s04-the-work-order.md](s04-the-work-order.md) | 8.4 The Work Order | 350 |
| [s05-from-contract-to-workplan.md](s05-from-contract-to-workplan.md) | 8.5 From Contract to Workplan | 420 |
| [s06-planning-with-the-strongest-model.md](s06-planning-with-the-strongest-model.md) | 8.6 Planning with the Strongest Model | 400 |
| [s07-linting-the-plan.md](s07-linting-the-plan.md) | 8.7 Linting the Plan | 350 |
| [s08-reviewing-the-plan.md](s08-reviewing-the-plan.md) | 8.8 Reviewing the Plan | 350 |
| [s09-a-plan-that-looked-right.md](s09-a-plan-that-looked-right.md) | 8.9 A Plan That Looked Right | 350 |
| [s10-where-decomposition-fails.md](s10-where-decomposition-fails.md) | 8.10 Where Decomposition Fails | 400 |
| [s11-measuring-plan-quality.md](s11-measuring-plan-quality.md) | 8.11 Measuring Plan Quality | 250 |
| [s12-whom-you-ll-work-with.md](s12-whom-you-ll-work-with.md) | 8.12 Whom You'll Work With | 200 |
| [s13-undercurrents-and-their-impact-on-planning.md](s13-undercurrents-and-their-impact-on-planning.md) | 8.13 Undercurrents and Their Impact on Planning | 400 |

## Devices

Engine Room: plan lint and import preview, wins and gaps from G-AD, blocker B-04 · Run the Numbers: the cost of one plan error across seven leaves and across seventy · Questions to Ask of any plan · Failure File: overlapping writers · My Advice on where the top tier is worth its price · Asset Note: workplans are reusable decompositions.

## Try it

Take a change that touched more than five files. Write the workplan you wish you had been given. Count the leaves a small model could have passed.

## Human review

The author confirms the thesis wording. A fleet operator checks 8.7 against the pinned lint.

## Where the human stays

Reviewing the plan. This is the new code review.

## Open problems

GAP-01. No published comparison of planner tiers at matched spend.

## Half-life

*Durable:* the work order; one writer per path; lint before execution. *Perishable:* which tier plans best this year.

## Handoff

You have a linted workplan. Chapter 9 gives one leaf to one worker and leaves it alone.

## V4 decision

Reject a plan with a missing prerequisite.

Cross-check these additional sources against the claims in this chapter before approval. L-55a, L-55b, L-55c, L-55d.
