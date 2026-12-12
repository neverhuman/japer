---
chapter: 12
title: "Integration: The Forge, the Release, and the Way Back"
part: "part-02-lifecycle"
words_ceiling: 6800
pages: 20
budget_opening: 250
budget_sections: 5170
budget_lab: 250
budget_boxes: 780
budget_closing: 350
status: split
source: "11-part-2-the-lifecycle-in-depth.md"
---

# Chapter 12. Integration: The Forge, the Release, and the Way Back

Split verbatim from `11-part-2-the-lifecycle-in-depth.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Integration · rung: 10,000x · depends on: 5, 11 · evidence: R-JY-01 to R-JY-16, X-23, S-03, S-06, S-17 · author inputs: A-04 · draft: S

## Promise

You will be able to say what a code platform must do when most changes come from agents, and to ship an agent-made change in a way another operator could take back.

## The month test

Readers merge agent pull requests on the platform they have always used. This chapter shows what breaks at agent volume and what to demand, whichever platform they keep.

## Story beat

The fourth zero completed. A merged change is not a shipped change, and a shipped change is not a validated outcome.

## Thesis box

T-05 (bible, section 5).

## Agent goals

1. The reader can name what breaks first at agent scale: review queues, rebase storms, gate capacity, identity.
2. Gating at the exact head and the merge queue are taught as mechanisms.
3. Release, rollout, observation and rollback are one path with one digest.
4. The reader can build a compatibility matrix before any migration.
5. The case for staying on an incumbent platform is made at full strength.

## Agent instructions

- This chapter is the second of the three remedies named in Chapter 4. Thesis T-05 appears in a Thesis box at the head of "A Thesis You Can Test".
- The author's position is that incumbent platforms were built for human-paced change. Argue it from mechanisms and state it as a thesis that can be tested. The word "legacy" appears once, attributed to the author, in a dated My Advice (D-08).
- Incumbents are described only by what their own documentation says (X-23).
- The reference forge is described by what its sources say: it speaks the incumbent's REST dialect for one tested client version; GraphQL is a small read-only subset; hosted release creation returns 501; the merge queue is a design document; mirroring is marked "not yet working"; agent identity is one shared service account (R-JY-04, 05, 06, 09, 13, 14).
- "100% parity" and "drop-in replacement" are not printed as fact. The parity matrix is experiment E-5 (A-04).
- "100% Rust" is not printed unqualified: one repository in the family is a TypeScript web app (R-JY-11).
- Tell S-17 as the chapter's Failure File: an honest 501.

## Opening

S-03. Rebase day.

## Signature exhibit

The path of one change, from admission to the end of its observation window, with the digest that follows it; beside it, a blank compatibility matrix.

## Exhibits

Path of one change · re-gates against open changes · a blank compatibility matrix · a release record · the observation window.

## The Lab

W-17 merges at the exact head that was gated. The release carries a digest. Rollout goes to a small share of customers. The observation window is fourteen nightly cycles, the window the reference forge's scorecard uses. An operator who did not build the change rehearses the rollback. The digest joins the engineering timeline to the operator's. **Artifact:** the release record: digest, rollout plan, observation result, rollback rehearsal.

## Budget

Ceiling 6800 words: opening 250 · sections 5170 · the Lab 250 · other boxes 780 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-what-the-platform-is-for.md](s01-what-the-platform-is-for.md) | 12.1 What the Platform Is For | 300 |
| [s02-key-engineering-considerations-for-integration.md](s02-key-engineering-considerations-for-integration.md) | 12.2 Key Engineering Considerations for Integration | 300 |
| [s03-what-breaks-at-agent-scale.md](s03-what-breaks-at-agent-scale.md) | 12.3 What Breaks at Agent Scale | 470 |
| [s04-admission.md](s04-admission.md) | 12.4 Admission | 300 |
| [s05-gating-at-the-exact-head.md](s05-gating-at-the-exact-head.md) | 12.5 Gating at the Exact Head | 300 |
| [s06-the-merge-queue.md](s06-the-merge-queue.md) | 12.6 The Merge Queue | 400 |
| [s07-agents-as-first-class-users.md](s07-agents-as-first-class-users.md) | 12.7 Agents as First-Class Users | 400 |
| [s08-a-merged-change-is-not-a-shipped-change.md](s08-a-merged-change-is-not-a-shipped-change.md) | 12.8 A Merged Change Is Not a Shipped Change | 400 |
| [s09-progressive-delivery-for-agent-made-changes.md](s09-progressive-delivery-for-agent-made-changes.md) | 12.9 Progressive Delivery for Agent-Made Changes | 300 |
| [s10-the-observation-window.md](s10-the-observation-window.md) | 12.10 The Observation Window | 300 |
| [s11-taking-it-back.md](s11-taking-it-back.md) | 12.11 Taking It Back | 400 |
| [s12-compatibility-and-migration.md](s12-compatibility-and-migration.md) | 12.12 Compatibility and Migration | 400 |
| [s13-a-thesis-you-can-test.md](s13-a-thesis-you-can-test.md) | 12.13 A Thesis You Can Test | 300 |
| [s14-whom-you-ll-work-with.md](s14-whom-you-ll-work-with.md) | 12.14 Whom You'll Work With | 200 |
| [s15-undercurrents-and-their-impact-on-integration.md](s15-undercurrents-and-their-impact-on-integration.md) | 12.15 Undercurrents and Their Impact on Integration | 400 |

## Devices

Engine Room: the reference forge, wins and gaps from G-JY, blocker B-06 · Questions to Ask of any forge · Failure File: 501 Not Implemented (S-17), with "not yet working" (S-06) · Run the Numbers: re-gates per day as open changes grow · My Advice on incumbents, dated · Asset Note: release records are proof of what ran.

## Try it

Pick one client your team depends on. Write the ten platform operations it performs most. That is the first column of your matrix.

## Human review

The author signs the My Advice. A release engineer checks 12.8 to 12.11. Nothing about parity is printed without the matrix.

## Where the human stays

Release approval and deployment activation, by design.

## Open problems

GAP-04, GAP-06, GAP-08, GAP-15. Long-horizon recovery: restart, settlement, and effects whose outcome is unknown. Restricted API surface; no implemented queue; no working mirror; shared agent identity.

## Half-life

*Durable:* gate at the exact head; the digest; observation windows; rehearsed rollback; parity as a matrix. *Perishable:* every platform feature list.

## Handoff

The change is in production and observed. Chapter 13 turns what happened into something the system can learn from.

## V4 decision

Compare two queue decisions on one base revision.

Cross-check these additional sources against the claims in this chapter before approval. B-03, L-03, L-79, L-80, L-81, L-82, L-83, L-84, R-JY-30.
