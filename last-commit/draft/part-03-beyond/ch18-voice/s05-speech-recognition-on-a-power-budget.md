## Speech Recognition on a Power Budget {#sec-18-5}

Running an always-listening recognizer within honest energy and thermal bounds demands stating exact measurement scope beside every published speed claim [DECISION: D-23]. <!-- spine --> <!-- index: T-08; Thesis -->

> **Thesis.** I believe speech recognition can run at half the power, and a real-time loop of recognition, reasoning and speech can carry intent. <!-- T-08 -->
>
> **Evidence today.** Across paired R8 runs on 1 Zen 2 core (160 ms chunks), JSR live mode reports 0.331 J/audio-s and 57% of Zipformer INT8's CPU-register energy (1 of 12 timed CPU baselines) at 2.2× throughput, accuracy inconclusive, with a costlier final pass [@jsr-readme]. <!-- R-VX-01 R-VX-02 R-VX-03 --> Synthesis and runtime figures remain component-side or synthetic [@xsr-readme] [@isr-bench-e2e]. <!-- R-VX-06 R-VX-08 -->
>
> **Test.** Run paired whole-device power checks and an acoustic loopback waterfall covering interruption and actions [EXPERIMENT NOT RUN] [AUTHOR: approve]. <!-- E-6 -->

### Why Power Is a Product Requirement {#sec-18-5-1}

Energy turns a brief demo into gear you can keep running through a full workday. On wireless headsets, phones, and unplugged laptops, continuous live decoding drains batteries hours early. Waste heat degrades recognition too. Spinning cooling fans beside the microphone capsule push steady broadband noise into incoming frames. Servers trade milliwatts for throughput per dollar until wide fleet concurrency packs dense idle audio streams onto serious datacenter power bills.

### Measuring Honestly: Device Boundary, Mode, Comparator, Duty Cycle {#sec-18-5-2}

Efficiency numbers mislead when a report shrinks its measurement box. <!-- index: power measurement boundary --> Figure 18-3 nests four boundaries outward, from idle-subtracted CPU core registers to process CPU energy, full package draw, and whole-device power at a battery or wall meter. Core registers exclude memory controllers, idle floors, microphones, amplifiers, and radios. Joules per audio-second aren't watts without wall time. Hold thermal state, pass mode, comparator, and speech duty cycle fixed across paired runs.

![Figure 18-3. Four nested power measurement boundaries from CPU core registers to whole-device meter readings, with four comparison controls.](../figures/ch18/fig-18-3-power-boundary.svg){#fig-18-3 alt="Four nested rectangles representing widening power measurement scopes from inside to outside. The innermost solid filled box is CPU core energy registers, representing core-register scope. Surrounding it is a light tinted box for process CPU energy. Surrounding that is a dashed white box for the full SoC package including DRAM controller, caches, DSP, NPU, and idle floor. The outermost double-bordered box is whole device at battery or wall meter, including microphone ADC, amplifier, radio, and thermal losses, representing experiment E-6a scope. A four-cell strip along the bottom lists device and thermal state, live versus final mode, named comparator, and speech duty cycle."}

### Where the Power Goes: The Two Walls, Compute and Weight Fetch {#sec-18-5-3}

Offline batched GPU transcription amortizes reading model weights across many queued utterances at once. Single-stream live decoding can't wait to batch, so every incoming audio slice hauls active weights from memory again. Borrowing the Roofline throughput intuition from Williams, Waterman, and Patterson, each streaming step hits two walls, compute throughput and weight-fetch bandwidth [@williams2009]. <!-- L-Ch18-4 --> Roofline models floating-point throughput instead of wall joules directly, yet its balance lesson holds. Figure 18-4 shows why trimming only one wall stalls speed when both bind equally. <!-- index: two walls -->

![Figure 18-4. Illustrative two-wall balance plotting compute and memory-fetch ceilings beside normalized step times.](../figures/ch18/fig-18-4-two-walls-balance.svg){#fig-18-4 alt="Two side-by-side panels illustrating compute and weight-fetch ceilings. The left panel plots conceptual arithmetic intensity horizontally against attainable step rate vertically, where a sloped dashed weight-fetch bandwidth ceiling meets a flat solid compute ceiling at a highlighted knee labeled balance point where both walls bind. The right panel shows four zero-based horizontal bar pairs comparing solid compute bars and hatched weight-fetch bars in normalized illustrative units: at the balanced baseline both equal 1.0, halving compute alone leaves weight fetch at 1.0, halving weight fetch alone leaves compute at 1.0, and cutting both lowers both bars to 0.5."}

### Design Choices That Cut It {#sec-18-5-4}

Lowering single-stream energy takes cutting both walls together and refusing to decode empty air. Weight quantization trims bytes fetched per step while enabling faster integer math. Short chunks cap lag without padding silence. Because speakers leave quiet pauses between commands, *speech-gated sleep*{.def} parks decoding whenever a lightweight detector spots silence. <!-- index: speech-gated sleep --> Cheap features can also gate heavier layers, trading small wake lag during steady talk.

> **Run the Numbers.** Assume an illustrative always-on baseline of 0.50 J/audio-s process CPU energy over 86,400 s (24 h), or 43.20 kJ/day (12.00 Wh/day). <!-- illustrative --> Across 5 of 5 counterbalanced pairs per duty cycle (5 paired runs each), JSR's M4 Max median shifts yield 17.28 kJ/day (4.80 Wh/day) in silence (-60.0%), 29.42 kJ/day (8.17 Wh/day) in sparse speech (-31.9%), and 45.73 kJ/day (12.70 Wh/day) in dense speech (+5.85%) [@jsr-v5-release]. <!-- R-VX-04 illustrative --> Not watts without wall time, excluding DRAM, mic, radio, and speaker. <!-- index: Run the Numbers -->

### A Result, with Its Boundaries {#sec-18-5-5}

In live mode on 1 pinned Zen 2 core processing 160 ms chunks, JSR reports 31.5× real time at 0.331 J/audio-s over paired blocks, delivering 2.2× the throughput of Zipformer INT8 (1 of 12 timed public CPU comparators) at 57% of its core-register energy, excluding wall power [@jsr-readme] [@yao2024-zipformer] [A-02]. <!-- R-VX-01 R-VX-03 --> On unselected data, live accuracy differs by +0.09 [-0.12, +0.30] percentage points, reported inconclusive [@jsr-readme]. <!-- R-VX-02 --> Its final pass scores -0.93 [-1.23, -0.66] points at 14.8× real time and 0.721 J/audio-s, spending more energy than Zipformer INT8's 0.593 J row [@jsr-readme]. <!-- R-VX-02 R-VX-03 --> Whole-device metering under E-6a remains open against the drop-in power validator in section 18.12 [EXPERIMENT NOT RUN] [E-6]. <!-- E-6 --> Figure 18-5 displays all three Apple M4 Max sleep-gate medians side by side [@jsr-v5-release]. <!-- R-VX-04 -->

![Figure 18-5. Project-reported median process CPU energy change across three speech duty cycles on one laptop chip, November 30, 2026, five pairs per condition.](../figures/ch18/fig-18-5-energy-duty-cycle.svg){#fig-18-5 alt="A diverging horizontal bar chart anchored at zero percent showing median process CPU energy change relative to always-on mode across three speech duty cycles. Silence extends left to minus 60.0 percent in solid teal. Sparse speech extends left to minus 31.9 percent in solid dark gray. Dense continuous speech extends right to plus 5.85 percent in a diagonally hatched white bar labeled costs more. A footer notes Apple M4 Max app process CPU energy, n equals 5 counterbalanced pairs per condition, descriptive medians without statistical significance or whole-device claims, and 23.4 ms p95 added wake latency."}

> **Engine Room.** JSR `5b69bf1a9250` (crate 5.2.0, README v4.1.0/v4.2.0, release note v5.0.0), XSR v1.1.0 `491381dfeba2`, and ISR `325a57409e15`, read December 10, 2026 [@jsr-readme]. <!-- R-VX-01 R-VX-04 R-VX-06 R-VX-07 -->
>
> **What it is.** Rust streaming recognizer JSR, INT8 synthesizer XSR, and full-duplex runtime ISR pinning both [@isr-readme]. <!-- R-VX-05 R-VX-06 R-VX-07 -->
>
> **Wins.** JSR is Apache-2.0, bit-exact across 18 cross-ISA runs, with a 12-recognizer CPU table and pinned receipts [@jsr-readme]. <!-- R-VX-03 R-VX-05 --> XSR reports 82.9 ms M4 Max and 87.0 ms Zen 2 "True Audible TTFA" [@xsr-readme]. <!-- R-VX-06 --> ISR adds six-lane hash-chained logs, local defaults, and an MCP policy gate [@isr-readme]. <!-- R-VX-07 -->
>
> **Gaps.** JSR reports single-chip CPU-register energy, read English, inconclusive live accuracy, a costlier final pass, and shipped by "owner decision" at 734 edits against a 722 gate [VERIFY]. <!-- R-VX-01 R-VX-02 R-VX-11 --> XSR lacks a human listening panel [@xsr-readme]. <!-- R-VX-06 --> ISR's two benchmarks feed synthetic PCM onset data and a 32 ms, 3-tap simulated echo without loudspeaker-to-microphone capture [@isr-bench-e2e] [@isr-bench-interrupt]. <!-- R-VX-08 --> Five December 9, 2026 proposals declare "Nothing in this document has been run" and propose 4-bit cached weights, fewer frames, feature gating, and phonetic outputs beside a default-off live phoneme head already in source, with zero projected gains printed [VERIFY]. <!-- R-VX-12 -->
>
> **Blocker.** B-11, B-12, and a synthesizer listening panel. <!-- B-11 B-12 GAP-18 -->
>
> **How it closes.** E-6a, E-6b, and a blinded listener test. <!-- E-6 GAP-18 --> <!-- index: Engine Room -->
