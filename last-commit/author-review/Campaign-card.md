# Campaign card · Which data would you train on?

**Record selected for the author’s December 11, 2026 review.** Chapter 16 uses the book team’s corrected E-8 pilot. The [result table and replay instructions](../records/release-candidate/e08/README.md) and the [machine-readable record](../records/release-candidate/e08/corrected.json) are available in this repository. The record identifies the inputs, software versions, observation counts and paired scores.

**Decision.** Suppose you have a strict storage budget. Does the generated dataset help the evaluator more than the real rows you could store in the same number of bytes? Now suppose you can keep all the real rows. Would you make the same choice?

**What changed the answer.** The first comparison charged for rounded, compressed rows but trained on the original unrounded values. The corrected run trained on the rows recovered from the exact bytes charged. Across six regimes with two evaluators each, the fourfold synthetic arm improved the mean macro-F1 score against the byte-limited control. Against all of the real training rows, the same generator lost nine paired macro-F1 comparisons, won two and tied one. A team that can keep the full data has a different decision to make.

**What remains open.** The selected regimes and the two evaluators define the scope of this pilot. An independent sealed confirmation is still outstanding. The repository is the custodian of this published score record. The author’s response did not name a permission contact for underlying third-party material. The proposed card uses the book’s result and links to the record.
