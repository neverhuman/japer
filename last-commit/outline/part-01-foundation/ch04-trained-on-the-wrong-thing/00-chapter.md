---
chapter: 4
title: "Trained on the Wrong Thing: Why Models, Code, and Platforms Resist Autonomy"
part: "part-01-foundation"
words_ceiling: 6100
pages: 18
budget_opening: 250
budget_sections: 4600
budget_lab: 250
budget_boxes: 650
budget_closing: 350
status: split
source: "10-part-1-foundation-and-building-blocks.md"
---

# Chapter 4. Trained on the Wrong Thing: Why Models, Code, and Platforms Resist Autonomy

Split verbatim from `10-part-1-foundation-and-building-blocks.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: all · rung: all · depends on: 2, 3 · evidence: X-06, R-AD-06, R-AD-08, R-AD-09, R-AD-19, R-JK-09, S-02, X-02, X-04 · author inputs: A-19 · draft: S

## Promise

You will be able to explain why a capable model still fails inside a real repository, predict how a given tier will fail before you run it, and name the three places where the failure can be fixed.

## The month test

Readers blame the model or the prompt. This chapter gives them a structural diagnosis they can test, and a failure-mode table to predict from.

## Story beat

The book's diagnosis. One cause, three remedies. The next ten chapters are the remedies.

## Thesis box

T-01 (bible, section 5).

## Agent goals

1. A systems engineer gets just enough about models: what the training signal rewards, why capability is a distribution, what a tier is.
2. Each of the five mismatches is stated as a mechanism, a symptom the reader can observe, and a result that would show it is wrong.
3. The three remedies are mapped to the chapters that teach them.
4. The opposing case, that scale will make all of this unnecessary, is made at full strength.
5. Failure modes are taught as classes, each with a countermeasure in the harness.

## Agent instructions

- This is the author's thesis T-01. It appears in a Thesis box at the head of section 4.3 and is argued from mechanism. The evidence is thin; say so in the box.
- Do not state how any named lab trains its models beyond what that lab has published. "Trained on" refers to the public record: very large corpora of human-written code and text, followed by post-training whose details are mostly unpublished. Anything else is Reported or omitted.
- Each mismatch gets the same four parts in the same order: the mismatch, the symptom in a repository, the remedy, the test.
- Section 4.6 gives the case that general methods and scale win and that canon and harness work gets deleted. No rebuttal in that section. Chapter 14 returns to it under "building to delete".
- Explain a time-horizon measure before printing any number from one (X-06).
- Model names, prices and context sizes appear only in dated boxes. Price ratios appear only as a dated exhibit with the source's caveat (R-AD-19).
- S-02 is told in full in Chapter 9. Here it gets two sentences.
- The author reviews the five mismatches before drafting (A-19).

## Opening

Plain. Two sentences of S-02 may come first: a run that exited zero and left the stub in place.

## Signature exhibit

The five mismatches on one page: what the model learned from, what engineering needs, the symptom, the remedy and its chapter.

## Exhibits

Five mismatches on one page · training signal against engineering outcome · model failure-mode table · one diagnosis, three remedies · tier map.

## The Lab

The team writes down how each model tier is likely to fail on each of W-17's three obligations, then seals the predictions. **Artifact:** the sealed failure-prediction matrix.

## Budget

Ceiling 6100 words: opening 250 · sections 4600 · the Lab 250 · other boxes 650 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-just-enough-about-models.md](s01-just-enough-about-models.md) | 4.1 Just Enough About Models | 650 |
| [s02-how-models-fail-in-a-repository.md](s02-how-models-fail-in-a-repository.md) | 4.2 How Models Fail in a Repository | 750 |
| [s03-five-mismatches.md](s03-five-mismatches.md) | 4.3 Five Mismatches | 1100 |
| [s04-one-diagnosis-three-remedies.md](s04-one-diagnosis-three-remedies.md) | 4.4 One Diagnosis, Three Remedies | 650 |
| [s05-what-a-harness-can-and-cannot-fix.md](s05-what-a-harness-can-and-cannot-fix.md) | 4.5 What a Harness Can and Cannot Fix | 450 |
| [s06-the-case-that-scale-solves-it.md](s06-the-case-that-scale-solves-it.md) | 4.6 The Case That Scale Solves It | 550 |
| [s07-reading-capability-claims.md](s07-reading-capability-claims.md) | 4.7 Reading Capability Claims | 450 |

## Devices

Thesis box T-01 · Questions to Ask of any model before giving it work · Failure File: exit zero, stub intact (S-02, two sentences) · Run the Numbers: reliability compounding over a twenty-step task · My Advice on the diagnosis, dated. The default-tier box stays in Chapter 10.

## Try it

Take three failed agent tasks from your team. Assign each to one of the five mismatches, or to none. If most fit none, write down what this chapter is missing.

## Human review

An ML engineer checks 4.1 and 4.2. The author approves the wording of the five mismatches. A skeptic reads 4.6 and says whether it is their case.

## Where the human stays

Deciding which remedy to fund first.

## Open problems

GAP-10, GAP-11. No controlled result yet shows that any of the three remedies raises agent success (B-05, B-09).

## Half-life

*Durable:* failure modes as classes; capability as a distribution; fix the habitat as well as the model. *Perishable:* every statement about what current models can do.

## Handoff

You have a diagnosis and three remedies. Chapter 5 turns them into principles and choices.

## V4 decision

Diagnose the failed layer with a counterexample.

Cross-check these additional sources against the claims in this chapter before approval. D-17, L-23, L-24, L-25, L-26, L-29, L-30.

Check the original results and limitations for E-3, E-4.
