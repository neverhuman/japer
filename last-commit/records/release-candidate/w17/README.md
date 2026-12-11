# W-17 reference lab and E-9 regeneration replay

The clean W-17 service passed eight behavioral cases. All five seeded faults blocked the witness and failed their assigned behavioral check. A separate control made every mutant factory fail during setup. All five witnesses blocked and zero mutations received credit. The plan linter passed. The lab suite includes receipt binding, the five witness decisions, a simulated 14-night observation and an invariant breach that rolls back to the prior release. The stock witness demonstration itself records one night and remains pending. The extended lab suite passed 65 tests.

| Fault | Required observation |
|---|---|
| F1, UTC-only deadline | The New York check reports 14,820 seconds late in place of 420. |
| F2, warning deduplication reset | The repeated poll records two sink sends. |
| F3, queue mutation | The read-only queue case trips the runtime digest invariant. |
| F4, CSV alteration | The byte-parity case trips the guard at offset 192. |
| F5, silent sink failure | The timeout case observes confirmed delivery where it requires an unknown outcome. |

The withdrawal manifest revoked the resolver, held the predictor, wire module and release, and invalidated the old oracle receipt. The evaluator assembled both committed E-9 candidates from pin `877f5c9`. Attempt one failed on the missing package export. Attempt two passed nine protected-suite tests in Git, and eleven service tests. The owner's original workflow also installed two external tests. Their recovery from the run script reproduces eleven protected-suite passes and 64 passes with two failures in the full suite. Both failures concern the replacement grant in rights and lineage bookkeeping. One external test checks the replacement grant and absence of the old identifier. The other checks that three field names and a version literal appear in the source.

The committed resolver and sink replacements have recorded hashes. The replay assembled candidate files alongside the historical dependencies in an evaluator checkout. The original builder prompt excludes both the withdrawn resolver source and the two external tests. Its manifest and exact input digests confirm that it included two stop-use derivatives, the predictor and service wire. The builder's only logged tool call was the final submission. Attempt two fails the registered derivative-exclusion condition. The original outer evaluator checked source strings without dispatching a v2 message. The recovered contract, input manifest and original external evaluator are preserved alongside this record. A digest comparison alone cannot establish lawful provenance.

Run from the book directory. The script reads committed sources, applies the attribution repair in a fresh directory below the lane's build folder, and checks the expected candidate failures.

```sh
python3 tools/release_w17.py --output build/w17-reviewed.json
cmp build/w17-reviewed.json records/release-candidate/w17/replay.json
```

## Fresh isolated attempt

Attempt 3 used a new model session and an empty container home. The builder received a brief and nine allowlisted files pinned by SHA-256 in `attempt3/input-manifest.json`. The resolver, predictor, wire module, old initializer, prior candidates, tests, repository and history were absent. The prompt carried the surviving API and webhook requirements. The builder had no host checkout or container socket. It returned replacements for all five requested modules without making a tool call. The registered two-role team was reduced to one mid-tier builder. The CLI reached its 6-minute limit during automatic confirmation of the structured result. The first completed response and the CLI's retained response contained byte-identical candidates.

An independent, network-disabled verifier executed 23 checks. Twenty passed, including dispatch of two distinct v2 envelopes, canonical checksums, a timeout followed by reconciliation and duplicate suppression. The original v1 service failed the new dispatch assertion. The fresh candidate failed two behavioral checks on reporting denied spoken actions, and the aggregate oracle failed with them. Each of the four withheld source modules was rejected by the input allowlist in a negative control. The fresh signed laboratory receipt recorded failure and the fresh witness blocked. An otherwise passing laboratory receipt bound to the prior service digest also blocked. The behavior result is a technical hold. An independent clean implementation has now been attempted; the next builder needs a surviving contract for how to report one denied request containing multiple forbidden actions. Rights and legal clearance remain with counsel.

Run the following to reproduce the submission digest, tests, receipt and stale-receipt control. The evaluator uses the exact local Docker image named in `attempt3/verify.py`, Python 3.12 and the host's installed pytest and PyYAML packages. It mounts the assembled lab and test dependencies read-only and has networking disabled. Generation metadata, the five submitted modules and the per-check results are stored in `attempt3/`.

```sh
python3 records/release-candidate/w17/attempt3/verify.py build/e09-attempt3.json
cmp build/e09-attempt3.json records/release-candidate/w17/attempt3/verification.json
```
