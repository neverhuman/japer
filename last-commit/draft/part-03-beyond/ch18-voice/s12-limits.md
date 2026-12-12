## Limits {#sec-18-12}

Dependable voice interfaces state where speech degrades and yield to text, because room acoustics, speaker diversity, and unrun hardware loops limit demos. <!-- index: acoustic limits -->

### Rooms, Accents, Overlapping Speech {#sec-18-12-1}

Reverberant rooms smear consonants, far-field mics capture fan noise and crosstalk, and accented or jargon-heavy engineering speech draws higher error rates than quiet read English. Headsets, directional arrays, push-to-talk switches, and screen confirmation narrow those hazards without removing ambient risk.

### What Has Not Been Measured End to End {#sec-18-12-2}

Strong component numbers do not certify a room-level voice loop. ISR's benchmarks feed synthetic PCM onset and simulated echo rather than live speaker-to-microphone audio [@isr-bench-e2e] [@isr-bench-interrupt]. <!-- R-VX-08 --> XSR lacks a human listening panel, and JSR's read-English live benchmark sits at single-core register scope [@xsr-readme] [@jsr-readme]. <!-- R-VX-02 R-VX-06 --> A verified companion harness (`experiments/e06_voice_bench/`, 26/26 unit tests passing) enforces power-boundary and split six-lane barge-in gates on synthetic fixtures, while live hardware metering (E-6a) and acoustic loopback testing (E-6b) stay open pending edge instrumentation. <!-- E-6 --> Table 18-2 separates component records from open end-to-end gates. <!-- R-VX-12 --> <!-- index: E-6 -->

Table: Table 18-2. Voice system evidence boundaries separated by claim class.

| Component or gate | Class | Recorded anchor | Open boundary |
| ------------ | ---------------- | ---------------------------- | ---------------------------- |
| Hardware ASR floor (JSR) | Project-reported | 57% CPU-reg energy at 2.2× Zipformer INT8 (1/12), +0.09 pp inconclusive | Single core, read English, sleep-gate 5/10 burst bug |
| Streaming onset (XSR) | Project-reported | 82.9 ms M4, 87.0 ms Zen 2 TTFA | No blinded human listening panel |
| Barge-in runtime (ISR) | Project-reported | Six-lane hash log, 32 ms simulated echo | Synthetic PCM, zero live mic capture |
| End-to-end voice (E-6) | Open gate | 26/26 harness unit tests passing | Whole-device power meter and acoustic loopback |

### When Not to Use Voice {#sec-18-12-3}

Voice wins when hands or eyes are busy and loses when privacy, noise, or dense two-dimensional data dominate. Keep a keyboard ready for shared offices, multi-file diffs, schemas, wide tables, secrets, and bulk irreversible actions. Speaking a credential aloud invites eavesdroppers, and stepping through a schema by ear wastes minutes one glance settles.
