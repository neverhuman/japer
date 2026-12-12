---
chapter: 17
title: "The First Artifact: From Problem to Committed Solution"
part: "part-03-beyond"
words_ceiling: 4800
pages: 14
budget_opening: 250
budget_sections: 3300
budget_lab: 250
budget_boxes: 650
budget_closing: 350
status: split
source: "12-part-3-beyond-the-lifecycle.md"
---

# Chapter 17. The Single Shot: From Problem to Solution in One Pass

Split verbatim from `12-part-3-beyond-the-lifecycle.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Execution, with the search moved into the weights · rung: 1,000,000x · depends on: 15 · evidence: R-EZ-01, R-EZ-02, R-EZ-03, R-OT-08, X-19, X-25 · author inputs: A-07 · draft: S

## Promise

You will be able to say what a single-shot claim means, test one, and predict what such models would change in a workplan.

## The month test

Readers have heard that new models will "just solve it". This chapter gives the three separate claims hidden in that sentence and a test for each.

## Story beat

The loop of Chapter 15 is paid for once, in training, and collapses into one inference. If it holds, the ladder's top rung changes shape.

## Thesis box

T-07 (bible, section 5).

## Agent goals

1. The reader understands the two places a search can live: in a loop at run time, or in the weights.
2. "Single shot" is defined so that it can be tested.
3. Speed of delivery, novelty and held-out utility are kept apart.
4. The first-artifact test is specified well enough to run.
5. The case for the loop is made at full strength.

## Agent instructions

- Thesis T-07 appears in a Thesis box at the head of "What \"Single Shot\" Means". The campaigns behind this chapter are told in Chapter 16; do not retell them.
- This is the most forward-looking chapter. Its claims are the author's research and are not public. Everything from the author's manuscripts is marked † and worded as "the author's manuscript reports" (R-EZ-01 to R-EZ-03).
- What the manuscripts report, and how to print it: on ten synthetic regression tasks, a median warm request of about 13 ms to fitted source code, ten successful builds, and a median optimized compile under half a second. The manuscript's utility pilot and its source-generation pilot use different designs. Therefore speed and usefulness have not been shown on the same artifact (B-10). Say this in the same paragraph as the numbers.
- A related manuscript reports wins on 353 of 1,649 matched tasks against a strong ensemble baseline. That is about 21%. Its displayed 600-task atlas is selected by outcome. Print the rate with the denominator, and say that the atlas is selected.
- One public study by the author's group is cited by its URL (X-25).
- A published hypernetwork that emits a small classifier's weights from a training set is the nearest public analogue (X-19). Describe it from the paper.
- Nothing here is printed as established until an independent replay exists (A-07, E-7).
- Section 17.9 must leave the reader able to argue against the chapter.

## Opening

Plain. One paragraph: the loop in the last chapter took forty candidates; what if the first answer were already good?

## Signature exhibit

Three claims, three tests: delivery in one pass, novelty, held-out utility, each with its measure and its present evidence.

## Exhibits

Two places to put a search · three claims, three tests · the first-artifact test · break-even between training and run-time search.

## The Lab

The predictor problem is given to a single-shot solver: problem in, executable out. The first artifact, not the best of several, is put through the first-artifact test and the same gate. Against Chapter 15's search at declared budgets, the search scores better and the single shot is far faster. The team uses the single shot for a first draft and search for refinement. **Artifact:** a first-artifact test record. All numbers illustrative.

## Budget

Ceiling 4800 words: opening 250 · sections 3300 · the Lab 250 · other boxes 650 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-two-places-to-put-a-search.md](s01-two-places-to-put-a-search.md) | 17.1 Two Places to Put a Search | 250 |
| [s02-what-self-play-taught.md](s02-what-self-play-taught.md) | 17.2 What Self-Play Taught | 200 |
| [s03-self-play-for-algorithms.md](s03-self-play-for-algorithms.md) | 17.3 Self-Play for Algorithms | 250 |
| [s04-what-single-shot-means.md](s04-what-single-shot-means.md) | 17.4 What "Single Shot" Means | 250 |
| [s05-three-claims-that-get-confused.md](s05-three-claims-that-get-confused.md) | 17.5 Three Claims That Get Confused | 250 |
| [s06-the-first-artifact-test.md](s06-the-first-artifact-test.md) | 17.6 The First-Artifact Test | 450 |
| [s07-the-models-coming-online.md](s07-the-models-coming-online.md) | 17.7 The Models Coming Online | 250 |
| [s08-when-the-single-shot-wins.md](s08-when-the-single-shot-wins.md) | 17.8 When the Single Shot Wins | 250 |
| [s09-the-case-for-the-loop.md](s09-the-case-for-the-loop.md) | 17.9 The Case for the Loop | 250 |
| [s10-what-it-would-change.md](s10-what-it-would-change.md) | 17.10 What It Would Change | 250 |
| [s11-what-is-not-known.md](s11-what-is-not-known.md) | 17.11 What Is Not Known | 250 |
| [s12-the-lifecycle-and-the-undercurrents-in-the-single-shot.md](s12-the-lifecycle-and-the-undercurrents-in-the-single-shot.md) | 17.12 The Lifecycle and the Undercurrents in the Single Shot | 400 |

## Devices

Engine Room: the author's single-shot research, from G-IV, blocker B-10 · Questions to Ask of any single-shot claim · Failure File: an atlas selected by outcome · Run the Numbers: break-even between amortized training and run-time search · Asset Note: a solver is the most compressed form of a generator.

## Try it

Take one "the model just solved it" story you have heard. Write which of the three claims it supports and what evidence the other two would need.

## Human review

An independent researcher replays or declines to endorse. The author decides what may be named. Nothing marked † is printed without A-07.

## Where the human stays

Defining the task families, holding the forbidden-feedback boundary, and judging novelty.

## Open problems

GAP-19. No independent measurement of first commitment, novelty and held-out utility on one artifact.

## Half-life

*Durable:* two places for a search; three claims kept apart; the first-artifact test. *Perishable:* everything else in the chapter.

## Handoff

A search can live in a loop or in the weights. Chapter 18 turns to the scarcest input, a person's attention.

## V4 decision

Separate time to first artifact from utility.

Cross-check these additional sources against the claims in this chapter before approval. B-13, L-05, T-10.

V5 review source for the running exercise — R-EZ-32. Preserve the limits of the observation.
