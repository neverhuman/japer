# Pitfalls

Source: `tips/06-pitfalls-and-safeguards.md`, final edition, 10 December 2026. The register P-01 through P-50 is that file's. P-51 through P-54 were added for this authoring tree. They name failures the earlier file did not have a row for: two editions treated as one spine, a loaded archive, a leaked headline, and an invented scene. Scene invention is also P-01. P-54 is the form it takes when a drafter fills a Lab or an opening.

Caught-by codes such as L09 point at `docs/08-production.md` and at the source runbook's check table. HF codes are the source's hard failures. They are not redefined here.

## Truth and evidence

| ID | Pitfall | Safeguard |
|---|---|---|
| P-01 | A fact, scene, quotation, or person is invented | Tokens. The scene bank only. |
| P-02 | A bold claim is printed as a fact | Thesis boxes. Protected phrases. |
| P-03 | A percentage loses its count | Count before rate. |
| P-04 | A multiplier loses its baseline | The multiplier rule in the spine. |
| P-05 | A source's caveat is dropped | Boundary in the same sentence or the next. Ledger section 9. |
| P-06 | A carried fact is stale | Re-verify every dagger entry. |
| P-07 | Versions are mixed | The Engine Room header names version and date read. |
| P-08 | A computational result is described as built or tested | Screen, report, and physical tiers stay distinct. |
| P-09 | A static audit is described as proving behavior | "Proves" is banned. Chapter 11 teaches the limit. |
| P-10 | Another organization's system is characterized beyond its sources | Reported class. Nothing beyond the source. |
| P-11 | A private name leaks | Sanitization. |
| P-12 | The Lab is used as proof | The Lab is constructed and illustrative. |
| P-13 | Too much is quoted | 14 words, one per source. |
| P-14 | A fact enters the ledger with no source | Only the researcher adds entries, each with a source and a class. |

## The agent process

| ID | Pitfall | Safeguard |
|---|---|---|
| P-15 | Too much context produces generic text | Load lists in `docs/08-production.md`. |
| P-16 | A plan error is copied into every section | Plan check before drafting. |
| P-17 | The writer grades its own work | A different verifier, clean context. |
| P-18 | Parallel drafters drift | Spine terms. Handoff files. |
| P-19 | A chapter recaps the last one | Point, do not reteach. |
| P-20 | Length creeps | Ceilings are ceilings. |
| P-21 | A token is quietly removed | Tokens stay in the record. |
| P-22 | The output is patched and the cause stays | Change the guide when the same fault recurs. |
| P-23 | Two agents write one file | One section file, one writer. |
| P-24 | A brief is treated as text to print | Field names never appear in prose. Printed headings carry no numbers. |
| P-25 | Repair loops without end | Three rounds, then the lead reviews the brief. |

## Prose

| ID | Pitfall | Safeguard |
|---|---|---|
| P-26 | Signposting | Style file, section on flow. |
| P-27 | Hype, including "the world's most" | Style file bans. Style scan. |
| P-28 | Stacked hedges | Hedge once, and say what is uncertain. |
| P-29 | Uniform rhythm | Short and long sentence shares. |
| P-30 | Lists where an argument belongs | Lists for parallel items, then a paragraph each. |
| P-31 | A moral at the end of every section | No summary sentence. |
| P-32 | Abstraction without an example | One example per 400 words. |
| P-33 | Sentences that could be in any book | The final read in the style file. |
| P-34 | Dramatic punctuation | No em dashes, ellipses, or exclamation marks in running text. |

## Teaching, legal, project

| ID | Pitfall | Safeguard |
|---|---|---|
| P-35 | Too high a level to act on | A worked artifact, Questions to Ask, and Try It. |
| P-36 | A tool tutorial | Tools only in dated boxes. |
| P-37 | Breadth crowds out depth | Fixed part budgets. |
| P-38 | Figures as decoration | Reference the figure before it appears. |
| P-39 | Boxes crowd out the chapter | Box limits in the format file. |
| P-40 | The opposing case is a straw man | A skeptic reviews it. |
| P-41 | The book contradicts its own method | The production record is printed in the preface. |
| P-42 | Legal advice | `[COUNSEL]` on every legal passage. |
| P-43 | "Legacy" used as a fact about an incumbent | Incumbents from their own documentation. The word once, attributed, in a dated box. |
| P-44 | Unpublished research printed without clearance | Dagger marks. Blank cards for uncleared campaigns. |
| P-45 | Copied code or text | License check. The quotation limit. |
| P-46 | A person named without consent | Roles, unless permission is recorded. |
| P-47 | The manuscript is finished before anyone outside reads it | Three human holds. |
| P-48 | An experiment contradicts a thesis | Print the result. The Thesis box already says what would overturn it. |
| P-49 | Experiments slip | The book is complete with Thesis boxes as they stand. |
| P-50 | The author's time runs out | The ordered queue in `docs/10-decisions.md`. |

## Added for this tree

| ID | Pitfall | How it shows | Safeguard |
|---|---|---|---|
| P-51 | Two editions treated as one spine | A drafter restores Decomposition, a fifth part, or a 24-chapter number | `docs/00-authority.md`. The checker. |
| P-52 | The archive is loaded as instructions | A tips file's chapter number is copied into a section | `tips/` is cited. `docs/` wins. |
| P-53 | A headline leaks into running text | A bare rate, an unqualified power claim, an unqualified parity claim, or a superlative in Job, Allowed, goals, or handoff | `tools/style_scan.py`. Ledger section 9. |
| P-54 | An invented scene stands in for the Lab or an opening | A company, a person, or a dialogue the scene bank does not contain | `[SCENE NEEDED]`. Lab facts stay the fixed list. |
| P-55 | A guessed clock or a stale head | A heading time that did not come from `date -u`, or a status cell whose commit was not read from that lane | `docs/15-agent-conduct.md` |
| P-56 | A contract narrower than the ledger | Allowed claims that point at themselves and block a boundary the ledger already prints | `tools/check_conduct.py` compares section 10.6 with the enrich template |
| P-57 | A reading printed as the source | A cause, a tautology, or a wider time than the row | The phrase list in `tools/check_conduct.py` |
| P-58 | A home dropped, or a one-home sentence reprinted | A closer missing a gap whose home list includes that chapter, or the cohort sentence outside its one section | `tools/check_conduct.py` |
| P-59 | A teaching draft is copied as the voice | Short denials and ledger IDs become the chapter | `docs/16-vibe-writing.md`. The teaching draft is a boundary note. |
| P-60 | A skipped hold is treated as a pass | The lead continues, and the record says a person read the chapter | `docs/08-production.md`. A skipped hold names the clock time and is not a passed hold. |

## Early warnings

Stop when a verifier reports no failures on a first draft. Stop when a chapter lands within 1% of its ceiling. Stop when two chapters have nearly identical style measures in every row. Stop when a draft has no tokens in a chapter the outline lists as waiting on the author. Stop when the same ledger entry is paraphrased more strongly each time it appears. Stop when Engine Room and Thesis boxes together pass 5% of a chapter. Stop when a Lab box runs over 250 words or mentions an earlier station. Stop when a section's first sentence would fit any chapter. Stop when a researcher could not find a primary source and the fact is still in the draft. Stop when the same fault shows in three chapters.

## What each current file prevents

| File | Prevents |
|---|---|
| `docs/00-authority.md` | The wrong package being treated as the book |
| `docs/01-mission.md` | Drift in the reader and the promise |
| `docs/02-spine.md` | Drift in terms, stages, and theses |
| `docs/03-style.md` | Hype, filler, and a voice that changes by chapter |
| `docs/04-format.md` | Chapters that do not assemble |
| `docs/05-evidence-ledger.md` | Invented, inflated, or stale facts |
| `docs/08-production.md` | Self-graded work |
| `docs/10-decisions.md` | An agent answering a question only the author can answer |
| `outline/` | A missing section, or a claim worded past its ceiling |
| `docs/12-front-back.md` | A preface that promises what the chapters do not deliver |
| `AGENTS.md` | Starting in a file that is not the authority |
| `docs/14-red-team-review.md` | A review that names a failure and does not say how to reproduce it |
| `docs/15-agent-conduct.md` | A guessed status, a second copy of the rubric, an unsigned clustering correction |
| `docs/16-vibe-writing.md` | A sentence with the rhythm of a finding and not the finding |
| `tools/check_conduct.py` | Those sentences and omissions returning in a later commit |
