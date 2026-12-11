"""E-5 Forge Parity Matrix & Migration/Restore Rehearsal Harness.

Self-contained local verification harness for Appendix C.5 (E-5) and
PREREGISTRATION.md Section 9. Live production forge runs remain ``not_run``.
"""

from .migration_rehearsal import (
    MigrationRehearsalReport,
    RefParityResult,
    RepoManifest,
    compute_repo_manifest,
    create_sample_source_repo,
    run_migration_rehearsal,
    sanitize_forge_metadata,
    verify_ref_parity,
)
from .mock_forge import MockForgeConfig, MockForgeServer
from .parity_matrix import (
    DEFAULT_CLIENT_VERSIONS,
    FROZEN_SURFACES,
    PARITY_VOCABULARY,
    CapabilitiesError,
    MatrixCell,
    ParityMatrixReport,
    ParityStatus,
    ParitySummary,
    ProbeResult,
    fetch_capabilities,
    run_parity_matrix,
    validate_status,
)

__all__ = [
    "CapabilitiesError",
    "DEFAULT_CLIENT_VERSIONS",
    "FROZEN_SURFACES",
    "MatrixCell",
    "MigrationRehearsalReport",
    "MockForgeConfig",
    "MockForgeServer",
    "PARITY_VOCABULARY",
    "ParityMatrixReport",
    "ParityStatus",
    "ParitySummary",
    "ProbeResult",
    "RefParityResult",
    "RepoManifest",
    "compute_repo_manifest",
    "create_sample_source_repo",
    "fetch_capabilities",
    "run_migration_rehearsal",
    "run_parity_matrix",
    "sanitize_forge_metadata",
    "validate_status",
    "verify_ref_parity",
]
