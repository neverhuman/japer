# Production

Source: `tips/05-production-runbook.md`, final edition, 10 December 2026. Load paths below point at `docs/` and `outline/`. The archive is cited, not loaded as a second set of instructions. The numeric rubric in that source, section 9, is not restated here, so two copies cannot drift. A chapter is still held to a score of 85 or more with no hard failure, as that section defines it.

This pass does not draft the manuscript. The rules below govern the drafting that comes later. The drafter of a unit is never its verifier.

## What done means

A chapter is done when it passes the checks below, scores 85 or more on the source rubric with no hard failure, and its named human reviewers have read it.

The book is done when all 21 chapters, the preface, five appendices, the glossary, and the figure specifications are done; the assembled body is at or under 125,000 words; the whole-book pass is complete; and the author has written or approved Chapters 1 and 21 and every My Advice and Thesis box.

## Roles

One agent holds one role at a time.

| Role | Does | May not |
|---|---|---|
| Lead | Opens waves, assigns work, resolves conflicts, keeps the decision log | Draft chapters; change the spine without a person |
| Planner | Turns a brief into work orders; sets section budgets; lists evidence | Write prose |
| Researcher | Builds the evidence pack from the ledger; re-verifies dagger facts | Add a fact without a source and a class |
| Drafter | Writes one work order at a time | Use evidence not in the work order; exceed a ceiling; invent anything |
| Verifier | Runs the checks in a clean context, on a different model family where possible | Rewrite the draft |
| Continuity editor | Checks definitions, the Lab, pointers, repetition, and voice | Change facts |
| Figure maker | Writes specs and draws from them | Add data not in the spec |
| Copy editor | Applies the style mechanics | Change meaning or claims |

## What each role loads

| Role | Loads |
|---|---|
| Planner | `docs/01-mission.md`, `docs/02-spine.md`, this file, `docs/03-style.md` sections on targets and flow, the chapter file and its part file, the Lab rows up to this chapter, the ledger entries the brief names plus ledger section 9, the handoff of each chapter this one depends on |
| Researcher | The chapter file, `docs/05-evidence-ledger.md`, the primary sources |
| Drafter | Spine definitions, lifecycle, and theses; `docs/03-style.md`; `docs/04-format.md`; one section file; the evidence pack for that section; the previous section as drafted |
| Verifier | The same governing docs, `docs/09-pitfalls.md`, the chapter file, the ledger, the draft, the record |
| Continuity editor | `docs/02-spine.md`, `docs/11-continuity.md`, `outline/00-book-map.md`, drafts so far, handoff files |

Nobody loads the whole package to be safe. Every role does load `docs/15-agent-conduct.md` and `docs/16-vibe-writing.md` before editing or drafting. Nobody loads another chapter's draft except to check a pointer or to avoid repeating a home concept.

## Waves and holds

The wave order is in `outline/00-book-map.md`. A wave opens when the previous wave's freeze list is frozen.

Three human holds are advised.

1. After Wave 1. A person reads Chapters 2 and 10, including the cohort count.
2. After Wave 3. A person reads Part II for repetition and for whether the Lab reads as one story.
3. Before Wave 6 ends. The author writes or approves Chapters 1 and 21, every Thesis box, and every My Advice.

If no person is available, the lead records the hold, the time from `date -u`, and that no person read the chapter, then continues drafting. A skipped hold is not a passed hold. The book is not done.

## The loop for one chapter

1. The researcher writes an evidence pack: each ledger entry the brief names, its class, its mark, its printable wording, and for dagger entries the result of re-verification.
2. The planner writes one work order per section file. Budgets sum to the section total. Blocking questions go to the lead before drafting.
3. The lead checks the plan. Every section has an evidence list or is marked `teaching, not a measured claim`. No two sections teach the same home concept. The lead answers every item the plan marks as a decision requested, in the decision log, before the drafter starts. A plan with an unanswered request is not a work order.
4. The drafter writes one section at a time. Each factual sentence carries its trace. Missing evidence becomes a token.
5. The figure maker writes a spec for each exhibit.
6. The verifier runs the checks. The report lists failures by section and sentence.
7. The drafter repairs what the verifier found. A second verification covers the repaired sentences. Three rounds at most.
8. Continuity, then copy edit, then the human review the brief names.
9. The handoff records terms introduced, the state of the Lab, and what the next chapter must not repeat. If the same fault appears in two chapters, the lead proposes a change to the style file or this file.

## The work order is one section file

The source template addressed `chNN.sM` as a block inside a chapter draft. Here the work order is the section file under `outline/`. Its fields are the ones the splitter already created: Job, Agent goals, Subsections, Allowed claims, Forbidden claims, Evidence to load, Lab, Depends on, Handoff, Done when.

When a planner fills a section, the budget is the `words` value in that file. A move of up to 20% between sections of the same chapter is noted on both files. The chapter ceiling does not move. The manuscript may also record the move in its own budget file. This package writes the from and to ceilings on both section files when those two numbers are posted. Nobody raises the chapter total. Subsection word counts are a planning split that sums to the section ceiling. The label on that split is `planning split, not emphasis`.

Allowed claims are either ledger sentences, with IDs, or the single line `teaching, not a measured claim`.

## Checks a script can run

The source IDs stay in force for the manuscript: length, structure, section budgets, style measures, banned words, mechanics, bare percentages, multipliers, traces, ledger IDs, sanitization, protected phrases, boxes, Lab facts, figures, closers, references, headings, quotations, and repetition. `tools/check_outline.py` checks the tree. `tools/style_scan.py` checks the phrases that leak. `tools/audit_gaps.py` checks that enrichment did not leave a section ungrounded. `tools/check_conduct.py` checks retired sentences, the print-once cohort sentence, gap homes, teaching-draft length, and that section 10.6 still matches the enrich template. Do not re-run `tools/enrich_sections.py`. The checks L01 through L20, the seven judgment checks, and the twelve hard failures stay in `tips/05-production-runbook.md`, sections 8 and 9, with the point rubric. The chapter record is section 7 of that file. The whole-book pass is section 13. This file does not keep a second copy. On the manuscript branch, `tools/verify_manuscript.py` runs L01 through L20.

## Checks that need a person

Does the wording stay inside the ledger entry's class and boundary? Does every number recompute? Would the primary reader have known this after a month? Is the opposing case one its holders would sign? If the Engine Room and Thesis boxes are removed, does the chapter still teach its promise? Is the Lab one station, the right artifact, with no recap? Can the reader do what the promise says?

## Blocked inputs

Do not draft a result, a scene, a clearance, or a legal conclusion in order to finish a section. Leave the token. The author queue is in `docs/10-decisions.md`.
