# Style

Source: `tips/02-style-guide.md`, final edition, 10 December 2026. The measured targets in that file were taken from *Fundamentals of Data Engineering*. This file keeps those targets, the term list, the bans, and the claim templates.

`tips/02_Style_and_Storytelling.md` belongs to the rejected 24-chapter edition. Three moves from it are kept because they do not fight the measured targets or the banned list: a chapter resolves one decision and exposes the next; a section has to work for a reader going straight through, a reader opening it at a desk, and a team reading it together; show a mechanism that works, then the limit that mechanism exposes. Its authority line, its subtitle, the term "AI coding assistant", and its page count are not used. Ledger entry M-01 is the page count for the model book.

Where this file and a chapter file disagree about the wording of a specific claim, the chapter file wins. Where this file and the evidence ledger disagree about a fact, the ledger wins.

## Voice

A battle-tested process-control engineer explaining systems to a peer across a whiteboard—bold, crisp, operational, and allergic to hype (see `docs/18-v2-editorial-standard.md`). Plain words, complete sentences, no performance, and no defensive compliance-bot hedging. The author has governed semiconductor fabs and shipped production data platforms; he states what worked, what broke, and what experiment settles an open claim without hiding behind repetitive boilerplate. The reader is addressed as "you" and is assumed to be competent and busy. Opinions are stated as opinions and dated. Numbers arrive with their limits attached cleanly.

Profound, in this book, means a mechanism, a count, and a named judge. It does not mean a superlative.

## v2 Bestseller Anti-Patterns (Banned Alongside Hype/Filler)

- **Commit-log chapter openings:** Never open a chapter with a 12-char Git SHA or internal README citation; open with an operational clash, real war story, or sharp decision question.
- **Compliance-bot repetition:** State epistemological rules once in the Preface (*How to Read Claims in This Book*) and once in Chapter 20 (§20.6). Do not pepper every page with *"illustrative, not fleet data"*, *"constructed; not evidence"*, or raw `[EXPERIMENT NOT RUN]` brackets.
- **Pre-1.0 bug-tracker Engine Room boxes:** Lead with the universal architectural pattern demonstrated, followed by a concise 2-sentence *Open Edge* note; move Git SHAs and internal blocker matrices to the companion repo.

## Measurable targets

| Measure | Target for every chapter | How it is checked |
|---|---|---|
| Mean sentence length | 17 to 21 words | Script |
| Sentences of 12 words or fewer | 22% to 32% | Script |
| Sentences of 30 words or more | 12% at most | Script |
| Median paragraph | 60 to 110 words; 3 to 6 sentences | Script |
| "you" and "your" | 6 to 11 per 1,000 words | Script |
| First person | "I" 1 to 4 per 1,000, outside boxes; "we" only for the author and the reader together | Script |
| Questions | 6% of sentences at most, outside Questions to Ask boxes | Script |
| Concrete examples | At least one per 400 words | Reviewer |
| Figures | 4 to 6 per chapter | Record |
| Tables | 1 to 3 per chapter | Record |
| Cross-references | 2 to 5 per chapter, each naming the chapter | Script |
| Heading every | 200 to 450 words | Script |

The model book measured about 18.8 words a sentence, about 8.5 "you" or "your" per 1,000 words, and about 4.6 "we" per 1,000. A chapter outside a range is reported. The drafter fixes it or says why.

## How a chapter flows

Part II chapters open in this order.

1. An optional sourced scene, 250 words at most, and only from the scene bank.
2. One paragraph on why this stage matters to the reader's work.
3. The promise from the brief, in the reader's terms.
4. One roadmap sentence that lists what the chapter covers, in order, and points to the lifecycle figure.

Other chapters use the first three and a shorter roadmap. No epigraphs. No history lesson. No definition of a term the spine already defines.

A section opens by saying what it is for, in one sentence that could not open any other section. It then teaches the idea, why it holds, an example, and what to do about it. It ends when it has said it. No summary sentence at the end of a section.

One idea to a paragraph. The first sentence carries it. A paragraph that needs "also" to join two ideas is two paragraphs.

Sections follow because of their order. Where a link is needed, state the dependency. Every chapter ends with the handoff from its brief, in one or two sentences, inside the Conclusion.

Use a short lead-in and a list for considerations and for Questions to Ask. After the list, take each item in a short paragraph. Do not leave a list unexplained, and do not turn an argument into bullets.

## Story

1. Start with what happened. A scene gives the date, what was done, and what was observed, and only then what it shows. A scene is at most 250 words.
2. Use the number as the turn. The fact does the work.
3. One scene per chapter opening at most. One Failure File per chapter. Two From the Floor boxes at most.
4. The Lab is a serial. Each station begins where the last ended and closes on the artifact. Never recap earlier stations.
5. Campaigns are told from their cards, in the card's order, including what was discarded.
6. If a result was self-judged, computational only, or released by override, the story says so where it happens.
7. No invented people, dialogue, or detail. People in sourced scenes are named only with permission. Otherwise use the role.

## Person and tense

"You" is the reader. "I" is the author, used for judgment and experience. "We" means the author and the reader working through something together. Present tense for what is true. Past tense with a date for what happened. Active voice with a named actor. The Lab is present tense.

## Terms

| Use | Not |
|---|---|
| agent (a model plus a harness); worker (an agent doing one work order) | bot, AI, assistant, copilot, unless naming a product in a dated box |
| tier: frontier, mid, small, your own | a model's product name in running text |
| the cheapest hosted tier | the product name of that tier |
| contract, work order, workplan | ticket, task spec, prompt, unless a prompt is meant |
| receipt, witness | proof, unless quoting the canon's own term |
| validated outcome | shipped PR, merged change |
| the model book | a long form of that title after the first mention in the preface |
| incumbent platforms | "legacy platforms", except once, attributed to the author, in Chapter 12's My Advice |

A defined term keeps one meaning. Italicize it where it is first defined in a chapter.

## Do not write

Hype: revolutionary, game-changing, unprecedented, world-class, cutting-edge, magic, superhuman, the world's most, 10x as an adjective.

Filler: very, really, quite, simply, just, basically, essentially, actually, clearly, obviously, of course, it is important to note, it is worth noting, needless to say.

Signposting: in this section we will, as mentioned earlier, let's dive in, let's take a closer look, in conclusion, to summarize, the key takeaway is.

Also out: a colon or a question used to set up a reveal; one-line paragraphs for effect; therapy and cheerleading; an empty contrast that answers a claim nobody made; stacked hedges. Hedge once, where the uncertainty is, and say what it is.

"Proves", "solves", "guarantees", and "eliminates" are not used about any system.

## Mechanics

American spelling. Serial comma. No em dashes in running text. No semicolons where a period works. No ellipses for effect. No exclamation marks. Contractions are allowed: you'll, don't, it's. Spell out one to nine in prose. Numerals for 10 and above, for measurements, and for anything compared. A space before a unit: 13 ms, 0.33 J. Dates as October 18, 2026. Times as 24-hour with a zone. Headings in title case, with no numbers in the printed heading.

## Claims

| Class | Template |
|---|---|
| Measured | A count, a date, and who judged it. |
| Project-reported | "The project reports…", with the measure and the conditions. |
| Reported | "The company says…", and that the method is unpublished when that is so. |
| Author thesis | Inside a Thesis box only: "I believe…" |
| Projection | "If… then…", with each assumption stated. |
| Lab | Inside a Lab box. Any number is marked illustrative. |

The count comes before the rate. The judge is named. The boundary is in the same sentence or the next. An interval that includes zero is said to include zero. A comparison names both sides, the measure, and the conditions.

The sentences a technical editor can defend are in `docs/05-evidence-ledger.md`, section 9. Do not write a wider sentence than the row you are using.

## Boxes

| Box | Voice |
|---|---|
| The Lab | Present tense, third person, roles not names. Ends on the artifact. |
| Engine Room | Five labeled rows. Gaps get the same space as wins. |
| Thesis | First person for the thesis. Flat and exact for the evidence and the test. |
| Questions to Ask | Questions a reader can ask at work the next day. |
| Run the Numbers | The arithmetic, with each assumption on its own line. |
| Failure File | What happened, what it cost, what changed. No moral. |
| My Advice | First person, dated, one position, after the other side's best case. |
| From the Floor | The practitioner's words, the role, and the date. |
| Asset Note | Three sentences on what this stage adds to what the firm owns. |
| Campaign Card | Nine fields, filled or marked unknown. |

## Before handing a chapter on

Read it once as the primary reader and mark any sentence that could appear in any book, any paragraph the reader already knew after a month with an agent, any number without its count, date, and judge, any place the chapter repeats an earlier chapter, and any place the author's systems are praised and not described. Fix or cut each mark.
