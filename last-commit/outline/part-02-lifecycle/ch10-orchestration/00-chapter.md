---
chapter: 10
title: "Orchestration: Fleets, Routing, and the 97% Question"
part: "part-02-lifecycle"
words_ceiling: 7500
pages: 22
budget_opening: 250
budget_sections: 5870
budget_lab: 250
budget_boxes: 780
budget_closing: 350
status: split
source: "11-part-2-the-lifecycle-in-depth.md"
---

# Chapter 10. Orchestration: Fleets, Routing, and the 97% Question

Split verbatim from `11-part-2-the-lifecycle-in-depth.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Execution at scale · rung: 1,000x · depends on: 3, 8, 9 · evidence: R-AD-01, R-AD-06, R-AD-07, R-AD-11, R-AD-12, R-AD-17 to R-AD-21, S-01, S-07, S-13, S-15, S-16, S-21 · author inputs: A-01, A-10, A-12, A-13 · draft: S · **anchor chapter**

## Promise

You will be able to run many workers under one controller, start every task at the cheapest capable tier, and report what the fleet finished in a sentence that survives an audit.

## The month test

Readers run two or three agents in parallel and feel fast. This chapter gives them the coordination cost, a routing rule, and the difference between four things all called "completed".

## Story beat

The third zero, and the book's most valuable page: a real count, shown with everything it leaves out.

## Thesis box

T-04 (bible, section 5).

## Agent goals

1. The reader understands why adding agents adds coordination cost, and how one writer per path limits it.
2. The routing ladder is taught as a rule: start cheap, move up only on objective failure.
3. The reader can reproduce the count behind the headline and state its five companions.
4. The reader can define a cohort before routing.
5. Cost per validated outcome becomes the reader's unit.

## Agent instructions

- Thesis T-04 appears in a Thesis box at the head of "The 97% Question". The count has a 95% Wilson interval of 93.7% to 98.5%; print the interval with the count.
- The figure is printed only as this scoped sentence: 216 of 223 tasks first judged on the cheapest hosted tier passed, on one day, as judged by the fleet's own leads. The label and routing boundaries in ledger section 9, including 31, 192, 247, and 24, stay in the prose of section 10.6 and are not added to the figure.
- Print what it leaves out in the same exhibit: 128 of 351 judged tasks were first judged on another tier or provider; five of the seven non-passes later passed on the same tier; the pass labels are self-reported; the metric's own dictionary entry warns against presenting it as independently verified (R-AD-07); the dashboard prints 96.8 (R-AD-17).
- Tokens were recorded on 4 of 683 rows for that tier. "Low token budget" has no support yet and appears only inside the Thesis box (A-10).
- The claim that 97% of coding tasks *can* be completed on that tier is the author's thesis T-04 until experiment E-1 reports. It is printed only in the Thesis box.
- Model and project names appear only in a dated exhibit, with the author's permission (A-18). Credit rates appear only as a dated exhibit with the source's caveat (R-AD-19).
- Do not claim the fleet beats a single agent (A-12) or any scale figure (A-13).
- Tell S-01 with its date and time. It is the best scene in the book.

## Opening

S-01. The night the default changed.

## Signature exhibit

The count behind the headline, by project, with the tasks first judged elsewhere and the metric's warning label; beside it, the table "Four things called completed".

## Exhibits

The count behind the headline · four things called "completed" · the routing ladder · a cohort record · cost per validated outcome.

## The Lab

A cohort record is written before routing. W-17's seven leaves run in the fleet. Five pass first at the cheapest tier. One escalates after two objective failures. One is declined by the router because it touches the unowned legacy queue client, and goes to a person. **Artifact:** the cohort record and the cost-per-validated-outcome sheet for W-17. All numbers illustrative.

## Budget

Ceiling 7500 words: opening 250 · sections 5870 · the Lab 250 · other boxes 780 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-the-mythical-agent-month.md](s01-the-mythical-agent-month.md) | 10.1 The Mythical Agent-Month | 400 |
| [s02-key-engineering-considerations-for-orchestration.md](s02-key-engineering-considerations-for-orchestration.md) | 10.2 Key Engineering Considerations for Orchestration | 300 |
| [s03-the-single-controller-fleet.md](s03-the-single-controller-fleet.md) | 10.3 The Single-Controller Fleet | 400 |
| [s04-attention-as-a-budget.md](s04-attention-as-a-budget.md) | 10.4 Attention as a Budget | 400 |
| [s05-start-cheap-the-routing-ladder.md](s05-start-cheap-the-routing-ladder.md) | 10.5 Start Cheap: The Routing Ladder | 450 |
| [s06-the-97-percent-question.md](s06-the-97-percent-question.md) | 10.6 The 97% Question | 920 |
| [s07-four-things-called-completed.md](s07-four-things-called-completed.md) | 10.7 Four Things Called "Completed" | 450 |
| [s08-defining-a-cohort-before-you-route.md](s08-defining-a-cohort-before-you-route.md) | 10.8 Defining a Cohort Before You Route | 450 |
| [s09-cost-per-validated-outcome.md](s09-cost-per-validated-outcome.md) | 10.9 Cost per Validated Outcome | 400 |
| [s10-when-cheap-is-wrong.md](s10-when-cheap-is-wrong.md) | 10.10 When Cheap Is Wrong | 400 |
| [s11-fleet-pathologies.md](s11-fleet-pathologies.md) | 10.11 Fleet Pathologies | 300 |
| [s12-operating-the-fleet.md](s12-operating-the-fleet.md) | 10.12 Operating the Fleet | 400 |
| [s13-whom-you-ll-work-with.md](s13-whom-you-ll-work-with.md) | 10.13 Whom You'll Work With | 200 |
| [s14-undercurrents-and-their-impact-on-orchestration.md](s14-undercurrents-and-their-impact-on-orchestration.md) | 10.14 Undercurrents and Their Impact on Orchestration | 400 |

## Devices

Engine Room: the reference fleet, wins and gaps from G-AD, blockers B-01 and B-02 · Run the Numbers: lanes bought by a 20-to-1 and a 100-to-1 price ratio, dated · Questions to Ask of any completion rate · Failure File: the metric with a warning label (S-07) · My Advice on the default tier · Asset Note: the routing ledger is evidence only if the cohort was fixed first.

## Try it

For one week, record for every delegated task the first tier tried, who judged the result, and whether it was still in production fourteen days later. Report all four "completed" rates.

## Human review

The author approves every printed number and name. A statistician checks the exhibit against the public export and the tally script.

## Where the human stays

Owning the fleet, fixing the cohort, and reading the exceptions.

## Open problems

GAP-01, GAP-02, GAP-05, GAP-17. Plans still need the strongest model and a human review. Self-reported success. No composed, qualified production path for native coding execution. No token budget; no cohort covering all incoming orders; no fleet-versus-single-agent run.

## Half-life

*Durable:* start cheap; cohort before routing; four meanings of completed; cost per validated outcome. *Perishable:* every price, tier name and rate.

## Handoff

The fleet reports that it is done. Chapter 11 asks who says so.

## V4 decision

Cap the queue at the attention available to judge it.

Cross-check these additional sources against the claims in this chapter before approval. B-03, B-04, R-AD-02, R-AD-03, R-AD-04, R-AD-05, R-AD-09, R-AD-10, R-AD-14, R-AD-16, R-AD-22, R-JY-06, R-JY-07, S-10.

Check the original results and limitations for E-2.
