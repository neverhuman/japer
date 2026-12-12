## Who Tests the Test? {#sec-11-7}

Moving trust off human diff reads onto automated gates makes gate calibration mission-critical. On a Micron fab floor, nobody assumes an inspection microscope stayed calibrated all quarter. Fault-detection engineers feed calibrated defect wafers straight through the metrology station and confirm every seeded flaw alarms. Software gates require the exact same fault-injection discipline.

### Protected Oracles in Practice {#sec-11-7-1}

Protecting independent checks takes hard credential walls and an isolated runner host rather than prompt wording. Hold three controls together: block worker write access to visible property suites and runner manifests, block worker read access to withheld holdout cases, and keep check authorship outside the worker's turn. Break one leg and your gate drops back below the trust boundary. <!-- spine --> <!-- index: protected oracle; security -->

### Seeded Faults and Mutation {#sec-11-7-2}

Even isolated gates drift when upgrades silently disable assertions. A *seeded fault*{.def} is a deliberate defect injected into a candidate diff, fixture, or harness run to verify gate rejection. At program level, *mutation testing*{.def} creates copies that "differ from P only in the occurrence of simple errors" [@demillo1978, 36]. <!-- L-72 --> Surviving copies split into real blind spots or an *equivalent mutant*{.def} whose observable behavior matches the original on all inputs [@demillo1978, 36]. <!-- L-72 -->

At control-plane level, Admiralty exercises eight offline seeded-fault scenarios (`F1` through `F8`, Table 11-2) using a fake-agent binary over real Git worktrees, SQLite, and a fake clock [@admiralty-seeded-manifest; @admiralty-harness; @admiralty-seeded-benchmark-test; @admiralty-release-status]. <!-- R-AD-05 --> Those runs validate gate mechanics offline without standing in for production cohorts (Figure 11-5). <!-- spine R-AD-05 --> <!-- index: seeded fault; mutation testing; equivalent mutant -->

Table: Table 11-2. Reference harness offline seeded-fault scenarios (F1 to F8), reviewed December 2026. <!-- R-AD-05 -->

| Scenario | Behavior checked offline |
| -------- | ------------------------ |
| `F1` | Failed check rejected |
| `F2` | Scope violation rejected |
| `F3` | Tree-mutating check rejected |
| `F4` | Two-writer conflict prevented |
| `F5` | Crash recovery burns zero attempts |
| `F6` | 30 simulated idle minutes, zero turns |
| `F7` | Overlapping runs serialized |
| `F8` | Provider pool backoff holds |

![Figure 11-5. Isolated change verification across the protected-oracle boundary with an independent verifier above offline seeded-fault and mutation testing of the gate itself.](../figures/ch11/fig-11-5-seeded-fault-gate-test.svg){#fig-11-5 alt="Two-band diagram showing isolated change verification across the trust boundary on top and offline seeded-fault plus mutation testing of the gate logic beneath."}

<!-- spine R-AD-05 -->

### An Independent Verifier with a Different Model and a Different Context {#sec-11-7-3}

Checking a diff with a separate model family in a fresh context removes the worker's persuasive reasoning, yet diversity narrows correlated error without erasing it. In 1986, John Knight and Nancy Leveson tested whether "programs that have been developed independently will fail independently" [@knight1986, 96] and rejected that hypothesis: separate teams still failed together on subtle specification edge cases. <!-- L-76 --> Treat dual-model review as partial decorrelation reserved for high-risk paths, nightly sweeps, and gate edits. <!-- index: independent verifier; correlated failure -->

### When Verifiers Collude {#sec-11-7-4}

Correlated passes stem from four shared leaks: inheriting the worker's trace, relying on worker-authored unit tests, ambiguous contract phrasing, and queue pressure to turn red lights green. Standing orders banning relaxed criteria counter queue pressure (Principle 7). <!-- R-AD-14 spine --> Where empirical feedback disappears completely, METR's November 20, 2026 report noted a persistent gap in performance on judgment-heavy tasks, leaving oracle-free classes open as GAP-03 [@metr2026-q4]. <!-- X-06 GAP-03 --> <!-- index: GAP-03; B-01 -->

> **The Lab (constructed).** Every visible check on W-17 lands green on July 15, 2026: queue entry at 09:40 UTC, export job green at 09:58 UTC (05:58 America/New_York), cutoff 10:00 UTC (06:00 America/New_York), and file arrival 10:07 UTC (06:07 America/New_York). <!-- spine illustrative --> The queue stays read-only and legacy CSV bytes stay unchanged. <!-- spine illustrative -->
>
> Then the isolated metrology host evaluates the sealed contract checks and fails outright. The worker keyed alerts on `export_attempt_id` alone, dropping `deadline_revision` from the fixed tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`, and its worker-authored tests mirrored that shortcut. <!-- spine illustrative --> When a genuine deadline revision fires, the candidate suppresses the second alert, so the merge witness emits `block` via hard cap. Before trusting the gate, operators inject 5 seeded mutants (`companion/w17-lab/verification/`) covering timezone collapse, duplicate warnings, queue writes, CSV drift, and silent drops, requiring 5 of 5 rejections. <!-- spine illustrative -->
>
> **Artifact:** the W-17 merge witness blocking the green failure, plus the 5-of-5 seeded-fault calibration record. <!-- lab --> <!-- index: The Lab -->

The earlier W-17 predictor gave us a test we should have written sooner. It converted the difference between arrival and deadline to whole seconds before checking the sign. A file one millisecond late looked punctual. In `tests/test_lead.py`, compare arrivals immediately before, exactly at and immediately after the deadline. Only the last one should trigger a miss. <!-- R-JK-31 -->

Compare the timestamps first. The revised service rounds a positive partial second up for its integer report. Keep the full timestamps so a later reader can reconstruct the decision. A test written around the old integer calculation would have agreed with the bug. <!-- R-JK-31 -->
