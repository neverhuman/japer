# The Last Commit author review

Run `make release-candidate` from the book directory. The target checks the [manifest](manifest.json), reconstructs the chapters and artwork from pinned Git objects, typesets both PDFs, renders both HTML editions, then reconstructs the sources in an empty directory and compares every chapter and figure asset. It writes the four editions, cover and review ZIP under `build/author-review/`. The separate `make experiment-edition` target reproduces the earlier 532-page edition.

The review ZIP opens with links to the paperback and author decisions. The [page comparison](page-review/README.md) identifies the historical counterpart of each physical page. The [evidence ledger supplement](../../docs/05-evidence-ledger-release.md) indexes the studies and their replays. The [resource record](resources.md) identifies the physical and licensed inputs still required. The [four exercise reads](editorial/reader-review.md) document decisions readers could reach, corrections and remaining limits.

The author and statistician own the frozen cohort wording, the chapter owners adopt changes on their live writing branches, and counsel owns rights clearance. The cover, authorial decisions, KDP Previewer and physical proof require publisher review before upload. The [owner handoff](authoring/README.md) includes each writing branch’s sample build and print-tool patches.

For an independent full render, run `python3 records/release-candidate/cold_render.py` after the release build. It uses an empty directory below the lane’s build folder, checks the source manifest and compares SHA-256 digests for the two PDFs, both HTML editions and the wrap.
