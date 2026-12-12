---
chapter: 19
title: "Security, Accountability, and Responsibility"
part: "part-04-ownership"
words_ceiling: 4800
pages: 14
budget_opening: 250
budget_sections: 3300
budget_lab: 250
budget_boxes: 650
budget_closing: 350
status: split
source: "13-part-4-security-ownership-and-what-comes-next.md"
---

# Chapter 19. Security, Accountability, and Responsibility

Split verbatim from `13-part-4-security-ownership-and-what-comes-next.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

undercurrents: Accountability, Security, Provenance · depends on: 7, 9, 12 · evidence: R-JY-08, R-JY-09, R-JY-16, R-AD-03, R-AD-21, R-OT-01, X-21, X-22, S-21, S-22 · author inputs: counsel · draft: C

## Promise

You will be able to write a threat model for an agent system, give every agent an identity and a bounded grant, and show afterwards who answered for each change.

## The month test

Readers run agents under their own credentials. This chapter shows what that means when an agent reads hostile text, and what to change first.

## Story beat

Three undercurrents get their own chapter, as security does in the model book. The firm learns to answer for what its machines do.

## Agent goals

1. The reader understands how the threat model changed: the agent reads untrusted text and can act.
2. Prompt injection is presented as unsolved, with containment as the working defense.
3. Identity, authority and the accountable human are three separate things.
4. Provenance is recorded so that it can be used as evidence.
5. Liability, regulation and safety are summarized accurately and briefly.

## Agent instructions

- Do not claim that any technique prevents prompt injection. Teach limits on what an injected instruction can reach.
- The reference forge's agent identity is, by its own document, one shared service account at phase 0 (R-JY-09). Use it as the Engine Room's central gap.
- The harness's isolation profile is trusted-local (R-AD-03). Say what that does not protect against.
- Supply-chain provenance is described from the published framework (X-21).
- Legal subsections are short, sourced (X-22) and marked `[COUNSEL]`.
- The code of practice in 19.12 is at most ten lines. Each line must be checkable.
- No fear-selling. Every threat is paired with a control and its cost.

## Opening

S-21. An owner makes one project single-provider, and a guard process ends anything else.

## Signature exhibit

The agent threat model on one page: what the agent can read, what it can reach, what can reach it, and the control at each boundary.

## Exhibits

The agent threat model · identity, authority, accountability · containment rings · one accountability ledger entry.

## The Lab

A customer-supplied export label contains text addressed to the agent, telling it to pause the queue. The worker's credential is read-only, so the instruction has nothing to act with. The accountability ledger shows which identity read the label, under whose grant, and who answered for the change. **Artifact:** the threat model, one ledger entry and a one-page incident review for W-17.

## Budget

Ceiling 4800 words: opening 250 · sections 3300 · the Lab 250 · other boxes 650 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-the-threat-model-changed.md](s01-the-threat-model-changed.md) | 19.1 The Threat Model Changed | 450 |
| [s02-prompt-injection.md](s02-prompt-injection.md) | 19.2 Prompt Injection | 250 |
| [s03-containment.md](s03-containment.md) | 19.3 Containment | 250 |
| [s04-supply-chain.md](s04-supply-chain.md) | 19.4 Supply Chain | 250 |
| [s05-identity.md](s05-identity.md) | 19.5 Identity | 250 |
| [s06-authority.md](s06-authority.md) | 19.6 Authority | 250 |
| [s07-the-accountable-human.md](s07-the-accountable-human.md) | 19.7 The Accountable Human | 250 |
| [s08-provenance-and-the-accountability-ledger.md](s08-provenance-and-the-accountability-ledger.md) | 19.8 Provenance and the Accountability Ledger | 250 |
| [s09-who-judges-the-judge.md](s09-who-judges-the-judge.md) | 19.9 Who Judges the Judge? | 200 |
| [s10-liability-regulation-and-safety.md](s10-liability-regulation-and-safety.md) | 19.10 Liability, Regulation and Safety | 250 |
| [s11-energy-and-compute.md](s11-energy-and-compute.md) | 19.11 Energy and Compute | 200 |
| [s12-a-code-of-practice-for-agentic-engineers.md](s12-a-code-of-practice-for-agentic-engineers.md) | 19.12 A Code of Practice for Agentic Engineers | 250 |
| [s13-whom-you-ll-work-with.md](s13-whom-you-ll-work-with.md) | 19.13 Whom You'll Work With | 200 |

## Devices

Engine Room: identity and isolation in the reference stack, wins and gaps from G-JY and G-AD, blocker B-03 · Questions to Ask before granting an agent any credential · Failure File: an approval removed, not faked (S-22; points to Chapter 11) · Run the Numbers: blast radius of one over-broad token · Asset Note: provenance records are what make an asset provable.

## Try it

List every credential your coding agent can use today. For each, write the worst thing an injected instruction could do with it.

## Human review

A security engineer reads the whole chapter. Counsel reads 19.10.

## Where the human stays

Accountable for every change; owner of every grant.

## Open problems

GAP-06, GAP-07, GAP-16. Prompt injection. Agents under shared or borrowed credentials. Liability is unsettled.

## Half-life

*Durable:* contain rather than detect; identity, authority and accountability as separate things. *Perishable:* specific attacks, regulations and frameworks.

## Handoff

You can say who answered for each change. Chapter 20 asks what the firm owns.

## V4 decision

Trace an untrusted label to a permission boundary.

Cross-check these additional sources against the claims in this chapter before approval. B-07, L-12, R-AD-22, R-JY-15.
