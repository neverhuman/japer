# Original submissions and retrospective scoring

The public E-1 task suite at `bd78404` contains thirty Python tasks across five classes. Agy ran one small-tier call and one mid-tier call on every task. The first evaluator had 26 collection failures and four syntax failures on the first attempts. It also reported collection failures for all thirty second attempts. This caused sixteen unnecessary escalations. The archived candidates support a retrospective analysis of routing. The decisions the live router made differ from those the corrected scorer would have made.

Independent scoring with the frozen suite confirmed the owner’s corrected measurements at `e3c6ff8`. The small tier accepted 16/30 (53.3%, Wilson 95% interval 36.1%–69.8%). All fourteen first-attempt failures passed on their already-created second artifacts. Those workers had received failure messages from the original scorer. The corrected cohort's 30/30 final acceptance has a Wilson interval of 88.6%–100%. Production survival still requires fourteen calendar days and linked incident evidence.

| Class | First attempts accepted | Second attempts needed under corrected scoring | Accepted on second attempt among those needed |
|---|---:|---:|---:|
| Bug fixes | 4/6 | 2 | 2 |
| Parser edge cases | 5/6 | 1 | 1 |
| Refactors | 3/6 | 3 | 3 |
| Test authoring | 3/6 | 3 | 3 |
| Data transformations | 1/6 | 5 | 5 |

| Invocation set | Calls | Input tokens | Cache-read tokens | Output tokens |
|---|---:|---:|---:|---:|
| All observed calls | 60 | 348,833 | 16,932 | 662,775 |
| First attempts | 30 | 146,106 | 0 | 157,994 |
| Retrospective routing subset | 44 | 235,066 | 0 | 390,699 |

The counts sum the provider's response-event fields. They carry no dollar conversion. The provider reported a small-tier model identity on all first attempts. One distinct provider identifier appeared on all second attempts. Its mapping to the requested mid tier could not be independently verified. The receipts keep the hashes of the identifiers. Instructions asked workers to use only the visible prompt. One mid-tier worker invoked a shell twice on a task whose first attempt passed. The other 59 workers issued only submission calls. The local run records do not demonstrate enforced filesystem isolation.

## E-3 repository profiles

The evaluator rescored 36 submitted patch maps against `f744cda`. Each arm received the same twelve tasks. All original baseline suites passed. Canonical Python passed the held-out requirements for 12/12 tasks, the competent alternative for 9/12, and the polyglot profile for 9/12. The two contrasts with the canonical arm each give a paired difference of 0.25 (95% interval −0.0411 to +0.5323, exact McNemar p = 0.25). All 36 pass, localization, baseline, held-out and failure-class fields agree with the owner's commit `b891d33`.

| Repository profile | Input tokens | Cache-read tokens | Output tokens |
|---|---:|---:|---:|
| Canonical Python | 148,783 | 0 | 105,622 |
| Competent alternative | 107,350 | 27,945 | 108,341 |
| Python, C and Node | 160,534 | 15,053 | 140,534 |

The worker received each profile's file tree and file contents. Context lengths and observed usage differed across profiles. All thirty-six workers requested the mid tier. Their recorded tool calls consist solely of submissions. Three workers resubmitted after their first structured output failed schema validation. No financial meters or explicit per-cell spend cap appear in the committed run.

## Replay

Both bundles contain the submitted source, candidate SHA-256 and per-call telemetry. No account credential or live model access is needed to run the independent scorer. Use Python with pytest, and install make, a C compiler and Node for the polyglot arm.

```sh
python3 records/release-candidate/routing/score.py build/e1-rescored.jsonl
cmp build/e1-rescored.jsonl records/release-candidate/routing/scored.jsonl
python3 records/release-candidate/routing/score.py --study E3 build/e3-rescored.jsonl
cmp build/e3-rescored.jsonl records/release-candidate/routing/e03-scored.jsonl
```

`read_submissions.py` can reconstruct either bundle from the owner's original study log and agent-run directory. It selects the provider-accepted final submission, sums usage across response events and retains the names of other tools invoked. It excludes the prompts and discussion. The scorer exports the suite from Git into fresh lane-local scratch and verifies each artifact digest before evaluation.

## Concurrent runs

At 21:14 UTC on 11 December 2026 the owner's active checkout contained 15 E-2 result rows out of 60 and 12 E-7 result rows out of 48. Early E-2 rows reported zero tests. The driver read `tests_run` and `error_type` while the evaluator returns `tests_total` and `error`. The owner should rescore the original artifacts and retain the actual integrated test counts before making a parent-order comparison. E-7's commitment log continued to grow. Its human comparator remains open. These partial records are excluded from the two replay bundles above.
