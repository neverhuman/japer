---
chapter: 7
title: "Intent: Contracts, Authority, and Protected Oracles"
part: "part-02-lifecycle"
words_ceiling: 5400
pages: 16
budget_opening: 250
budget_sections: 4030
budget_lab: 250
budget_boxes: 520
budget_closing: 350
status: split
source: "11-part-2-the-lifecycle-in-depth.md"
---

# Chapter 7. Intent: Contracts, Authority, and Protected Oracles

Split verbatim from `11-part-2-the-lifecycle-in-depth.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Intent · rung: 100x · depends on: 2, 5, 6 · evidence: R-JK-13, R-AD-02, R-AD-14, R-AD-15, S-08 · author inputs: none · draft: S

## Promise

You will be able to turn a spoken request into a contract an agent can execute and cannot quietly redefine.

## The month test

A daily agent user writes prompts. This chapter replaces the prompt with a contract, an oracle the worker cannot touch, and a written grant of authority.

## Story beat

The source of truth moves from code to intent. The first piece of the generator is made.

## Agent goals

1. The reader can write outcomes, constraints, non-goals and delegated authority for a real request.
2. The reader understands why a check the worker can read or edit is not a check.
3. Authority is treated as part of intent: what may be touched, spent and decided without asking.
4. Spec-driven workflows are shown with their failure modes, not as a cure.

## Agent instructions

- Teach from the reader's own requests. The Lab is the worked example, not the lesson.
- Give one complete contract on one page. Keep it under 40 lines.
- "Protected oracle" is defined in the bible. Show three ways protection fails: the worker can read it, the worker can edit it, the worker wrote it.
- Section 7.9 is a catalog of spec failures with one sourced or Lab example each.
- Do not claim that specifications remove the need for verification. Point to Chapter 11.

## Opening

Plain. The three sentences from Chapter 1 and the four meanings of "once".

## Signature exhibit

Contract W-17 on one page, with each line tied to the check that will verify it.

## Exhibits

Contract W-17 with its checks · three ways protection fails · an authority grant · catalog of specification failures.

## The Lab

The contract becomes executable. Each of the three obligations gets acceptance examples, including a deadline revised after the first warning and a customer whose deadline is in another time zone. The product owner holds a protected oracle the workers will never see. The authority grant gives a read-only queue credential, one notification sink and a spending cap. **Artifact:** the executable contract, the protected oracle and the authority grant.

## Budget

Ceiling 5400 words: opening 250 · sections 4030 · the Lab 250 · other boxes 520 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-where-the-source-of-truth-moves.md](s01-where-the-source-of-truth-moves.md) | 7.1 Where the Source of Truth Moves | 350 |
| [s02-key-engineering-considerations-for-intent.md](s02-key-engineering-considerations-for-intent.md) | 7.2 Key Engineering Considerations for Intent | 300 |
| [s03-writing-intent.md](s03-writing-intent.md) | 7.3 Writing Intent | 480 |
| [s04-contracts-first.md](s04-contracts-first.md) | 7.4 Contracts First | 400 |
| [s05-executable-specifications.md](s05-executable-specifications.md) | 7.5 Executable Specifications | 350 |
| [s06-protected-oracles.md](s06-protected-oracles.md) | 7.6 Protected Oracles | 400 |
| [s07-delegated-authority.md](s07-delegated-authority.md) | 7.7 Delegated Authority | 400 |
| [s08-design-in-the-loop.md](s08-design-in-the-loop.md) | 7.8 Design in the Loop | 350 |
| [s09-how-specifications-fail.md](s09-how-specifications-fail.md) | 7.9 How Specifications Fail | 400 |
| [s10-whom-you-ll-work-with.md](s10-whom-you-ll-work-with.md) | 7.10 Whom You'll Work With | 200 |
| [s11-undercurrents-and-their-impact-on-intent.md](s11-undercurrents-and-their-impact-on-intent.md) | 7.11 Undercurrents and Their Impact on Intent | 400 |

## Devices

Questions to Ask before delegating anything · Failure File: a contract with no non-goals · Asset Note: contracts and oracles are the first components of the generator · From the Floor: a product owner on deciding what "once" means.

## Try it

Take one request from this week. Write its contract in under 40 lines. Then list which lines the worker could redefine without your noticing.

## Human review

A product owner reads the contract and says whether they would sign it.

## Where the human stays

Stating the outcome, resolving ambiguity, granting authority.

## Open problems

GAP-03: work with no oracle. No standard format for delegated authority.

## Half-life

*Durable:* contract = intent + check; protected oracles; authority as part of intent. *Perishable:* specification tooling and file formats.

## Handoff

You have a contract and an oracle. Chapter 8 divides the contract into pieces a small model can pass.

## V4 decision

Write the warning cutoff into the contract.

V5 review source for the running exercise — R-JK-31. Preserve the limits of the observation.
