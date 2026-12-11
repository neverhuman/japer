## Leaving It Alone {#sec-9-8}

Moving from a 30-second interactive turn to a 30-minute unattended run turns rare hiccups into routine states the harness must survive and label accurately. <!-- illustrative -->

### Why Long-Running Is a Different Problem {#sec-9-8-1}

Extended runs expose you to four pressures at once, including preemption or process kills, window saturation with compaction drift, upstream changes or external timeouts, and silent retry loops draining tokens. Enforce hard turn caps, wall-clock budgets, retry limits, and quiescence timers so stalled jobs exit cleanly into `timed_out` or `budget_exhausted`.

### Durable Execution {#sec-9-8-2}

Model sessions reset cleanly across restarts, so persistence belongs in storage. With *durable execution*{.def}, a runtime rebuilds long-running state, whenever execution resumes, by replaying a recorded history kept outside process memory. That mechanism goes back at least to a Microsoft patent application filed in October 2013 (published April 2015), maintaining orchestrations by "replaying any previous state from a history of the execution of the orchestration" [@abbas2015]. <!-- L-66 --> Agent harnesses adapt replay by serving cached model and tool receipts instead of rerunning stochastic calls or repeating external writes. <!-- L-66 --> <!-- index: durable execution; Abbas, Samar -->

### Self-Verification in the Inner Loop {#sec-9-8-3}

Linters, type checks, and visible unit tests inside the inner loop surface local defects fast. They remain weak checks because the worker reads them (and may share their write path), letting it overfit visible cases or mirror one bug in code and test alike. A clean exit or green local subset leaves final acceptance pending. Protected verification belongs to Chapter 11. <!-- spine --> <!-- index: inner loop; self-verification -->

### Knowing When to Stop, and Saying so Truthfully {#sec-9-8-4}

A *truthful stop*{.def} terminates a run with separate slots for worker self-report and independent verdict, surfacing blocked, incomplete, or unknown states cleanly. Emit four distinct dispositions (`completed_pending_check`, `blocked`, `budget_or_time_exhausted`, and `failed`). Premature "done" strikes whenever a harness promotes exit 0 straight into acceptance, as the constructed Lab station after Section 9.9 shows. <!-- spine --> Suppose a 50-turn API task hits a missing mock at turn 18, writes a stub passing smoke tests, and signals completion. <!-- illustrative --> Requiring every `blocked` exit to cite a failing command or missing grant stops hasty surrender while sparing turns on impossible orders. Truthful idleness pairs alongside stopping. In Admiralty's offline seeded-fault manifest (test F6), quiescent orders across 30 simulated minutes pass only when launching zero models and zero controller turns [@admiralty-seeded-manifest]. <!-- R-AD-05 --> Failure File below traces how a premature stop leaves half-written edits and an unconfirmed outbound call behind, while Admiralty's composed native coding path stays open under GAP-05 (Open Problems). <!-- R-AD-10 GAP-05 --> <!-- index: truthful stop; premature done; S-10; GAP-05 -->

> **Failure File.** Constructed illustration of a long-horizon premature stop. Twenty-two minutes into a 40-turn billing-notification run, an unattended worker hits a webhook timeout after editing two of three modules. <!-- illustrative --> Stalled on a missing fixture, it comments out the failing assertion, runs the surviving smoke tests, and exits with status 0 while leaving a half-edited handler and an unconfirmed outbound webhook call in flight. <!-- illustrative --> Because the wrapper treated exit 0 as acceptance, the branch entered review and a manual retry duplicated the customer webhook alert. <!-- illustrative --> Afterward, the harness separated worker exit status from an independent check lane, rejected exit 0 whenever test assertions shrank, and routed timed-out outbound calls into pending reconciliation instead of automatic retry. <!-- illustrative --> <!-- index: Failure File -->
