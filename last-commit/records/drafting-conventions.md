# Drafting conventions

The markup every drafter, verifier and editor uses. `docs/03-style.md` governs wording and `docs/04-format.md` governs structure; this file only says how their rules are written down in the atoms so the tools can check them. Where this file and those disagree, they win, and this file is wrong.

## Where prose goes

```
draft/<part>/<chapter>/00-opening.md          the opening: scene, why it matters, promise, roadmap
draft/<part>/<chapter>/sNN-<slug>.md          one per outline section, same file name as the outline
draft/<part>/<chapter>/zz-closers.md          Where the Human Stays ... Additional Resources
```

`manuscript/chNN-<slug>.md` is assembled by `tools/assemble.py`. Never edit it. The chapter title (`#`) is written by the assembler; atoms start at `##`.

## Headings

```
## Two Timelines {#sec-2-9}
### Building a Service and Using It {#sec-2-9-1}
```

- Every section and subsection in the outline appears, in order, with its anchor: `sec-N-M` and `sec-N-M-K`.
- Printed headings carry no numbers, are in title case, and end in no punctuation except a question mark.
- A heading is never followed directly by another heading. Every A-head has an opening paragraph before its first B-head: one sentence that says what the section is for and could not open any other section.
- Closers are A-heads with these anchors: `{#sec-N-human}`, `{#sec-N-open}`, `{#sec-N-halflife}`, `{#sec-N-conclusion}`, `{#sec-N-resources}`.

## Traces

Every sentence that carries a number, a date or a named system ends with a hidden trace after its full stop:

```
On October 18, 2026, fleet leads recorded a first judgment on the cheapest hosted tier for 223 tasks. <!-- R-AD-18 -->
```

- Several IDs: `<!-- R-AD-18 R-AD-24 -->`.
- `spine`: a definition or fixed fact from `docs/02-spine.md`.
- `lab`: a Lab fixed fact, inside the Lab box only.
- `illustrative`: a hypothetical number in a teaching example. Prefer words to numerals in hypotheticals.
- A sentence with a note citation is traced by the note.
- A dagger (†) entry needs a re-verification row in `evidence/reverification.md` marked `confirmed`, or the sentence carries `[VERIFY]`.

## Notes and citations

Public sources and repository files are cited with pandoc citations against `evidence/references.yaml`. They render as Chicago notes, a full note the first time and a short one after:

```
Brooks stated his law as an outrageous oversimplification: adding manpower to a late software project makes it later [@brooks1975, 25].
```

- Put the citation before the sentence's full stop.
- Only keys that exist in `evidence/references.yaml` or a supplement beside it (`evidence/references-external-agy.yaml`) may be used. Never add one from memory.
- Quotations: 14 words or fewer, one per source, only where the exact words matter, inside straight double quotes.

## Boxes

A box is a blockquote whose first paragraph opens with its fixed bold label. Every line of the box, including the blank lines between paragraphs, starts with `>`.

```
> **The Lab (constructed).** Station 2. The product owner ...
>
> **Artifact:** contract W-17 ...

> **Thesis.** I believe nearly all well-planned coding tasks can be completed by the cheapest tier on a low token budget. <!-- T-04 -->
>
> **Evidence today.** ...
>
> **Test.** ...

> **Engine Room.** Admiralty 0.1.0, revision 56e97250b487, read December 10, 2026.
>
> **What it is.** ...
>
> **Wins.** ...
>
> **Gaps.** ...
>
> **Blocker.** ...
>
> **How it closes.** ...

> **Questions to Ask.** Before you trust a completion rate:
>
> - Which of the four meanings of "completed" does this rate use?
> - ...
```

Labels, exactly: `The Lab (constructed).` `Engine Room.` `Thesis.` `Questions to Ask.` `Run the Numbers.` `Failure File.` `My Advice.` `From the Floor.` `Asset Note.` `Try It.`

Limits (words, excluding the label): Lab 250, Engine Room 220, Thesis 150, Run the Numbers 150, Failure File 150, My Advice 120, From the Floor 120, Asset Note 60, Try It 100; Questions to Ask holds 5 to 9 questions. Exactly one Lab, one Questions to Ask and one Try It per chapter. The Try It is the last block before the closers. A box sits in the atom of the section it follows.

## Figures

```
See Figure 2-4: the two histories run in parallel and meet only at the digest of the release.

![Figure 2-4. Two timelines joined by the digest of the running release.](../figures/ch02/fig-02-4-two-timelines.svg){#fig-2-4 alt="Two horizontal timelines ..."}
```

- The text names the figure and says what to look for before the figure appears.
- The caption opens `Figure N-K.` and is one sentence. Real data: the caption carries the date and the ledger ID. A diagram's caption makes no claim. A chart of Lab numbers says illustrative.
- Each figure has `figures/chNN/fig-NN-K-<slug>.spec.md` with: figure id, title, kind, purpose, data, elements, the one thing to see, alt text.
- Figure N-1 in Chapters 6 to 18 is the lifecycle figure with that chapter's stage filled. Chapter 2's Figure 2-1 is the master figure.

## Tables

```
Table: Table 2-1. Each stage asks one question and leaves one product a person can inspect.

| Stage | Question | Product | Typical failure |
|-------|----------------------|------------------|----------------------|
```

The caption sits above the table and opens `Table N-K.` Seven columns at most, twelve rows at most. The dashes in the separator row set relative column widths in print, so give every column at least as many dashes as its longest word has letters, plus two: a column of stage names needs at least 14 ("Verification" is 12 letters). A narrower column hyphenates its words in print (a typesetting test on December 11, 2026 printed "Verifica-tion" from a 7-dash column).

## Glossary and index marks

The first definition of a spine term in each chapter is marked `*term*{.def}` (`docs/04-format.md`, "Index and glossary tags"). Print sets it in italic with an index entry; the screen edition makes it a `<dfn>`. Mark the term only where the sentence defines it, once per chapter, with the spine's exact wording nearby.

```
Beneath the six stages lies the *substrate*{.def}: the codebase itself.
```

An index entry is an HTML comment on the paragraph, after its last sentence: `<!-- index: receipts; parent order -->`. Index the lifecycle stages, the undercurrents, gap IDs, thesis IDs, box titles and every spine term where a paragraph teaches them, not where it only mentions them.

## Tokens

Leave a token where only the author, an experiment, counsel or a later check can supply the content: `[AUTHOR]`, `[AUTHOR: approve]`, `[A-nn]`, `[DECISION: D-nn]`, `[E-n]`, `[EXPERIMENT NOT RUN]`, `[INTERVIEW]`, `[SCENE NEEDED]`, `[COUNSEL]`, `[VERIFY]`. A token is never hidden behind smoother prose. Every token is listed in `records/author-queue.md` at handoff.

## Checks

```
python3 tools/verify_manuscript.py --chapters 2 --section 2.3 -v   # after each section
python3 tools/verify_manuscript.py --chapters 2 --partial          # while the chapter is incomplete
python3 tools/verify_manuscript.py --chapters 2                    # the full gate, L01-L22
python3 tools/evidence_pack.py --chapters 2                        # the entries the chapter may use
```

A script cannot judge a claim's class, a month test or the opposing case. Those are the verifier's seven judgment checks (`docs/08-production.md`), and the challenge method in `docs/14-red-team-review.md` once it is adopted.

Two checks exist because a sentence with a valid trace can still say more than its source (red-team finding, December 11, 2026):

- **L21, trace agreement (warning).** Every number in a traced sentence, in digits or words, must appear in the cited entries of the chapter's evidence pack, and every traced ID must be in the pack. A warning is not a verdict. The verifier recomputes the number or narrows the sentence, and records each disposition in `records/chNN.record.yaml` under the sentence's claim.
- **Stale pack (L10).** A pack records a digest of its inputs. If the ledger, a re-read, an addition, the spine or the chapter's outline files change, the pack is stale: a warning while drafting, a failure at the full gate. Regenerate it with `python3 tools/evidence_pack.py --chapters N`, and check it with `--check`.

In a pack, each entry with a re-read shows the governing wording first and labels the ledger row below it as provenance. Print nothing wider than either.

**Vibe-writing is prose that sounds checked but isn't.** A red-team probe on December 11, 2026 ran 31 such sentences through the checker, and all 31 passed. They now trip these checks:

| Pattern | Example | Check |
|---|---|---|
| An attribution with no source | "Studies show…", "It is widely known…", "Experts agree…" | L22 fails |
| A named person with no source | "Imagine a developer named Sam…", "Alice, a senior engineer, …" | L22 fails; use a role, as the Lab does |
| A quotation put in someone's mouth with no source | "As one engineer put it, '…'" | L22 fails. A quoted phrase with no speaker may be a mention, so it warns |
| A rate in words with no count | "Ninety-seven percent of the tasks…" | L07 fails, like the digits |
| A rate with no number | "nearly all", "the vast majority of" | L07 warns |
| A multiplier in words | "twice as", "doubled", "ten times faster", "an order of magnitude" | L08 warns, like "10x" |
| A measured quantity in words with no trace | "Twenty-four tasks were never judged." | L09 fails, like the digits. "Six stages" and "three failures follow:" are structure, not measurements |
| A generalization about people | "Most teams…", "Developers often…" | L22 warns unless traced, or framed as a condition ("if nobody reads the log") |
| Scene detail with no source | "Last spring, a fintech team in Austin…" | L22 warns; leave `[SCENE NEEDED]` |
| Vague time, a recap, a stock phrase, "not X but Y", a stacked hedge | "In recent years", "As we have seen", "plays a crucial role", "may potentially" | L22 warns |

One pattern is left to the verifier, because no pattern match can judge it: a causal claim with no mechanism or source ("Because the plan was short, the run succeeded"). That is judgment check 2 (recompute and trace) and check 4 (the opposing case).

A warning is not a verdict. The verifier keeps the sentence only if it names its mechanism, its source or its count, and records the disposition in the chapter record.

**Further checks from the same review** (agy's list, December 11, 2026):

- **Engine Room:** five labeled rows, as `docs/04-format.md` says: What it is, Wins, Gaps, Blocker, How it closes.
- **Thesis box:** prints its T-nn exactly as `docs/02-spine.md` states it, after "I believe". A wider or narrower thesis fails L13.
- **Retired text:** the archive's superseded figures and the sentences the review retired fail L12 in the manuscript, as they do in the package. The needles live in `tools/check_conduct.py`. The cohort sentence prints once, in 10.6, under the T-04 box. A rate near 97% fails outside 10.6 in words as well as digits.
- **Traces:** a trace to a superseded addition (L-13, L-14) fails and names the ledger ID to cite. A bolded dagger row is a dagger. The chapter record cannot mark a fact re-verified when `evidence/reverification.md` says otherwise.
- **Comments:** a comment holds trace IDs (and `spine`, `lab`, `illustrative`) or an `index:` tag, nothing else. The screen edition shows trace lists to readers who switch them on and drops every other comment. Comments, link targets and citation locators are scanned for private names like running text, because the atoms are public.
