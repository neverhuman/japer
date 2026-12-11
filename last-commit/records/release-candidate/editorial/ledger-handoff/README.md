# Decisions for the evidence owner

The 538-page author proof uses 69 proposed ledger labels at 159 locations. The tables pair each proposed scope with its bibliography key, live chapter locations and the two Git passages the reader checked. The evidence owner decides which rows to enter in the authoritative ledger. The ten chapter-level source-adoption checks remain open pending that decision.

| Chapter | Adopt scope | Limit scope | Hold | Proof uses |
| --- | ---: | ---: | ---: | ---: |
| [1](ch01.tsv) | 4 | 2 | 0 | 16 |
| [8](ch08.tsv) | 1 | 3 | 0 | 13 |
| [9](ch09.tsv) | 6 | 2 | 0 | 14 |
| [11](ch11.tsv) | 4 | 3 | 0 | 18 |
| [12](ch12.tsv) | 2 | 4 | 0 | 21 |
| [13](ch13.tsv) | 3 | 4 | 0 | 13 |
| [14](ch14.tsv) | 5 | 3 | 0 | 15 |
| [17](ch17.tsv) | 1 | 3 | 0 | 8 |
| [18](ch18.tsv) | 4 | 4 | 0 | 14 |
| [19](ch19.tsv) | 2 | 9 | 0 | 27 |
| **Total** | **32** | **37** | **0** | **159** |

## Recording a decision

For **Adopt scope**, compare the proposed sentence with the research passage and the checker’s correction. For **Limit scope**, also inspect the named application, measurement boundary or project-specific example in the listed chapter sections. Enter the permitted proposition and its qualification together. Two primary-source checks now support limited scopes. The [Chapter 1 note](primary-ch01.md) identifies Karpathy’s original dated post. The [Chapter 17 note](primary-ch17.md) locates Rice’s performance map and distinguishes the chapter’s notation. The evidence owner still needs to review both entries.

Section anchors and source line numbers refer to the joined manuscript at `9c3612e3ea89e59aceec296d181f162615a3c287147aacdec6e4aea2243ae717`. Repeated section and line entries mean the paragraph uses the label more than once. For a Git locator such as `40a534e:last-commit/records/wave3-research.md:808`, open the named file at that revision and go to line 808. The historical chapter audits retain their original sentence hashes and dispositions. The two dated primary checks above update their earlier source-access findings for L-68b and L-63c. The [per-chapter audits](../chapters/) and [quotation inventory in the author proof](../../../../build/author-review/editorial/quotation-checks.tsv) support a closer read.

Apply the ledger’s source-class and quotation rules to accepted entries. Record the exact source examined, verification date, section and scope in the evidence owner’s checkout. A borrowed-term credit can justify a lineage entry beyond the usual chapter allowance. A prospective direct quotation needs its own verified wording and locator. A source entry grants no permission for a personal account or an unpublished case. After an owner commit, pin its revision, regenerate the affected evidence packs and rerun the chapter checks.

The original crosswalk contains 73 labels. L-39, L-40, L-42 and L-43 already have Chapter 6 ledger entries at `700603b`. Together they account for the other six locations in the current proof. The earlier per-use audit recorded three additional uses, one each for L-64, L-Ch19-1 and L-Ch19-5. The current text separates the adjacent project claims and author application from those external-source attributions.

From the render checkout’s book directory, run `python3 records/release-candidate/editorial/ledger-handoff/verify.py` after building the named proof. It checks coverage, the source and checker locators, the chapter scopes and every listed trace location.
