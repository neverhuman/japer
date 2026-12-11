# Figure 16-6. Compiled training data at four times the original row count

**Figure ID.** fig-16-6

**Title.** Compiled training data at four times the original row count

**Kind.** Paired interval plot.

**Purpose.** A storage-constrained reader can use the decoded byte-matched comparison. A reader with the full real training split can use the second comparison. Both corrected matched-byte intervals lie above zero. Both full-split intervals include zero.

**One thing to see.** On this pilot the mean differences favor the generator over the byte-matched control. Both full-real intervals span zero.

**Data.** Generator score minus comparator score, in absolute score units. Each point averages two evaluator differences within each of six open pilot regimes and then averages across regimes. The bars are the 95% percentile intervals from 5,000 draws of six regimes with replacement, keeping paired evaluators together. The held-out rows are real. The sealed confirmation panel remains open.

**Elements.** Four horizontal intervals with capped endpoints and square means share a common score axis. The dashed zero line crosses every row. Direct labels distinguish the two metrics and comparators. The chart is 367.2 by 161 points with 9-point minimum type and 1-point minimum stroke. The editable source, outlined SVG and vector PDF come from the pinned theme and E-8 receipt.

**Alt text.** Four paired differences in score show the compiled generator relative to each comparator. Against decoded byte-matched rows, mean ROC-AUC rises 0.024 and macro-F1 rises 0.050. Both intervals lie above zero. Against full real training rows, the respective means are minus 0.001 and minus 0.007, and both intervals include zero. Six regimes were resampled, keeping the two evaluators together.
