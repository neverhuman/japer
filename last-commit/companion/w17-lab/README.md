# W-17 Reference Lab — Six O'Clock Customer Export Service

> **Constructed Reference Lab.** Order W-17 and its artifacts are constructed, illustrative teaching material accompanying *The Last Commit*. Nothing in this directory is observed fleet data, and running these tests does not establish empirical production rates.

This self-contained, offline Python reference lab implements the complete lifecycle engineering substrate for **Order W-17** (*Six O'Clock Customer Export Service*) using only the Python standard library, `pyyaml`, and `pytest`.

## Quick Start

```bash
make test         # Run the full pytest suite (including tests/sealed/, F1-F8 conformance, and forge lab)
make lint-plan    # Run deterministic static plan linter (PL001-PL013) on workplan-w17.yaml
make witness      # Run sealed oracle, 5/5 seeded-fault gate, bound receipt, merge witness, D1, and ledger
make drill        # Run Dynamic IP grant-withdrawal taint propagation and clean-room regeneration manifest
make conformance  # Run portable F1-F8 harness conformance & seeded-fault suite (admiralty-harness-seeded-v1)
make forge-lab    # Run 30-minute local Git forge lab (speculative K=4 vs naive rebase) & 14-day Delivery Scorecard JSON
```

## Directory Map

| Path | Book Reference | What It Implements |
| ---- | -------------- | ------------------ |
| `contracts/contract-w17.yaml` | Ch 7, App B.1–B.2, App E | 5-group Order W-17 contract (`read_only_queue`, `miss_detection_and_timezone`, `warn_once_idempotency`, `sink_record_and_reconcile`, `non_goals_csv_parity_and_no_deploy`) + explicit `authority_grant` |
| `workplans/workplan-w17.yaml` + `tools/plan_lint.py` | Ch 8, Fig 8-4, Fig 8-5 | 7-leaf DAG (`W-17-1`..`W-17-7`) + static linter (`PL001`–`PL011` hard errors, `PL012`–`PL013` warnings, deterministic wave order & SHA-256 preview digest) + deliberate bad-plan fixtures in `workplans/fixtures/` |
| `service/` | Ch 1, 7, 8, 19, 20 | Read-only `queue_reader.py`, isolated swappable `zone_resolver.py` (bound to `grant-tz-helper-v1` for E-9), `predictor.py`, warn-once `notify_ledger.py`, reconcile-before-retry `sink_client.py`, bit-for-bit `csv_parity.py`, and integration order `wire.py` |
| `harness/` | Ch 9, Ch 10, App B.4 | SHA-256 pinned `manifest.py`, `recovery_fsm.py` (`INIT -> RUNNING -> VERIFYING -> ACCEPTED \| FAILED \| UNKNOWN_OUTCOME -> RECONCILING -> SETTLED`), write-time redacting JSONL `trace_log.py`, standalone 3-interlock CLI wrapper `minimal_harness.py`, and human attention governor + 9-day fleet replay simulator `attention_governor.py` |
| `verification/` | Ch 11, App B.5 | 4-field HMAC-SHA256 bound `receipt.py` (`check_digest`, `revision`, `result_hash`, `runner_signature`), closed 5-value `merge_witness.py` (`pass`, `review`, `block`, `ratchet_fail`, `release_fail`), and offline 5-mutant `seeded_fault_gate.py` |
| `integration/` | Ch 12, App B.6 | Deployed release digest `D1 = sha256(artifact_digest \|\| config_digest)` (`release_digest.py`), 14-night `observation_window.py`, and runnable local-Git `forge_lab.py` (20-PR speculative `K=4` queue vs. naive rebase loop, non-approving agent principals, and 14-Day Delivery Scorecard JSON) |
| `governance/` | Ch 19, Ch 20, App B.9 | Append-only SHA-256 hash-chained `accountability_ledger.py`, 5-layer Dynamic IP `rights_ledger.py` (`Train`/`Retain`/`Transfer`/`Distribute` with `C`/`S`/`H`), and directed `lineage_taint.py` propagating grant withdrawals into a clean-room regeneration manifest |
| `tests/` & `tests/sealed/` | Ch 9–12, Ch 20, App C (E-9) | Full unit + integration test suite, portable `F1`–`F8` harness conformance suite (`test_fault_conformance_f1_f8.py`), forge lab tests (`test_forge_lab.py`), and reusable black-box protected oracle (`tests/sealed/`) |
