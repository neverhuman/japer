<!-- Provisional Wave 5 draft (agy / Gemini, based on docs/12-front-back.md at 40a534e); introduces no new argument; verify and freeze after all 21 chapters freeze. -->

# Notes {.unnumbered}

<!-- Structural assembly slot (target: about 3 pages per docs/12-front-back.md). Populate after all 21 chapters freeze, grouping entries for Chapters 1 through 21 with primary sources first. Source pipeline (tools/build_book.py): Pandoc citeproc with build-src/csl/chicago-notes-bibliography-access-dates.csl and evidence/references*.yaml. Chapter review proofs set suppress-bibliography=true, so confirm endnote conversion or bibliography placement when assembling the full interior. -->

The notes are organized by chapter, with primary sources listed first. Each public-source note records the author or organization, title, publication date, URL, and date read. Every repository fact names the repository, the pinned Git revision, and the date the file was read. Unpublished author material is labeled as such.

At build freeze, Pandoc `--citeproc` populates the footnotes and endnotes from the consolidated CSL-YAML bibliographies in Chicago notes-and-bibliography format. In the screen edition, a separate toggle displays the hidden ledger trace behind each factual sentence.

[VERIFY: confirm final chapter-by-chapter note rendering]

# Index {.unnumbered}

<!-- Production checklist for final index assembly (target: about 4 pages per docs/12-front-back.md). Verify coverage and page locators across all 21 chapters and Appendices A through E after text freeze:
- Six lifecycle stages (and substrate): Intent, Planning, Execution, Verification, Integration, Learning, plus canonical codebase.
- Six undercurrents (spine order): Accountability, Security, Provenance, Observability, Economics, and Entropy.
- Gap IDs: GAP-01–GAP-20.
- Thesis IDs: T-01–T-10.
- Box titles: The Lab, Engine Room, Thesis, Questions to Ask, Run the Numbers, Failure File, My Advice, From the Floor, Asset Note, and Try It.
- Every spine term defined in docs/02-spine.md and tagged at first chapter use, plus chapter-level inline index entries.
Also verify alphabetical sorting, subentry structure, see and see-also cross-references, and duplicate chapter-heading suppression when enabling \printindex under memoir and imakeidx. -->

This section is an assembly stub held open until pagination settles across all 21 chapters and Appendices A through E. In the print build, `build-src/book.latex` loads the `imakeidx` package and invokes `\makeindex`. During conversion, the Pandoc Lua filter turns `*term*{.def}` definitions and inline index comments into `\index` entries. In the HTML edition, the filter drops those tags because page locators apply only to print.

At final print assembly, add a raw LaTeX `\printindex` directive here, configure `imakeidx` to suppress a duplicate Index chapter heading, and compile with LuaLaTeX to produce the sorted index.

[AUTHOR: schedule professional indexer review prior to final KDP upload]

# About the Author {.unnumbered}

<!-- Reconciliation slot per docs/12-front-back.md: must agree with Preface sections P.1 (How This Book Came to Be) and P.8 (How This Book Was Made), with no unframed multiplier claims. Do not draft biographical text without author input. -->

[AUTHOR: supply author biography. Must agree with Preface sections How This Book Came to Be and How This Book Was Made, no unframed multiplier claims.]

# Colophon {.unnumbered}

<!-- Provisional production colophon. Reconcile before final press upload with Preface section P.8 (How This Book Was Made), build-src/book.latex (base review template sets 7 x 9.19 in trim with 5.1 in text block), tools/figures/theme.py, and docs/17-kdp-paperback.md (no-bleed 7.00 x 10.00 in paperback export, 1 in top and bottom body margins, 0.85 in mirrored gutter). Confirm the gutter margin against the final page-count bracket and verify Pandoc and LuaLaTeX versions on the frozen build host. -->

[AUTHOR: approve and reconcile with Preface section How This Book Was Made]

The body text of *The Last Commit* is set in EB Garamond at 11 pt nominal size with a 1.03 line-spread factor. It uses proportional lining figures, standard TeX and common ligatures, and micro-typographic protrusion and expansion. Display headings, running heads, captions, tables, review tokens, and diagram labels are set in Linux Biolinum O, scaled to match the body x-height. Code listings and inline literal identifiers use DejaVu Sans Mono at 0.78 scale.

All illustrations are pure-vector diagrams and charts authored in live-text SVG at a placed width of 5.10 in (367.2 pt) to match the printed text block. Every source figure keeps labels at 8.0 pt or larger at placed size and obeys a 0.75 pt minimum stroke floor. The figure helpers default to 0.8 pt strokes to leave scaling headroom. Figure conventions forbid drop shadows, gradients, and color-only encoding so distinctions hold in grayscale print. For print, `rsvg-convert` renders each source SVG to vector PDF. For the HTML edition, `pdftocairo` writes an outlined SVG from that PDF so glyph placement stays fixed.

The paperback edition is trimmed to 7.00 × 10.00 in (no-bleed) for black-ink-on-white print, with 1 in top and bottom body margins and a 0.85 in mirrored inside gutter. The inside gutter is rechecked against the final page count before upload. Digital editions use `#1A1A1A` primary text ink, `#5E5E5E` secondary gray, `#C9C9C6` rules, `#F3F3F0` shaded boxes, and `#16697A` teal as the sole accent color. The print exporter sets body ink to black and maps the `#16697A` accent to a distinct gray.

The book is built from plain Markdown source files with Pandoc 3.1 (using `--citeproc` and a custom Lua filter) and typeset with LuaLaTeX under the `memoir` document class. The local paperback exporter writes a PDF 1.7 proof with fully embedded font programs. It runs automated checks for trim, ink margins, font sizes, font embedding, raster resolution, stroke widths, transparency, black-ink color space, consecutive blank pages, and page-number parity before press conversion.

For the full record of how this book was authored, verified, and revised, including agent-assisted drafting, verification catches, and author changes, see the Preface section *How This Book Was Made*.
