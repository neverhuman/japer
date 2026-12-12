## Observing One Agent {#sec-9-10}

Observability starts at the single run. Execution specifies what the harness writes at exit, while Chapter 13 curates traces into eval suites. <!-- spine -->

### The Trace as the Unit of Evidence {#sec-9-10-1}

An *execution trace*{.def} is the append-only record of one run linking manifest digest, active grant, tool calls, hook refusals, observed provider identity, declared stop, and check verdict. Never confuse a trace with the worker's final summary. Written after compaction, a summary skips retried errors, refused hooks, and host telemetry needed during audits. <!-- index: execution trace; observability -->

### What to Record and What to Redact {#sec-9-10-2}

Keep four trace blocks inspectable while redacting sensitive payloads at write time (Figure 9-5). Separate requested from observed provider identity before traces leave the runner: Admiralty's release rules mandate that "Provider identity remains unknown unless independently observed," exposing stripped gateway headers honestly [@admiralty-release-status]. <!-- R-AD-22 --> Redact credentials, one-time grants (retaining revoked grant IDs), and raw untrusted bodies at write time into typed length-and-hash markers so secrets never replicate across log stores. <!-- index: provider identity; redaction; Figure 9-5 -->

![Figure 9-5. Fields retained in one execution trace beside three payload classes redacted when logged.](../figures/ch09/fig-09-5-trace-anatomy.svg){#fig-9-5 alt="Two-column trace diagram pairing four retained blocks (run header, world and budget record, action and hook timeline, and dual stop record) beside three write-time redaction classes (secrets, one-time grants, and untrusted text bodies)."}
