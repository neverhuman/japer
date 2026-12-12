# The Last Commit: build and checks. Run from last-commit/.
#
#   make check            outline, gaps, style scan, manuscript checks, cohort tally
#   make pdf html         typeset the chapters in CHAPTERS into build/$(NAME).pdf and .html
#   make test             the verifier's fixture tests
#
# Drafting happens in draft/<part>/<chapter>/, one atom per outline section.
# manuscript/ is assembled from the atoms and is not edited by hand.

PY       ?= python3
CHAPTERS ?= 2,10
NAME     ?= anchors
MODE     ?= review

.PHONY: all check test figures assemble evidence pdf html tally clean

all: check pdf html

check:
	$(PY) tools/check_ci_runners.py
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
	$(PY) tools/build_book.py --name $(NAME) --chapters $(CHAPTERS) --formats pdf

html:
	$(PY) tools/build_book.py --name $(NAME) --chapters $(CHAPTERS) --formats html --skip-figures

clean:
	cd build && latexmk -C -jobname=$(NAME) $(NAME).tex 2>/dev/null || true
	rm -f build/$(NAME).md build/$(NAME).tex

KDP_DIR ?= build/$(NAME)-kdp
.PHONY: paperback
paperback:
	$(PY) tools/build_book.py --name $(NAME) --chapters $(CHAPTERS) --formats pdf --skip-figures --mode $(MODE) $(if $(filter 1,$(MATTER)),--reader-matter)
	$(PY) tools/kdp_proof.py build/$(NAME).tex $(KDP_DIR)

.PHONY: release
release:
	$(MAKE) CHAPTERS=$$(seq -s, 21) NAME=release KDP_DIR=build/v$(shell cat VERSION)-kdp MODE=reader MATTER=1 paperback
	$(PY) tools/review_package.py
	$(PY) tools/verify_review.py
