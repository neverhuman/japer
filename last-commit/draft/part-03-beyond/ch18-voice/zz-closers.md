## Where the Human Stays {#sec-18-human}

A person states the intent, confirms the read-back, interrupts mid-reply when scope shifts, and approves irreversible side effects or deployment activation. <!-- spine -->

## Open Problems {#sec-18-open}

GAP-18 names the chapter's open problem for the reference speech stack: End-to-end voice measurement: whole-device power, acoustic turn-taking, interruption, and action correctness. <!-- GAP-18 --> Experiment E-6 closes blockers B-11 and B-12 once run [EXPERIMENT NOT RUN]. <!-- E-6 B-11 B-12 --> A separate blinded listening panel for XSR intelligibility also stays open. <!-- GAP-18 --> <!-- index: GAP-18; B-11; B-12 -->

## Half-Life {#sec-18-halflife}

**Durable.** Latency and power budgets, explicit measurement boundaries, interruption handling with read-back, the same verification gate, and a causal record. **Perishable.** Every component timing, energy figure, comparator, and architecture choice.

## Conclusion {#sec-18-conclusion}

The opening showed a runtime logging emitted words alongside buffered text discarded at barge-in. <!-- R-VX-07 --> That discipline anchors your whole voice loop. When you treat speech as a real-time system, you overlap streaming recognition, endpointing, shallow reasoning, and streaming synthesis while keeping a cascaded text seam wherever tools need deterministic inspection. Budget latency at median and tail from acoustic onset to speaker output, meter whole-device energy across silence, sparse, and dense speech instead of stopping at CPU registers, and balance compute against weight fetch on single-stream hardware. Pair spoken read-back with typed contracts and the independent gate, then join all six hash-chained lanes directly to your deployed release digest so every dispatched action stays reconstructable. Yet an auditable voice loop cannot verify who shares the room or constrain ambient host credentials on its own. Intent can now enter by voice. Part IV asks how to secure, own, and staff what has been built. <!-- spine -->

## Additional Resources {#sec-18-resources}

- JSR README [@jsr-readme]: paired single-core CPU-register benchmarks, inconclusive accuracy interval, and final-pass tradeoff [A-18].
- ISR README [@isr-readme]: full-duplex floor control and six-lane causal record architecture.
- ITU-T Recommendation G.114 [@itu2003-g114]: one-way telecommunication transmission delay planning bands.
- Dean and Barroso [@dean2013]: why interactive services manage tail latency beyond the median.
- Williams, Waterman, and Patterson [@williams2009]: the Roofline model of compute and memory bandwidth.
- Clark and Brennan [@clark1991]: medium-dependent constraints and costs of conversational grounding.
- Carlini and coauthors [@carlini2016]: foundational demonstration of hidden acoustic command injection.
