# Format

Source: `tips/03-format-spec.md`, final edition, 10 December 2026. The style file governs wording. This file governs structure and markup.

One change from that source: the source says one chapter is one file. In this tree the drafting atom is one section file. An assembled chapter, one file per chapter under a future `manuscript/` directory, is a build product. Drafters do not edit it by hand. Nothing in `tips/` is edited during drafting.

## Repository layout

```
last-commit/
  docs/                 governing files, including this one
  outline/
    00-book-map.md
    <part>/00-part.md
    <part>/<chapter>/00-chapter.md
    <part>/<chapter>/<section>.md
  cards/                one file per shared object
  tips/                 archive; cite it; do not treat it as a second instruction
  tools/                checker, style scan, gap audit
```

A proposed change to a brief goes in the chapter review for a person to decide. Renaming a chapter, moving a section, or raising a ceiling starts in `outline/00-book-map.md` and the chapter file together.

## A manuscript file, once assembled

The build writes one file per chapter. Its front matter carries `chapter`, `title`, `part`, `stage`, `words_ceiling`, `draft`, `status` (`planned`, `drafted`, `verified`, `continuity`, `human-reviewed`), and `ledger_revision`.

The chapter title is the only level-one heading. A section anchor is `sec-N-M`. A subsection anchor is `sec-N-M-K`. The numbers come from the brief and appear in anchors and records. Printed headings carry no numbers.

Each factual sentence in a draft ends with a hidden trace, for example `<!-- R-AD-18 -->`. Several IDs are separated by spaces. The build strips them. The verifier reads them. A factual sentence with no trace fails verification.

## Headings

| Level | Markdown | Use |
|---|---|---|
| Chapter | `#` | Once, title case |
| A-head | `##` | Each section in the brief, title case |
| B-head | `###` | Each subsection in the brief, title case |
| C-head | `####` | A division inside a subsection when it has three or more parallel parts |
| Run-in | `**Bold lead.**` | A short labeled paragraph, sentence case |

A heading is never followed directly by another heading. No heading has a single child. Headings do not end in punctuation except a question mark.

## Boxes

All boxes are blockquotes that begin with a bold label. The label text is fixed.

| Box | Limit | Per chapter |
|---|---|---|
| The Lab | 250 words | Exactly one, after the section it illustrates |
| Engine Room | 220 words | At most one |
| Thesis | 150 words | Only where the brief names a thesis |
| Questions to Ask | 5 to 9 questions | One |
| Run the Numbers | 150 words | At most one |
| Failure File | 150 words | At most one |
| My Advice | 120 words | At most two |
| From the Floor | 120 words | At most two, only from a recorded interview |
| Asset Note | 60 words | One, in Chapters 7 to 18 |
| Try It | 100 words | One, last before the closers |

The Lab label is `The Lab (constructed).` An Engine Room names the system, the version, and the date read, then five rows: what it is, wins, gaps, the blocker, and how it closes. A Thesis box has three rows: Thesis, Evidence today, Test.

The campaign card in Chapter 16 is a nine-row table, not a blockquote. Its template is commissioned for Appendix B. It is not drafted in this pass.

After the last section, the closers are A-heads in this order: Where the Human Stays, Open Problems, Half-Life, Conclusion, Additional Resources. Together they take 350 words. Whom You'll Work With and the undercurrents section are numbered sections in the brief and come before the closers.

Open Problems names gaps by ID, with one line each on what would close them. Half-Life has two labeled sentences: Durable and Perishable. The Conclusion says what the reader can now do and ends on the handoff. Use 30 to 120 words for one consequential decision and the handoff. A chapter’s open evidence gates belong in Open Problems. Additional Resources lists 5 to 10 items, primary sources first, each with a one-line reason to read it.

## Figures

Four to six per chapter, from the brief's exhibits line. The signature exhibit is always included. Number them `Figure N-K` in order of appearance. Figure N-1 in Chapters 6 to 18 is the lifecycle figure with that chapter's stage highlighted.

The text mentions the figure number before the figure and says what to look for. A caption is one sentence. If the data is real, the caption carries the date and the ledger ID. A diagram's caption makes no claim. A chart of Lab numbers says "illustrative".

Every figure has a spec an illustrator can work from: figure id, title, kind, purpose, data (a ledger ID or "illustrative"), elements, the one thing to see, and alt text.

Drawing rules from the source: vector, one typeface, black with two grays and one accent, meaning never depends on color alone, sentence-case horizontal labels, no drop shadows, gradients, clip art, logos, or product screenshots. Bars start at zero. Intervals are drawn when the source gives them. Sample sizes are on the chart. Maximum width 5.5 inches. Text no smaller than 8 points at that width.

Three figures are drawn once and reused.

The lifecycle figure has six equal boxes, left to right: Intent, Planning, Execution, Verification, Integration, Learning. Solid forward arrows. The arrow from Learning back to Intent runs above the stages and is labeled "learning feeds the next intent". Below the stages, "failed check" and "impossible objective" both leave Verification, returning to Execution and to Intent. A dotted line leaves Integration and runs back beneath every stage, labeled "an escaped defect reopens the stage that let it through". The substrate band reads "SUBSTRATE: the canonical codebase". Under that, the six undercurrents in spine order: Accountability, Security, Provenance, Observability, Economics, Entropy. The current chapter's stage is filled. Chapter 6 highlights the substrate band. Chapters 9 and 10 both highlight Execution. Chapters 13 and 14 both highlight Learning. Chapters 15 to 17 highlight Execution and Learning. Chapter 18 highlights Intent. The figure is not redrawn or relabeled.

The ladder is the spine's table set as a figure. Evidence and projection are marked differently. The validation stack is seven levels from characters to objectives, with a marker for where the person stands.

## Tables, code, and references

A table has a caption above: `Table N-K. What the table shows.` Seven columns at most. Twelve rows at most on a page. Longer tables go to an appendix. Units go in the heading. A cell holds a phrase. Use a table where the reader compares. Otherwise use prose.

Fenced code, with a language tag, at most 25 lines. Pseudocode by default. A real language or tool appears only inside a dated box. Templates are printed in full once, in Appendix B, and excerpted at 12 lines or fewer. Nothing is copied from a repository unless its license allows it and the author approves. No host names, absolute paths, account names, credentials, or project code names in any block.

Cross-references name the chapter: "see Chapter 11". A section reference names the section and the chapter. Forward references may promise. Backward references may point. Neither reteaches. Figures and tables are referred to by number. The Lab's earlier stations are not referenced by page.

A public-source fact gets a numbered note: author or organization, title, date, URL, and the date read. A repository fact gives the repository, the revision, and the date read. Unpublished author material is cited as such. Quotations are 14 words or fewer, one per source, and only where the exact words matter.

## Index and glossary tags

The first definition of a spine term in each chapter is marked `*term*{.def}`. The glossary is generated from the spine and these tags. An index entry is an HTML comment on the paragraph, `<!-- index: receipts -->`. The lifecycle stages, the undercurrents, gap IDs, thesis IDs, box titles, and every spine term are index terms.

## Tokens

A draft may contain these, and may not hide a gap behind smoother prose.

| Token | Meaning |
|---|---|
| `[AUTHOR]` | Only the author can supply this |
| `[A-nn]` | Waiting on that author input |
| `[DECISION: D-nn]` | A default is in force |
| `[E-n]` | Waiting on that experiment |
| `[EXPERIMENT NOT RUN]` | The protocol exists and the result does not |
| `[INTERVIEW]` | A From the Floor slot with no recording yet |
| `[SCENE NEEDED]` | A scene the author may supply; the chapter works without it |
| `[COUNSEL]` | Needs legal review |
| `[VERIFY]` | A dagger fact to re-verify before print |

## Length

Page targets assume 340 words a page, including figures. The word ceiling counts the chapter except figure specs, notes, hidden traces, and inline review tokens. The planner may move up to 20% between sections. Nobody may raise the chapter total. Section word budgets in the outline are a planning split. They sum to the section ceiling. They are not a claim about emphasis. Under `docs/18-v2-editorial-standard.md`, aim for a crisp 15–20% bloat reduction (~410–440 bound 7×10 pages across 21 chapters): define terms once, tell `opencode-ssh` once (Ch 9), write deep Undercurrents only for the 2–3 that bite per stage (summarizing the rest in a compact table), and keep Engine Room boxes focused on universal patterns rather than commit-SHA inventories. The assembled body must not exceed 125,000 words.
