---
chapter: 5
section: "5.3"
slug: major-architecture-concepts
words: 550
status: enriched
home_concepts: []
evidence: []
source: "10-part-1-foundation-and-building-blocks.md"
---

# 5.3 Major Architecture Concepts

## Job

Teach these beats, in order, and nothing beyond them: Inner loops and outer loops; Control plane and data plane for agents; Trust boundaries and blast radius; The system of record for evidence; Reversible and irreversible decisions; Brownfield versus greenfield.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under 550 words.
3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.

## Subsections

Planning split, not emphasis. The counts below sum to the section ceiling.

### 5.3.1 Inner loops and outer loops

- words: 92
- teach: Inner loops and outer loops
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.3.2 Control plane and data plane for agents

- words: 92
- teach: Control plane and data plane for agents
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.3.3 Trust boundaries and blast radius

- words: 92
- teach: Trust boundaries and blast radius
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.3.4 The system of record for evidence

- words: 92
- teach: The system of record for evidence
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.3.5 Reversible and irreversible decisions

- words: 91
- teach: Reversible and irreversible decisions
- example: none supplied by the brief
- must-not: the section Forbidden claims

### 5.3.6 Brownfield versus greenfield

- words: 91
- teach: Brownfield versus greenfield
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

- [ ] The draft is at or under 550 words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.

## Teaching draft

The inner loop is one worker on one leaf: observe, decide, act, check. The outer loop is the fleet, the plan, and the merge. Confusing them puts a fleet policy inside a single prompt. Chapter 9 owns the inner loop. Chapter 10 owns the outer one.

The control plane decides identity, grant, routing, and whether a change may merge. The data plane is the checkout, the tools, and the bytes of the export. A policy that lives only in the data plane can be edited by the worker who was meant to obey it. Keep the oracle and the grant on the control plane.

Trust boundaries are the lines a hostile instruction should not cross. Blast radius is what it can still do after it crosses one. Draw both before you pick a framework. The system of record for evidence is the receipt and the witness, not the chat. Chapter 11 owns that record.

A reversible decision can be undone at the cost of a re-run. An irreversible decision has already warned a customer, deployed, or widened a grant. One-way doors stay with a person. Brownfield means the codebase and the deadlines already exist, as the export service does. Greenfield means they do not. W-17 is brownfield: the bytes of the export are not yours to reinvent, and the clocks are already fixed. The Lab does not choose a language in this section. It records that the choice is expensive.
