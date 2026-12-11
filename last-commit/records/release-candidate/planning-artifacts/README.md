# E-2 planning and E-7 artifact checkpoint

The evaluator reconstructed submitted artifacts from acknowledged provider responses. It exported Agy's frozen sources at `877f5c9` into fresh lane-local scratch, executed the E-2 integrated parent tests against each submitted patch plus starter, and evaluated each committed E-7 artifact on held-out instances.

## E-2 integrated parents

The first controller ran from 21:01 to 21:31 UTC on 11 December 2026. It produced six complete parents across five arms before a canceled idle subscription. Its 42 role submissions, independent scores and partial summary remain in `first-attempt/`. The first driver expected different evaluator field names and initially reported zero tests. The second owner controller started at 21:35 UTC. Its 84 distinct provider sessions finished by 21:43 UTC and shared no session IDs with the first. It ran all twelve orders from the beginning. Its records were committed at `252de9ee086d855ff3bce97177b3f46f375f6011`. The following results use that complete second cohort.

Each of 60 workers submitted a nonempty file map and each of 24 planners submitted a plan. The scorer replayed the files under their original names. All 60 integrated pass/fail decisions, 60 test counts and 60 counts of passing tests matched the committed owner results. The independent scorer separates seven pytest collection errors from failed assertions. Every plan passed static lint. No planner or worker reported a blocking question, and no session recorded additional tool calls through its submission.

| Planner and worker | Parent passes | Counted test outcomes | Worker input / cache-read / output tokens |
|---|---:|---:|---|
| Frontier → small | 4/12 | 26 | 122,010 / 0 / 67,172 |
| Frontier → mid | 10/12 | 28 | 121,176 / 0 / 87,525 |
| Small → small | 2/12 | 26 | 101,517 / 6,114 / 65,363 |
| Small → mid | 7/12 | 27 | 91,917 / 0 / 135,609 |
| Single mid tier | 9/12 | 28 | 76,227 / 0 / 141,539 |

One frontier plan and one small-tier plan were generated per parent. Each supplied two worker arms. The twelve frontier plans consumed 79,057 input and 281,005 output tokens, and the twelve small-tier plans consumed 79,250 input and 15,107 output tokens. Both reported zero cache-read tokens. Usage ends at the accepted submission. Total resource budgets differed and no financial meter was available. The frontier-plan/mid-worker arm exceeded the single mid-tier arm by one integrated order, a paired difference of 0.083 (95% interval −0.158 to 0.326, exact McNemar p=1). Physical builder isolation remains unverified.

A post-hoc parser diagnostic appended the omitted `.py` suffix when a bare key matched an expected starter filename. This altered 8 frontier-plan/small-worker submissions, 10 small-plan/small-worker submissions and 2 small-plan/mid-worker submissions. The resulting five parent pass counts in table order were 10, 10, 7, 7 and 9. Strict scores above use the original names.

## E-7 artifact identity and sequence

The owner closed the final evaluation at 21:43:57 UTC on 11 December 2026. The frozen ledger is byte-identical to the original at `ea5f0867a3de2c4edbf1b1d4c190c534bd5bdb0b`. All 48 evaluations had a strictly earlier matching commitment. The evaluator matched the family, arm, split, commit ID, byte count and SHA-256 to the exact catalog recipe or submitted program. It reproduced every selection from the 120 archived candidates. Independent held-out scoring matched all 384 recorded fields. The 72 generating sessions recorded no additional tool calls through their accepted submissions.

| Arm | Delivered | Novel | Utility passed | All three | Wilson 95% interval for joint rate |
|---|---:|---:|---:|---:|---:|
| Catalog retrieval | 12/12 | 0/12 | 0/12 | 0/12 | 0.000–0.242 |
| Single emission (frontier) | 12/12 | 12/12 | 12/12 | 12/12 | 0.758–1.000 |
| Best of four (mid tier) | 12/12 | 12/12 | 12/12 | 12/12 | 0.758–1.000 |
| Four-turn refinement (mid tier) | 12/12 | 12/12 | 11/12 | 11/12 | 0.646–0.985 |

The iterative E7-10 candidate reduced held-out cost by 9.25%, below the 10% utility threshold. Single emission exceeded catalog retrieval by 1.00 in joint pass rate (paired 95% interval 0.657–1.000). Its difference from refinement was 0.083 (−0.169 to 0.354). Since both the tier and the generation strategy changed, neither effect can be isolated. The owner records the arm assignments at `097c27f`. The summary records paired intervals and exact McNemar values for every arm comparison.

The best-of-four screen attempted to call a missing novelty helper. Its exception handler assigned a constant diversity score to valid candidates. It then preferred a syntactically valid submission with the expected entry point and the longest source among tied candidates. This limits interpretation of the selector. A post-hoc sensitivity check ranked the same 48 submissions by syntactic validity, actual minimum normalized AST distance to the pinned catalog, then source length. A separate process froze all twelve winning SHA-256 digests before scoring those choices. Two selections changed and all twelve passed the joint bar. The original comparison had already opened the held-out cases. The iterative driver returned training-split validity, candidate score, baseline and relative margin as feedback. Independent generation, verification of builder filesystem isolation and the human comparison remain open.

## Replay

```sh
dir=records/release-candidate/planning-artifacts
python3 "$dir/replay.py" E2 build/e2-reviewed.jsonl
cmp build/e2-reviewed.jsonl "$dir/e02-scored.jsonl"
python3 "$dir/replay.py" E2 build/e2-first-attempt.jsonl --planning-bundle "$dir/first-attempt/planning.jsonl.gz"
cmp build/e2-first-attempt.jsonl "$dir/first-attempt/e02-scored.jsonl"
python3 "$dir/replay.py" E2 build/e2-suffix-diagnostic.jsonl --normalize-suffix
cmp build/e2-suffix-diagnostic.jsonl "$dir/e02-suffix-diagnostic.jsonl"
python3 "$dir/replay.py" E7 build/e7-reviewed.jsonl
cmp build/e7-reviewed.jsonl "$dir/e07-scored.jsonl"
python3 "$dir/summary.py" build/paired-study-summary.json
cmp build/paired-study-summary.json "$dir/summary.json"
python3 "$dir/repair_best_of_four.py" freeze build/repaired-e7-selection.json
cmp build/repaired-e7-selection.json "$dir/repaired-selections.json"
python3 "$dir/repair_best_of_four.py" score build/repaired-e7-selection.json --output build/repaired-e7-results.json
cmp build/repaired-e7-results.json "$dir/repaired-results.json"
```

The compressed E-2 bundle contains submitted plans and patches, per-response usage sums and names of other worker tools invoked. The E-7 bundle contains the actual selected programs and all available alternate source submissions. Independent replay checks the static rank of best-of-four candidates and remeasures the train-split margin for the iterative candidates before grading the committed bytes on held-out instances. The separate ledger preserves the owner's original pre/post order. The capture script accepts the project-specific run logs, ledger and frozen catalog source. Both replays run offline.
