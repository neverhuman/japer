.PHONY: test lint-plan witness drill conformance forge-lab

PYTHON ?= python3

test:
	$(PYTHON) -m pytest -v

lint-plan:
	$(PYTHON) -m tools.plan_lint workplans/workplan-w17.yaml --contract contracts/contract-w17.yaml

witness:
	$(PYTHON) -m tools.run_witness witness

drill:
	$(PYTHON) -m tools.run_witness drill

conformance:
	$(PYTHON) -m pytest -v tests/test_fault_conformance_f1_f8.py

forge-lab:
	$(PYTHON) -m integration.forge_lab
