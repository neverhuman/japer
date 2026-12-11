# The Last Commit: build and checks. Run from last-commit/.
#
#   make check            outline, gaps, style scan, manuscript checks, cohort tally
#   make pdf html         typeset the chapters in CHAPTERS into build/$(NAME).pdf and .html
#   make paperback         build and inspect the named paperback PDF (docs/17-kdp-paperback.md)
#   make rendered         check what a reader of those files sees (after make pdf html)
#   make test             the verifier's fixture tests
#
# Drafting happens in draft/<part>/<chapter>/, one atom per outline section.
# manuscript/ is assembled from the atoms and is not edited by hand.

PY       ?= python3
CHAPTERS ?= 2,10
NAME     ?= anchors
MATTER   ?= 0
MATTER_ARG = $(if $(filter 1,$(MATTER)),--reader-matter)

.PHONY: all check test figures assemble evidence pdf html paperback rendered tally clean

all: check pdf html rendered paperback

check:
	$(PY) tools/check_outline.py
	$(PY) tools/audit_gaps.py
	$(PY) tools/style_scan.py
	$(PY) tools/verify_manuscript.py --chapters $(CHAPTERS)
	$(PY) tools/tally_cohort.py --no-write

test:
	$(PY) -m pytest -q tools/tests

figures:
	$(PY) tools/figures/build.py

assemble:
	$(PY) tools/assemble.py --chapters $(CHAPTERS)

evidence:
	$(PY) tools/evidence_pack.py --chapters $(CHAPTERS)

tally:
	$(PY) tools/tally_cohort.py

pdf:
	$(PY) tools/build_book.py --name $(NAME) --chapters $(CHAPTERS) --formats pdf $(MATTER_ARG)

paperback: pdf
	$(PY) tools/kdp_proof.py build/$(NAME).tex build/$(NAME)-kdp $(if $(filter 1,$(EVEN_PAGES)),--even-pages)

html:
	$(PY) tools/build_book.py --name $(NAME) --chapters $(CHAPTERS) --formats html --skip-figures $(MATTER_ARG)

rendered:
	$(PY) tools/check_rendered.py --name $(NAME) --chapters $(CHAPTERS) $(MATTER_ARG)

clean:
	cd build && latexmk -C -jobname=$(NAME) $(NAME).tex 2>/dev/null || true
	rm -f build/$(NAME).md build/$(NAME).tex

# Rebuild the locked cross-branch proof from its archived review inputs.
.PHONY: experiment-edition
experiment-edition:
	mkdir -p build/full-experiment-edition
	tar -xzf records/full-edition-review/edition-replay.tar.gz -C build/full-experiment-edition
	bash build/full-experiment-edition/build.sh a5b68b7

.PHONY: release-candidate
release-candidate:
	$(PY) tools/release_candidate.py
