# The Last Commit: Final Writing Package

Final edition · December 10, 2026 · Author: Jepson Taylor

Fourteen markdown files. Together they are everything an agent team needs to write a 400-page book: the mission, the structure down to subsections with word budgets, the style, the format, the evidence, the production method, the known pitfalls and the decisions that remain with the author.

This edition replaces the package of December 7.

---

## The book in brief

- **Title:** *The Last Commit*. Default subtitle: *Agentic Engineering from the First Agent to the Autonomous Fleet*.
- **Mission:** one durable lifecycle, one honest way to count, one public ledger of what is still broken.
- **Reader:** a senior engineer or platform lead who already uses coding agents daily and must make them work for a team.
- **Idea:** the agentic engineering lifecycle. Intent, Planning, Execution, Verification, Integration, Learning, on a substrate (the canonical codebase), with six undercurrents beneath.
- **Thesis:** leverage is bounded by the cost of validation.
- **Diagnosis:** models, code and platforms were shaped for human hands. One diagnosis, three remedies.
- **Size:** four parts, 21 chapters, 124,900 words, 368 body pages, about 400 bound.
- **Detail:** 241 sections and 816 subsections, each section with a word budget.

| Part | Chapters |
|---|---|
| I. Foundation and Building Blocks | 1 The Last Commit · 2 The Lifecycle · 3 Autonomy and Leverage · 4 Trained on the Wrong Thing · 5 Designing Good Agentic Architecture |
| II. The Lifecycle in Depth | 6 The Canonical Codebase · 7 Intent · 8 Planning · 9 Execution · 10 Orchestration · 11 Verification · 12 Integration · 13 Learning · 14 Specialization |
| III. Beyond the Lifecycle | 15 Invention · 16 Field Notes: Eight Campaigns · 17 The Single Shot · 18 Voice |
| IV. Security, Ownership, and What Comes Next | 19 Security, Accountability, and Responsibility · 20 Dynamic IP · 21 Initial Commit |

---

## The files

| File | What it is | Who loads it |
|---|---|---|
| `README.md` | This file | Everyone, once |
| `01-book-bible.md` | Mission, definitions, the lifecycle, the ladder, the Lab, the ten theses, the reference stack, narrative design, positioning | Every agent, first |
| `02-style-guide.md` | Voice, measured style targets, flow, storytelling, word lists, claim templates, before-and-after examples | Drafters, verifiers, copy editors |
| `03-format-spec.md` | Repository layout, file format, headings, boxes, figures, tables, cross-references, notes, tokens, length control | Drafters, figure makers, verifiers |
| `04-master-outline.md` | Parts and chapters with budgets; the story; the Lab's 21 stations; the Gap Ledger; the order of production | Lead, planners, continuity editor |
| `05-production-runbook.md` | Roles, what each loads, the chapter loop, work orders, records, 20 scripted checks, the rubric, dispatch prompts, the whole-book pass | Lead, every role |
| `06-pitfalls-and-safeguards.md` | A pre-mortem, 50 pitfalls with the rule that prevents each, early warnings | Lead, verifiers |
| `07-evidence-ledger.md` | Every fact the book may use, with source, class and limits; the sentences that can be printed today | Researchers, verifiers |
| `10-part-1-foundation-and-building-blocks.md` | Briefs for Chapters 1 to 5 | Planners, drafters |
| `11-part-2-the-lifecycle-in-depth.md` | Briefs for Chapters 6 to 14 | Planners, drafters |
| `12-part-3-beyond-the-lifecycle.md` | Briefs for Chapters 15 to 18 | Planners, drafters |
| `13-part-4-security-ownership-and-what-comes-next.md` | Briefs for Chapters 19 to 21 | Planners, drafters |
| `20-front-and-back-matter.md` | Preface, five appendices, glossary, notes, index, the companion | Wave 5 |
| `30-open-decisions-and-experiments.md` | Decisions with defaults, ten experiments, the author queue | Author, lead |

Each chapter brief gives: the word ceiling and page target; stage, rung, dependencies, ledger entries and drafting tier; a promise; a month test; the story beat; the thesis box where there is one; agent goals; agent instructions, including how each sensitive claim is worded; the opening; the signature exhibit and the planned exhibits; the Lab station and its artifact; a budget line; numbered sections with a word budget each and subsections in order; the boxes to use; an exercise; the human reviewers; the closers; and the handoff to the next chapter.

---

## How to start

Give the lead agent this directory and this prompt.

> You are managing editor for *The Last Commit*. Read `01-book-bible.md`, `04-master-outline.md`, `05-production-runbook.md` and `06-pitfalls-and-safeguards.md`. Set up the repository in `03-format-spec.md`, section 1. Run Wave 0, then Wave 1: Chapters 2 and 10. For each chapter follow the loop in the runbook, section 5: evidence pack, plan, plan check, draft one work order at a time, figures, independent verification, repair, continuity, copy edit. Use the dispatch prompts in section 11. The drafter of a chapter never verifies it. Keep a decision log and an author queue. Where the author's input is missing, write the teaching sections in full and leave the correct token. When evidence and a brief disagree, the evidence wins. Continue through Wave 6 unless a person stops you at a hold. Deliver 21 chapters, the preface, five appendices, the glossary, figure specifications, the chapter records and the author queue.

The author's own first steps are in `30-open-decisions-and-experiments.md`, section 4.

---

## How this package keeps quality high

| Risk | What the package does |
|---|---|
| Experienced readers learn nothing new | A month test on every section; one primary reader; a reader panel |
| A headline number does not hold | Ten theses printed as thesis, evidence and test; count before rate; scripted checks for bare percentages and multipliers |
| It reads as a product pitch | Principle first; one Engine Room box per chapter; gaps given equal space; a brochure test |
| It reads as machine-written | Style targets measured from the model book; banned lists; before-and-after examples; a human read of two anchor chapters before the other nineteen |
| The chapters do not read as one book | Verbatim definitions; Chapter 2 frozen first; handoff files; one running case with fixed facts; a continuity editor |
| Too much ground for 400 pages | A word budget for every section; one home chapter per concept; a no-repetition check |
| Invented detail | Tokens in place of guesses; a ledger trace on every factual sentence; a verifier from a different model family |

The full register is `06-pitfalls-and-safeguards.md`.

---

## What changed since December 7

- **Length.** From 507 body pages to 368; about 400 bound.
- **Two new chapters.** Chapter 4 gives the diagnosis the newer outlines are built on: five ways models are trained on the wrong thing, and three remedies. Chapter 16 tells eight real invention campaigns from fixed cards, with their nulls and holds.
- **Two merges.** Architecture with technology choice. Organization with the closing chapter.
- **The canon moved** to the head of Part II, as the substrate beneath the lifecycle, the way storage sits in the model book.
- **Ten theses.** The author's boldest claims are now printed in the author's voice, each with its evidence today and the experiment that would settle it. Earlier editions could only scope them down.
- **Model-book skeleton.** Every lifecycle chapter has Key Engineering Considerations second and the same closers last.
- **Three new files.** A style guide with measured targets, a format specification, and a pitfalls register. The runbook replaces the earlier agent guide and can drive the whole book.
- **Word budgets** for every section, planned exhibits, and a handoff sentence for every chapter.
- **Evidence.** The campaigns, the speech proposals, an interval for the fleet count, and a tenth experiment.

One correction to the December 7 package: it described `Step18_Feature_Engineering.md` as unrelated. It is the record of one of the eight campaigns, a negative result, and is now used in Chapter 16.

---

## What was checked, and what was not

- **Repositories.** Nine were cloned and read at pinned revisions on December 6; the fleet count was reproduced by script. They were not re-read for this edition.
- **The model book.** Measured again from the supplied PDF on December 10: sentence and paragraph lengths, direct address, figures, tables, cross-references, recurring sections.
- **The new archive.** Start-here and vision files, the two "edition 4.0" specifications, and the opening sections of the nine speech proposals were read. The 40,000-word outlines and the chapter cards were not read in full. Facts taken from these files are marked † in the ledger and were not re-verified against the repositories.
- **Arithmetic.** The interval for 216 of 223, the sign test for eight of eight, and 353 of 1,649 were recomputed.
- **This package.** A script checked chapter titles, word and page totals, section numbering, section budgets against chapter ceilings, required fields in every brief, that every ID used is defined, and that every file reference resolves.

**Not done:** no chapter has been drafted; no author manuscript was read; no legal review has taken place; market sources from December 7 were not re-read; the proposal and market plan from December 7 were not reissued and their page and chapter counts are now out of date.
