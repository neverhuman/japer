# Reproducible test and summary targets for pre-registered book experiments.
# Each suite runs in its own pytest process so local helper module names
# (such as evaluator.py or suite.py) never collide across directories.

PYTHON ?= /usr/bin/python3

.PHONY: test test-common test-gap09 test-e01 test-e02 test-e03 test-e04 test-e05 test-e06 test-e07 test-e08 test-e09 test-e10 test-p4

test: test-common test-gap09 test-e01 test-e02 test-e03 test-e04 test-e05 test-e06 test-e07 test-e08 test-e09 test-e10 test-p4

test-common:
	$(PYTHON) -m pytest -q tests/

test-gap09:
	$(PYTHON) -m pytest -q gap09_public_scan/

test-e01:
	$(PYTHON) -m pytest -q e01_cheapest_tier/

test-e02:
	$(PYTHON) -m pytest -q e02_planner_worker/

test-e03:
	$(PYTHON) -m pytest -q e03_canon_outcomes/

test-e04:
	$(PYTHON) -m pytest -q e04_canon_coder/

test-e05:
	$(PYTHON) -m pytest -q e05_forge_parity/

test-e06:
	$(PYTHON) -m pytest -q e06_voice_bench/

test-e07:
	$(PYTHON) -m pytest -q e07_first_artifact/

test-e08:
	$(PYTHON) -m pytest -q e08_compiled_data/

test-e09:
	$(PYTHON) -m pytest -q e09_regen_drill/

test-e10:
	$(PYTHON) -m pytest -q e10_merge_queue/

test-p4:
	$(PYTHON) -m pytest -q p4_software_campaigns/
