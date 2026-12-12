# Authority

## Current edition

Follow [book versioning](23-editions.md) for v5.0.0 and later. The V4 review contract remains the editorial baseline. The V5 audit proposes changes. Only implemented changes belong in release notes.

*The Last Commit* · authoring system · 10 December 2026 spine

Read this file before any other file in the repository. An agent that starts in `tips/` and follows whichever document calls itself final will write the wrong book.

## V4 author review

The approved V4 revision supersedes archived part names and page targets. Follow [the review contract](20-v4.md) and the V4 decision in each chapter brief. Keep the 21 chapter numbers and stable section identifiers.

## Original planning assumptions

The frozen book is four parts, 21 chapters, 124,900 words of chapter text, 368 body pages, and about 400 pages bound. The chapter titles, order, section order, and word ceilings are the ones in `tips/04-master-outline.md` and the four part briefs `tips/10-part-1-foundation-and-building-blocks.md` through `tips/13-part-4-security-ownership-and-what-comes-next.md`.

The working files are:

| Concern | File |
|---|---|
| Mission, readers, spirit | `docs/01-mission.md` |
| Definitions, lifecycle, Lab, theses, gaps | `docs/02-spine.md` |
| Where each chapter lives, and in what order to draft | `outline/00-book-map.md` |
| One chapter's contract | `outline/<part>/<chapter>/00-chapter.md` |
| One section's assignment | the section file linked from that chapter |
| The door | `AGENTS.md` |
| Conduct, and the sentences that have gone wider than their source | `docs/15-agent-conduct.md`, `docs/16-vibe-writing.md` |
| **v2 Fab-Control Bestseller Standard (adopted Dec 12, 2026)** | **`docs/18-v2-editorial-standard.md`** |

`tips/` is an archive. Cite it. Do not edit it. Do not treat a file there as a current instruction unless this file says that file is the spine.

## What wins a conflict

Highest first:

1. This file, on what the book is and which package is the spine.
2. `docs/10-decisions.md`, on an open decision. It keeps the IDs in `tips/30-open-decisions-and-experiments.md` and records every dropped row from `tips/14-OPEN-DECISIONS.md`.
3. `docs/05-evidence-ledger.md`, on a fact. It is a copy of `tips/07-evidence-ledger.md`. Rules for using it are in `docs/05-evidence-rules.md`. The copy wins if the two differ.
4. **`docs/18-v2-editorial-standard.md`**, on v2 voice, Preface-once epistemology, opening hooks, anti-bloat trimming, 6-question verification, accurate action taxonomy, statistical equivalence, and de-cluttered figure design (superseding defensive v1 hedging conventions where they hurt reader flow).
5. The chapter file, on how that chapter may word a sensitive claim.
6. The section file, on what that section teaches and how long it is.
7. `docs/03-style.md`, then `docs/04-format.md`. They were extracted from `tips/02-style-guide.md` and `tips/03-format-spec.md`.

A gap's home chapters are the ones in the spine's gap table. A chapter closer names every gap whose home list includes that chapter. The chapter file may word the line. It may not omit a home the table lists.

`docs/15-agent-conduct.md` and `docs/16-vibe-writing.md` bind an agent at work. They do not outrank a fact in the ledger, a rule in the spine, or a contract in the chapter file. They do outrank a draft sentence that only sounds finished. `AGENTS.md` is the door into the package. It is not a row in the list above.

A headline in an old outline is not a fact. The ledger's claim class wins. A missing result narrows the sentence and names the experiment. It does not stop the chapter, and it does not get written as if the experiment had already been run.

When a default is in force, the manuscript carries `[DECISION: D-nn]`. Agents do not answer author inputs, invent scenes, or clear `[COUNSEL]`.

## Do not load these while splitting or drafting

- `tips/COMPLETE_AUTHORING_SPEC.md`
- `tips/MASTER_OUTLINE.md`
- `tips/the_last_commit_master_agent_book_specification_edition_4_0.md`
- `tips/the_last_commit_complete_agent_book_blueprint.md`
- `tips/00_START_HERE.md` as an instruction (it points at files that are not in this folder)

Those files are a mechanism bank. A mechanism may be used in a later enrichment pass only when the section's existing job already calls for it, and it may not bring its old chapter number with it.

## Not adopted

Recorded so a later agent does not "restore" them.

- The 24-chapter, 7-part, 86,000-word edition described in `tips/00_START_HERE.md`. Its architecture file and its `chapters/CH01.md`–`CH24.md` packets are not in this folder. Its evidence discipline is kept. Its table of contents is not.
- The 5-part contents in `tips/02-TABLE-OF-CONTENTS.md`. It is not generated from the briefs on disk. It gives Chapter 16 to auto research and puts Dynamic IP before security. Auto research stays in Chapter 15. The eight campaigns keep Chapter 16. Dynamic IP stays Chapter 20.
- Edition 4.0 (24 chapters, about 168,000 words, about 490 pages) and the 18-chapter blueprint (about 165,000 words, about 500 pages). Both miss the page budget.
- The decision IDs in `tips/14-OPEN-DECISIONS.md`. They collide with the 21-chapter IDs. D-26 is the subtitle in the adopted file and a workforce topic in the other. A topic merge belongs in `docs/10-decisions.md`, not in a second ID space.
- The stage name Decomposition. The frozen stages are Intent, Planning, Execution, Verification, Integration, and Learning, on the Substrate.
- A tenfold gain per ladder rung printed as a measurement. The exponents are a labeled model in Chapters 3 and 21.
- Any parity sentence about the forge until a systems card names the tree that was read. The bible says Jeryu. The commission also names `jeryu-forge`. Those are not yet pinned to one snapshot.

## Defaults that drafting uses

Confirmed by editing this file or `docs/10-decisions.md`, not by an agent mid-draft.

- Subtitle: *Agentic Engineering from the First Agent to the Autonomous Fleet*. "1Mx" stays inside thesis T-10.
- The cohort result prints as a count with its qualifiers. Chapter 10's title keeps the number as a question.
- The Lab is nightly customer exports and the two clocks, order W-17, constructed.
- The platform argument is thesis T-05. "Legacy" appears once, attributed, in a dated advice box. The case for staying is written in full.
- Dynamic IP uses the working definition in `docs/02-spine.md` until the author supplies a page and two examples (A-06).
- Byline: Jepson Taylor. Credits and the note that agents helped write the book wait for the preface.

## How a change is allowed

Renaming a chapter, moving a section, or raising a word ceiling starts in `outline/00-book-map.md` and the chapter file together. A section file does not outgrow its ceiling by quiet addition. `tools/check_outline.py` is the test that the tree still matches the spine.
