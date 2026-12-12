# Mission

Extracted from the 10 December 2026 book bible (`tips/01-book-bible.md`, sections 1, 2, 9, 10, and 11). The sentences below are the book's. A rewrite of the mission belongs in this file first, then in the chapters.

## The book on one page

| | |
|---|---|
| **Working title** | *The Last Commit* |
| **Subtitle** | Open decision D-26. Default for drafting: *Agentic Engineering from the First Agent to the Autonomous Fleet*. The author's earlier subtitle, *Agentic Engineering and the Path to the 1Mx Engineer*, remains available. |
| **Mission** | Give every engineering team that is fighting for autonomous programming one durable lifecycle, one honest way to count, and one public ledger of what is still broken, so that they know what to build next and what not to claim yet. |
| **Primary reader** | A senior or staff engineer, or a platform lead, who already uses coding agents every day and now has to make them work for a whole team. |
| **Secondary reader** | The engineering leader who signs for the result. |
| **The big idea** | The agentic engineering lifecycle: Intent, Planning, Execution, Verification, Integration, Learning. It rests on a substrate, the canonical codebase, and six undercurrents run beneath it. |
| **The thesis** | Leverage is bounded by the cost of validation. Every tenfold gain comes from moving the human one level up the validation stack. The tenfold step is a model until it is measured. See `docs/02-spine.md`. |
| **The diagnosis** | Models, codebases and platforms were all shaped for human hands. There is one diagnosis and three remedies: reshape the code, rebuild the platform, retrain the model. |
| **The one stance** | Verification first. Autonomy is granted only as far as independent checks can carry it. |
| **The promise** | Learn to build an engineering system that can produce, check, deliver, and improve software—and know when that system deserves more autonomy. After this book you can place any agent failure on the lifecycle, count a whole job, name your rung on the ladder, and name the one bottleneck between you and the next gain. |
| **Positioning (v2)** | For senior engineers, staff engineers, and engineering leaders who already use coding agents daily, *The Last Commit* is the definitive engineering manual for moving from personal AI coding habits to verifiable, autonomous software delivery—treating agentic coding as an industrial process control system rather than prompt craft. |
| **Shape** | Four parts, 21 chapters (Chapter 17 titled *The First Artifact: From Problem to Committed Solution*). Part II follows the lifecycle in order. |
| **Length** | Target ~105,000–115,000 crisp chapter words (~410–440 bound 7×10 pages; ceiling 124,900 words). |
| **Model** | *Fundamentals of Data Engineering* (Reis and Housley, 2022) for teaching technique, format and flow. The ideas, the evidence and the voice are this book's own. |
| **What only this book has** | A count method for "100%", a ranked Gap Ledger, a reference stack shown with its failures, ten bold theses each printed with its evidence and its test, eight real invention campaigns with their nulls, and Dynamic IP. |

## Mission tests

A chapter that fails all three does not belong in the book.

1. **Durable.** Would this still be true if every tool named in it were replaced?
2. **Countable.** Does it give the reader something to measure on their own team?
3. **Honest about the gap.** Does it say what does not work yet, who owns closing it, and what evidence would close it?

## Vision

In ten years a team opens this book to settle an argument about how agent work should be organized, the way teams open the model book to settle arguments about data pipelines. The tools named in it are gone. The lifecycle, the count and the principles still hold. The Gap Ledger at the back is mostly closed, and the reader can see which of the author's theses were right.

## Spirit

The book is ambitious and it is honest, and it never trades one for the other. The author believes large things: that hand-written commits are ending, that a million-fold peak is reachable, that small models on canonical code will do most of the work, that the platforms teams use today are legacy. The book says so in the author's voice. Then it shows the evidence as it stands and the experiment that would settle the matter. A reader should finish both more ambitious and harder to fool.

Ambition is spent in Thesis boxes. It is not spent by printing a hypothesis as a result.

## Overall goals

1. **Be the reference.** A reader can open any chapter cold, find the stage, the questions to ask and the failure signatures, and use them that day.
2. **Give the field its vocabulary.** Lifecycle, substrate, undercurrents, leverage per attention-hour, whole-job counting, the validation stack, Dynamic IP. Each is defined once and used unchanged.
3. **Print the gaps.** Every chapter ends with open problems. The Gap Ledger ranks them. Wins and gaps for the author's own systems appear side by side.
4. **Earn every number.** No figure appears without its numerator, denominator, date and who judged it.
5. **Teach judgment, not tools.** Tools appear as dated examples in boxes.
6. **Pass the month test.** Every section gives something to a reader who has already used a coding agent daily for a month.
7. **Read as one book.** One voice, one running case, one figure, no repetition, a handoff at the end of every chapter.

## Seven commitments

1. A claim has a class and a source in the ledger, or it is cut. Classes are in `docs/02-spine.md`.
2. The author's systems get the same scrutiny as anyone's.
3. The case against is made at full strength before it is answered.
4. A hypothesis is called a hypothesis and comes with the experiment that would settle it.
5. No scene is invented. The Lab is constructed and always labeled.
6. Nothing is repeated. A concept is taught once, in its home chapter, and pointed to afterward.
7. The book says how it was written, including how much of it agents drafted and what people changed.

## Five propositions

These five sentences are the program the book is arguing. Each one is made specific by a thesis in `docs/02-spine.md`. They are not measured laws. Do not print them as findings.

| Proposition | Where the book makes it specific |
|---|---|
| A canonical environment moves repeated, accidental choices out of the worker's inference path. | T-02, Chapter 6 |
| Powerful planning and independent verification can make economical execution more useful. The whole policy has to be measured. | T-03, Chapter 8; T-04, Chapter 10 |
| Cheap candidate generation increases the value of reliable integration, evaluation, recovery, and operations. | Chapters 11, 12, and 13 |
| Useful experience can become reusable data, specialist behavior, and better first solutions to later problems. | T-06, Chapter 14; T-07, Chapter 17 |
| Dynamic IP is the maintained ability to regenerate and improve a capability, supported by lawful access, tested evaluators, working systems, and transferable knowledge. | T-09, Chapter 20. The printable definition is the one in the spine until A-06 arrives. |

## Readers and paths

**Primary reader.** Senior or staff engineer, or platform lead. Uses a coding agent every day. Has seen it work on small tasks and fail on large ones. Has been asked to make it work for a team. Prerequisites: has shipped production software; has used a coding agent for a month.

**Secondary reader.** The engineering leader who must decide budgets, set policy and answer for outcomes.

**Also served.** ML engineers (Chapters 4, 13, 14). Researchers and R&D leads (15, 16, 17). Voice and product engineers (18). Security, legal and finance partners (19, 20).

| Path | Chapters |
|---|---|
| The whole argument in seven chapters | 1, 2, 3, 4, 10, 11, 20 |
| Engineer starting Monday | 2, 3, 6, 7, 8, 9, 11 |
| Platform lead | 2, 5, 6, 10, 11, 12, 19 |
| Engineering leader | 1, 3, 4, 10, 20, 21 |
| ML engineer | 2, 4, 13, 14, 15, 17 |
| By rung | Find your rung in Chapter 3, then read the chapters the ladder lists for the next one |

## Positioning

| Title | What it owns | What it leaves open |
|---|---|---|
| *Vibe Coding* (Kim and Yegge, 2025) | The on-ramp and the cultural moment | Experienced users report learning little (M-04) |
| *AI Engineering* (Huyen, 2025) | Building applications on foundation models | Software engineering with agents is out of scope (M-05) |
| *Agentic Engineering* (Osmani, early release, listed for 2027) | The term; individual to software-factory patterns | No count method, gap ledger, learning loop, invention, voice or ownership model (M-07) |
| *Agentic Engineering at Scale* (Ford, early release, listed for 2027) | Enterprise adoption, legacy code, harness engineering | The same omissions (M-08) |

For engineers and leaders who already run coding agents and need them to work for a team, *The Last Commit* is the reference that organizes the whole practice into one lifecycle, shows how to count a whole job, and prints what still does not work. Other books teach a workflow or a tool. This one teaches the discipline and keeps a ledger of its gaps.

The sentence above is the positioning line from the book bible, with one change made on this pass. The source sentence said "what agents really finish." The style file bans that filler. The replacement uses the mission's own term, a whole job. The contrast in the next sentences is the bible's and is left as written.

## What this book is not

- Not a tutorial for any tool, model or product.
- Not a prompt collection.
- Not an introduction to coding with AI. The reader has already started.
- Not a forecast of job losses, and not a manifesto.
- Not a product manual for the author's systems.
- Not legal advice. Chapters 19 and 20 are reviewed by counsel and say so.
- Not finished when printed. The Gap Ledger continues on the companion site.
