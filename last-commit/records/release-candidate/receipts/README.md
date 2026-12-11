# Author proof verification

The [proof receipt](proof-receipt.json) identifies all four editions and the wrap. The [independent render](cold-render.json) matched all five files byte for byte. The cold render finished producing the fully embedded paperback before its verification process stopped. Its own output then passed the reader checks and matched the primary build’s preflighted paperback. [Fresh assembly](fresh-reassembly.json) compared 332 inputs after the chapter and section reorganization.

The integrated target built 538 physical paperback pages with 103 vector figures and 84 tables. The 21 chapters contain 118,650 words. The ordinary PDF has 584 pages. Both PDFs and both HTML editions passed the chapter-anchor and marker checks. The physical page map covers 720 marker occurrences under 68 distinct labels. The private-term and home-path checks passed the extracted reader text of both PDFs, both HTML files and the cover.

The 462 editorial checks produced 340 passes, 105 warnings and 17 failures. Ten failures require source adoption. Five flag repeated text in owner wording, decision markers or the gap inventory. Two are the frozen Chapter 10 length limits. Each [chapter handoff](editorial-chapter-handoffs.tsv) identifies its required human review. The ebook and print files in the ZIP remain author-review copies.

The book tool suite passed 79 tests, the operations suite passed two, and the conduct check passed. The standalone default `make check` looks for loose Chapter 10 draft atoms in the render checkout and exits on their absence. The checkout inherited this layout from `02fb68f`. The release target assembles Chapter 10 from its frozen input and verifies its consuming text in all four formats. The raw default target cannot certify the integrated edition.

The ZIP contains the grouped author decisions, experiment cards, source-use and figure reviews, and both directions of the historical page comparison. Physical print inspection, named human acceptance, rights clearance and publisher approval remain open.
