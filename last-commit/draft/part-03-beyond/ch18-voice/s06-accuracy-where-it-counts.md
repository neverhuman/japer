## Accuracy Where It Counts {#sec-18-6}

Aggregate word error rate hides the highest-cost errors in agent voice control, because one altered identifier redirects live execution while harmless filler slips change nothing at all. <!-- index: domain adaptation -->

### Names, Numbers, Commands {#sec-18-6-1}

Standard transcription benchmarks score every spoken token equally. Dropping a minor article triggers the exact same penalty as swapping "staging" for "scaling" or flipping one digit inside a regional cluster identifier. <!-- illustrative --> Podcast captions absorb minor blips smoothly because a human reader silently repairs an odd syllable from surrounding context. An automated tool dispatcher shows zero leniency and forwards whatever token clears the parser verbatim. Negations, release tags, account suffixes, environment labels, digits, and action verbs deserve dedicated weighted slices in your evaluation metrics instead of vanishing beneath a flattering corpus average.

### Adapting to a Domain {#sec-18-6-2}

You steer recognizers toward local engineering vocabulary using custom lexicons, explicit pronunciation hints, contextual phrase biasing, and grammar-constrained decoding across bounded command slots. Updating declarative tables ships far faster than retraining acoustic weights whenever a team deploys or renames an internal service. Biasing brings an unmistakable counterweight, though. Weight rare operational commands too heavily and false positives spike, warping ordinary conversational words into risky triggers whenever syllables loosely overlap. Pair every domain-biasing pass with a general-speech regression suite so crisp technical jargon never corrupts plain everyday phrasing during extended dialogue.

> **Failure File.** On November 30, 2026, JSR speech-gated sleep on Apple M4 Max (5/5 pairs each across three duty cycles) cut median process CPU energy by 60.0% in silence and 31.9% in sparse speech, yet added 5.85% in dense speech with 23.4 ms p95 wake lag, labeled "descriptive 5-pair medians, no whole-machine or statistical-significance claim" [@jsr-v5-release]. <!-- R-VX-04 --> A ten-burst playback test fell silent on 5 of 10 bursts (bursts 6 to 10) under investigation [@jsr-v5-release]. <!-- R-VX-04 --> Live accuracy vs. Zipformer INT8 read "+0.09 [-0.12, +0.30] pp, inconclusive" [@jsr-readme]. <!-- R-VX-02 --> Cost: dense-speech energy rose and parity stayed open. All three cycles, the interval, and the playback note shipped beside the headline. <!-- R-VX-02 R-VX-04 --> <!-- index: Failure File -->
