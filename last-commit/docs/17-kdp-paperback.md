# Writing and building the Amazon KDP paperback

This is the print specification for *The Last Commit*. It applies to new chapters, revised figures and the assembled paperback interior. The book uses Amazon Kindle Direct Publishing (KDP), with a standard **7 × 10 inch, no-bleed paperback with black ink on white paper**. The digital edition keeps its teal accent. The print export maps it to a distinct gray and sets body ink to black. The chapter contracts govern content and the [format guide](04-format.md) governs manuscript markup.

## Write for the printed page

Use the existing Markdown headings, paragraphs, lists, tables, captions, boxes and notes. The template sets justified **11-point EB Garamond** body copy, Linux Biolinum headings, single line spacing, a **0.2-inch** first-line indent and zero extra paragraph spacing. Let it set page breaks and running heads. When a table is too wide, shorten headings, split the table or move detail into prose. Preserve units, qualifiers and source notes. Garamond is one of the options Amazon suggests. These exact families and paragraph settings are the book’s design choices. [KDP fonts](https://kdp.amazon.com/en_US/help/topic/G202145450) · [KDP paragraph formatting examples](https://kdp.amazon.com/en_US/help/topic/G202145400)

Design charts for the **5.1-inch text block**. In the figure spec, state the unit, the one thing to see, and the alt text. Use vector source with editable labels and the book's figure generator. Target at least **8-point labels at placed size** and strokes of **0.8 point or more** to allow for scaling. Directly label series or use distinct shapes or patterns so that the distinction survives grayscale printing. Leave vertical room for the whole caption when placing tall art. The regular PDF and paperback builds flag a figure and caption that exceed the text block. Inspect the printed caption, legend, footnote and axis extremes together. [Book figure conventions](04-format.md#figures)

## Measure at final size

| Measure | KDP guidance and book setting |
|---|---|
| Page and safe area | The no-bleed PDF page equals the selected trim. KDP requires at least 0.25 inch on the outside, top and bottom. This book uses one-inch top and bottom body margins and a 0.85-inch mirrored gutter. Check running heads, artwork and folios as well as paragraphs. |
| Inside margin | The KDP minimum is 0.375 inch for 24–150 pages, 0.5 for 151–300, 0.625 for 301–500, 0.75 for 501–700 and 0.875 for 701–828. Recheck actual page count after reflow. |
| Type and rules | KDP’s floor is **7 points** for type and **0.75 point** for drawn lines. Check superscripts, table rules and chart labels after scaling. Embed every font. This exporter embeds full font programs, as KDP recommends. Bold italic chart labels use the installed Linux Libertine O Bold Italic companion because the installed Biolinum family lacks that cut. |
| Pagination | For this left-to-right book, odd folios fall on right-hand pages and even folios on left-hand pages. Allow up to four consecutive blank pages at the beginning or in the middle and ten at the end. [KDP pagination checks](https://kdp.amazon.com/en_US/help/topic/G201834260) |
| Images | Raster placements need **at least 300 pixels per printed inch on both axes**. A 5.1-inch-wide placement needs at least 1,530 source pixels across. KDP recommends a maximum of 600 DPI to limit processing delays. Vector paths remain sharp at any scale. For a black-ink edition, KDP recommends at least 10% gray fill for shaded backgrounds. |

[Paperback submission specifications](https://kdp.amazon.com/en_US/help/topic/G201857950) · [Trim, bleed and margin tables](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6) · [Preparing images](https://kdp.amazon.com/en_US/help/topic/G202169030)

## Build and inspect a chapter proof

Work from the book directory in the lane containing the chapter atoms, citation sources and figure generators. Choose a representative set of drafted chapters large enough to make a paperback proof. An isolated short chapter can be checked in its regular PDF and included in the next combined proof. This example selects the two anchor chapters.

```sh
make CHAPTERS=2,10 NAME=anchors paperback
```

The full `make all` gate also runs this target. The target builds the ordinary PDF from the selected chapters, then writes the paperback to `build/anchors-kdp/paperback-interior-proof.pdf`. Each build name gets its own output directory. The exporter uses the installed original fonts, FontTools, Fontconfig, LuaLaTeX, librsvg, Ghostscript, MuPDF and Poppler. It checks trim, ink margins, font sizes and embedding, raster resolution, stroke widths and transparency. It also checks black-ink color space, consecutive blanks, printed page-number sequence and parity, and the 650 MB upload limit. It compares extracted text and a 300-dpi rendering before and after full font embedding. The proof retains open author tokens for review.

Open the resulting PDF at print size. Check that the longest table fits, diagram labels clear their lines, captions sit with their figures, boxes break legibly, and cross-references point to the right exhibits. For the chapter handoff, record the tested revision, chapter selection, physical page count, proof path, and any remaining visual or editorial issue. Continue to run the ordinary manuscript and HTML checks for their respective editions.

Use `MATTER=1` when the proof should include the preface, Appendices A–E, glossary and colophon. Use the same chapter selection, build name and matter setting for the PDF, both HTML editions and rendered checks. A named proof introduction, if present, goes before the preface. The template supplies the title page. The provisional copyright, dedication, endnote and index shells stay in their source files until final assembly.

```sh
make CHAPTERS=3,4,5 NAME=wave2a MATTER=1 pdf html rendered paperback
```

## Publication handoff

Amazon prefers PDF/X-1a for submission. The local proof is PDF 1.7. For a PDF/X-1a delivery, select the appropriate press output condition, run an independent PDF/X conformance check, and repeat the final print measurements on the converted file. [KDP manuscript file guidance](https://kdp.amazon.com/en_US/help/topic/G202145060)

Use black ink on white paper and the 7 × 10 inch trim when configuring the KDP paperback. Recheck the current KDP page-count limits for those selections when preparing the complete book. Use the final interior's page count to obtain the matching cover template. Clear draft legends and author marks, check page sequence, review the separate cover and interior in KDP Print Previewer, and inspect a physical proof. The local paperback check supplies measurements for that review. [KDP print options](https://kdp.amazon.com/en_US/help/topic/G201834180) · [Prepare the final PDF](https://kdp.amazon.com/en_US/help/topic/G202145060) · [KDP cover calculator](https://kdp.amazon.com/cover-calculator)

For the complete 21-chapter experiment proof, run `make experiment-edition` from this book directory. This target restores the archived editorial inputs into its dedicated build directory and runs the ordinary PDF, both HTML editions and the paperback checks. The [edition record](../records/full-edition-review/edition.md) identifies the source revisions, measured trim, interior count and remaining editorial holds. Use `make paperback` with the current chapter atoms when drafting a new chapter.

The paperback exporter keeps inline code in small footnotes above the 7-point floor. A font specimen measured the note’s monospace path at 7.19 points after scaling. Use the full proof’s measured minimum when reporting compliance for a specific edition.

For the integrated author proof, run `make release-candidate`. From the pinned inputs in [the release manifest](../records/release-candidate/manifest.json), it builds both PDFs and both HTML editions under `build/author-review/`. The paperback is `author-review-kdp/paperback-interior-proof.pdf`. Include the physical page numbers, proof digest and open author decisions with a chapter handoff. For new research artwork, target a minimum placed stroke of 0.85 point and an 8-point label. The [authoring branch patches](../records/release-candidate/authoring/README.md) include tested sample builds.

The [release supplement to the evidence ledger](05-evidence-ledger-release.md) links each empirical comparison to its replay record.
