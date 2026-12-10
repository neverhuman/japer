# The Last Commit: Style Guide

Final edition · December 10, 2026

How the book sounds and how it moves. The targets in section 2 were measured from *Fundamentals of Data Engineering*; the verifier measures each draft against them. Where this guide and a chapter brief disagree about wording of a specific claim, the brief wins.

---

## 1. The voice in one paragraph

A senior engineer explaining the work to a peer across a table. Plain words, complete sentences, no performance. The author has built these systems and says what worked, what did not and what is still unknown. The reader is addressed as "you" and is assumed to be competent and busy. Opinions are stated as opinions and dated. Numbers arrive with their limits attached. The tone is the model book's: conversational, unhurried, specific, never breathless.

---

## 2. Measurable targets

| Measure | Model book | Target for every chapter | How it is checked |
|---|---|---|---|
| Mean sentence length | 18.8 words | 17 to 21 | Script |
| Sentences of 12 words or fewer | 27% | 22% to 32% | Script |
| Sentences of 30 words or more | 11% | 12% at most | Script |
| Median paragraph | about 100 words | 60 to 110 words; 3 to 6 sentences | Script |
| "you" and "your" | 8.5 per 1,000 words | 6 to 11 | Script |
| First person | "we" 4.6 per 1,000 | "I" 1 to 4 per 1,000, outside boxes; "we" only for author and reader together | Script |
| Questions | 6% of sentences | 6% at most, outside Questions to Ask boxes | Script |
| Concrete examples | "For example" about once a page | At least one per 400 words | Reviewer |
| Figures | 10 per chapter of 13,000 words | 4 to 6 per chapter | Record |
| Tables | 2 per chapter | 1 to 3 per chapter | Record |
| Cross-references to other chapters | about one per 2,000 words | 2 to 5 per chapter, each naming the chapter | Script |
| Heading every | about 300 words | 200 to 450 words | Script |

A chapter outside a range is not automatically wrong. The verifier reports it and the drafter either fixes it or says why.

---

## 3. How a chapter flows

### 3.1 The opening

Part II chapters open the way the model book's lifecycle chapters do.

1. An optional sourced scene, 250 words at most.
2. One paragraph on why this stage matters to the reader's work.
3. The promise from the brief, in the reader's terms.
4. One roadmap sentence that lists what the chapter covers, in order, and points to the lifecycle figure.

Other chapters use items 1 to 3 and a shorter roadmap. No epigraphs, no history lesson, no definition of terms the bible already defines.

### 3.2 The section

A section opens by saying what it is for, in one sentence that could not open any other section. It then teaches in this order: the idea, why it holds, an example, what to do about it. It ends when it has said it. No summary sentence at the end of a section.

### 3.3 The paragraph

One idea. The first sentence carries it. The rest support it with a reason, an example or a consequence. A paragraph that needs "also" to join two ideas is two paragraphs.

### 3.4 Transitions and handoffs

Sections follow from one another because of their order, not because a sentence announces the next one. Where a link is needed, state the dependency: "A contract nobody can check is a wish. The next section makes it checkable." Every chapter ends with the handoff the brief gives, in one or two sentences, inside the Conclusion.

### 3.5 Lists of considerations

The model book's signature move is a short lead-in followed by a list of questions or factors. Use it for *Key Engineering Considerations* and for Questions to Ask. After the list, take each item in a short paragraph. Do not leave a list unexplained, and do not turn an argument into bullets.

---

## 4. Storytelling

1. **Start with what happened.** A scene gives the date, what was done and what was observed, in that order, and only then what it shows. A scene is at most 250 words.
2. **Use the number as the turn.** "Exit code 0. The stub was still there." The fact does the work; do not add an adjective.
3. **One scene per chapter opening at most**, and only from the scene bank. One Failure File per chapter. Two From the Floor boxes at most.
4. **The Lab is a serial.** Each station begins where the last ended and closes on the artifact earned. Never recap earlier stations.
5. **Campaigns are told from their cards**, in the card's order, including what was discarded.
6. **Stories carry their limits.** If a result was self-judged, computational only, or released by override, the story says so where it happens, not in a footnote.
7. **No invented people, dialogue or detail.** People in sourced scenes are named only with permission; otherwise by role.

---

## 5. Person and tense

- "You" is the reader. "I" is the author, used for judgment and experience. "We" means the author and reader working through something together.
- Present tense for what is true. Past tense with a date for what happened.
- Active voice with a named actor. "The verifier rejects the change", not "the change is rejected".
- The Lab is told in the present tense.

---

## 6. Words

### 6.1 Use these terms, and only these

| Use | Not |
|---|---|
| agent (a model plus a harness); worker (an agent doing one work order) | bot, AI, assistant, copilot (unless naming a product in a dated box) |
| tier: frontier, mid, small, your own | a model's product name in running text |
| the cheapest hosted tier | the product name of that tier |
| contract, work order, workplan | ticket, task spec, prompt (unless a prompt is meant) |
| receipt, witness | proof, unless quoting the canon's own term |
| validated outcome | shipped PR, merged change |
| the model book | long forms of the title after first mention in the preface |
| incumbent platforms | "legacy platforms", except once, attributed to the author, in Chapter 12's My Advice |

A defined term keeps one meaning for the whole book. Italicize it where it is first defined in a chapter. After that, plain.

### 6.2 Do not write

- **Hype:** revolutionary, game-changing, unprecedented, world-class, cutting-edge, magic, superhuman, the world's most, 10x as an adjective.
- **Filler and intensifiers:** very, really, quite, simply, just, basically, essentially, actually, clearly, obviously, of course, it is important to note, it is worth noting, needless to say.
- **Signposting:** in this section we will, as mentioned earlier, let's dive in, let's take a closer look, in conclusion, to summarize, the key takeaway is.
- **Drama:** a colon or a question used to set up a reveal; one-line paragraphs for effect; "here's the thing".
- **Therapy and cheerleading:** don't worry, the good news is, you've got this.
- **Empty contrast:** sentences built as "this is not X, it is Y" when nobody claimed X.
- **Stacked hedges:** may potentially, could possibly, might perhaps. Hedge once, where the uncertainty is, and say what it is.

### 6.3 Punctuation and mechanics

- American spelling. Serial comma.
- No em dashes in running text. Use a comma, a colon, parentheses or two sentences.
- No semicolons where a period works.
- Straight sentences; no ellipses for effect; no exclamation marks.
- Contractions are allowed where the model book would use them: "you'll", "don't", "it's".
- Numbers: spell out one to nine in prose; numerals for 10 and above, for all measurements and for anything compared. Thousands separators. A space before a unit: 13 ms, 0.33 J.
- Dates: October 18, 2026. Times: 24-hour with zone, 05:58 America/New_York.
- Headings in title case. No numbers in printed headings.

---

## 7. Writing a claim

| Class | Template |
|---|---|
| Measured | "On October 18, 2026, 216 of the 223 tasks first judged on the cheapest hosted tier passed." |
| Project-reported | "The project reports 57% of the baseline's CPU energy per audio-second in live mode." |
| Reported | "The company says the system ran most of the experiments; it has not published how many." |
| Author thesis | Inside a Thesis box only: "**Thesis.** I believe…" |
| Projection | "If one evaluation costs a cent, a thousand dollars buys 100,000 candidates." |
| Lab | Inside a Lab box, with "illustrative" on any number |

Rules that apply to every class:

1. The count comes before the rate. "216 of 223 (96.9%)", never "97%" alone.
2. The judge is named. "As judged by the fleet's own leads."
3. The boundary is in the same sentence or the next. Not in a footnote, not three paragraphs later.
4. An interval that includes zero is said to include zero.
5. A comparison names both sides, the measure and the conditions.
6. "Proves", "solves", "guarantees" and "eliminates" are not used about any system.

---

## 8. Boxes have voices

| Box | Voice |
|---|---|
| The Lab | Present tense, third person, roles not names. Ends on the artifact. |
| Engine Room | Telegraphic. Four labeled rows. Gaps get the same space as wins. |
| Thesis | First person for the thesis. Flat and exact for evidence and test. |
| Questions to Ask | Second person questions a reader can ask at work tomorrow. |
| Run the Numbers | Show the arithmetic. State each assumption on its own line. |
| Failure File | What happened, what it cost, what changed. No moral. |
| My Advice | First person, dated, one position. Comes after the other side's best case. |
| From the Floor | The practitioner's words, lightly trimmed. The role and the date. |
| Asset Note | Three sentences. What this stage adds to what the firm owns. |
| Campaign Card | Nine fields, filled or marked unknown. No prose. |

---

## 9. Before and after

**Hype to fact.**
Before: "Our revolutionary routing approach achieves an incredible 97% success rate with the cheapest models."
After: "On one day in October 2026, fleet leads recorded a first judgment on the cheapest hosted tier for 223 tasks. They judged 216 a pass."

**Signpost to substance.**
Before: "In this section, we will explore the important topic of protected oracles and why they matter."
After: "A check the worker can read is a check the worker can satisfy without doing the work."

**Abstraction to example.**
Before: "Ambiguity in requirements can lead to significant downstream issues."
After: "'Warn me once' has at least four meanings. Once per export, once per night, once per recipient, once ever. The worker will pick one and will not tell you which."

**Hedge to stated uncertainty.**
Before: "This could potentially suggest that tuning might possibly help in some cases."
After: "No training run exists yet. The mechanism predicts a gain on canonical code; experiment E-4 would measure it."

**Moral to fact.**
Before: "This powerful story teaches us that we must always verify."
After: "The run exited with code 0 in 97 seconds. The stub was still in place."

---

## 10. Final read

Before handing a chapter to the verifier, the drafter reads it once as the primary reader and marks:

- any sentence that could appear in any book on any subject;
- any paragraph the reader already knew after a month with an agent;
- any number without its count, date and judge;
- any place the chapter repeats what an earlier chapter taught;
- any place the author's systems are praised and not described.

Each mark is fixed or cut.
