# The Last Commit · V4 author review

Jepson Taylor · [Feedback and remaining decisions](../docs/22-v4-disposition.md) · [Review contract](../docs/20-v4.md)

Read Chapters 1 and 21 together first. In each case record the time at which the operator could still act. Then compare the independent delivery receipt. The book follows that distinction between a decision and its outcome through 21 chapters, five appendices and 109 figures.

| Download | Use |
|---|---|
| [Complete PDF](The-Last-Commit.pdf) | 494 pages in color, including front and back covers |
| [Paperback](Paperback.pdf) | 459 pages, grayscale 7 × 10 inch interior |
| [Full wrap](Cover.pdf) | White paper, 1.0337 inch spine |
| [EPUB](The-Last-Commit.epub) | Reflowable reader |
| [Standalone HTML](The-Last-Commit.html) | Download and open locally |
| [Word manuscript](The-Last-Commit.docx) | Edit the full manuscript |
| [Chapters ZIP](Chapters.zip) | Assign individual Word files to reviewers |

Use the raw download button on GitHub. Save [SHA256SUMS](SHA256SUMS) with the seven files and run `sha256sum -c SHA256SUMS` in the download directory. These digests identify this export. Local rebuilds can differ in embedded timestamps.

## Replay the decisions

Follow the Preface installation block for the [pinned companion](https://api.github.com/repositories/1252795807/tarball/66c3f37). In `last-commit/companion/w17-lab`, with the environment active, run the following commands.

```sh
make lint-plan witness drill
python factory.py
python -m pytest -q
python ../cache-campaign/trials.py
python ../cache-campaign/replay.py
python -m pytest -q ../cache-campaign
```

1. Compare the missing dependency with the restored plan. Inspect the owner map and PL006 repair. The portable 11-check exercise is separate from [the 48-rule auditor observations](../companion/audit/observations.json).
2. Look for defer, deny, repair, refresh and accept in that order. Change the review allowance and repeat the test.
3. Check that C needs a fresh judgment after B moves the base. The shadow queue has no production write authority.
4. Compare 1,390 reads for frequency search with 1,437 for random search and 1,404 for LRU. Keep the incumbent on a tie and reject the faulty scorer before promotion.

## Build from V4

From `last-commit`, use the [print toolchain](../docs/17-kdp-paperback.md) and the document and EPUB exporters in `tools/`. The V4 target invokes the paperback target and derives the spine from the resulting page count. Run the following from a checkout of `book/last-commit-v4`.

```sh
SOURCE_DATE_EPOCH=1765411200 make v4
python3 tools/verify_review.py
```

Send chapter and section numbers with review notes. The color and print editions paginate differently. Rights, independent studies, specialist reviews and physical proof approval remain open.

## Verification record

The paperback preflight found 350 embedded fonts, 7.43 pt minimum type, 0.799 pt minimum stroke and zero raster placements. The export passed the printed-mark margin check and matched the typeset pages when rendered at 144 dpi. The 459 pages include three blank pages. The cover uses a 1.0337 inch spine.

The public companion archive at `66c3f37` passed the Preface commands in a fresh virtual environment. The 69 lab tests and one cache test passed. The lab replay produced a 10/11 plan with the omitted dependency and 11/11 after restoration. The cache judge rejected the faulty result before testing on held-out traffic.

The [chapter report](../docs/22-v4-disposition.md) separates editorial warnings from hard failures. Use the [numbered review list](../records/v4-numbers.md) when checking quantities against the evidence.
