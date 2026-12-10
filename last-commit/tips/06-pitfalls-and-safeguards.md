# The Last Commit: Pitfalls and Safeguards

Final edition · December 10, 2026

How this book could fail, how each failure would show itself, and which rule in this package prevents or catches it. The verifier and the lead load this file. A pitfall with no safeguard is a defect in the package; report it.

Safeguard references: **Bible** `01`, **Style** `02`, **Format** `03`, **Outline** `04`, **Runbook** `05`, **Ledger** `07`. L-numbers are the scripted checks in the runbook, section 8.1. HF-numbers are the hard failures in the runbook, section 9.

---

## 1. A pre-mortem

Suppose it is a year from now and the book has failed. These are the ten most likely reasons, most likely first.

| # | Why it failed | What prevents it |
|---|---|---|
| 1 | **It told experienced readers what they already knew.** Reviews said so, as they did of comparable titles. | The month test on every section (Runbook 6, 8.2). One primary reader (Bible 9). A reader panel after Waves 1 and 3. |
| 2 | **A reviewer checked a headline number and it did not hold.** One inflated claim discredited the rest. | Ten theses printed only as thesis, evidence and test (Bible 5). Count before rate (Style 7). L07, L08, L12; HF-2, HF-3. |
| 3 | **It read as a brochure for the author's products.** | Principle first; Engine Room limits (Format 4); the brochure test (Runbook 8.2, 13); gaps given equal space. |
| 4 | **It read as machine-written.** Even rhythm, signposting, summaries at the end of every section. | Measured style targets (Style 2); banned lists (Style 6.2); before-and-after examples (Style 9); L04 to L06; a human anchor read. |
| 5 | **Twenty-one chapters by different agents did not read as one book.** Terms drifted; the running case contradicted itself. | Bible definitions used verbatim; Chapter 2 frozen first; handoff files; the continuity editor; the Lab read alone (Runbook 13). |
| 6 | **It was too thin at 400 pages for so much ground.** | Section budgets; one home chapter per concept; Part II deep, Parts III and IV short; a cut plan (Outline 7). |
| 7 | **It dated within a year.** | No tool in running text; dated boxes; Half-Life closers; the companion ledger. |
| 8 | **It repeated itself.** | L20; "point, do not re-teach" in every work order; the whole-book repetition cut. |
| 9 | **The chapters only the author could finish were never finished.** | The author queue sorted by what each item unlocks (Runbook 10); complete structure with tokens so the remaining work is small and visible. |
| 10 | **Nobody knew it existed.** | Outside this package's scope. The lifecycle figure, the scorecard and the Gap Ledger are designed to be published ahead of the book. |

---

## 2. The register

### 2.1 Truth and evidence

| ID | Pitfall | How it shows | Safeguard | Caught by |
|---|---|---|---|---|
| P-01 | A fact, scene, quotation or person is invented to fill a gap | A vivid detail with no trace | Tokens in place of guesses (Format 11); scene bank only (Style 4) | L09; HF-1 |
| P-02 | The author's bold claims are printed as facts | "Our forge has full parity"; "half the power" | Thesis boxes (Bible 5); protected phrases | L12; HF-2 |
| P-03 | A percentage loses its count | "97% of tasks" | Count before rate (Style 7) | L07; HF-3 |
| P-04 | A multiplier loses its baseline | "100x faster" | The multiplier rule (Bible 3.2) | L08; HF-3 |
| P-05 | A source's own caveat is dropped | An interval that includes zero is not mentioned; "self-reported" disappears | Boundary in the same or next sentence (Style 7); printable sentences (Ledger 9) | Judgment check 1; HF-4 |
| P-06 | A carried fact is stale or wrong | A † number printed without re-checking | The researcher re-verifies every † entry (Runbook 5) | L10 |
| P-07 | Versions are mixed | A latency from one release beside a quality score from another | The Engine Room header names version and date read (Format 4) | Judgment check 1 |
| P-08 | A computational result is described as built or tested | "The evolved design outperforms…" | Screen, report, physical tiers (Chapter 15 and 16 briefs) | HF-12 |
| P-09 | A static audit is described as proving behavior | "The auditor guarantees correctness" | Chapter 11 brief; "proves" is banned (Style 7) | HF-12 |
| P-10 | Another organization's system is characterized beyond its sources | Speculation about a competitor's method | Reported class; nothing beyond the source (Bible 3.3) | HF-11 |
| P-11 | A private name leaks | A host name, a model product name, a project code name in prose | Sanitization (Format 8; Style 6.1) | L11; HF-6 |
| P-12 | The Lab is used as proof | "As W-17 shows, fleets…" | Lab rules (Bible 4.6) | HF-5 |
| P-13 | Too much is quoted from a source | A paragraph from an article or a README | 14 words, one per source (Format 10) | L19 |
| P-14 | A fact enters the ledger with no source | A convenient number appears mid-draft | Only the researcher adds entries, each with source and class (Runbook 2) | Lead |

### 2.2 The agent process

| ID | Pitfall | How it shows | Safeguard | Caught by |
|---|---|---|---|---|
| P-15 | Too much context produces generic text | A drafter given the whole package writes about everything | Load lists per role (Runbook 3) | Lead |
| P-16 | A plan error is copied into every section | Work orders overlap; a section has no example | Plan check before drafting (Runbook 5) | Lead |
| P-17 | The writer grades its own work | Verification finds nothing | Separate verifier, different model family, clean context (Runbook 2) | Lead; section 3 below |
| P-18 | Parallel drafters drift apart | Two words for one thing; two versions of the Lab | Bible terms verbatim; waves with freeze lists (Outline 6); handoff files | Continuity editor |
| P-19 | A chapter recaps the last one | "In the previous chapter we saw…" | No-recap rule (Style 3.4); banned signposts | L05, L20 |
| P-20 | Length creeps | Every chapter lands exactly on its ceiling; the book passes 125,000 words | Ceilings are ceilings; 85% complete beats 100% padded (Format 13) | L01; whole-book pass |
| P-21 | A token is quietly removed | `[A-06]` vanishes and a paragraph of guesswork replaces it | Tokens tracked in the record (Runbook 7) | Record comparison between drafts |
| P-22 | The output is patched and the cause stays | The same fault recurs in the next chapter | "Fix the guide, not the sentence" (Runbook 5, step 9) | Lead's fault log |
| P-23 | Two agents write one file | Conflicting edits | One file, one writer (Format 1) | Lead |
| P-24 | A brief is treated as text to print | Planning labels, "month test" or section numbers appear in the chapter | Printed headings carry no numbers (Format 3); field names never appear in prose | L18; verifier |
| P-25 | Repair loops without end | Round four of fixes to the same section | Three rounds, then the lead reviews the brief (Runbook 5) | Record |

### 2.3 Prose

| ID | Pitfall | How it shows | Safeguard | Caught by |
|---|---|---|---|---|
| P-26 | Signposting and throat-clearing | "In this section we will explore…" | Style 3.2, 6.2 | L05 |
| P-27 | Hype | "revolutionary", "world's most" | Style 6.2 | L05, L12 |
| P-28 | Stacked hedges | "may potentially suggest" | Hedge once, where the uncertainty is (Style 6.2) | L05 |
| P-29 | Uniform rhythm | Every sentence about 20 words; every paragraph four sentences | Short and long shares (Style 2) | L04 |
| P-30 | Lists where an argument belongs | A page of bullets with no reasoning | Lists only for parallel items; each item then explained (Style 3.5) | Verifier |
| P-31 | A moral at the end of every section | "This shows the importance of…" | No summary sentence (Style 3.2) | L05; verifier |
| P-32 | Abstraction without an example | A page with no concrete case | One example per 400 words; each work order names its example | Judgment check; reviewer |
| P-33 | Sentences that could be in any book | "Software is changing rapidly" | The final read (Style 10) | Drafter; verifier |
| P-34 | Dramatic punctuation | Em dashes, one-line paragraphs, rhetorical questions | Style 6.2, 6.3 | L06 |

### 2.4 Teaching and structure

| ID | Pitfall | How it shows | Safeguard | Caught by |
|---|---|---|---|---|
| P-35 | Too high a level to act on | The reader agrees and can do nothing | A worked artifact, Questions to Ask and Try It in every chapter | Rubric: usable tomorrow |
| P-36 | A tool tutorial | Steps for one product's interface | Tools only in dated boxes (Bible 2.4) | Verifier |
| P-37 | Breadth crowds out depth | Part III as long as Part II | Fixed part budgets (Outline 1) | L01 |
| P-38 | Figures as decoration | A figure the text never uses | Reference before appearance; "the one thing to see" (Format 5) | L15 |
| P-39 | Boxes crowd out the chapter | Six boxes on four pages | Box limits per chapter (Format 4) | L13 |
| P-40 | The opposing case is a straw man | An objection nobody holds | A skeptic reviews it; "something its holders would sign" | Judgment check 4; human review |
| P-41 | The book contradicts its own method | A chapter on verification that was not verified | The production record is printed in the preface | Whole-book pass |

### 2.5 Legal and reputation

| ID | Pitfall | How it shows | Safeguard | Caught by |
|---|---|---|---|---|
| P-42 | Legal advice | "You own code your agents write" | `[COUNSEL]` on every legal passage; three jurisdictions | HF-10; counsel |
| P-43 | Unfair statements about named companies | "Legacy" used as a fact about an incumbent | Incumbents described from their own documentation; "legacy" once, attributed, in a dated box | L12; author |
| P-44 | Unpublished research printed without clearance | Manuscript numbers stated as results | † marks; A-07, A-08, A-21; blank cards for uncleared campaigns | L10; author |
| P-45 | Copied code or text | A repository excerpt with no license check | Format 8, 10 | Verifier; author |
| P-46 | A person named without consent | An engineer identified in a scene | Roles, not names, unless permission is recorded | Verifier |

### 2.6 The project

| ID | Pitfall | How it shows | Safeguard | Caught by |
|---|---|---|---|---|
| P-47 | The whole manuscript is finished before anyone outside reads it | Structure hardens; changes become expensive | Three human holds; a reader panel (Runbook 4, 12) | Lead |
| P-48 | An experiment contradicts a thesis | E-1 returns a lower rate; E-3 shows no lift | The Thesis box already says what would overturn it. Print the result; revise the chapter. | Author |
| P-49 | Experiments slip | Theses stay theses at press time | The book is complete with Thesis boxes as they stand | None needed |
| P-50 | The author's time runs out | Chapters 1 and 21 remain tokens | A short, ordered author queue; agents prepare raw material | Lead |

---

## 3. Early warnings for the lead

Stop and look when any of these appears.

- A verifier reports no failures on a first draft.
- A chapter lands within 1% of its ceiling.
- Two chapters have nearly identical style measures in every row.
- A draft has no tokens in a chapter the outline lists as waiting on the author.
- The same ledger entry is paraphrased more strongly each time it appears.
- Engine Room and Thesis boxes together pass 5% of a chapter.
- A Lab box runs over 250 words or mentions an earlier station.
- A section's first sentence would fit any chapter.
- A researcher could not find a primary source and the fact is still in the draft.
- The fault log shows the same fault in three chapters.

---

## 4. What each file is for, as a safeguard

| File | Prevents |
|---|---|
| Bible | Drift in terms, structure and claims; loss of the mission |
| Style guide | Machine-sounding prose; hype; hedging; a voice that changes by chapter |
| Format specification | Chapters that do not assemble; untraceable sentences; inconsistent boxes and figures |
| Master outline | Wrong order of work; broken dependencies; a Lab that contradicts itself; length drift by part |
| Production runbook | Self-graded work; plan errors; endless repair; unverified facts |
| This file | Known failures going unnoticed |
| Evidence ledger | Invented, inflated or stale facts |
| Chapter briefs | Thin or repetitive chapters; missing sections; a claim worded the wrong way |
| Front and back matter | Appendices that argue; a preface that promises what the chapters do not deliver |
| Decisions and experiments | Work stalled on choices only the author can make; theses with no way to settle them |
