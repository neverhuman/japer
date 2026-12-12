## The Single-Controller Fleet {#sec-10-3}

Concurrent workers stay governable only when one durable controller holds dispatch state, locks owned paths, and separates coding from judging. Peer swarms that let agents chat freely and negotiate file edits amplify coordination noise because nobody arbitrates collisions or halts loops. A *single-controller fleet*{.def} places one authoritative coordinator over work orders, file leases, provider quotas, and stop switches. <!-- index: single-controller fleet; Admiralty -->

Admiralty (`https://github.com/neverhuman/admiralty`) implements a clean four-level hierarchy with one name per role: **Owner -> Admiral -> Commodores -> task workers** [@admiralty-readme; @admiralty-github]. <!-- R-AD-01 --> The human **Owner** signs contracts, sets policies, and holds the kill switch. The **Admiral** supervises cross-order safety, global quota pools, and overlap serialization. Each **Commodore** runs one work order's DAG waves, escalations, and serialized merge train, dispatching isolated **task workers** onto disjoint leaves. One single-writer SQLite store (`WAL` mode, foreign keys enforced) holds all state so one command pauses the entire line [@admiralty-github]. <!-- R-AD-01 -->

Split planning, execution, and judgment across distinct roles. A task worker edits scoped files and returns a diff plus trace, while a separate verifier lane or Commodore judges it against the contract. Standing orders instruct fleet leads to "Never invent hashes" and bar relaxing gate criteria. <!-- R-AD-14 --> Letting builders grade their own diffs always breeds drift. <!-- index: role separation; independent judgment -->

Parallel lanes share one codebase through strict *one writer per path*{.def} leases enforced in storage rather than prompt prose. Admiralty enforces single-writer exclusivity with a SQLite partial unique index on active `(order_id, task_id)` attempts, mounts each worker in its own Git worktree (`adm/wo-<order>/t-<task>-a<n>`), and serializes concurrent orders whose `owned_paths` collide under `on_overlap = "serialize"` [@admiralty-github; @admiralty-harness]. <!-- R-AD-03 R-AD-05 --> Shared state (leases, tiers, retries, and merge order) writes strictly to the controller's append-only store. <!-- index: one writer per path; shared state -->

> **Engine Room.** Admiralty, version `0.1.0` source preview, `https://github.com/neverhuman/admiralty`, read December 2026 [@admiralty-github; @admiralty-readme; @admiralty-release-status]. <!-- R-AD-01 -->
>
> **What it is.** Single-controller fleet console (`Owner -> Admiral -> Commodores -> task workers`) pairing Rust and single-writer SQLite with typed orders, static plan lint, and tiered routing [@admiralty-github]. <!-- R-AD-01 R-AD-04 R-AD-06 -->
>
> **Wins.** Isolated worktrees, SQLite single-writer leases, commit trailers, clean verification lanes, serialized merges, offline seeded-fault checks (`F1`–`F8`), and economics modules where unknown stays unknown [@admiralty-github]. <!-- R-AD-03 R-AD-05 R-AD-12 -->
>
> **Gaps.** Native coding execution stays unqualified at startup, isolation stops at `trusted_local` without containers, and October 2026 logs came from multiplexer lanes with self-reported passes and sparse tokens. <!-- R-AD-10 R-AD-18 R-AD-22 -->
>
> **Blocker.** Wider authority waits on independent behavioral acceptance and fixed-cohort accounting linking orders to measured tokens. <!-- B-01 B-02 -->
>
> **How it closes.** Qualify the native loop end to end, run fixed-cohort evaluation with independent checks, and ship container isolation. <!-- E-1 B-01 B-02 --> <!-- index: Engine Room; Admiralty -->
