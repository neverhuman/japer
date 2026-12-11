# Author working edition

Start with **Jepson - Editorial follow-up.docx** in the delivered author packet. The master Word manuscript is editable and supports comments and Track Changes. Its chapters, part introductions, prefatory material and appendices are also available as individual Word files. Choose one route for your edits. The paperback gives you the printed sequence, figures and index. The cover is a proposal for the author to mark up. The production audit remains the comparison against the earlier proof.

## Rebuild the packet

From the active book checkout, first restore the verified base with `make release-candidate`. The author exporter checks the base manuscript digest before applying a change. Use the book’s normal print tools and fonts, Pandoc, rsvg-convert and Python with ReportLab installed. Run:

```sh
python3 records/release-candidate/author-edition/build.py
```

The packet lands at `build/author-edition/The Last Commit - Author Edition.zip`. Each file in `edits/` applies to one chapter or matter section and checks the original wording before replacing it. Chapters 2 and 10 have frozen sources. Revised art and captions, links to result cards, template destinations and current page locators are verified in the actual exports. The letter is [editable here](AUTHOR-LETTER.md).

The manuscript retains open evidence, author and rights questions. The chapter verification table and current physical-page register are bundled with the paperback. The publisher still needs the named reviews, final cover template and bound print inspection before release.
