# The Last Commit: Open Decisions and Author Inputs

Final edition 5.0 · 10 December 2026

What only the author, or a named human, can decide or supply. Agents never resolve these themselves. Each decision has a default that drafting uses until the author says otherwise; text that depends on a default carries `[DECISION: D-nn]`.

Contents: (1) five decisions to make first; (2) all decisions; (3) author inputs; (4) what else humans supply; (5) risks.

---

## 1. Five decisions to make first

These shape every chapter. Answer them, or accept the defaults, before the skeleton is drafted. Then start experiment E-1, which is the cheapest step with the largest effect on the book.

| | Decision | Default | Why it matters now |
|---|---|---|---|
| D-01 | Subtitle | *Engineering Autonomous Software and Machines That Invent* | It sets the promise on the cover. The alternative, *Agentic Engineering and the Path to the 1Mx Engineer*, commits the book to a multiplier it cannot yet measure |
| D-02 | Multipliers on the ladder | The Validation Ladder names rungs by what the human still validates. The order-of-magnitude hypothesis is printed, labeled, in Chapter 3 (3.5.3) and Chapter 21 (21.4.2) only | Earlier outlines disagreed. A factor of ten per rung is the single easiest claim for a critic to attack |
| D-03 | How the cheapest-tier result is printed | As a count with five qualifiers: 216 of 223, first judged, one day, self-judged, routed work. Chapter 10's title keeps "the 97% Question" | This is the book's most quotable number. Printing it carefully is what lets the rest be believed |
| D-11 | The Lab's domain | Nightly customer exports with two clocks (`07-THE-LAB.md`) | Earlier outlines used builds in some editions and exports in others. One has to be frozen before Chapter 2 |
| D-15 | The stance on the incumbent platforms | The pull-request model's assumptions are legacy. The incumbents publish the strain and are rebuilding capacity. The trust model is the open question, and no public comparison under agent load exists | The brief says the incumbents "are not prepared". Their own October 2026 posts show them preparing. The book is stronger making the narrower claim it can defend |

---

## 2. All decisions

| ID | Decision | Default used in drafting | Alternative | Affects |
|---|---|---|---|---|
| D-01 | Subtitle | See above | See above | Cover, preface |
| D-02 | Multipliers | See above | Restore a tenfold label per rung as an explicit model throughout | Ch. 1, 3, 21 |
| D-03 | Printing the count | See above | None recommended | Ch. 3, 10 |
| D-04 | Names of the three laws | The Validation Bound; the Entropy Tax; the Amortization Principle | Author's own names | Ch. 3 and every reference |
| D-05 | Byline and credits | Jepson Taylor; contributors credited in acknowledgments; the use of agents in writing disclosed in the preface | Co-authors | Cover, preface |
| D-06 | Lifecycle stage names | Intent, Decomposition, Execution, Verification, Integration, Learning, on the Substrate | None after the skeleton is frozen | Every chapter |
| D-07 | Chapter 4's title | "Trained on the Wrong Thing: A Stack Built for a Different Reader" | A calmer title ("Built for a Different Reader") if the author prefers less provocation | Ch. 4 |
| D-08 | May a My Advice box name the author's own systems? | No | Yes, with a disclosure line | Ch. 5 and all advice boxes |
| D-09 | Strength of the fewer-languages position | A thesis with a full opposing subsection and one dated advice box | Stronger (a rule) or weaker (an observation) | Ch. 5, 6, 14 |
| D-10 | Neutral stewardship of the standard | Stated as a gap and a possible path; no commitment printed | The author commits to offering it to a neutral body by a date | Ch. 6 |
| D-11 | Lab domain | Exports | Builds | Whole book |
| D-12 | The price table | One dated table of tier names and published rates, in Chapter 10; a ratio in prose in Chapter 8 | No vendor tier names anywhere | Ch. 8, 10 |
| D-13 | Vendor model names in prose | Never in prose; only in dated tables | Named in prose | Ch. 10, 14 |
| D-14 | A model as judge | A layer with a measured agreement rate or no standing | A stronger endorsement if the author has agreement data | Ch. 11 |
| D-15 | Stance on incumbents | See above | The brief's stronger wording | Ch. 4, 12 |
| D-16 | Where the parity matrix lives | An excerpt in Chapter 12; the full, versioned matrix online (Appendix F points to it) | Full matrix in print | Ch. 12, App. F |
| D-17 | Naming incumbents | Named when attributing their own published figures; described neutrally | Unnamed ("a large platform") | Ch. 1, 12 |
| D-18 | The data compiler's role in the software factory | The transferable principle only; no claimed bridge to code or traces | A stated use, if the author supplies one with a measurement (A-15) | Ch. 13 |
| D-19 | The size class | "30 to 100 billion parameters", stated as the author's dated judgment | A different range | Ch. 4, 14 |
| D-20 | Naming the own model | "A self-hosted model in the 35-billion-parameter class" in prose (the size comes from its name); its name in a note | Named in prose | Ch. 7, 9, 14 |
| D-21 | Which campaigns appear | Two public campaigns on full cards; the company-reported seven-table study as a short card only if A-22 is answered; the unrelated feature-engineering study excluded | Include more | Ch. 15, 16 |
| D-22 | If the pilots are not cleared | Section 17.5 becomes a half-page statement that pilots exist, their class, and that E-7 is how they will be judged | Hold Chapter 17 until cleared | Ch. 17 |
| D-23 | A persona name for the voice interface | None. "The voice loop" and the component names | A persona name the author chooses (A-16) | Ch. 18 |
| D-24 | "Dynamic IP": capitalization and definition | Capital D, capital IP; the glossary's definition; "the book's operating concept" | The author's own wording (A-23) | Ch. 19, 21 |
| D-25 | The transactions subsection (19.5.5) | Included, counsel-reviewed | Cut | Ch. 19 |
| D-26 | Workforce effects | No headcount or labor-market predictions; one short section on responsibility to people | The author's stated view, in the first person | Ch. 20 |
| D-27 | A real regeneration drill in Chapter 21 | Included after the Lab's, as a separate real account, if run and cleared by print | Lab only | Ch. 21 |

---

## 3. Author inputs

Facts, scenes and clearances only the author has. Each lists what it unblocks and what drafting does without it.

| ID | Input | Unblocks | Without it |
|---|---|---|---|
| A-01 | Results of E-1 (the cheapest-tier cohort) | A rate, an acceptance rate and a token budget in Ch. 3, 10, 14 | The count with its qualifiers and the protocol |
| A-02 | Whole-device power measurements (E-6a) | "Half the power", if earned | The recorded 57% with its qualifiers |
| A-03 | An acoustic-loop run (E-6b) | End-to-end voice latency and interruption figures | Component figures, labeled |
| A-04 | A frozen client workload and client-version list for the forge (E-5) | A complete parity matrix | The matrix as documented today |
| A-05 | Results or a timeline for E-4 (a canon-tuned coder) | Any result in Ch. 14 | Thesis and protocol; empty cells |
| A-06 | A real regeneration drill (E-9) and counsel's review of the agreements involved | A real account in Ch. 19 and 21 | Protocol; the Lab's constructed run |
| A-07 | Clearance and a public artifact for the first-artifact pilot | Section 17.5.2 | The half-page substitute (D-22) |
| A-08 | Clearance for the self-play manuscript and any results of the related self-play program | Section 17.5.1 | The method only (Ch. 15); the substitute (D-22) |
| A-09 | Current status of the blade campaign, including anything built or tested | A physical result in Ch. 15 | "Computational only" |
| A-10 | Full token and cost records for the fleet | Fleet economics with figures in Ch. 10 | The rules and the coverage numbers |
| A-11 | Results or a timeline for E-3 (does the canon predict outcomes) | Any causal statement in Ch. 6 | Thesis and protocol |
| A-12 | A live run of the 12-order benchmark | Harness-versus-single-agent figures in Ch. 8, 9 | "Specified; not run" |
| A-13 | Fleet scale: projects, lanes, hosts, people, over what period | Context for Ch. 3 and 10 | The ledger's own numbers only |
| A-14 | Personal scenes (the last hand-typed change; a day with agents and no discipline) and ten to fifteen interviews with outside teams, with recorded permission | Openings of Ch. 1 and Part I; texture in Ch. 20 | `[SCENE NEEDED]`; one organization's practice, stated as such |
| A-15 | The data compiler's intended role in the software factory, with a measurement if there is one | Section 13.5.8 | "An open question" |
| A-16 | Voice: the author's own account of steering a fleet by voice; any names that may be printed | Part V's cold open; texture in Ch. 18 | The runtime's record, or a tag |
| A-17 | Results or a timeline for E-2 (planner by worker) | Any result in Ch. 8 | Thesis and protocol; empty cells |
| A-18 | Sanitization rules: which internal host names, project code names and people may appear | Every Engine Room scene | Roles, dates and public repository names only |
| A-19 | The author's review of the five mismatches in Chapter 4 | Admission of Ch. 4 | Drafted; held for review |
| A-20 | Current revisions and status of every invention campaign | Ch. 15 and 16 at current versions | Carried entries, re-read at the public mirror |
| A-21 | Permission to cite the unrelated feature-engineering study | Nothing by default (excluded, D-21) | Excluded |
| A-22 | For the company-reported seven-table study: budgets, seeds, compute, and permission to print its table | A short third card in Ch. 15 | One sentence with a citation |
| A-23 | The author's own definition of Dynamic IP and, if he wishes, where the term comes from | Sections 19.1.2 and the preface | The glossary's definition |

---

## 4. What else humans supply

- **A named admitter** for each part: a person who reads each chapter and signs its handoff receipt.
- **Counsel** for every `[COUNSEL]` tag in Chapters 19 and 20, with a date on each reviewed statement.
- **One outside reader who disagrees** with the agent-first thesis, for Chapters 4, 12 and 14.
- **Two practitioners** who run batch or export systems, to read the Lab in Chapters 7, 8 and 11.
- **A snapshot from the authoritative forge** for each reference repository before manuscript lock. The public mirrors can trail.
- **An illustrator** for about 75 exhibits specified in `09-FIGURES-AND-EXHIBITS.md`.
- **The author's hand** on the first page of each part, before the development pass, so drafters can calibrate to his voice.

---

## 5. Risks

| Risk | Likelihood | Effect | What reduces it |
|---|---|---|---|
| The book's theses outrun its evidence at print | High unless E-1 runs | Critics dismiss the whole on its weakest claim | Run E-1 first; keep every thesis boxed with its test; print the Gap Ledger |
| A reference system changes materially between drafting and print | High | Chapters 6, 9, 12, 13 and 18 go stale | Pinned revisions; versioned online appendices; the "what expires" closers; a refresh at lock |
| The headline claims in the brief are printed as written | Medium | A single disprovable sentence (parity, 97%, half the power, "best") undermines trust in the receipts | Ledger section 7; gates GE-3 and GA-4; decisions D-03 and D-15 |
| The incumbents close the capacity gap before print | Medium | The forge argument looks dated if it rests on capacity | The argument rests on the trust model (Chapter 12, section 12.3) |
| Unpublished results are not cleared | Medium | Chapter 17 loses its most distinctive section | D-22's substitute; E-7 as the stated path |
| The prose reads as machine-written | Medium | Readers stop | The style guide's banned patterns and examples; read-aloud passes; the author's hand on each part's first page |
| The book grows back toward 600 pages | Medium | Misses the brief; loses the model book's economy | Section page budgets; the 8% tolerance; `tools/bookctl.py` |
| Legal statements are wrong or dated | Low with counsel | Liability; loss of credibility with the secondary audience | `[COUNSEL]` on every one; narrow, dated wording |
| The Lab feels artificial | Medium | The continuity device becomes a distraction | Practitioner readers; the rule that nobody in the Lab is careless; small, exact facts |
