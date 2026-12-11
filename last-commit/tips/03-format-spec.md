# The Last Commit: Format Specification

Final edition · December 10, 2026

How every file in the manuscript is laid out, so that 21 chapters drafted by different agents assemble into one book without rework. The style guide governs wording. This file governs structure and markup.

---

## 1. Repository layout

```
book/
  package/            the files of this package, read-only to drafters
  manuscript/
    ch01-the-last-commit.md ... ch21-initial-commit.md
    front/            preface.md, dedication.md
    back/             appendix-a.md ... appendix-e.md, glossary.md
  figures/
    shared/           lifecycle.svg, ladder.svg, validation-stack.svg
    ch06/             fig-06-01.svg, fig-06-01.spec.md, ...
  records/
    ch06.plan.md      the planner's work orders
    ch06.record.yaml  claims, checks, tokens, measurements
    ch06.review.md    the verifier's report
    ch06.handoff.md   what the next chapter's drafter needs
  evidence/           snapshots of every source a chapter cites
  build/              assembled manuscript; never edited by hand
```

One chapter is one file. One agent writes a file at a time. Nothing in `package/` is edited during drafting; a proposed change to a brief goes in the chapter's review file for a person to decide.

---

## 2. A manuscript file

````markdown
---
chapter: 10
title: "Orchestration: Fleets, Routing, and the 97% Question"
part: 2
stage: Execution
words_ceiling: 7500
draft: 2
status: verified            # planned | drafted | verified | continuity | human-reviewed
ledger_revision: 2026-12-10
---

# Chapter 10. Orchestration: Fleets, Routing, and the 97% Question

Opening paragraphs.

![Figure 10-1. The agentic engineering lifecycle, with Execution highlighted.](../figures/ch10/fig-10-01.svg)

## The Mythical Agent-Month {#sec-10-1}

Text.

### Why Many Agents {#sec-10-1-1}

Text.
````

- The chapter title is the only level-one heading.
- A section's anchor is `sec-N-M`; a subsection's is `sec-N-M-K`. The numbers come from the brief and appear only in anchors and records. Printed headings carry no numbers, as in the model book.
- Each factual sentence ends with a hidden trace to the ledger: `<!-- R-AD-18 -->`. Several IDs are separated by spaces. The build strips them; the verifier reads them. A factual sentence with no trace fails verification.

---

## 3. Headings

| Level | Markdown | Use | Case |
|---|---|---|---|
| Chapter | `#` | Once | Title case |
| A-head | `##` | Each section in the brief | Title case |
| B-head | `###` | Each subsection in the brief | Title case |
| C-head | `####` | A division inside a subsection, when it has three or more parallel parts | Title case |
| Run-in | `**Bold lead.** Text continues` | A short labeled paragraph, as in a list of considerations | Sentence case |

A heading is never followed directly by another heading; at least one sentence comes between. No heading has a single child. Headings do not end in punctuation except a question mark.

---

## 4. Boxes

All boxes are blockquotes that begin with a bold label. The label text is fixed. Limits are word ceilings.

```markdown
> **The Lab (constructed).** Text in the present tense. … **Artifact:** the linted workplan.

> **Engine Room: Admiralty, 0.1.0 source preview, read December 6, 2026.**
> **What it is.** One sentence from its own description.
> **Wins.** Two to four, each traced.
> **Gaps.** Two to four, each traced, in the source's terms.
> **The blocker.** B-02, in one sentence.
> **How it closes.** The experiment or work, and who owns it.

> **Thesis.** I believe the strongest model belongs in the plan.
> **Evidence today.** What exists, with counts and limits.
> **Test.** Experiment E-2, and the result that would overturn the thesis.

> **Questions to Ask.** A lead-in sentence.
> 1. First question?
> 2. Second question?

> **Run the Numbers.** Assumptions, one per line. Then the arithmetic. Then the result with its unit.

> **Failure File.** What happened, what it cost, what changed.

> **My Advice (December 2026).** One position, first person.

> **From the Floor.** "Quoted words." Role, organization type, month and year.

> **Asset Note.** Three sentences.

> **Try It.** The exercise, and what to write down.
```

| Box | Limit | Per chapter |
|---|---|---|
| The Lab | 250 words | Exactly one, placed after the section it illustrates |
| Engine Room | 220 words | At most one |
| Thesis | 150 words | Only where the brief names a thesis |
| Questions to Ask | 5 to 9 questions | One |
| Run the Numbers | 150 words | At most one |
| Failure File | 150 words | At most one |
| My Advice | 120 words | At most two |
| From the Floor | 120 words | At most two; only from a recorded interview |
| Asset Note | 60 words | One, in Chapters 7 to 18 |
| Try It | 100 words | One, last before the closers |

The campaign card in Chapter 16 is a nine-row table, not a blockquote. Its template is in Appendix B.

### Closers

After the last section, in this order, each as an A-head: `## Where the Human Stays`, `## Open Problems`, `## Half-Life`, `## Conclusion`, `## Additional Resources`. Together they take 350 words. *Whom You'll Work With* and the undercurrents section are numbered sections in the brief and come before them.

- **Open Problems** names gaps by ID with one line each on what would close them.
- **Half-Life** has two labeled sentences: *Durable* and *Perishable*.
- **Conclusion** says what the reader can now do and ends on the handoff. It is 120 to 200 words.
- **Additional Resources** lists 5 to 10 items, primary sources first, each with a one-line reason to read it.

---

## 5. Figures

- **Count.** Four to six per chapter, from the brief's Exhibits line. The signature exhibit is always included.
- **Numbering.** `Figure N-K` in order of appearance. Figure N-1 in Chapters 6 to 18 is the lifecycle figure with that chapter's stage highlighted.
- **Reference before appearance.** The text mentions "Figure 10-3" before the figure, and says what to look for.
- **Caption.** One sentence stating what the figure shows. If the data is real, the caption carries the date and the ledger ID. If it is a diagram, no claim is made in the caption. A chart of Lab numbers says "illustrative".
- **Specification.** Every figure has a spec file an illustrator or a drawing agent can work from:

```markdown
figure: 10-3
title: The count behind the headline
kind: stacked bar            # diagram | chart | table-figure | screenshot-free
purpose: Show how many judged tasks the 216 of 223 leaves out.
data: R-AD-18 (tally script output, October 18, 2026)
elements: one bar of 351 judged tasks split 223 / 128; the 223 split 216 / 5 / 2
the one thing to see: more than a third of judged tasks never started on the cheapest tier
alt text: A bar of 351 tasks. 223 were first judged on the cheapest hosted tier, of which 216 passed.
```

- **Drawing rules.** Vector. One typeface. Black, two grays and one accent color; meaning never depends on color alone. Labels are sentence case and horizontal. No drop shadows, gradients, clip art, logos or screenshots of products. Direct labels in place of a legend where possible. Maximum width 5.5 inches; text no smaller than 8 points at that width.
- **Charts.** Bars start at zero. Intervals are drawn when the source gives them. Sample sizes are on the chart.

---

## 6. The shared figures

Three figures are drawn once in `figures/shared/` and reused.

### 6.1 The lifecycle figure

```
        +---------------------------- learning feeds the next intent ----------------------------+
        v                                                                                        |
   [ Intent ] --> [ Planning ] --> [ Execution ] --> [ Verification ] --> [ Integration ] --> [ Learning ]
        ^                               ^                  |    |                 |
        |                               +--- failed check -+    |                 |
        +----------- impossible objective ----------------------+                 |
        .................. an escaped defect reopens the stage that let it through
   ===============================================================================================
     SUBSTRATE: the canonical codebase
   ===============================================================================================
     Accountability | Security | Provenance | Observability | Economics | Entropy
```

- Six boxes of equal size, left to right. Solid forward arrows. One solid arrow from Learning back to Intent. Return paths are dashed and labeled.
- One band beneath the stages for the substrate. One band beneath that with the six undercurrents in this order.
- Highlighting: the current chapter's stage is filled with the accent; all else is outlined. Chapter 6 highlights the substrate band. Chapters 9 and 10 both highlight Execution. Chapters 13 and 14 both highlight Learning. Chapters 15 to 17 highlight Execution and Learning and add a small loop glyph between them. Chapter 18 highlights Intent and adds an arrow entering and an arrow leaving the figure.
- The figure is never redrawn, restyled or relabeled.

### 6.2 The ladder

The table in the bible, section 4.3, set as a figure: seven rows, the bottleneck removed at each step shown on the riser. Evidence and projection are marked by a solid or hollow marker.

### 6.3 The validation stack

Seven levels from characters to objectives, drawn as a stack. A marker shows where the person stands at each rung.

---

## 7. Tables

- A caption above: `Table N-K. What the table shows.`
- Seven columns at most; 12 rows at most on a page. Longer tables go to an appendix.
- Column headings in sentence case. Units in the heading, not in cells.
- A cell holds a phrase, not a paragraph.
- A table is used where the reader compares. Otherwise use prose.

---

## 8. Code and templates

- Fenced blocks with a language tag. 25 lines at most.
- Pseudocode or a neutral notation by default. A real language or tool appears only inside a dated box.
- Templates (contract, work order, receipt, cohort record, campaign card) are printed in full once, in Appendix B, and excerpted in chapters at 12 lines or fewer.
- Nothing is copied from a repository unless its license allows it and the author approves.
- No host names, absolute paths, account names, credentials or project code names in any block.

---

## 9. Cross-references

- To a chapter: "see Chapter 11". To a section: "see 'Receipts' in Chapter 11", linked to its anchor.
- Forward references are allowed to promise; backward references are allowed to point. Neither re-teaches.
- Figures and tables are referred to by number, never as "the figure below".
- The Lab's earlier stations are not referenced by page; the reader is assumed to have followed it.

---

## 10. Sources and notes

- A fact from a public source gets a numbered note: `[^10-4]`. Notes are collected at the end of the chapter file and assembled into the back matter.
- A note gives author or organization, title, date, URL, and the date read. Repository facts give the repository, the revision and the date read.
- Unpublished author material is cited as such: "Author manuscript, not yet public".
- Quotations are 14 words or fewer, one per source, and only where the exact words matter. Everything else is paraphrased.

---

## 11. Tokens

A draft may contain these. A draft may not hide a gap.

| Token | Meaning |
|---|---|
| `[AUTHOR]` | Only the author can supply this |
| `[A-nn]` | Waiting on that author input |
| `[E-n]` | Waiting on that experiment |
| `[INTERVIEW]` | A From the Floor slot with no recording yet |
| `[SCENE]` | A scene the author may supply; the chapter works without it |
| `[COUNSEL]` | Needs legal review |
| `[VERIFY]` | A † fact to re-verify before print |

---

## 12. Index and glossary tags

- First definition of a bible term in each chapter: `*term*{.def}`. The glossary is generated from the bible and these tags.
- Index entries: `<!-- index: receipts -->` on the paragraph. The lifecycle stages, the undercurrents, gap IDs, box titles and every bible term are index terms.

---

## 13. Length control

- Page targets assume 340 words per page including figures, which is the model book's density.
- The word ceiling in each brief counts everything in the chapter file except figure specs, notes and hidden traces.
- The budget line in each brief divides the ceiling among the opening, the sections, the Lab, the other boxes and the closers. The planner may move up to 20% between sections. Nobody may raise the chapter total.
- A chapter that is complete at 85% of its ceiling is better than one padded to 100%.
- The assembled body must not exceed 125,000 words. If it does, the continuity editor cuts repetition first, then examples that duplicate a point, then the longest section of the longest chapter.
