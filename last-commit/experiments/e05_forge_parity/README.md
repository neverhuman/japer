# Experiment E-5: Forge Parity Matrix & Migration/Restore Rehearsal Harness

Reproducible, stdlib-only conformance and migration rehearsal harness implementing
the protocol specified in `experiments/PREREGISTRATION.md` (Section 9) and
`draft/appendices/appendix-c-experiment-protocols.md` (Section C.5; Thesis T-05,
input A-04, blocker B-06, gap GAP-08).

> **Scope Honesty Notice:** This harness is verified end-to-end against a
> self-contained local mock Git forge HTTP server (`mock_forge.py`) and a real
> local Git bare-mirror / bundle / clean-room restore pipeline
> (`migration_rehearsal.py`). **Live production forge evaluation remains
> `not_run` (`[EXPERIMENT NOT RUN]`).**

## Components

- `parity_matrix.py`: Queries a target forge's `/capabilities` JSON endpoint and
  executes a frozen conformance matrix across 8 API surfaces (`repo_crud`,
  `branch_protection`, `exact_head_gate`, `pull_request_api`, `graphql_subset`,
  `releases_api`, `webhooks`, `agent_scoped_tokens`) and pinned client versions
  (`gh-cli/2.65.0`, `gh-cli/2.50.0`, `agent-sdk/1.0.0`).
  - Strictly classifies every `(surface, client_version)` cell into the closed
    5-value vocabulary: `supported`, `partial`, `unsupported`, `unknown`,
    `intentionally_different`.
  - **Fail-closed denominator integrity:** `unsupported`, `unknown`, `partial`,
    and `intentionally_different` cells always stay in `total_cells` and are
    never excluded from summary ratios.
  - **Fail-closed lie detection:** live HTTP observations override `/capabilities`
    claims. An HTTP `501 Not Implemented` on hosted releases always classifies as
    `unsupported` and flags `capabilities_consistent=False` if advertised
    otherwise.
- `migration_rehearsal.py`: Executes a real local Git migration and clean-room
  restore rehearsal:
  1. Bare-Git mirror backup (`git clone --mirror` + `git fsck --full --strict`).
  2. Portable bundle export (`git bundle create --all` + SHA-256 + `bundle verify`).
  3. Clean-room restore into a fresh isolated bare repo strictly from the bundle
     (`git init --bare` + `git fetch <bundle>` + `git fsck --full --strict`).
  4. SHA-256 ref-parity verification across branch tips, lightweight and
     annotated/signed tags, all reachable commit objects, and cryptographically
     signed commit trees (`git verify-commit` / `git verify-tag`), asserting zero
     lost commits.
  5. Metadata sanitization helper (`sanitize_forge_metadata`) stripping live
     credentials so fresh scoped tokens are minted on arrival.
- `mock_forge.py`: Tiny stdlib `http.server.ThreadingHTTPServer` fixture
  implementing a partial Git forge (returning HTTP `501 Not Implemented` on
  hosted releases with zero side effects, `501` with REST route hints on
  unsupported GraphQL mutations and outbound mirror push, and explicit `409`
  exact-head enforcement).
- `test_e05.py`: End-to-end `pytest` verification suite exercising the live local
  HTTP fixture server and real Git migration/restore pipeline.

## Quickstart

Run the full test suite from the repository root (`last-commit/`):

```bash
pytest -v experiments/e05_forge_parity/test_e05.py
```

Run the standalone self-tests:

```bash
python3 experiments/e05_forge_parity/parity_matrix.py --self-test --format markdown
python3 experiments/e05_forge_parity/migration_rehearsal.py --rehearse
```

Run the privacy and home-path scanner:

```bash
python3 tools/scan_private.py --check-home-paths --paths experiments/e05_forge_parity/
```
