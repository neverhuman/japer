---
chapter: 5
title: "Designing Good Agentic Architecture"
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

# Chapter 5. Designing Good Agentic Architecture

Split verbatim from `10-part-1-foundation-and-building-blocks.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: all · rung: all · depends on: 2, 3, 4 · evidence: bible sections 4.5 and 6; R-AD-01, R-JK-13, R-JY-01, R-JY-02, R-JY-05, R-JY-13, R-VX-07, X-23, M-07, M-08 · author inputs: A-04 · draft: C

## Promise

You will be able to review an agentic architecture against twelve principles, and choose models, tools and platforms by asking what makes wrong code cheapest to reject.

## The month test

Readers have opinions about tools. Few have a test for an architecture that survives a change of tool, or a way to tell a durable choice from a perishable one.

## Story beat

Principles before parts, then one question for every choice.

## Agent goals

1. Each principle is one sentence, one paragraph of reasoning and one violation smell.
2. The reader can sketch seven architectures and say when each fits.
3. One question organizes every technology choice.
4. The reference stack appears once, as one example, with its missing pieces marked.

## Agent instructions

- One paragraph per principle, about 120 words: the principle, why it holds, and its violation smell. The wording of the twelve principles is in the bible and does not change.
- The form of section 5.2 is an acknowledged debt to the model book's architecture chapter. The principles are this book's own.
- Each contested choice ends with a My Advice box: first person, dated, after the alternative's best case.
- Platform choice here is a checklist of what to demand. Chapter 12 is the deep treatment. Incumbent platforms are described only by what their own documentation says (X-23). No parity statement about any forge without a matrix (A-04).
- Section 5.7 gives each reference system one paragraph with its status as in the bible, section 6. No selling.
- Two other books cover harness engineering and enterprise adoption (M-07, M-08). Name them as further reading. Do not criticize them.

## Opening

Plain. An architecture review in which every component worked and the system did not may come first if the author supplies it (`[SCENE]`).

## Signature exhibit

Twelve principles on one page, each with its violation smell.

## Exhibits

Twelve principles with violation smells · control plane and data plane · seven architecture types · durable versus perishable by layer · the reference stack with its gaps.

## The Lab

W-17's proposed design fails two principles: the doer and the judge share a test file, and the queue credential is broader than read-only. The team then makes three choices: a language for the service, where the predictor runs, and a notification sink. Two sinks are rejected because they can neither deduplicate nor reconcile an uncertain delivery. **Artifact:** the twelve-principle review sheet and a decision record with review horizons.

## Budget

Ceiling 6100 words: opening 250 · sections 4600 · the Lab 250 · other boxes 650 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-what-is-agentic-architecture.md](s01-what-is-agentic-architecture.md) | 5.1 What Is Agentic Architecture? | 350 |
| [s02-principles-of-good-agentic-architecture.md](s02-principles-of-good-agentic-architecture.md) | 5.2 Principles of Good Agentic Architecture | 1500 |
| [s03-major-architecture-concepts.md](s03-major-architecture-concepts.md) | 5.3 Major Architecture Concepts | 550 |
| [s04-types-of-agentic-architecture.md](s04-types-of-agentic-architecture.md) | 5.4 Types of Agentic Architecture | 500 |
| [s05-choosing-technologies-the-one-question.md](s05-choosing-technologies-the-one-question.md) | 5.5 Choosing Technologies: The One Question | 400 |
| [s06-choosing-models-and-platforms.md](s06-choosing-models-and-platforms.md) | 5.6 Choosing Models and Platforms | 400 |
| [s07-a-reference-stack-with-its-gaps.md](s07-a-reference-stack-with-its-gaps.md) | 5.7 A Reference Stack, with Its Gaps | 300 |
| [s08-who-s-involved-with-designing-an-agentic-architecture.md](s08-who-s-involved-with-designing-an-agentic-architecture.md) | 5.8 Who's Involved with Designing an Agentic Architecture? | 200 |
| [s09-undercurrents-and-their-impact-on-architecture-and-technology-choice.md](s09-undercurrents-and-their-impact-on-architecture-and-technology-choice.md) | 5.9 Undercurrents and Their Impact on Architecture and Technology Choice | 400 |

## Devices

Questions to Ask: a twelve-question review · Failure File: a principle violated in production · Engine Room: the reference stack on one page, from the G-registers · My Advice on durable versus perishable, and on platforms, both dated · Run the Numbers: the opportunity cost of a framework migration.

## Try it

Run the twelve-question review on one agent system you operate and record the first principle it breaks. Then list each layer of your stack, mark it durable or perishable, and write the date you will next re-evaluate it.

## Human review

The author confirms the wording of the twelve principles and signs each My Advice with its date.

## Where the human stays

Every one-way-door decision.

## Open problems

No single open reference implementation covers all six stages. No neutral benchmark exists for whole harnesses. Parity between forges is asserted more often than tabulated.

## Half-life

*Durable:* the principles, the concepts, the one question. *Perishable:* the tooling behind each architecture type, every My Advice verdict, every price and model name.

## Handoff

You can judge an architecture. Part II builds one, starting beneath the lifecycle with the codebase.

## V4 decision

Locate the interlock that survives a disobedient worker.

Cross-check these additional sources against the claims in this chapter before approval. D-17, L-31, L-32, L-33, L-34, L-35.

Check the original results and limitations for E-1, E-3, E-5, E-8.
