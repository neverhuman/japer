---
id: R-VX-07
name: ISR
claim_class: Project-reported
chapters: [18]
source: `tips/07-evidence-ledger.md`, copied into `docs/05-evidence-ledger.md`, final edition 10 December 2026. The trees were not re-read for this card. R-VX-07 and R-VX-08.
---

# ISR

What the ledger says it is: A full-duplex runtime. Ledger section 9: it records what was heard, known, done, and said in a hash-chained log. End-to-end latency in a room has not been measured.

## Inspected wins

R-VX-07: a hash-chained log with six lanes, consent modes, and an interrupt record that keeps spoken and unspoken text. Local by default.

## Inspected gaps

R-VX-08: the end-to-end figure is a software milestone. Interruption is tested with simulated echo. Room playback is not yet tested. The runtime pins a recognizer and a synthesizer; that pin is not a measured room result. The ledger also records a TypeScript part of this runtime.

## What would close the gap

E-6b (B-12): the Lab's read-only scenario with hardware loopback, overlapping speech, and an interruption after dispatch.

Not established: Acoustic end-to-end latency. That a spoken request has produced a gated change in the forge. That simulated echo is a room.
