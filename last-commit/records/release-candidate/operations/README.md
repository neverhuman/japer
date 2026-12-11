# Repository structure and integration policy replays

Both replays use protocol registration `e3902a8` and the study inputs, scoring code and historical outcomes from `877f5c9`. Run these commands from the book directory. They create a fresh child below the lane's build directory on each invocation. The scanner needs read access to the 60 public Git revisions.

```sh
python3 tools/release_operations_test.py
python3 tools/release_operations.py gap09 --workers 6
python3 tools/release_operations.py e10
```

## GAP-09

At the 60 recorded Git commits, 43 repositories scored at least 8 of 10 on the registered static checks. The proportion was 71.7%, with a Wilson 95% interval of 59.2% to 81.5%. The replay fetched every SHA directly, verified each checked-out HEAD, and reproduced all 600 check outcomes. The binaries and test suites of the public projects were never executed. Each language contributed 10 projects.

| Language | Scored at least 8 | Wilson 95% interval |
| --- | ---: | ---: |
| C++ | 9/10 | 59.6–98.2% |
| Go | 6/10 | 31.3–83.2% |
| Java | 8/10 | 49.0–94.3% |
| Python | 9/10 | 59.6–98.2% |
| Rust | 3/10 | 10.8–60.3% |
| TypeScript | 8/10 | 49.0–94.3% |

These checks count observable properties. A root build manifest can satisfy the single-command check. Its presence alone cannot establish that a build succeeds. The documentation check accepts a contributing guide, and the static language rule awards the type-discipline point to all four named compiled-language strata. The binary scores describe this selected set of libraries and tools. The interval does not correct for selection or establish the rate across public repositories.

The registration from December 11 at 19:39 UTC identifies the design and six strata. The board entry at 20:38 UTC announced the scan. Neither supplies the 60 individual names. The first Git entry for the roster is `989bede` at 20:49 UTC, which also records the completed results. The historical summary gives 20:46 UTC as completion. An independent dated list preceding the scan remains outstanding. [Per-repository commits, checks and interval calculations](gap09.json)

## E-10

One seeded stream submitted 120 changes against 40 local Git modules over eight simulated hours. Each strategy ran real Git operations and deterministic tests. The event clock assigned each gate four simulated minutes. The speculative strategy allowed four concurrent candidates. The endpoint in the table is the elapsed simulated time between submission and final merge or rejection for all 120 entries, including submissions rejected before a gate.

| Strategy | Merged/submitted | Conflict / failing test | Gates / wasted | Median elapsed minutes | p95 elapsed minutes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Incumbent rebase | 108/120 | 6 / 6 | 375 / 261 | 10.64 | 19.62 |
| Serial queue | 108/120 | 6 / 6 | 114 / 0 | 13.51 | 27.06 |
| Speculative queue | 108/120 | 6 / 6 | 120 / 6 | 4.00 | 4.01 |

On this stream, speculative minus incumbent mean elapsed time was −6.93 minutes (paired bootstrap 95% interval −7.93 to −5.97). Serial minus incumbent was +3.84 (+3.11 to +4.71). These intervals resample the same 120 submissions in paired arms with 5,000 draws. Submissions affected one another through the shared queue. Generalization across workload days requires new independent streams.

The historical queue-wait field combines different events across strategies. It cannot establish time spent waiting to start the first gate. The comparison above uses the common elapsed-time endpoint. The registered queue-wait crossover, matched platform day and human-review outcomes remain open. No financial or energy costs were metered. [Submission-level endpoint audit](e10.json)
