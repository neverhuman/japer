# The Last Commit: Production Runbook

Final edition · December 10, 2026

How a team of agents takes this package to a complete manuscript that people can review. The book is produced by the method it teaches: intent is fixed first, the plan gets the strongest model, the cheapest capable model drafts, a different model verifies, and a person answers for the result.

---

## 1. What "done" means

**A chapter is done** when it passes every check in section 8, scores 85 or more on the rubric in section 9 with no hard failure, and its named human reviewers have read it.

**The book is done** when all 21 chapters, the preface, five appendices, the glossary and the figure specifications are done; the assembled body is at or under 125,000 words; the whole-book pass in section 13 is complete; and the author has written or approved Chapters 1 and 21 and every My Advice and Thesis box.

---

## 2. Roles

One agent holds one role at a time. The drafter of a chapter is never its verifier.

| Role | Tier | Does | May not |
|---|---|---|---|
| **Lead** (managing editor) | Strongest | Opens waves, assigns chapters, resolves conflicts between briefs and evidence, keeps the decision log, runs the whole-book pass | Draft chapters; change the bible without a person |
| **Planner** | Strongest | Turns a brief into work orders; sets section budgets; lists evidence per section; raises blocking questions | Write prose |
| **Researcher** | Cheapest capable | Builds the chapter's evidence pack from the ledger; re-verifies † facts against primary sources; snapshots sources into `evidence/` | Add a fact to the ledger without a source and a class |
| **Drafter** | As the brief says | Writes one work order at a time | Use evidence not in the work order; exceed a ceiling; invent anything |
| **Verifier** | Strongest, and a different model family from the drafter where possible, in a clean context | Runs the checks; traces every factual sentence; recomputes every number; scores the rubric | Rewrite the draft |
| **Continuity editor** | Strongest | Checks definitions, the Lab, pointers, repetition and voice across chapters | Change facts |
| **Figure maker** | Cheapest capable | Writes figure specs; draws figures from specs | Add data not in the spec |
| **Copy editor** | Cheapest capable | Applies the style guide's mechanics | Change meaning or claims |

---

## 3. What each role loads

Context is a budget. Load only this.

| Role | Loads |
|---|---|
| Planner | Bible; this runbook; style guide sections 2 and 3; the chapter brief and its part opener; the Lab rows up to this chapter; ledger entries the brief names plus the ledger's section 9; handoff files of the chapters this one depends on |
| Researcher | The brief; the ledger; primary sources |
| Drafter | Bible sections 3, 4 and 5; style guide; format spec; one work order; the evidence pack for that work order; the previous section as drafted |
| Verifier | Bible; style guide; format spec; pitfalls file; the brief; the ledger; the draft; the record |
| Continuity editor | Bible; master outline; all drafts so far; all handoff files |

Nobody loads the whole package "to be safe". Nobody loads another chapter's draft except to check a pointer or avoid repeating it.

---

## 4. Waves and holds

The waves and their dependencies are in `04-master-outline.md`, section 6. A wave opens when the previous wave's freeze list is frozen.

**Human holds.** The team can run every wave without stopping. Three holds are strongly advised because they are cheap and what they catch is expensive:

1. **After Wave 1.** A person reads Chapters 2 and 10. If the voice, the figure or the handling of the 97% count is wrong, it is wrong 19 more times.
2. **After Wave 3.** A person reads Part II for repetition and for whether the Lab reads as one story.
3. **Before Wave 6 ends.** The author writes or approves Chapters 1 and 21, every Thesis box and every My Advice.

If no person is available at a hold, the lead records that the hold was skipped and continues.

---

## 5. The loop for one chapter

1. **Evidence pack** (researcher). One file per chapter: each ledger entry the brief names, its class, its mark, its exact printable wording, and for † entries the result of re-verification.
2. **Plan** (planner). One work order per section, from the template in section 6. Budgets sum to the brief's section total. Blocking questions go to the lead now, not during drafting.
3. **Plan check** (lead). Every section has an evidence list or is marked teaching only. No two sections teach the same thing. Nothing duplicates an earlier chapter's home concept. The month-test sentence is specific.
4. **Draft** (drafter). One work order at a time, in order. Each factual sentence carries its trace. Missing evidence becomes a token, never a guess.
5. **Figures** (figure maker). A spec for each exhibit in the brief; the lifecycle figure with the right highlight.
6. **Verify** (verifier). Section 8, then the rubric. The report lists failures by section and sentence.
7. **Repair** (drafter). Fix what the verifier found. A second verification covers the repaired sentences and everything they touch. Three rounds at most; after that the lead decides whether the brief is wrong.
8. **Continuity** (continuity editor), then **copy edit**, then **human review** as the brief names.
9. **Handoff and learning.** The drafter writes the handoff file: the terms this chapter introduced, the state of the Lab, the Asset Note, anything the next chapter must not repeat. The lead logs what the verifier caught. If the same fault appears in two chapters, the lead proposes a change to the style guide or this runbook, not a fix to the sentence.

---

## 6. Work order template

```
## Work order chNN.sM
Section: N.M <title>
Budget: <words, from the brief; changes of up to 20% noted here>
Purpose: <one sentence: what the reader can do after this section>
Month test: <what this gives a reader with a month of daily agent use>
Subsections: <from the brief, in order>
Evidence allowed: <ledger IDs with class and printable wording> | teaching only
Example to use: <the concrete example this section is built around>
Must point to, not repeat: <chapter and section for each prior concept>
Boxes placed here: <box names, if any>
Exhibit: <figure or table number, if any>
Stop and ask if: <conditions>
Done when: <checks>
```

---

## 7. The chapter record

```yaml
chapter: 10
wave: 1
draft_tier: S
verifier_model_family: ""
words: 0
ceiling: 7500
sections:
  - id: "10.6"
    words: 0
    month_test: ""
    claims:
      - sentence_id: "10.6-s4"
        class: Measured
        ledger: [R-AD-18]
        recomputed: true
style:
  mean_sentence: 0
  short_share: 0
  long_share: 0
  you_per_1000: 0
  i_per_1000: 0
figures: []
boxes: []
lab:
  station: 10
  artifact: ""
  fixed_facts_hold: true
thesis_box: T-04
tokens_remaining: []
dagger_facts_reverified: []
pointers: []
rubric_score: 0
hard_failures: []
questions_for_humans: []
verification_rounds: 0
```

The preface's account of how the book was made is generated from these records.

---

## 8. Verification

### 8.1 Checks a script can run

| ID | Check | Rule |
|---|---|---|
| L01 | Length | At or under the ceiling; a warning under 80% |
| L02 | Structure | Every section and subsection in the brief is present, in order, with its anchor |
| L03 | Section budgets | Within 20% of the work order |
| L04 | Style measures | The ranges in the style guide, section 2 |
| L05 | Banned words | The lists in the style guide, section 6.2 |
| L06 | Mechanics | No em dashes, exclamation marks or ellipses in running text |
| L07 | Bare percentages | Every percentage has its count in the same or the adjacent sentence |
| L08 | Multipliers | Every "Nx", "N-fold" or "N times" is flagged for the multiplier rule |
| L09 | Traces | Every sentence containing a number, a date or a named system has a ledger trace |
| L10 | Ledger | Every traced ID exists; every † ID appears in `dagger_facts_reverified` or the sentence carries `[VERIFY]` |
| L11 | Sanitization | No model product names, host names, paths, addresses, account names or project code names outside dated exhibits |
| L12 | Protected phrases | "100% parity", "drop-in replacement", "100% Rust", "half the power", "50% power", "world's most" and "97% of" appear only inside a Thesis box or a quotation of the author |
| L13 | Boxes | Counts and word limits from the format spec; exactly one Lab box |
| L14 | Lab facts | Times, the tuple and the permissions match the bible, section 4.6 |
| L15 | Figures | Four to six; each referenced before it appears; each has a spec and alt text |
| L16 | Closers | Present, in order; the Conclusion ends on the handoff; 5 to 10 resources |
| L17 | References | Every chapter, section, figure and table reference resolves |
| L18 | Headings | No numbers; title case; none stacked; none with a single child |
| L19 | Quotations | 14 words or fewer; one per source |
| L20 | Repetition | No run of eight or more words shared with an earlier chapter, outside bible definitions |

### 8.2 Checks that need judgment

1. **Trace.** For each factual sentence, read the ledger entry. Does the wording stay inside the entry's class and boundary?
2. **Recompute.** Every number, from the ledger's raw figures.
3. **The month test.** For each section, would the primary reader have known this already?
4. **The opposing case.** Where the brief calls for one, is it something its holders would sign?
5. **The brochure test.** Remove every Engine Room and Thesis box. Does the chapter still teach everything in its promise?
6. **The Lab.** One station, the right artifact, no recap, labeled as constructed.
7. **The promise.** After the chapter, can the reader do what the promise says? The Try It should be possible from the chapter alone.

---

## 9. Rubric

| Criterion | Points |
|---|---|
| Keeps its promise and passes the month test | 15 |
| Teaches in the brief's structure, clearly, with a concrete example per section | 15 |
| Evidence: every claim traced, classed and bounded | 20 |
| Limits and the opposing case are stated fully | 10 |
| The Lab and continuity | 10 |
| Prose: style measures met, nothing from the banned lists, reads as one voice | 10 |
| Exhibits earn their space | 5 |
| Boxes and closers complete and within limits | 5 |
| Usable tomorrow: Questions to Ask, Try It, the artifact | 10 |

**Hard failures.** Any one sends the chapter back whatever its score.

1. An invented fact, scene, quotation, person or source.
2. A claim stated above its class, or an author thesis stated as fact outside its box.
3. A bare percentage or a multiplier without its denominator and baseline.
4. A limitation in the source left out of the text.
5. The Lab used as evidence, or one of its fixed facts changed.
6. An unsanitized name.
7. A section from the brief missing.
8. The chapter over its ceiling.
9. A factual sentence with no trace.
10. A legal passage without `[COUNSEL]`.
11. Another organization's system described beyond its sources.
12. A static audit described as proving run-time behavior, or a computational result described as built or tested.

---

## 10. Blocked inputs

A missing author input never stops a draft and is never papered over.

1. Write the teaching sections in full.
2. Where the author's material belongs, place the token and one sentence saying what will go there.
3. For a thesis, print the Thesis box from the bible as it stands today.
4. Add the item to `records/author-queue.md` with the chapter, the section, what is needed and what it unlocks.

The author queue, sorted by what each item unlocks, is the first thing a human reviewer sees.

---

## 11. Dispatch prompts

**Lead.** "You are managing editor for *The Last Commit*. Read the bible, the master outline, this runbook and the pitfalls file. Open Wave 1. For each chapter in the wave, dispatch a researcher, then a planner; check each plan; dispatch drafters one work order at a time; dispatch a verifier that did not draft; route repairs; then continuity, copy edit and human review. Keep a decision log. Do not change the bible. When evidence and a brief disagree, the evidence wins; record it and tell a person."

**Researcher.** "Build the evidence pack for Chapter N. For each ledger ID in the brief, copy the entry, its class and mark, and its printable wording. For each † entry, go to the primary source and record what you found and when. Snapshot each source. Do not paraphrase a source into a stronger claim. List anything in the brief that the ledger does not support."

**Planner.** "Load the bible, the brief for Chapter N with its part opener, the evidence pack, the Lab rows through this chapter, and the handoff files of the chapters it depends on. Produce one work order per section using the template. Budgets must sum to the brief's section total. For each section write the purpose, the month-test sentence, the example it is built around, the evidence allowed, and what must be pointed to and not repeated. Place each box. List blocking questions. Write no prose."

**Drafter.** "Load the bible sections 3 to 5, the style guide, the format spec and work order chNN.sM with its evidence. Write this section only, within budget, in the format spec's markup. Build it around the named example. Put a ledger trace on every factual sentence. Where evidence is missing, leave the correct token and say what belongs there. Do not summarize the section at its end. Return the section and its claims list."

**Verifier.** "You did not write this. Load the bible, the style guide, the format spec, the pitfalls file, the brief, the ledger, the draft and the record. Run checks L01 to L20 and report each failure with its location. Then, for every factual sentence, read its ledger entry and confirm the wording stays within the entry's class and boundary. Recompute every number. Apply the seven judgment checks. Score the rubric. List hard failures first. Do not rewrite anything."

**Continuity editor.** "Load the bible, the master outline, the drafts of Chapters 1 to N and their handoff files. Check every definition against the bible, the Lab against its fixed facts and its arc, every pointer, and every concept taught twice. Check that each chapter ends on its handoff and the next begins without recapping it. Report. Change wording only."

**Figure maker.** "For each exhibit in the brief for Chapter N, write a figure spec in the format spec's form: purpose, kind, data with its ledger ID or 'diagram', elements, the one thing to see, alt text. Use the shared lifecycle figure with this chapter's highlight as Figure N-1 where the format spec calls for it. Add no data."

---

## 12. Human reviews

| Review | Who | When | What they can change |
|---|---|---|---|
| Wave 0 lock | Author or a delegate | Before drafting | The bible; the default decisions |
| Anchor read | Author | After Wave 1 | Voice, figure, the handling of evidence |
| Technical | The reviewers each brief names | After verification | Facts and boundaries |
| Reader panel | Ten or more people who match the primary reader | After Waves 1 and 3 | Briefs not yet drafted, through the lead |
| Counsel | United States, United Kingdom, European Union | Before print | Chapters 19 and 20; Appendix B's rights templates |
| Author | The author | Every chapter; Chapters 1 and 21 in full | Everything |

---

## 13. The whole-book pass

Wave 6, run by the lead and the continuity editor on the assembled manuscript.

1. **Length.** Body at or under 125,000 words. Cut repetition first, duplicate examples second.
2. **Repetition.** Run L20 across all chapters. Each bible term is defined once per chapter at most and taught in one chapter only.
3. **The Lab, read alone.** Extract the 21 Lab boxes and read them in order. They must read as one story with no recap and no contradiction.
4. **The theses, read alone.** Extract the ten Thesis boxes. Each matches the bible. None is restated as fact elsewhere.
5. **The gaps.** Every Open Problems closer matches the Gap Ledger. Appendix D is regenerated from the ledger on the day.
6. **Handoffs.** Read each chapter's last paragraph and the next chapter's first. They should meet.
7. **Voice.** Compare style measures across chapters. A chapter that sits outside the others is revised.
8. **The brochure test for the book.** Count Engine Room boxes and the words in them. They should be under 5% of the body.
9. **Sanitization and tokens.** Run L11 and list every remaining token for the author.
10. **Front and back matter.** The preface's production table is generated from the records. The glossary matches the bible. Index tags are collected.
