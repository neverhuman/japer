## The Latency Budget {#sec-18-4}

Listeners react sharply to slow tail pauses between speech end and first audible word, even when internal server medians look deceptively brisk. <!-- index: latency budget; tail latency -->

### A Budget per Stage, at the Median and the Tail {#sec-18-4-1}

Design every voice path against an illustrative sub-500 ms conversational turn-taking window from speech end to first speaker sound, tightening or widening that target to fit room acoustics and action stakes. <!-- illustrative spine --> For general telecom links, Recommendation ITU-T G.114 classes one-way transit of 0 to 150 ms as acceptable for most applications, 150 to 400 ms as acceptable with interactivity planning, and above 400 ms as generally unacceptable except rare multi-hop satellite paths [@itu2003-g114]. <!-- L-Ch18-2 --> One-way transit isn't a round-trip agent reply. Your loop adds endpointing, recognition, generation, synthesis, and buffering across Figure 18-2. Budget median and p95 latency per stage [@dean2013]. <!-- L-Ch18-3 --> Dean and Barroso showed tail stalls dominate interactivity when variable operations combine [@dean2013]. <!-- L-Ch18-3 --> Note the structural shift. Their headline amplification comes from parallel fan-out, whereas voice runs mostly in series, so never sum per-stage p95 quantiles like means. <!-- L-Ch18-3 -->

### Software Timestamps and Acoustic Measurement {#sec-18-4-2}

A REST endpoint exposes most request delay to application clocks. Voice hides extra time outside memory inside capture buffers, OS mixers, codec frames, converters, speakers, and room air. Internal timestamps still isolate per-stage CI regressions when anchored to periodic hardware loopback tests crossing a real speaker and microphone. An acoustic waterfall for the reference stack awaits execution [A-03]. <!-- E-6 --> The constructed lab station names its core events later. <!-- spine -->

### Transport {#sec-18-4-3}

Running capture, recognition, reasoning, and synthesis on one local machine removes wide-area propagation delay and packet loss completely. Crossing wireless or public networks introduces codec framing, encryption work, round-trip transit latency, and adaptive jitter buffers that automatically widen whenever packets cluster unevenly. During a noisy cellular handoff, an expanding jitter buffer can stall spoken playback even while remote reasoning latency stays steady. Measure transport independently under realistic packet-loss curves so network jitter doesn't disguise itself as model slowness.
