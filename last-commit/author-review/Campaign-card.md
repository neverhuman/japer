# Which data would you train on?

In the E-8 pilot, the same generator looked better or worse depending on what the team could afford to keep. Chapter 16 asks a practical question: if storage is the constraint, how much predictive performance can you retain?

The original comparison charged the real-data arm for rounded, compressed rows but trained its evaluators on full-precision values. The replay trained on the rows recovered from the bytes actually charged. Six tabular regimes were tested with two evaluators each.

| If your alternative is… | Mean macro-F1 difference, generator minus alternative | Wins / ties / losses across 12 paired comparisons |
| --- | ---: | ---: |
| Real rows within the same byte budget | +0.0500 | 9 / 1 / 2 |
| The full real training split | −0.0074 | 2 / 1 / 9 |

Both rows use the same generator setting: four synthetic rows per original training row. The 95% interval for the mean difference runs from +0.0086 to +0.1215 against the byte-limited rows and from −0.0152 to +0.0022 against the full rows. The latter spans zero. Both evaluators share each regime’s data, so the interval keeps their results paired.

If storage is tight, the result gives you a reason to try the generator against what you can actually store. If you can keep the full data, the apparent advantage over compressed rows does not settle your decision. An independent sealed confirmation remains open.

**Record.** The book team’s corrected pilot is dated December 11, 2026. The public data and instructions identify the software, charged payloads, scores and replay command. Permission to reproduce underlying third-party materials remains with the relevant rights holders. [Scored results and replay](../records/release-candidate/e08/README.md) · [Machine-readable receipt](../records/release-candidate/e08/corrected.json)
