# V4 author review

Start with [the seven downloads](../v4-review/README.md). V4 uses the V3 reader at `4debcd6`. The comparison with `af6f0f6` was selective. V4 keeps V3’s section numbers, conclusions, cache replay and customer receipt. It takes index, typography and cover work from the other edition. The queue example follows the schema at `b9d5e05`. A generated row can omit the required rerun command, so the worked row is explicitly constructed.

The editorial pass covered all 21 chapter openings, chapter contracts, evidence packs and assembled chapter checks. It targeted disputed passages and duplicated text within chapters. A line-by-line human read, independent verification of every material claim and visual approval of every figure remain outstanding. The chapter records below identify where to start.

## Detailed feedback

Numbers match the 27 items in the feedback. Locations use the new edition’s headings and identifiers because pagination changed.

| Item | Location | Change |
|---|---|---|
| 1 | Preface, Table P-2 | Five appendices and 109 figures. |
| 2 | Colophon | Corrected the figure count to 109. |
| 3 | Numbered sections and Appendix B | Retained visible numbering, including run-in headings, and checked numbered references. |
| 4 | Table 11-2 | Explained the invariant IDs at the point of use. |
| 5 | Table 8-1 | Restored PL006, PL012 and PL013. |
| 6 | Preface, reading guide | Removed the period that interrupted the sentence about lab boxes. |
| 7 | Preface, conventions | Removed the doubled article and distinguished inline tags from box titles. |
| 8 | Contents and Chapter 14 | Rendered the range as 30–100B. |
| 9 | Chapter 17 | Shortened the chapter-title insertion in running text. |
| 10 | Chapter 12, release record | Reserved space for short listings before starting them. |
| 11 | Advice and calculation boxes, cover | Removed spaced lettering and adjusted tracking for search and extraction. |
| 12 | Preface and Chapters 1 and 6 | Removed the repeated universal claim about developers and the unsupported quotation. |
| 13 | Chapters 1, 3 and 19 | Aligned the ladder around rough MVP, stable MVP and SOC 2 enterprise. |
| 14 | Chapters 2 and 11 | Standardized “six verification questions.” |
| 15 | Lab boxes and tables | Kept the full box title and removed redundant inline tags there. |
| 16 | Figure 8-7 and §9.11 | The 10/12 result rescored saved outputs. A parser change needs new orders. |
| 17 | Chapters 1, 12 and 21 | Used `rel-w17-warning-v1` and separated the July 2026 miss from the July 2027 exercise. |
| 18 | Chapter 11, sample receipt | Used `protected-oracle-w17`. |
| 19 | Chapters 6 and 7, scan and pilot passages | Named the team where the reported result belongs to a group. Jepson should check voice throughout. |
| 20 | Chapter 10, fleet roles | Aligned Commodore and Admiral names with the role hierarchy. |
| 21 | Chapter 21, economics | Treated dollars per validated outcome as cost. |
| 22 | §1.8 | Consolidated consecutive METR citations. |
| 23 | §18.5 | Consolidated repeated README citations and retained separate benchmark support. |
| 24 | Preface, sources and revisions | Stated the common access window once. Bibliography records retain dates. |
| 25 | Same note and stack references | Linked the repository roots and retained path and revision locators. Some pins may precede public mirrors. |
| 26 | Chapter 1, terminology | Separated the dated proposal from subsequent adoption. |
| 27 | Chapter 15 | Cut the secondary-only failure account. |

## What the evidence supports

* **Chapters 1 and 21.** In [the constructed clock test](../companion/w17-lab/tests/test_lead.py), 05:40 leaves 20 minutes before the 06:00 cutoff. The 05:20 decision leaves 40. The subsequent receipts are separate observations in the fixture. The 05:52 arrival cannot prove the intervention caused an improvement.
* **Chapters 4 and 6.** Compare [the working directory](../companion/audit/observations.json) with [the extracted tree](../companion/audit/fixture.json). With 48 rules, the working scores went from 41 to 48 and findings from 28 to 27. In the extraction both scores were 48 and findings fell from 11 to 10. File selection differs between environments. No causal score gain or productivity effect follows.
* **Chapters 8–12.** Inspect [the exercises](../companion/w17-lab/factory.py). The ownership check falls from 11/11 to 10/11 when PL006 fails. The bounded judge refuses extra writes. The queue refreshes C after B advances. These are portable tests of the decision logic. A production enforcement boundary and live forge measurements require separate work.
* **Chapters 14–18.** [The cache trials](../companion/cache-campaign/trials.py) compare six candidates per arm. Count reads on held-out traffic, tie at 2,000 on unique traffic and stop when the evaluator counts hits. Avoid inferring a general search advantage from a single traffic seed. Figure 16-4 is hypothetical. See [source corrections](../evidence/reverification.md) and [prospective protocols](21-prospective.md). Original registered results stand.
* **Chapters 19–21.** Treat the three attempts as a regeneration exercise. Ask counsel to review the rights assumptions and the evidence a second team may receive.

## Review queue

The automated run covered 98,803 chapter words. Across 462 chapter/check pairs it returned 311 passes, 151 warnings and zero hard failures. Each warning below names a check, which can contain several findings. Start with L21 for claim scope, L17 for table counts and L20 for repeated text. Recreate the individual findings with `python3 tools/verify_manuscript.py --chapters $(seq -s, 21)` after assembly.

| Chapter and evidence | Warnings |
|---|---|
| [1](../records/ch01.evidence.md) | L04, L06, L08, L11, L21, L22 |
| [2](../records/ch02.evidence.md) | L04, L06, L22 |
| [3](../records/ch03.evidence.md) | L03, L04, L06, L08, L21, L22 |
| [4](../records/ch04.evidence.md) | L01, L02, L03, L04, L05, L06, L11, L21 |
| [5](../records/ch05.evidence.md) | L02, L03, L04, L06, L11, L21 |
| [6](../records/ch06.evidence.md) | L03, L04, L05, L06, L21, L22 |
| [7](../records/ch07.evidence.md) | L03, L04, L06, L22 |
| [8](../records/ch08.evidence.md) | L01, L03, L04, L06, L08, L20, L21, L22 |
| [9](../records/ch09.evidence.md) | L03, L04, L06, L11, L17, L18, L21, L22 |
| [10](../records/ch10.evidence.md) | L01, L03, L04, L06, L07, L08, L21, L22 |
| [11](../records/ch11.evidence.md) | L01, L03, L04, L06, L11, L17, L20, L21, L22 |
| [12](../records/ch12.evidence.md) | L01, L03, L04, L05, L06, L08, L17, L19, L21, L22 |
| [13](../records/ch13.evidence.md) | L01, L02, L03, L04, L06, L08, L11, L21, L22 |
| [14](../records/ch14.evidence.md) | L01, L03, L04, L05, L06, L08, L11, L21, L22 |
| [15](../records/ch15.evidence.md) | L03, L04, L06, L08, L11, L21, L22 |
| [16](../records/ch16.evidence.md) | L01, L02, L03, L04, L06, L08, L21, L22 |
| [17](../records/ch17.evidence.md) | L03, L04, L05, L06, L21, L22 |
| [18](../records/ch18.evidence.md) | L01, L03, L04, L06, L08, L21, L22 |
| [19](../records/ch19.evidence.md) | L01, L03, L04, L06, L11, L22 |
| [20](../records/ch20.evidence.md) | L01, L03, L04, L06, L20, L21, L22 |
| [21](../records/ch21.evidence.md) | L01, L03, L04, L05, L06, L11, L18, L20, L21, L22 |

The [numerical review queue](../records/v4-numbers.md) lists the 141 L21 comparisons where the cited record lacks a matching value. The pack lookup now resolves all cited IDs. Counts in headings, derived quantities and substantive mismatches need different treatment. The separate continuity scan found 26 warnings and zero errors.

## Decisions before release

Jepson should confirm the first-person fab language in Chapters 1 and 5, the commercial predictions, and the boundary between personal and team accounts. Select three outside cases with permission to share their evidence. Ask five independent readers to report a chapter, disputed claim, counterexample and proposed correction. Suggested assignments cover industrial control, repository auditing, harness and fleet operations, forge migration and experimental design.

Keep [the production gaps](02-spine.md) open. GAP-02 needs independent behavioral acceptance, GAP-05 a qualified native execution path, GAP-08 live queue capacity and latency, and GAP-10 matched conformance and outcome data. Commission independent replication before revising those claims. Obtain rights clearance, author sign-off and a physical proof check of the gutter, small labels, grayscale and spine before release.
