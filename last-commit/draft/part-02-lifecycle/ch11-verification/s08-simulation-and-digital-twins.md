## Simulation and Digital Twins {#sec-11-8}

Static scans inspect code at rest and unit tests freeze collaborators behind stubs. Stateful defects inside clocks, queues, and retry loops surface reliably only when candidate code runs across simulated time.

### Checking Behavior Before Production {#sec-11-8-1}

Borrowing from aerospace, Edward Glaessgen and David Stargel described a simulation built "to mirror the life of its corresponding flying twin" on April 23, 2012 [@glaessgen2012, 7]. <!-- L-73 --> In software delivery, a *digital twin*{.def} is a pre-production simulation mimicking dependencies, clocks, or load to score candidate behavior before release. <!-- L-73 --> Running a retry-backoff patch over a fake clock catches synchronized retry storms in seconds instead of waiting for production load. <!-- illustrative --> <!-- index: digital twin -->

### What a Twin Cannot Show {#sec-11-8-2}

A twin tests strictly the failure modes its builders modeled, placing simulation at rung four beneath live production observation. <!-- spine --> On W-17, a clock twin catches the suppressed revised-deadline warning cleanly without knowing whether an external partner link will stall until 06:07 America/New_York. <!-- spine illustrative --> Reserve twins for high-blast-radius contracts, calibrate them against recorded traffic headers, and add a new scenario after every escaped outage.

> **Engine Room.** Field Reference: Split Static Auditing and Offline Fault-Seeded Gates (Jankurai 0.9.0 and Admiralty 0.1.0, test suite, December 2026) [@jankurai-mission; @admiralty-harness; @admiralty-seeded-benchmark-test]. <!-- R-JK-01 R-JK-11 R-AD-01 -->
>
> **What it is.** Independent checks uses a two-layer verification pattern pairing a static conformance auditor (closed five-value witness and hard caps) with an isolated verification harness exercising offline seeded faults (`F1`–`F8`) over real Git worktrees and SQLite. <!-- R-JK-02 R-JK-03 R-AD-04 R-AD-05 -->
>
> **Wins.** Separates posture score from binary merge witness, rejects scope violations and tree-mutating checks offline, and checks workplan structure before spending worker tokens [@jankurai-mission; @admiralty-seeded-benchmark-test]. <!-- R-JK-03 R-AD-05 -->
>
> **Gaps.** Open Edge: static auditing never executes running apps, reference governance remains pre-1.0, and live-provider comparative runs remain open outside offline tests [@jankurai-jep-0001; @admiralty-release-status]. <!-- R-JK-11 R-JK-12 R-AD-05 R-AD-22 -->
>
> **Blocker.** Independent behavioral acceptance across live fleet cohorts remains open ahead of unattended release promotion. <!-- B-01 -->
>
> **How it closes.** Publish held-back live replay agreement rates under E-1, block progression on any editable oracle or false accept, transfer standard stewardship neutrally, and retain the revision used for fault injection. <!-- B-01 E-1 --> <!-- index: Engine Room; Jankurai; Admiralty; B-01 -->
