## Limits {#sec-18-12}

Dependable voice interfaces state plainly where speech degrades and return control to text, because acoustics, speaker diversity, and unrun benchmarks sit below clean demos. <!-- index: acoustic limits -->

### Rooms, Accents, Overlapping Speech {#sec-18-12-1}

Reverberant hard-walled rooms smear sharp consonant edges before a single audio frame enters the recognizer. Far-field microphones gather cooling fans, hallway crosstalk, and competing speakers talking over one another. Accented, dialectal, and jargon-heavy engineering speech also routinely draw higher error rates than quiet read English. Close-talk headsets, directional arrays, push-to-talk switches, and screen-plus-voice confirmation shrink those hazards without removing ambient noise risk completely.

### What Has Not Been Measured End to End {#sec-18-12-2}

Strong component readings don't certify a room-level loop for this stack. Neither ISR benchmark plays audio through a loudspeaker and microphone [@isr-bench-e2e] [@isr-bench-interrupt]. <!-- R-VX-08 --> XSR lacks a human listening panel [@xsr-readme]. <!-- R-VX-06 --> JSR accuracy panels evaluate read English, while its ten-burst sleep playback witness stays under investigation [@jsr-readme] [@jsr-v5-release]. <!-- R-VX-02 R-VX-04 --> Whole-device metering (E-6a) and acoustic loopback testing (E-6b) await execution [EXPERIMENT NOT RUN] [E-6]. <!-- E-6 --> Table 18-2 separates project-reported measurements from unrun December 9, 2026 proposals and open targets [VERIFY]. <!-- R-VX-12 --> <!-- index: E-6 -->

Table: Table 18-2. Evidence status of voice claims in this chapter, separated by claim class.

| Item | Class | Key figure or state | Scope limit | ID |
| ------------ | ---------------- | ---------------------------- | ---------------------------- | -------- |
| JSR live energy | Project-reported | 57% energy, 2.2× Zipformer INT8 (R8 blocks) | 1 Zen 2 core, CPU regs only | R-VX-01 |
| JSR live accuracy | Project-reported | +0.09 [-0.12, +0.30] pp, inconclusive | Unselected DEV, read English | R-VX-02 |
| JSR final pass | Project-reported | 0.721 vs. 0.593 J/audio-s, -0.93 pp | Higher energy than baseline | R-VX-02 |
| JSR sleep gate | Project-reported | -60.0%, -31.9%, +5.85% (5 pairs each) | M4 Max, p95 wake 23.4 ms | R-VX-04 |
| XSR v1.1.0 onset | Project-reported | 82.9 ms M4, 87.0 ms Zen 2 TTFA | No human listening panel | R-VX-06 |
| ISR benchmarks | Project-reported | Software M8, 32 ms 3-tap sim. echo | Synthetic PCM, no mic capture | R-VX-08 |
| Dec 9 proposals | Proposal (unrun) | Zero projected gains printed | Source export, nothing run | R-VX-12 |
| E-6a and E-6b | Not run (target) | Hardware meter and loopback pending | Covers GAP-18 (B-11, B-12) | E-6 |

### When Not to Use Voice {#sec-18-12-3}

Touchscreen consoles falter whenever hands or eyes are occupied. Voice falters whenever ears, privacy, or dense two-dimensional data dominate the task. Keep a keyboard ready for quiet shared offices, loud industrial floors, multi-file diffs, database schemas, wide tables, spoken credentials, and ambiguous bulk irreversible actions. Speaking a credential aloud turns nearby eavesdroppers into compromise, and stepping through a schema migration by ear spends minutes one visual glance settles.
