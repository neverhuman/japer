"""Verification primitives: 4-field bound receipts, 5-value merge witness, seeded-fault gate."""

from .merge_witness import (
    InvalidWitnessDecisionError,
    MergeWitness,
    WitnessDecision,
    evaluate_merge_witness,
    parse_decision,
)
from .receipt import (
    BOUND_FIELDS,
    VALID_RECEIPT_RESULTS,
    ReceiptVerificationResult,
    VerificationReceipt,
    issue_receipt,
    verify_receipt,
)
from .seeded_fault_gate import (
    SEEDED_FAULTS,
    SeededFaultGateReport,
    SeededFaultResult,
    run_seeded_fault_gate,
)

__all__ = [
    "BOUND_FIELDS",
    "InvalidWitnessDecisionError",
    "MergeWitness",
    "ReceiptVerificationResult",
    "SEEDED_FAULTS",
    "SeededFaultGateReport",
    "SeededFaultResult",
    "VALID_RECEIPT_RESULTS",
    "VerificationReceipt",
    "WitnessDecision",
    "evaluate_merge_witness",
    "issue_receipt",
    "parse_decision",
    "run_seeded_fault_gate",
    "verify_receipt",
]
