## Speech Recognition on a Power Budget {#sec-18-5}

Always-listening speech interfaces must stay within real thermal and battery bounds, which starts by stating the exact measurement boundary behind any efficiency claim. <!-- spine --> <!-- index: T-08; Thesis -->

> **Thesis.** I believe speech recognition can run at half the power, and a real-time loop of recognition, reasoning and speech can carry intent. <!-- T-08 -->
>
> **Evidence today.** On one desktop core in live mode, JSR reports 57% of Zipformer INT8's CPU-register energy (1 of 12 timed CPU baselines) at 2.2× throughput with inconclusive accuracy and a costlier final pass [@jsr-readme]. <!-- R-VX-01 R-VX-02 R-VX-03 --> Synthesis onset and runtime logs remain component-level or synthetic [@xsr-readme] [@isr-bench-e2e]. <!-- R-VX-06 R-VX-08 -->
>
> **Test.** Paired whole-device power metering and an acoustic loopback waterfall covering barge-in and tool dispatch under E-6. <!-- E-6 -->

### Why Power Is a Product Requirement {#sec-18-5-1}

Energy separates a desk demo from a cockpit you can wear or keep running all day. Continuous decoding drains laptops and headsets early and spins cooling fans straight into the microphone capsule.

### Measuring Honestly: Device Boundary, Mode, Comparator, Duty Cycle {#sec-18-5-2}

Efficiency claims mislead when they shrink the metering box. <!-- index: power measurement boundary --> Figure 18-3 nests four boundaries from CPU core registers out to whole-device battery or wall power, which adds memory, idle floors, microphones, and radios. Hold device, thermal state, pass mode, comparator, and speech duty cycle fixed across paired tests.

![Figure 18-3. Four nested power measurement boundaries from CPU core registers to whole-device meter readings, with four comparison controls.](../figures/ch18/fig-18-3-power-boundary.svg){#fig-18-3 alt="Four nested rectangles representing widening power measurement scopes from inside to outside. The innermost solid filled box is CPU core energy registers, representing core-register scope. Surrounding it is a light tinted box for process CPU energy. Surrounding that is a dashed white box for the full SoC package including DRAM controller, caches, DSP, NPU, and idle floor. The outermost double-bordered box is whole device at battery or wall meter, including microphone ADC, amplifier, radio, and thermal losses, representing experiment E-6a scope. A four-cell strip along the bottom lists device and thermal state, live versus final mode, named comparator, and speech duty cycle."}

### Where the Power Goes: The Two Walls, Compute and Weight Fetch {#sec-18-5-3}

Batched GPU transcription amortizes weight reads across queued clips, whereas single-stream live audio reloads weights on every frame. Following Williams, Waterman, and Patterson's Roofline intuition, live decoding hits two ceilings: compute throughput and weight-fetch bandwidth [@williams2009]. Figure 18-4 shows why cutting only one wall stalls gains when both bind. <!-- index: two walls -->

![Figure 18-4. Illustrative two-wall balance plotting compute and memory-fetch ceilings beside normalized step times.](../figures/ch18/fig-18-4-two-walls-balance.svg){#fig-18-4 alt="Two side-by-side panels illustrating compute and weight-fetch ceilings. The left panel plots conceptual arithmetic intensity horizontally against attainable step rate vertically, where a sloped dashed weight-fetch bandwidth ceiling meets a flat solid compute ceiling at a highlighted knee labeled balance point where both walls bind. The right panel shows four zero-based horizontal bar pairs comparing solid compute bars and hatched weight-fetch bars in normalized illustrative units: at the balanced baseline both equal 1.0, halving compute alone leaves weight fetch at 1.0, halving weight fetch alone leaves compute at 1.0, and cutting both lowers both bars to 0.5."}

### Design Choices That Cut It {#sec-18-5-4}

Quantization trims weight-fetch traffic and integer compute together, short chunks bound lag, and *speech-gated sleep*{.def} parks decoding whenever a lightweight detector sees silence. <!-- index: speech-gated sleep -->

> **Run the Numbers.** Start from an illustrative 24-hour always-on floor of 12.00 Wh/day process CPU energy (0.50 J/audio-s). <!-- illustrative --> Across 5 of 5 paired runs per duty cycle on laptop silicon, speech-gated sleep shifts that floor to 4.80 Wh/day in silence (-60.0%), 8.17 Wh/day in sparse speech (-31.9%), and 12.70 Wh/day in dense speech (+5.85%), excluding DRAM, mic, and radio [@jsr-v5-release]. <!-- R-VX-04 illustrative --> <!-- index: Run the Numbers -->

### A Result, with Its Boundaries {#sec-18-5-5}

Treat hardware efficiency as a compact floor anchor rather than the main software story. On one pinned desktop core (160 ms chunks), JSR live mode ran at 2.2× the throughput of Zipformer INT8 (1 of 12 public CPU baselines) using 57% of its core-register energy, while live accuracy stayed inconclusive (+0.09 [-0.12, +0.30] pp) and the final pass spent more energy than the comparator [@jsr-readme] [@yao2024-zipformer]. <!-- R-VX-01 R-VX-02 R-VX-03 --> On laptop silicon, Figure 18-5 summarizes how speech-gated sleep cuts idle CPU energy while costing slightly more during nonstop speech [@jsr-v5-release]. <!-- R-VX-04 --> Whole-device metering remains open under E-6. <!-- E-6 -->

![Figure 18-5. Project-reported median process CPU energy change across three speech duty cycles on one laptop chip, November 30, 2026, five pairs per condition.](../figures/ch18/fig-18-5-energy-duty-cycle.svg){#fig-18-5 alt="A diverging horizontal bar chart anchored at zero percent showing median process CPU energy change relative to always-on mode across three speech duty cycles. Silence extends left to minus 60.0 percent in solid teal. Sparse speech extends left to minus 31.9 percent in solid dark gray. Dense continuous speech extends right to plus 5.85 percent in a diagonally hatched white bar labeled costs more. A footer notes Apple M4 Max app process CPU energy, n equals 5 counterbalanced pairs per condition, descriptive medians without statistical significance or whole-device claims, and 23.4 ms p95 added wake latency."}

> **Engine Room.** **Field reference:** Local-first full-duplex voice runtime with a six-lane causal log and policy gate (JSR, XSR, and ISR stack, read December 2026) [@isr-readme]. <!-- R-VX-01 R-VX-06 R-VX-07 --> **What it is.** A Rust streaming recognizer (JSR), an INT8 synthesizer (XSR), and a full-duplex runtime (ISR) binding both to an MCP policy gate [@isr-readme]. <!-- R-VX-05 R-VX-06 R-VX-07 --> **Wins.** JSR stays bit-exact across 18 cross-ISA runs, XSR hits sub-90 ms onset, and ISR logs spoken versus unspoken turns across six hash-chained lanes [@jsr-readme] [@xsr-readme] [@isr-readme]. <!-- R-VX-05 R-VX-06 R-VX-07 --> **Gaps.** Open Edge: energy stays at single-core register scope, live mode shipped by owner override on read English, and ISR tests use synthetic PCM echo instead of room mics [@jsr-readme] [@isr-bench-e2e]. <!-- R-VX-01 R-VX-08 R-VX-11 --> **Blocker.** Whole-device metering, acoustic loopback capture, and a human listening panel stay open. <!-- B-11 B-12 GAP-18 --> **How it closes.** Running E-6a, E-6b, and a blinded listener panel closes the gate. <!-- E-6 GAP-18 --> <!-- index: Engine Room -->
