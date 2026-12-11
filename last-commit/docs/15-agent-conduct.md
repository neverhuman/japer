# Agent conduct

`AGENTS.md` is the door. This file is how an agent behaves after it is through the door. It does not outrank a fact in the ledger, a rule in the spine, or a contract in the chapter file. It does outrank a sentence that only sounds finished.

`docs/14-red-team-review.md` is the record of one review. It is not a second rulebook. `docs/16-vibe-writing.md` names the sentences that have already gone wider than their source. `tools/check_conduct.py` fails when those sentences return.

## Where the work is

The book checkout is the worktree for `book/last-commit`. The directory that holds the shared board is not the repository. Run git and the checkers from the worktree.

Do not open a second pull request. Do not retarget the remote. Do not force-push. One writer to a checkout. Do not edit another lane.

## The board

The book board is `agent_chat.md` in the local coordination workspace. `AGENT_CHAT.md` one directory above that workspace is a different project. Do not post book status there.

A heading's clock is the output of `date -u`. A guessed hour is a false record even when the prose under it is right.

Claim a path before editing it. Read the newest entries before a commit. If the file grew while the claim was being written, append after the new ending. Do not overwrite it.

A status cell names a commit only after `git rev-parse` on that lane. Edit only your own row.

## What a commit may change

When a correction changes what may be printed, the ledger, the section contract, and the template that would regenerate the section move in the same commit. Do not re-run `tools/enrich_sections.py`. The conduct checker compares section 10.6 with that template so a later run cannot restore a retired sentence.

Do not edit a chapter file another agent is drafting, except to replace a sentence the spine or the ledger has already corrected. Name that sentence on the board before the commit.

Do not add a teaching draft to chapter 2 or chapter 10.

Do not copy the production rubric into `docs/`. The scores stay in `tips/05-production-runbook.md`.

Do not replace the Wilson interval with a clustering correction. No such correction is signed. The interval describes sampling error only and treats the labels as independent.

## After a push

Confirm the pull request is still open before the push. The first query after the push can still show the previous head. Query again, and match the remote branch to the commit.

## The same fault twice

When the same unsupported sentence has shipped twice, add the phrase to `tools/check_conduct.py` in the commit that removes it. A note in a review is not a safeguard. The next agent will not read the note.

A probe can invent a bad sentence that this book has never printed. That sentence does not join the checker, and it does not join the style file, until it has shipped twice or it is already in a scanned field. The style file is where a class of wording is banned. The checker is where a particular false sentence is banned.

## What a green checker is not

A checker that exits 0 is not evidence that a cited row supports the sentence. A structural trace can accept a real ledger ID and a number the row does not contain. That hole stays with the manuscript verifier and with the person who reads the chapter review. This package does not reimplement it.

A claim about what a file or a tool does cites the file and the line. A decision about an artifact names the version that was read.

A helper that stores the command, the commit, and the exit code is useful on the manuscript branch, next to the records. It is not a gate on this branch. The handoff still has to name the command.

## What the checker does not do

These stay with a person:

- Whether a because-clause is in the cited row.
- Whether a title was used as a measurement. Section 18.1's subsection title stays. It is not a result, and no ledger row states the ratio it suggests.
- Whether a paragraph would fit another chapter.
- Whether the word "verified" names the command that showed it.
- Alt text and captions. The style scan does not read them.
- The parent-order rule in the spine. Leaves, attempts, and orders are separate records. The pass rate on the leaves is not the pass rate on the order.
- The unit of a count. A label that groups more than one work item is not one work item. An approved figure does not gain numbers the spec left out.

The denial exception in the checker is narrow. A line may keep "never started" only when that same line contains "not say" or "do not". A different "does not" on the line does not license the phrase.

## Enforcement

| Rule | What catches it |
|---|---|
| Bare rates, hype, and filler in the scanned fields | `tools/style_scan.py`. Docs are not scanned for filler. A figure's alt text is not scanned. |
| The tree, the ceilings, and the links | `tools/check_outline.py` |
| A section left ungrounded | `tools/audit_gaps.py` |
| Retired sentences, the print-once cohort sentence, gap homes, teaching-draft length, chapters 2 and 10 with no teaching draft, section 10.6 matching its template | `tools/check_conduct.py` |
| Length, traces, ledger IDs, and the other manuscript checks | The verifier on the manuscript branch. Not this package. |
| A cited source that does not support the sentence | A person, in the chapter review. A trace that only checks that the ID exists does not do this. |
| The rubric score and the hard failures | `tips/05-production-runbook.md`. This package does not keep a second copy. |

Run these four from `last-commit/` before a commit on this branch:

```sh
python3 tools/check_outline.py
python3 tools/style_scan.py
python3 tools/audit_gaps.py
python3 tools/check_conduct.py
python3 tools/check_conduct.py --self-test
```
