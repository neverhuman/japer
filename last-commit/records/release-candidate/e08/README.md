# E-8 corrected matched-byte control

The original runner selected rows against a compressed, rounded CSV budget, then gave its evaluator the unrounded array. This replay decompresses the exact payload and trains both registered evaluators on the decoded features and labels. All six original splits, selected-index digests, byte charges and twelve old control scores reproduced before rescoring. The full-real and compiled scores come from the archived run at `6d0be5a`. The frozen registration is `e3902a8`. No financial cost was metered.

The table gives the mean paired difference in score units and the 95% percentile interval from 5,000 bootstrap draws (seed 20261211). Each draw samples six regimes with replacement, keeping both evaluator results together. A regime contributes the mean of its two paired differences. The six chosen regimes limit interpretation of that interval.

| Synthetic rows relative to original training count | Comparator | ROC-AUC difference [95% interval] | Macro-F1 difference [95% interval] | Macro-F1 losses / ties / wins in 12 pairs |
|---|---|---|---|---|
| 1× | Decoded matched rows | +0.022391 [+0.006120, +0.041180] | +0.044583 [+0.007117, +0.109058] | 1 / 1 / 10 |
| 4× | Decoded matched rows | +0.023876 [+0.009371, +0.040666] | +0.049968 [+0.008623, +0.121490] | 2 / 1 / 9 |
| 1× | Full real training split | −0.002326 [−0.009376, +0.003681] | −0.012757 [−0.020646, −0.006781] | 10 / 0 / 2 |
| 4× | Full real training split | −0.000841 [−0.002992, +0.001242] | −0.007372 [−0.015248, +0.002183] | 9 / 1 / 2 |

The compressed generator improved average utility over the byte-limited rows on this open pilot. Full training rows yielded higher average macro-F1 for both synthetic sample counts. An independent sealed confirmation panel remains open. The original per-regime nearest-neighbor diagnostics apply to the original compiled arms.

Run from the book's directory in the repository containing the pinned inputs. The receipt records library versions, split digests, observation counts, exact charged payload digests and all scores.

```sh
python3 tools/release_e08.py --output build/e08-corrected.json
cmp build/e08-corrected.json records/release-candidate/e08/corrected.json
```
