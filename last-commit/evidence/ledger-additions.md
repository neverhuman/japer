# Ledger additions

Sources added while drafting, beyond `docs/05-evidence-ledger.md`. Each was opened and checked on the date shown, against the work itself (page images or the page's own HTML) and its publisher's or catalog record. The citation key resolves in `evidence/references.yaml`. A chapter may use an addition only for what its row says it supports, and may quote only the words given, once.

These are lineage sources: they credit a borrowed term or place an idea in its history, so a reader can follow it back. The book adds at most three per chapter, plus any credit owed for a borrowed term, and never a history lesson. Class "Published" means: name the author in the sentence or the note, say what the work says, and do not widen it into a claim about every team.

## Chapter 2

| ID | Class | Key | Section | What it supports | Words a chapter may quote | Limits |
|---|---|---|---|---|---|---|
| L-01 ✓ | Published | `royce1970`, `royce1987` | 2.1.1 | The classic phase-by-phase lifecycle that the agentic lifecycle is contrasted with: system requirements, software requirements, analysis, program design, coding, testing, operations. Royce's own warning about the bare sequence, and the five steps he added to it. | "the implementation described above is risky and invites failure" (`royce1987`, p. 329; the page in the 1970 WESCON printing is not verified) | The word "waterfall" is not in the paper; Bell and Thayer (1976) and Boehm (1988) attached the label later. Royce did not endorse a strict one-way sequence, and he did not reject sequential development either: on the same page he calls the approach "fundamentally sound" and announces five additional features, set out on pp. 331–35 of the reprint: design first, documentation, doing it twice, planned testing, and customer involvement. Say "the implementation described above", never "waterfall is risky". No scan of the 1970 printing was found, and the reprint runs 11 pages to the original's 9, so cite the quoted words to `royce1987`, p. 329, and the paper itself to `royce1970` without a pin page. Checked December 10, 2026. Reopened December 11, 2026. |
| L-02 ✓ | Published | `bockeler2026` | 2.1.3 | The pairing of guides (feedforward controls that steer an agent before it acts) and sensors (feedback controls that observe after it acts and help it correct itself), each either computational (tests, linters) or inferential (a model reviewing). The article's revision note says this version introduced guides and sensors. | "observe *after* the agent acts and help it self-correct" (section "Feedforward and Feedback"; the italics are hers) | Credit the pair to Böckeler, April 2, 2026. She did not coin "harness" or "harness engineering", and feedforward and feedback are control-theory terms she did not invent. A practitioner article, not peer reviewed. The book's use (guides before the action, sensors after it, at every stage) is the book's extension. Checked December 10, 2026. Reopened December 11, 2026. |
| L-03 ✓ | Published | `forsgren2018` | 2.6.3 | Failure after a change is expected, and recovery is a delivery measure: time to restore service, and the share of changes that degrade service or need remediation, a rollback being one remedy. | "failure is inevitable, so the key question becomes: How quickly can service be restored?" (p. 17) | Survey measures from the State of DevOps research, self-reported, not telemetry. Sets no length for an observation window. DORA has since renamed and redefined the measures, so the 2018 names are not current DORA terms. Checked December 10, 2026. Reopened December 11, 2026. |
| L-04 ✓ | Published | `boehm1988` | 2.1.1 (reserve) | A risk-driven, iterative alternative to document-driven lifecycles; Boehm's account of the waterfall model as Royce's 1970 refinement (p. 63). | "*risk-driven* approach to the software process" (p. 61; the italics are his) | In reserve: use only if 2.1.1 needs the iterative contrast, and then in place of another addition, to stay within three. The epigraph on p. 61 is not Boehm's own claim: he presents its statements as ones that exemplify the current debate. Checked December 10, 2026. Reopened December 11, 2026. |
| L-05 ✓ | Published | `reis2022` | 2.8 (and the figure credit) | The device this book borrows: a lifecycle drawn with a storage band beneath its stages and undercurrents that run under all of them. The model book's chapters close on "Undercurrents and Their Impact on…" (ledger M-01). | none; credit the device, do not quote | Credit the device and the word "undercurrents" to Reis and Housley, *Fundamentals of Data Engineering* (2022). The six stages and six undercurrents in this book are its own and are not the model book's. Bibliographic record checked against Open Library (ISBN 9781098108304) on December 10, 2026; the closers per M-01. |

## Chapter 10

| ID | Class | Key | Section | What it supports | Words a chapter may quote | Limits |
|---|---|---|---|---|---|---|
| L-06 ✓ | Published | `brooks1975` | 10.1 | Brooks's law, and his point that when every part of a task must be coordinated with every other, the effort of pairwise intercommunication grows as n(n-1)/2. The section title "The Mythical Agent-Month" borrows his title, so the credit is owed. | "Adding manpower to a late software project makes it later." (ch. 2, p. 25) | Brooks introduces the law with the words "Oversimplifying outrageously" (p. 25); say so if the law is stated, in paraphrase, and never put "outrageous oversimplification" in quotation marks: those are not his words. The n(n-1)/2 sentence (p. 18) is about the effort of intercommunication; "communication paths" is a later gloss, not his words. He wrote "manpower", not "people". Checked against the Open Library record and the 1975 text, December 10, 2026. Reopened December 11, 2026. The scan is the 1975 Addison-Wesley printing (ISBN 0-201-00650-2). |
| L-07 ✓ | Published | `simon1971` | 10.4 | Information consumes the attention of its recipients, so a wealth of information creates a scarcity of attention that has to be allocated. The source of "attention as a budget". | "a wealth of information creates a poverty of attention" (p. 40; the sentence ends on p. 41) | A 1969-70 symposium address about organizations and information, not about agents. Cite p. 40 for the quoted words. Popular versions drop his "Hence". Checked against a scan of the printed chapter and the Library of Congress record, December 10, 2026. Reopened December 11, 2026. |
| L-08 ✓ | Published | `wilson1927` | 10.6 | The interval printed beside 216 of 223 is Wilson's 1927 interval for an observed rate, which stays sensible near 0 and 1 where the textbook interval does not. | none needed | "Wilson score interval" is later usage, not his. The interval describes sampling error only; it corrects nothing for who judged the work or which tasks never reached the tier (the ledger's own boundary, R-AD-24). It also assumes independent trials, and these tasks are clustered by project, so it is narrower than the truth; keep "sampling error only" beside it until a statistician adds the clustering caveat (the ledger's owner, December 10, 2026). Checked against the JSTOR scan and the Crossref record, December 10, 2026. |
| L-09 ✓ | Published | `strathern1997` | 10.7 | The sentence "When a measure becomes a target, it ceases to be a good measure" is Strathern's own generalization (p. 308), illustrated by examination grades. She credits Hoskin with calling the effect Goodhart's law. | "When a measure becomes a target, it ceases to be a good measure." (p. 308) | Never put the sentence in Goodhart's mouth. If Goodhart is named, say Strathern was generalizing what others call Goodhart's law. Checked against the article scan and Cambridge Core, December 10, 2026. Reopened December 11, 2026. |
| L-10 | Published | `goodhart1984` | 10.7 (reserve) | Goodhart's own point, in his collected papers: an observed statistical regularity tends to collapse once pressure is placed on it for control purposes. | "any observed statistical regularity will tend to collapse" (1984 volume; chapter and page not verified) | About monetary statistics and control, narrower than the popular law. The 1975 printing was not seen; this is the 1984 reprint. Use only if the chapter names Goodhart. Checked against Crossref, December 10, 2026. On December 11, 2026 the words were found by an Open Library full-text search of the 1984 volume, but the page could not be opened (a lending copy). Not reopened: do not quote it until someone pins the page. |
| L-11 ✓ | Published | `campbell1979`, `campbell2011` | 10.7 (reserve) | Campbell's law: the more a quantitative indicator is used for decisions, the more it is subject to corruption pressures and the more it distorts the process it monitors. Closest of the three to agents gaming a count. | "The more any quantitative social indicator is used for social decision-making" (`campbell2011`, p. 34: the 1976 paper as reprinted in 2011) | The 1979 page usually cited (p. 85) is not verified; cite the 1979 article without a pin page. Campbell gives it as one of two "pessimistic laws (at least for the U.S. scene)". Cite `campbell1979` for the law and `campbell2011` for the quoted words. Checked against Crossref and the 1976 text, December 10, 2026. Reopened December 11, 2026. |
| L-12 ✓ | Published | `dora2026` | 10.7 (reserve) | DORA's current definitions: change fail rate is the ratio of deployments that need immediate intervention, such as a rollback or a hotfix; deployment rework rate is the ratio of unplanned deployments that follow an incident in production. | "The ratio of deployments that require immediate intervention following a deployment." | A web page that has changed (four metrics became five; MTTR was renamed). Cite with the access date. "Reached production and stayed" is this book's construct, not DORA's. Checked December 10, 2026. Reopened December 11, 2026. The page says "Last updated: January 5, 2026". |
| L-13 | Superseded by the ledger | `admiralty-usage-csv` | 10.6, 10.8 | The unit of count. **Now in the ledger:** R-AD-18 and section 9 carry it as of `623d494` ("The 223 are task labels as the leads wrote them. 31 of those labels group more than one work item, and all 31 passed. The other 192 passed 185 times."). Cite R-AD-18, not this row. | as section 9 prints it | This row stays only as the record of the recount (`tools/tally_cohort.py`, `evidence/cohort-tally.md`; reproduced independently by agy, `records/cohort-sensitivity-check-agy.md`). The single-label Wilson interval (92.7% to 98.2%) is not in the ledger and is not printed. |
| L-14 | Superseded by the ledger | `admiralty-usage-csv` | 10.6, 10.8 | First routed is not first judged. **Now in the ledger:** R-AD-18 and section 9 carry it, as corrected in `0498ef3`: the "none" clause is about the 247 labels first routed to the cheapest tier, not the 223 first judged there. Print section 9's wording as it stands; do not copy it from this row. Cite R-AD-18, not this row. | as section 9 prints it | The whole-export figure (45 of 396 labels never judged) is not in the ledger and is not printed. "Never judged in the export" is not "failed". |

## V4 repository observations

R-JK-30. Local Jankurai 1.7.6, standard 0.9.0, run 1797107497 and the root-instruction follow-up on the working W-17 directory. See companion/audit/observations.json and the two extracted-directory checks summarized in fixture.json. With 48 rules and an 85 floor, ownership weight 13 times 58/100 yields 7.54 points before, then 13 times 76/100 yields 9.88. Summing the dimensions gives 40.94 and 47.55, rounded to 41 and 48. The archive scores held at 48 with 11 then 10 findings. The first queue record for HLT-005-PYTHON-PRODUCT-TRUTH lacked rerun_command. The public b9d5e05 repair-queue schema requires it. No causal score or delivery claim follows.

## V4 lineage concordance

These legacy identifiers locate the cited CSL entries. A bibliographic mapping does not certify a quotation or extend a result to another population.

- L-100 — schmid2026
- L-101 — sutton2019
- L-102 — mitchell2019
- L-15 — amdahl1967
- L-16 — graicunas1937
- L-17 — parasuraman2000
- L-18 — paulk1993
- L-23 — dellacqua2023
- L-24 — kwa2025
- L-25 — workaccount2-2025
- L-26 — krakovna2020
- L-29 — sutton2019
- L-30 — jimenez2024
- L-31 — reis2022
- L-32 — bezos2016
- L-33 — conway1968
- L-34 — fowler2003
- L-35 — lin2026-scaling
- L-39 — peters2004
- L-40 — bradner1997
- L-42 — feathers2005
- L-43 — belady1976
- L-55a — brooks1975
- L-55b — parnas1972
- L-55c — johnson1978
- L-55d — fagan1976
- L-63 — smith1982
- L-64 — anthropic2024
- L-65 — anthropic2025
- L-66 — abbas2015
- L-67 — hashimoto2026
- L-68 — schmid2026
- L-68a — brooks1987
- L-68b — karpathy2025-vibecoding
- L-68c — cunningham1992
- L-68d — bainbridge1983
- L-68e — becker2025-metr-rct
- L-68f — backus1957
- L-69 — yao2023
- L-70 — saltzer1984
- L-71 — gorman2025
- L-72 — demillo1978
- L-73 — glaessgen2012
- L-74 — ctfphe1979
- L-75 — bacchelli2013
- L-76 — knight1986
- L-77 — naur1985
- L-79 — hoare2014
- L-80 — zuul-gating
- L-81 — ananthanarayanan2019
- L-82 — humble2010
- L-83 — governor2018
- L-84 — winters2020
- L-87 — grace2026
- L-88 — zheng2023
- L-89 — mcnemar1947
- L-90 — cawley2010
- L-91 — kwa2025
- L-95 — peters2004
- L-96 — shazeer2017
- L-97 — lambert2025tulu
- L-98 — amodei2016
- L-99 — humble2010

R-JY-30. Jujutsu Git compatibility, Colocated Jujutsu/Git workspaces and conflict caveats. GitHub Docs, Managing a merge queue, temporary branches and merge groups. Direct links in §12.12, reviewed 2026-12-12. Documentation only.

## V5 constructed exercises

R-JK-31. In the W-17 teaching service a 1 ms delay exposed integer truncation in the former predictor. See companion/w17-lab/tests/test_lead.py and audit-v5/rehearsal.py. The new comparison uses timestamp precision. Positive partial seconds round up in the integer payload. Notification confirmation is simulated. A rescued delivery has no observed untreated outcome.

R-EZ-31. Exploratory synthetic cache stress test. See audit-v5/campaign.py, traffic.csv and results.txt. Freeze keys 0 through 7 after six candidate sizes with seed 7. On seeds 1000 through 1499 with 40% hot draws and 2,000 requests per cold window, mean LRU reads less priority reads is 9.484 with 490 wins, 3 ties and 7 losses. Rotate keys by 64 modulo 128. The mean is then −66.584 with 500 losses. Break-even shifted share is 9.484 / (9.484 + 66.584), about 12.47%. No observed production rate.

R-EZ-32. In audit-v5/receipts.py the 48 recorded E-7 submissions match the result and ledger keys. No standalone candidate files with matching hashes were found under last-commit at 9831bd2. E7-10 utility margins 17.459201% and 9.251023% come from different arms. No within-run decline or causal estimate follows.
