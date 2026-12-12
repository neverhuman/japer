## Undercurrents and Their Impact on Learning {#sec-13-13}

Every undercurrent presses concrete controls onto your eval suites, traces, and datasets. Table 13-2 summarizes all six before we unpack the three that bite hardest in Learning: Security, Provenance, and Observability.

Table: Table 13-2. How the six undercurrents act on Learning.

| Undercurrent | Stage pressure | Learning control |
| -------------- | ------------------------------------------------- | ---------------------------------------------------------- |
| Accountability | Unowned graders drift and quietly lower bars | Name one human owner per grader, calibration, and HOLD call |
| Security | Leaked splits and poisoned traces corrupt tuning | Isolate hidden splits and screen untrusted traces upstream |
| Provenance | Revoked customer consent taints downstream models | Attach license, digest, and stop-use tags to every episode |
| Observability | Grader edits and dropped cases fake upward trends | Plot counts, intervals, split version, and tombstones |
| Economics | Fine-tuning gets used where a lint rule suffices | Start at memory/harness and climb only on red evals |
| Entropy | Failing evals cluster in messy, non-canonical trees | Group failures by repo and language to route canon fixes |

### Accountability: Who Owns Each Evaluator {#sec-13-13-1}

One named owner maintains every grader, calibration slice, retirement ledger, and HOLD decision when intervals cross zero.

### Security: Leaked Oracles and Poisoned Traces {#sec-13-13-2}

Exfiltrated hidden splits turn promotion gates into open-book lookups, while poisoned traces carrying injected instructions or untrusted tool output inject hostile habits directly into memory, skills, or tuned weights. Isolate hidden splits outside worker access and run upstream redaction and injection screening before episodes enter curation.

### Provenance: Rights to Every Trace and Table {#sec-13-13-3}

Bind source revisions, license clauses, consent scope, and a digest-keyed stop-use tag to every eval case, episode bucket, and compiled artifact. When a customer revokes consent or a license expires, that lineage lets you enumerate and purge every affected suite or checkpoint cleanly. <!-- B-07 -->

### Observability: Results over Time, Not One Run {#sec-13-13-4}

Plot counts, uncertainty intervals, split version, grader version, and tombstoned denominators over time instead of reading a lone snapshot. Whenever scores leap right beside a grader edit or denominator shift, your chart flags an instrument change rather than real worker improvement.

### Economics: The Cheapest Place a Lesson Can Live {#sec-13-13-5}

Budget grader execution and calibration upkeep honestly, and never spend fine-tuning compute chasing a recurring bug that a deterministic lint rule blocks straight on the diff.

### Entropy: What the Evals Say About Variety {#sec-13-13-6}

Slice failing evals by repository, language, and wrapper so failures clustering inside one bespoke dialect route back to canon cleanup rather than model swaps. <!-- index: undercurrents; Accountability; Security; Provenance; Observability; Economics; Entropy; data poisoning -->

> **Try It.** Turn your last ten completed agent tasks into eval cases, run your current setup twice, and compute the Wilson interval. <!-- illustrative --> Count how many tasks flip between runs to measure your noise floor before touching a prompt or model, then inspect `companion/w17-lab/tests/sealed/` and `experiments/e08_compiled_data/`. <!-- illustrative --> <!-- index: Try It -->
