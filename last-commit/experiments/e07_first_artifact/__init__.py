"""E-7 (Four-Arm First-Artifact Test) frozen benchmark package."""
from __future__ import annotations

from .barrier import (
    DEFAULT_LEDGER_PATH,
    DEFAULT_TIMEOUT_S,
    UTILITY_MARGIN_THRESHOLD_PCT,
    commit_and_evaluate,
    evaluate_committed,
    evaluate_train_feedback,
    verify_ledger,
)
from .novelty import (
    NOVELTY_THRESHOLD,
    ast_structural_distance,
    canonical_ast_dump,
    catalog_novelty,
    extract_ast_multiset,
    normalize_ast,
)
from .suite import (
    CATALOG,
    FAMILIES,
    FAMILY_BY_ID,
    TaskFamily,
    compute_utility_margin_pct,
    evaluate_on_split,
    get_baseline_score,
    get_family,
    list_family_ids,
    suite_manifest_sha256,
)

__all__ = [
    "CATALOG",
    "DEFAULT_LEDGER_PATH",
    "DEFAULT_TIMEOUT_S",
    "FAMILIES",
    "FAMILY_BY_ID",
    "NOVELTY_THRESHOLD",
    "TaskFamily",
    "UTILITY_MARGIN_THRESHOLD_PCT",
    "ast_structural_distance",
    "canonical_ast_dump",
    "catalog_novelty",
    "commit_and_evaluate",
    "compute_utility_margin_pct",
    "evaluate_committed",
    "evaluate_on_split",
    "evaluate_train_feedback",
    "extract_ast_multiset",
    "get_baseline_score",
    "get_family",
    "list_family_ids",
    "normalize_ast",
    "suite_manifest_sha256",
    "verify_ledger",
]
