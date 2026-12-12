## The Latency Budget {#sec-18-4}

Listeners feel slow tail pauses between speech end and first audible word immediately, even when median server timings look fast. <!-- index: latency budget; tail latency -->

### A Budget per Stage, at the Median and the Tail {#sec-18-4-1}

Budget every voice loop against a sub-500 ms conversational turn target from speech end to first speaker audio, tightening or widening the target to match acoustics and action risk. <!-- illustrative spine --> ITU-T Recommendation G.114 classifies one-way telecom transit of 0 to 150 ms as acceptable for most applications, 150 to 400 ms as acceptable with interactivity planning, and above 400 ms as generally unacceptable except rare multi-hop paths [@itu2003-g114]. One-way transit isn't an end-to-end agent turn: your pipeline adds endpointing, recognition, fast-reflex reasoning, synthesis, and playout buffering (Figure 18-2). Budget both median and p95 per stage [@dean2013]. Dean and Barroso showed how tail delays dominate interactivity when variable stages compose, though voice runs mostly in series rather than parallel fan-out, so never add per-stage p95 quantiles as if they were means [@dean2013].

### Software Timestamps and Acoustic Measurement {#sec-18-4-2}

REST APIs expose most request latency to application clocks. Voice hides extra delay in capture buffers, OS audio mixers, codec frames, speakers, and room air. Internal timestamps isolate per-stage CI regressions, provided you anchor them periodically with hardware acoustic loopback tests crossing a real speaker and microphone. Full acoustic loopback measurement on the reference stack stays open under E-6. <!-- E-6 -->

### Transport {#sec-18-4-3}

Running capture, recognition, reflex reasoning, and synthesis locally cuts out wide-area transit and packet loss. Crossing wireless networks adds codec framing, encryption, round-trip latency, and adaptive jitter buffers that widen whenever packets cluster. Measure transport under realistic packet loss so cellular jitter doesn't masquerade as model lag.
