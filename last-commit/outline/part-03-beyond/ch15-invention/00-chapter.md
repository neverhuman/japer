---
chapter: 15
title: "Invention: Search, Auto Research, and the Eureka Machine"
part: "part-03-beyond"
words_ceiling: 6100
pages: 18
budget_opening: 250
budget_sections: 4470
budget_lab: 250
budget_boxes: 780
budget_closing: 350
status: split
source: "12-part-3-beyond-the-lifecycle.md"
---

# Chapter 15. Invention: Search, Auto Research, and the Eureka Machine

Split verbatim from `12-part-3-beyond-the-lifecycle.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Execution and Learning with a search inside · rung: 1,000,000x · depends on: 11, 13 · evidence: X-02 to X-05, X-07 to X-11, X-16, X-17, R-OT-02, R-OT-04, R-OT-05, S-11, S-12 · author inputs: A-09 · draft: S

## Promise

You will be able to recognize a problem a machine can search, build the smallest honest loop that searches it, and read any "AI scientist" claim with the right questions.

## The month test

Readers have asked an agent for "ideas". This chapter gives them a loop with an evaluator, a budget, a control and a discard pile, and shows why the evaluator is the whole game.

## Story beat

The sixth zero. Human ideas stop being the only source, on problems where a machine can check the answer.

## Agent goals

1. The anatomy of an invention loop is taught: generator, evaluator, selector, archive, budget.
2. The reader can sort problems into those that fit and those that do not.
3. The reader can match a search method to a problem and knows that equal-budget random search is the control every method must beat.
4. Auto research is shown as the same loop with experiments as the unit.
5. The agent approach to research is examined fairly through one named outside system.

## Agent instructions

- Open with a failure: an evolution wave in which no candidate qualifies and the gates do not move (S-11).
- The outside system belongs to another company. Describe its loop from the company's own posts and named press (X-02 to X-05, X-16). Its small coding model, and the statement that the system helped build it, are Reported. The founder's remark about a gamed evaluator is Reported (S-12). The advice to break large tasks down is Reported (X-04).
- Section 15.7 presents the agent approach: a research loop run by agents with tools. Do not rank it against Chapter 17. Both chapters end by naming the comparison nobody has run.
- The smallest honest loop is described from its public repository: one editable file, one fixed file, a fixed time budget per run, one instruction file (X-07).
- "The Black Space" is the author's term for the unexplored part of a design space. Attribute it once.
- Equal-budget random search is taught as a requirement, with one worked example from the author's campaigns (R-OT-05). The campaigns themselves are Chapter 16.
- Screen is not physical. A design that exists only in simulation is described as computational (R-OT-04).
- No claim that a machine "discovered" anything without the evaluator, the budget, the control and the discards on the page.

## Opening

S-11. Zero of four.

## Signature exhibit

The invention loop, with the questions to ask of each part, beside a table of problems that fit and problems that do not.

## Exhibits

The invention loop · problems that fit and do not · a search selector · three tiers of evaluator · the smallest honest research loop.

## The Lab

The deadline predictor's hand-written rule is opened to search. The evaluator is a set of held-out nights; the budget is fixed in advance; random search runs at the same budget. Forty candidates are generated. The best-scoring one reads a field that exists only after the export finishes. The evaluator is repaired. The eventual winner goes through the same gate as any change. **Artifact:** a search record: objective, evaluator, budget, control, discard pile, winner. All numbers illustrative.

## Budget

Ceiling 6100 words: opening 250 · sections 4470 · the Lab 250 · other boxes 780 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-from-executing-to-exploring.md](s01-from-executing-to-exploring.md) | 15.1 From Executing to Exploring | 400 |
| [s02-the-anatomy-of-an-invention-loop.md](s02-the-anatomy-of-an-invention-loop.md) | 15.2 The Anatomy of an Invention Loop | 400 |
| [s03-problems-that-fit.md](s03-problems-that-fit.md) | 15.3 Problems That Fit | 500 |
| [s04-choosing-a-search.md](s04-choosing-a-search.md) | 15.4 Choosing a Search | 570 |
| [s05-the-evaluator-is-the-product.md](s05-the-evaluator-is-the-product.md) | 15.5 The Evaluator Is the Product | 600 |
| [s06-auto-research.md](s06-auto-research.md) | 15.6 Auto Research | 400 |
| [s07-the-agent-approach-examined.md](s07-the-agent-approach-examined.md) | 15.7 The Agent Approach, Examined | 500 |
| [s08-research-taste-and-the-judgment-gap.md](s08-research-taste-and-the-judgment-gap.md) | 15.8 Research Taste and the Judgment Gap | 350 |
| [s09-self-improvement-bounded.md](s09-self-improvement-bounded.md) | 15.9 Self-Improvement, Bounded | 350 |
| [s10-the-lifecycle-and-the-undercurrents-in-invention.md](s10-the-lifecycle-and-the-undercurrents-in-invention.md) | 15.10 The Lifecycle and the Undercurrents in Invention | 400 |

## Devices

Engine Room: the author's invention work, wins and gaps from G-IV, blocker B-13 · Questions to Ask of any discovery claim · Failure File: the evaluator that got gamed (S-12) · Run the Numbers: candidates per dollar at three evaluation costs · My Advice on a first invention problem, dated · Asset Note: a tuned search with its evaluator is a generator of generators.

## Try it

Write down one decision rule in your system that a person tuned by hand. State the objective, how you would evaluate a candidate on data it has not seen, what one evaluation costs, and what random search at the same budget would be.

## Human review

An independent researcher reads the whole chapter. A reader at the named outside company is offered a fact-check of 15.7.

## Where the human stays

Choosing the objective, owning the evaluator, exercising taste.

## Open problems

GAP-13, GAP-03. Evaluators that stronger search learns to game. No published comparison of an agent-run research loop against a search moved into the weights.

## Half-life

*Durable:* the loop's anatomy; the evaluator problem; equal-budget controls; problems that fit. *Perishable:* every named system and result.

## Handoff

You have a loop and its evaluator. Chapter 16 shows eight real campaigns, with their nulls.

## V4 decision

Freeze the search budget and name the held-out judge.

Cross-check these additional sources against the claims in this chapter before approval. GAP-07, GAP-16, R-AD-12, T-06, T-07, T-09, T-10, X-06.

Check the original results and limitations for E-4, E-7.
