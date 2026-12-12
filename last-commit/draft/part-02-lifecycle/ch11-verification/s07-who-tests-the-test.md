## Who Tests the Test? {#sec-11-7}

Moving trust off human diff reads onto automated gates makes gate calibration mission-critical. On a Micron fab floor, nobody assumes an inspection microscope stayed calibrated all quarter. Fault-detection engineers feed calibrated defect wafers straight through the metrology station and confirm every seeded flaw alarms. Software verification gates require that exact fault-injection discipline.

Protecting independent checks requires hard credential walls and an isolated runner host rather than prompt wording. Hold three controls together: block worker write access to visible property suites and runner manifests, block worker read access to withheld holdout cases, and keep check authorship outside the worker's turn. Break one leg and your gate falls back beneath the trust boundary. <!-- spine --> <!-- index: protected oracle; security -->

Even isolated gates drift when upgrades quietly disable assertions. A *seeded fault*{.def} is a deliberate defect injected into a candidate diff, fixture, or harness run to verify gate rejection. At program level, *mutation testing*{.def} builds copies that "differ from P only in the occurrence of simple errors" [@demillo1978, 36]. <!-- L-72 --> Surviving copies split into real blind spots or an *equivalent mutant*{.def} whose observable behavior matches the original on all inputs [@demillo1978, 36]. <!-- L-72 -->

At control-plane level, Admiralty exercises eight deterministic offline seeded-fault scenarios (`F1` through `F8`) using an offline fake-agent binary over real Git worktrees, SQLite, and a simulated clock (`benchmarks/seeded/manifest.json`) [@admiralty-github; @admiralty-seeded-manifest; @admiralty-harness; @admiralty-seeded-benchmark-test]. <!-- R-AD-05 --> Table 11-2 maps every fault scenario directly to its named harness invariant (`I1`, `I4`, `I5`, `I8`, `I9`, `I10`, `I11`) and exact enforced guarantee (Figure 11-5). <!-- spine R-AD-05 --> You can run the portable Python conformance twin directly in `companion/w17-lab/tests/test_fault_conformance_f1_f8.py` via `(cd companion/w17-lab && make conformance)`. <!-- R-AD-05 --> That command executes 9 of 9 passing pytest cases (all eight fault drills plus an aggregate invariant summary) in roughly 2 to 4 seconds offline over real Git worktrees, SQLite partial unique indexes, `MinimalHarness`, `AttentionGovernor`, and a deterministic `FakeClock`. <!-- R-AD-05 --> Appendix F (Section F.3) catalogs all 11 harness invariants (`I1` through `I11`) and every exact expected reject reason. <!-- R-AD-05 --> <!-- index: seeded fault; mutation testing; equivalent mutant -->

Table: Table 11-2. Admiralty offline seeded-fault scenarios (F1–F8) and defined harness invariants (I1, I4, I5, I8–I11) [@admiralty-github; @admiralty-seeded-manifest]. <!-- R-AD-05 -->

| Scenario | Invariant | Invariant definition | Offline fault verified |
| -------- | --------- | -------------------- | ---------------------- |
| `F1` | `I4` | Independent clean verification in detached verify worktree | Failing contract check never advances integration ref |
| `F2` | `I5` | Strict path scope (`owned_paths` only, zero protected edits) | Out-of-scope or protected path edit rejected |
| `F3` | `I4` | Independent clean verification (check must not mutate tree) | Tree-mutating check rejected (`tree_mutated_by_check`) |
| `F4` | `I1` | Single active writer per `(order_id, task_id)` via SQLite index | Concurrent active attempt on same task blocked |
| `F5` | `I8` | Crash-safe PID reconciliation preserving accepted commits | Dead attempt recovered without burning coding attempts |
| `F6` | `I11` | Zero idle model turns on quiescent orders and healthy Admiral | 30 simulated idle minutes launch zero model turns |
| `F7` | `I10` | Cross-order overlap safety under `on_overlap = "serialize"` | Concurrent orders touching overlapping paths serialized |
| `F8` | `I9` | Bounded exponential pool backoff with clock-based recovery | Exhausted pool suspends dispatch until backoff expires |

![Figure 11-5. Isolated change verification across the protected-oracle boundary with an independent verifier above offline seeded-fault and mutation testing of the gate itself.](../figures/ch11/fig-11-5-seeded-fault-gate-test.svg){#fig-11-5 alt="Two-band diagram showing isolated change verification across the trust boundary on top and offline seeded-fault plus mutation testing of the gate logic beneath."}

<!-- spine R-AD-05 -->

Checking a diff with a second model family in a fresh context removes the worker's persuasive reasoning, yet diversity narrows correlated error without erasing it. In 1986, John Knight and Nancy Leveson tested whether "programs that have been developed independently will fail independently" [@knight1986, 96] and rejected that hypothesis: separate teams still failed together on subtle specification edge cases. <!-- L-76 --> Reserve dual-model review as partial decorrelation for high-risk paths, nightly sweeps, and gate edits. Watch for four sources of verifier collusion: inheriting the worker's trace, relying on worker-authored tests, ambiguous contract phrasing, and queue pressure to soften criteria (blocked by standing orders under Principle 7). <!-- R-AD-14 spine --> Where objective feedback vanishes altogether, METR's November 20, 2026 update documented a persistent performance gap on judgment-heavy tasks [@metr2026-q4]. <!-- X-06 GAP-03 --> <!-- index: independent verifier; correlated failure; GAP-03; B-01 -->

> **The Lab (constructed).** Every visible check on W-17 lands green on July 15, 2026: queue entry at 09:40 UTC, export job green at 09:58 UTC (05:58 America/New_York), cutoff 10:00 UTC (06:00 America/New_York), and file arrival 10:07 UTC (06:07 America/New_York). <!-- spine illustrative --> The queue stays read-only and legacy CSV bytes stay unchanged. <!-- spine illustrative -->
>
> Then the isolated metrology host evaluates `protected-oracle-w17` and fails outright. <!-- lab --> The worker keyed alerts on `export_attempt_id` alone, dropping `deadline_revision` from the fixed tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`, and its worker-authored tests mirrored that shortcut. <!-- spine illustrative --> When a genuine deadline revision fires, the candidate suppresses the second alert, so the merge witness emits `block` via hard cap. Before trusting the gate, operators inject 5 seeded mutants (`companion/w17-lab/verification/seeded_fault_gate.py`) covering timezone collapse, duplicate warnings, queue writes, CSV drift, and silent drops, requiring 5 of 5 rejections. <!-- spine illustrative -->
>
> **Artifact:** the W-17 merge witness blocking the green failure, plus the 5-of-5 seeded-fault calibration record. <!-- lab --> <!-- index: The Lab -->
