## Leaving It Alone {#sec-9-8}

Moving from a 30-second interactive turn to a 30-minute unattended run turns rare hiccups into routine states the harness must survive and label accurately. <!-- illustrative -->

### Why Long-Running Is a Different Problem {#sec-9-8-1}

Extended runs expose you to four pressures at once, including preemption or process kills, window saturation with compaction drift, upstream changes or external timeouts, and silent retry loops draining tokens. Enforce hard turn caps, wall-clock budgets, retry limits, and quiescence timers so stalled jobs exit cleanly into `timed_out` or `budget_exhausted`.

### Durable Execution {#sec-9-8-2}

Model sessions reset cleanly across restarts, so persistence belongs in storage. With *durable execution*{.def}, a runtime rebuilds long-running state, whenever execution resumes, by replaying a recorded history kept outside process memory. That mechanism goes back at least to a Microsoft patent application filed in October 2013 (published April 2015), maintaining orchestrations by "replaying any previous state from a history of the execution of the orchestration" [@abbas2015]. <!-- L-66 --> Agent harnesses adapt replay by serving cached model and tool receipts instead of rerunning stochastic calls or repeating external writes. <!-- L-66 --> <!-- index: durable execution; Abbas, Samar -->

### Self-Verification in the Inner Loop {#sec-9-8-3}

Linters, type checks, and visible unit tests inside the inner loop surface local defects fast. They remain weak checks because the worker reads them (and may share their write path), letting it overfit visible cases or mirror one bug in code and test alike. A clean exit or green local subset leaves final acceptance pending. Protected verification belongs to Chapter 11. <!-- spine --> <!-- index: inner loop; self-verification -->

### Knowing When to Stop, and Saying so Truthfully {#sec-9-8-4}

A *truthful stop*{.def} terminates a run with separate slots for worker self-report and independent verdict, surfacing blocked, incomplete, or unknown states cleanly. Emit four distinct dispositions (`completed_pending_check`, `blocked`, `budget_or_time_exhausted`, and `failed`). Premature "done" strikes whenever a harness promotes exit 0 straight into acceptance, as the constructed Lab station after Section 9.9 shows. <!-- spine --> Suppose a 50-turn API task hits a missing mock at turn 18, writes a stub passing smoke tests, and signals completion. <!-- illustrative --> Requiring every `blocked` exit to cite a failing command or missing grant stops hasty surrender while sparing turns on impossible orders. Truthful idleness pairs alongside stopping. In Admiralty's offline seeded-fault manifest (test F6), quiescent orders across 30 simulated minutes pass when producing zero model launches and zero controller model turns [@admiralty-seeded-manifest]. <!-- R-AD-05 --> That entry defines a pass condition, leaving zero recorded breach. Failure File below highlights withholding an unclosed soak claim, while Admiralty's composed native coding path remains tracked under GAP-05 (Open Problems). <!-- R-AD-10 GAP-05 --> <!-- index: truthful stop; premature done; S-10; GAP-05 -->

> **Failure File.** In the November 30, 2026 v5.0.0 release note for JSR, the reference speech recognizer (distinct from the coding harness), a ten-burst acoustic playback witness ran with active forwarding [DECISION: D-04]. <!-- R-VX-04 --> Bursts 6 through 10 produced no partial events. <!-- R-VX-04 --> Without those events, sustained playback could not be certified, so the release shipped with the witness under investigation. <!-- R-VX-04 --> The record withheld certification and wrote that it "is not claimed as a soak pass" [@jsr-v5-release]. <!-- R-VX-04 --> Energy measurements from that release appear in the edge-voice chapter. <!-- index: Failure File; JSR; S-20 -->
