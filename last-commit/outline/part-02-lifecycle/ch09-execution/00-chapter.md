---
chapter: 9
title: "Execution: Harnesses, Context, and Recovery"
part: "part-02-lifecycle"
words_ceiling: 6100
pages: 18
budget_opening: 250
budget_sections: 4600
budget_lab: 250
budget_boxes: 650
budget_closing: 350
status: split
source: "11-part-2-the-lifecycle-in-depth.md"
---

# Chapter 9. Execution: Harnesses, Context, and Recovery

Split verbatim from `11-part-2-the-lifecycle-in-depth.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

stage: Execution · rung: 100x · depends on: 4, 7, 8 · evidence: R-AD-03, R-AD-09, R-AD-10, R-AD-16, R-AD-22, R-JY-08, R-JK-17, S-02, S-10, S-20 · author inputs: none · draft: C

## Promise

You will be able to leave one worker alone on one work order and get back a change, a trace and a truthful stop.

## The month test

Readers know how to drive an agent. Few can say which world the worker saw, what it was allowed to do, or how the task would survive a restart.

## Story beat

The second zero. Supervision of every step ends, and the harness takes its place.

## Agent goals

1. The reader can list what a harness is responsible for and audit their own against the list.
2. Context is taught as a budget with a manifest, not as a longer prompt.
3. The reader can design a sandbox by blast radius.
4. Long-running work is taught as a recovery problem.
5. "Fix the harness, not the output" becomes a habit.

## Agent instructions

- This chapter covers ground other books cover well. Go deep where they do not: which world the worker saw, truthful stopping, and recovery. Keep the rest brief and point to further reading.
- S-02 is told in full here: exit 0, independent check fails, the cause is the checkout. Sanitize names.
- The reference harness is a source preview. Its general native execution is unqualified and its isolation profile is trusted-local (R-AD-10, R-AD-22). Say so in the Engine Room.
- No vendor tutorial. Protocols and connectors get one page.

## Opening

S-02.

## Signature exhibit

The harness responsibility map: what it decides before, during and after the model acts, beside a context manifest for one work order.

## Exhibits

Harness responsibility map · a context manifest · blast-radius rings · recovery state machine · anatomy of a trace.

## The Lab

One worker is left alone on the predictor leaf with a context pack: the contract excerpt, the owner map, the test map and a baseline commit. At minute nine it reports done. The visible tests pass. The team opens the sealed prediction from Chapter 4: premature "done". A restart mid-task is recovered from the handoff note. **Artifact:** the trace, the context manifest and the handoff note for the leaf.

## Budget

Ceiling 6100 words: opening 250 · sections 4600 · the Lab 250 · other boxes 650 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-the-loop-at-the-center.md](s01-the-loop-at-the-center.md) | 9.1 The Loop at the Center | 350 |
| [s02-key-engineering-considerations-for-execution.md](s02-key-engineering-considerations-for-execution.md) | 9.2 Key Engineering Considerations for Execution | 300 |
| [s03-context-is-the-program.md](s03-context-is-the-program.md) | 9.3 Context Is the Program | 600 |
| [s04-which-world-did-the-worker-see.md](s04-which-world-did-the-worker-see.md) | 9.4 Which World Did the Worker See? | 350 |
| [s05-tools-and-the-action-space.md](s05-tools-and-the-action-space.md) | 9.5 Tools and the Action Space | 350 |
| [s06-environments-and-sandboxes.md](s06-environments-and-sandboxes.md) | 9.6 Environments and Sandboxes | 400 |
| [s07-permissions-hooks-and-deterministic-control.md](s07-permissions-hooks-and-deterministic-control.md) | 9.7 Permissions, Hooks and Deterministic Control | 350 |
| [s08-leaving-it-alone.md](s08-leaving-it-alone.md) | 9.8 Leaving It Alone | 400 |
| [s09-recovery.md](s09-recovery.md) | 9.9 Recovery | 400 |
| [s10-observing-one-agent.md](s10-observing-one-agent.md) | 9.10 Observing One Agent | 250 |
| [s11-fix-the-harness-not-the-output.md](s11-fix-the-harness-not-the-output.md) | 9.11 Fix the Harness, Not the Output | 250 |
| [s12-whom-you-ll-work-with.md](s12-whom-you-ll-work-with.md) | 9.12 Whom You'll Work With | 200 |
| [s13-undercurrents-and-their-impact-on-execution.md](s13-undercurrents-and-their-impact-on-execution.md) | 9.13 Undercurrents and Their Impact on Execution | 400 |

## Devices

Engine Room: the reference harness, wins and gaps from G-AD, blocker B-03 · Questions to Ask before leaving a worker alone · Failure File: thirty quiet minutes that were not quiet (S-10) or the soak that was not claimed (S-20) · Run the Numbers: the token cost of an instruction file read on every turn · Asset Note: harness rules are stored corrections.

## Try it

For one task you delegated this week, write the context manifest after the fact. Mark every item you cannot reconstruct.

## Human review

A harness engineer checks 9.6 and 9.9 against the pinned release status.

## Where the human stays

Setting the limits, and reading the stop.

## Open problems

GAP-04, GAP-05. No qualified production path for native coding execution in the reference stack. Truthful stopping remains model-dependent.

## Half-life

*Durable:* harness responsibilities; context manifests; blast radius; recovery. *Perishable:* window sizes, protocols, sandbox technology.

## Handoff

One worker can finish one leaf. Chapter 10 runs all of them and counts what was finished.

## V4 decision

Run a bounded worker and recover from a stale receipt.

Cross-check these additional sources against the claims in this chapter before approval. L-63, L-64, L-65, L-66, L-67, L-68, L-69, L-70, R-AD-01, R-JY-09, X-18.

Check the original results and limitations for E-2.
