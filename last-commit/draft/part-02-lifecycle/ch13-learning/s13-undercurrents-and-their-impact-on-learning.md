## How Security, Provenance, and Observability Guard the Outer Loop {#sec-13-13}

Every undercurrent maps onto concrete controls across your eval suites, traces, and training splits. Table 13-2 summarizes all six before I examine the three that bite hardest in Learning: Security, Provenance, and Observability. <!-- index: undercurrents; Accountability; Security; Provenance; Observability; Economics; Entropy; data poisoning -->

Table: Table 13-2. How the six undercurrents act on Learning.

| Undercurrent | Stage pressure | Learning control |
| -------------- | ------------------------------------------------- | ---------------------------------------------------------- |
| Accountability | Unowned graders drift and quietly lower bars | Name one human owner per grader, calibration, and HOLD call |
| Security | Leaked splits and poisoned traces corrupt tuning | Isolate hidden splits and screen untrusted traces upstream |
| Provenance | Revoked customer consent taints downstream models | Attach license, digest, and stop-use tags to every episode |
| Observability | Grader edits and dropped cases fake upward trends | Plot counts, intervals, split version, and tombstones |
| Economics | Fine-tuning gets used where a lint rule suffices | Start at memory/harness and climb only on red evals |
| Entropy | Failing evals cluster in messy, non-canonical trees | Group failures by repo and language to route canon fixes |

**Security** bites first through leaked splits and poisoned traces. Exfiltrated hidden cases turn promotion gates into open-book lookups. Poisoned traces carrying injected instructions or hostile tool output bake bad habits straight into memory, skills, or model weights. Keep hidden splits outside every worker's credential boundary, and run redaction plus injection screening before episodes leave quarantine.

**Provenance** bites next whenever customer consent changes after data collection. Bind source revisions, license terms, consent scope, and a digest-keyed stop-use tag to every eval fixture, curated episode, and compiled summary. When a customer revokes consent or a license expires, complete lineage lets you enumerate and purge every affected suite or checkpoint cleanly. <!-- B-07 -->

**Observability** bites last because quiet instrument drift mimics agent progress. Plot pass counts, confidence intervals, split version, grader version, and tombstoned denominators over time rather than reading lone snapshots. Whenever scores leap right beside a grader edit or denominator change, your chart exposes an instrument shift instead of real capability gain.

> **Try It.** Turn your last ten completed agent tasks into eval cases, run your current setup twice, and compute the Wilson interval. <!-- illustrative --> Count how many tasks flip between runs to measure your noise floor before touching a prompt or model, then inspect `companion/w17-lab/tests/sealed/` and `experiments/e08_compiled_data/`. <!-- illustrative --> <!-- index: Try It -->
