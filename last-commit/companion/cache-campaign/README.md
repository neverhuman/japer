# The cache decision

Run `python3 replay.py` from this directory. It uses only the Python standard library. Each row gives the policy, number of priority keys, development misses and held-out misses. Lower is better.

| Campaign field | Record |
| --- | --- |
| Question | Can selective recency updates reduce backend reads on a cache with 16 slots? |
| Candidate | On a cache hit, move a key to the back of the eviction queue only if the key belongs to the chosen set. |
| Search and budget | Rank keys by development frequency. Try six prefix sizes. Break ties by smaller set. |
| Controls | Repeat with a seeded random ordering and the same six sizes. Also score FIFO and ordinary LRU. |
| Data boundary | Two synthetic 2,000-request streams. The hot-key probability falls from 0.8 in development to 0.4 on the held-out stream. |
| Judge | Each cache miss counts as one backend read. All arms see the same trace, start empty and hold the same number of entries. |
| Result | On held-out traffic the frequency arm recorded 1,390 misses, random 1,437, FIFO 1,457 and LRU 1,404. |
| Cost and limits | The development sweep ignores CPU, metadata, freshness, parallel requests and real traffic. The published held-out trace is visible to anyone extending the exercise. |
| Disposition | Keep the existing production policy. Freeze a new candidate and test it on a fresh representative workload with correctness and operating costs before promotion. |
