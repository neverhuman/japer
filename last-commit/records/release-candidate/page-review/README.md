# Comparing the two paperback proofs

Start with [the candidate page map](candidate-to-historical.tsv). Find the physical PDF page in the first column and open the listed pages of the historical proof beside it. Physical page 1 is the first page of the PDF. Printed folios restart after the front matter. For an older bookmark, use [the historical page map](historical-to-candidate.tsv) in the opposite direction. [Proof digests, measured page counts and cover dimensions](proofs.json)

The map checks a 144 DPI rendering before comparing normalized extracted text. “Same rendered page” means both pages produced the same complete image at that resolution. “Same extracted text, changed rendering” flags visual changes such as repositioned type or revised artwork. Where text differs, the locator lists older or newer pages sharing distinct seven-word passages. It includes each page contributing at least 8% of these matched passages. A page with no distinct passage has no text locator. Repeated identical pages are paired with the nearest physical page number. Splits and joins can map one page to several pages.

The chapter-edit column names the revision described in the release manifest when a page contains a changed seven-word sequence found in that chapter’s Markdown. Chapter-level summaries can cover several edits. Appendix C rows also identify new study headings at their printed pages. A page with an empty chapter-edit cell can still contain revised figure art, changed punctuation, a short edit, page furniture or repagination. The page render and the adjacent historical pages provide the visual check.

The [cover guide](cover-guide.svg) shows fold, trim, bleed, spine-text area and barcode reserve on black-ink white stock. Its dimensions use the even bound count in the measurement file. The guide accompanies the typeset wrap in the author-review package. The publisher still needs to approve the artwork and inspect a physical proof of the accepted interior and cover.

Run from the render lane's book directory. This command checks the measured candidate against the archived result before replacing the generated maps and cover guide.

```sh
candidate_sha=$(python3 -c 'import json; print(json.load(open("records/release-candidate/page-review/proofs.json"))["candidate_sha256"])')
python3 records/release-candidate/page_map.py --expected-sha256 "$candidate_sha"
```

For a new proof, run the script without the expected hash and inspect both page maps. The historical proof must match the registered SHA-256 in the script. The cover calculator is read from the committed source at `877f5c9`.
