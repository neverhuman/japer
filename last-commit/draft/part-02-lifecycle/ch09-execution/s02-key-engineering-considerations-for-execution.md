## Five Checks Before Stepping Away {#sec-9-2}

Settle five checks before leaving a worker unattended, because post-hoc logs miss unpinned inputs and in-flight side effects. <!-- index: Execution; engineering considerations -->

First, pin the exact world the worker sees: checkout path, baseline commit, and visible tests. Change any single input on disk and the worker faces a different problem than the one you approved (Section 9.4). <!-- index: checkout -->

Second, bound what the worker can reach and name the worst damage possible inside that fence. An authority grant defines reach, while blast radius names the worst misfire if untrusted input hijacks a tool call (Sections 9.5 through 9.7). <!-- spine --> <!-- index: blast radius -->

Third, separate how the worker stops from how you confirm it told the truth. Treat worker exit status and local test runs as inner-loop hints, never acceptance. Pair every declared stop with an independent check outside the worker's write path (Section 9.8). <!-- spine --> <!-- index: truthful stop -->

Fourth, define crash recovery before the first kill signal lands. Mid-run process deaths shift the job to revoking dead credentials and reconciling partial edits or unconfirmed external effects before any retry launches (Section 9.9). <!-- spine --> <!-- index: recovery; GAP-04 -->

Fifth, specify the exact evidence bundle written at exit. Every unattended run must emit a context manifest, an append-only execution trace, and a compact handoff note (Section 9.10).
