"""Setup errors must fail closed and must never count as demonstrated fault detection."""
from service.csv_parity import CsvParityViolationError
from verification import seeded_fault_gate as gate


def test_fixture_error_blocks_every_mutant_and_earns_zero_credit(monkeypatch):
    def broken(fault_id):
        # Mimic the exact expected type and message, from the wrong execution stage.
        type_name, message = gate.EXPECTED_FAILURE[fault_id][1].split(": ", 1)
        errors = {"RuntimeError": RuntimeError, "AssertionError": AssertionError,
                  "CsvParityViolationError": CsvParityViolationError}
        def fail_before_service_exists():
            raise errors[type_name](message)
        return fail_before_service_exists

    mutants = [(name, description, broken(name)) for name, description, _ in gate.SEEDED_FAULTS]
    monkeypatch.setattr(gate, "SEEDED_FAULTS", mutants)
    report = gate.run_seeded_fault_gate()
    assert report.baseline_passed
    assert report.total_faults == 5
    assert all(result.witness_decision == gate.WitnessDecision.BLOCK for result in report.results)
    assert report.caught_faults == 0
    assert not report.gate_healthy
