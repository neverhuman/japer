## Limits {#sec-18-12}

Dependable voice interfaces state where speech degrades and yield to text, because acoustics, speaker diversity, and unrun benchmarks limit clean demos. <!-- index: acoustic limits -->

### Rooms, Accents, Overlapping Speech {#sec-18-12-1}

Reverberant rooms smear consonants before frames enter the recognizer. Far-field mics collect fan noise, hallway crosstalk, and overlapping voices. Accented or jargon-heavy engineering speech draws higher error rates than quiet read English. Headsets, directional arrays, push-to-talk switches, and screen confirmation reduce those hazards. Ambient noise risk remains.

### What Has Not Been Measured End to End {#sec-18-12-2}

Strong component readings don't certify a room-level loop for this stack. Neither ISR benchmark plays audio through a loudspeaker and microphone [@isr-bench-e2e] [@isr-bench-interrupt]. <!-- R-VX-08 --> XSR lacks a human listening panel [@xsr-readme]. <!-- R-VX-06 --> JSR accuracy panels evaluate read English, while its ten-burst sleep playback witness stays under investigation [@jsr-readme] [@jsr-v5-release]. <!-- R-VX-02 R-VX-04 --> Whole-device metering (E-6a) and acoustic loopback testing (E-6b) await execution [EXPERIMENT NOT RUN] [E-6]. <!-- E-6 --> A tested drop-in benchmark harness (`experiments/e06_voice_bench/`, 26/26 unit tests passing) enforces Joules-versus-Watts, CPU-versus-wall-plug, and split six-lane barge-in gates on synthetic fixtures. <!-- E-6 --> Live hardware runs remain blocked on target edge power-meter instrumentation and loopback capture [EXPERIMENT NOT RUN]. <!-- E-6 --> Table 18-2 separates project-reported claims from unrun December 9, 2026 proposals and open targets [VERIFY]. <!-- R-VX-12 --> <!-- index: E-6 -->

Table: Table 18-2. Evidence status of voice claims in this chapter, separated by claim class.

| Item | Class | Key figure or state | Scope limit | ID |
| ------------ | ---------------- | ---------------------------- | ---------------------------- | -------- |
| JSR live energy | Project-reported | 0.331 J/audio-s, 57%, 2.2× Zipformer INT8 (1/12) | 1 Zen 2 core, CPU regs | R-VX-01, R-VX-03 |
| JSR live accuracy | Project-reported | +0.09 [-0.12, +0.30] pp, inconclusive | Unselected DEV, read English | R-VX-02 |
| JSR final pass | Project-reported | 0.721 vs. 0.593 J/audio-s, -0.93 pp | Higher energy than baseline | R-VX-02 |
| JSR sleep gate | Project-reported | -60.0%, -31.9%, +5.85% (5/5 pairs each) | M4 Max, p95 wake 23.4 ms | R-VX-04 |
| XSR v1.1.0 onset | Project-reported | 82.9 ms M4, 87.0 ms Zen 2 TTFA | No human listening panel | R-VX-06 |
| ISR benchmarks | Project-reported | Software M8, 32 ms 3-tap sim. echo | Synthetic PCM, no mic capture | R-VX-08 |
| Dec 9 proposals | Proposal (unrun) | Zero projected gains printed | Source export, nothing run | R-VX-12 |
| E-6a and E-6b | Not run (target) | Hardware meter and loopback pending | Covers GAP-18 (B-11, B-12) | E-6 |

### When Not to Use Voice {#sec-18-12-3}

Touchscreens falter when hands or eyes are busy. Voice falters when ears, privacy, or dense two-dimensional data dominate. Keep a keyboard ready for shared offices, loud floors, multi-file diffs, schemas, wide tables, secrets, and bulk irreversible actions. Speaking a credential aloud invites eavesdroppers, while stepping through a schema by ear wastes minutes one glance settles.
