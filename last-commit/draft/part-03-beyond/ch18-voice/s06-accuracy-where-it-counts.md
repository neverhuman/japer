## Accuracy Where It Counts {#sec-18-6}

Aggregate word error rate hides the costliest mistakes in voice engineering control: flipping one identifier or negation redirects execution while harmless filler slips change nothing. <!-- index: domain adaptation -->

### Names, Numbers, Commands {#sec-18-6-1}

Standard transcription benchmarks score every token equally, penalizing a dropped article the same as swapping "staging" for "scaling" or flipping a cluster digit. <!-- illustrative --> Human readers repair subtitle blips silently. An automated dispatcher forwards whatever clears the parser verbatim, so negations, release tags, environment labels, digits, and action verbs need weighted evaluation slices instead of vanishing inside an overall average.

### Adapting to a Domain {#sec-18-6-2}

Steer recognizers toward local engineering vocabulary with custom lexicons, pronunciation hints, contextual phrase biasing, and grammar-constrained command slots. Declarative tables ship far faster than retraining acoustic weights when services rename. Pair every biasing pass with a general-speech regression suite so heavily weighted operational commands don't trigger false positives during ordinary dialogue.

> **Failure File.** On November 30, 2026, speech-gated sleep cut idle CPU draw yet increased dense-speech energy across 5 of 5 paired runs (+5.85%, 23.4 ms p95 wake lag) and fell silent on 5 of 10 bursts in a ten-burst playback test under investigation [@jsr-v5-release]. <!-- R-VX-04 --> Meanwhile, live accuracy stayed inconclusive against its streaming baseline (+0.09 [-0.12, +0.30] pp) [@jsr-readme]. <!-- R-VX-02 --> Shipping all three duty cycles, the inconclusive interval, and the silent-burst bug beside the headline kept the team from trusting an incomplete sleep optimization. <!-- R-VX-02 R-VX-04 --> <!-- index: Failure File -->
