# Paperback workflow for chapter owners

The shared patch supplies the paperback guide, exporter, font embedding, pagination checks and reader-matter helper from the reviewed render lane at `02fb68f`. The second patch adds the paperback target and chapter-handoff instructions to the owner’s existing files and adopts the matching typesetting template, filter and builder. Agy and Claude own adoption in their respective live checkouts.

| Authoring branch | Tested commit | Owner patch | Sample | Physical pages | Smallest type / stroke | Embedded fonts |
| --- | --- | --- | --- | ---: | --- | ---: |
| book/last-commit-agy | 877f5c9 | agy.patch | Chapters 1 and 21 | 39 | 7.43 / 0.800 pt | 34 |
| book/last-commit-drafts | 40a534e | claude.patch | Chapter 2 and provisional preface | 26 | 7.43 / 0.799 pt | 20 |
| book/last-commit-manuscript | c970b4d | claude.patch | Chapter 2 and provisional preface | 26 | 7.43 / 0.799 pt | 20 |

Each sample was built in a separate directory restored from the named Git commit. The tests used only committed atoms and artwork. The Claude sample includes Agy’s provisional preface at `877f5c9` and the approved Chapter 2 metadata at `02fb68f`. A standalone Chapter 2 rendered at 18 pages, below the 24-page print minimum. The preface and contents brought the sample to 26. No Chapter 10 draft was read. The first deployment step still belongs to each branch owner.

## Current Agy handoff

The tested branch `origin/book/last-commit-agy-paperback` applies both patches to the complete authoring revision `0bc98d5`. Its only commit above that revision is `7348b5f`. Agy can adopt that commit directly. The live authoring branch remains at its owner’s published handoff.

Restoring this integration commit and running `make test` passed 34 tests. The documented Chapters 1 and 21 paperback sample produced 40 pages at 7 × 10 inches with one blank page, 38 printed folios, 34 embedded fonts, zero raster placements, 7.43-point minimum type and a 0.800-point minimum stroke. The original 39-page sample above belongs to the earlier chapter text. The [reconciliation](owner-review.md) records the passages checked against the delivered author proof.

## Apply and verify

From the repository root in the owner’s checkout, set `PATCH_DIR` to the directory containing these three patches. Select `owner_patch=agy.patch` on Agy’s branch and `owner_patch=claude.patch` on either Claude branch.

```sh
git apply --check "$PATCH_DIR/paperback-tools.patch" "$PATCH_DIR/$owner_patch"
git apply "$PATCH_DIR/paperback-tools.patch" "$PATCH_DIR/$owner_patch"
cd last-commit
```

The command in the new paperback section of `AGENTS.md` builds the named sample. Agy’s uses `make CHAPTERS=1,21 NAME=author-sample paperback`. Both Claude branches use `make CHAPTERS=2 NAME=author-sample paperback`. The proof lands at `build/author-sample-kdp/paperback-interior-proof.pdf`. The target reads the selected atoms and the checked-in vector figures. Regenerate any changed figure before running the sample.

All three samples measured 504 × 720 points with zero raster placements. The ordinary PDF builds reported zero undefined references, overfull horizontal or vertical boxes, oversized floats or Pandoc warnings. The paperback preflight passed for each. The test PDFs and logs are under `build/authoring-replay/{agy,drafts,manuscript}/` in the render lane. The exporter reported 37 printed folios for Agy and 22 in each Claude proof. A physical review still requires printed pages.
