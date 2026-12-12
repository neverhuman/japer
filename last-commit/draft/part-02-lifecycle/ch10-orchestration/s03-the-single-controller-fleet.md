## The Single-Controller Fleet {#sec-10-3}

Concurrent workers stay governable only when one controller holds dispatch state, locks owned paths, and separates coding from judging.

### Topologies, and Why One Controller {#sec-10-3-1}

Peer swarms let agents chat freely and negotiate edits, amplifying coordination noise because nobody arbitrates collisions or halts loops. A *single-controller fleet*{.def} puts one coordinator over orders, leases, and budgets. Admiralty models that tree from Owner to Admiral to Commodores^[The 2026 fleet briefs use *captains* and *super captain* for the roles Admiralty's README names Commodores and Admiral [@admiralty-readme; @admiralty-native-observer].] to workers on Rust and SQLite [@admiralty-readme]. <!-- R-AD-01 --> One dispatch log gives you one stop switch. <!-- index: single-controller fleet; Admiralty -->

### Roles and Independent Judgment {#sec-10-3-2}

Split planning, execution, and judgment across distinct roles. A worker edits scoped files and returns a diff plus trace, while a separate lane or lead evaluates it against the contract. Standing orders tell fleet leads to "Never invent hashes" and bar relaxing gate thresholds. <!-- R-AD-14 --> Letting builders grade themselves always breeds drift. <!-- index: role separation; independent judgment -->

### Shared State and One Writer per Path {#sec-10-3-3}

Parallel lanes share one codebase through *one writer per path*{.def}. Each leaf receives an isolated Git worktree and disjoint files until its lease closes. Shared state, including leases, tiers, retries, and merge order, writes strictly to the controller's append-only store. <!-- index: one writer per path; shared state -->

> **Engine Room.** Admiralty, version 0.1.0 source preview, read December 10, 2026 [@admiralty-readme; @admiralty-release-status]. <!-- R-AD-01 -->
>
> **What it is.** Single-controller fleet console (Owner, Admiral, Commodores, workers) pairing Rust and SQLite with typed orders, static plan lint, and tiered routing. <!-- R-AD-01 R-AD-04 R-AD-06 -->
>
> **Wins.** Isolated worktrees, commit trailers, clean verification lanes, serialized merges, offline seeded-fault checks on Git and SQLite, and economics modules where unknown stays unknown. <!-- R-AD-03 R-AD-05 R-AD-12 -->
>
> **Gaps.** Native coding execution stays unqualified at startup, isolation covers trusted-local runs without containers yet, and 2026 logs came from multiplexer lanes with self-reported passes and sparse tokens. <!-- R-AD-10 R-AD-18 R-AD-22 -->
>
> **Blocker.** Wider authority waits on independent behavioral acceptance and fixed-cohort accounting linking orders to measured tokens. <!-- B-01 B-02 -->
>
> **How it closes.** Open Edge. Qualify the native loop end to end, run fixed-cohort evaluation with independent checks, and ship container isolation. <!-- E-1 B-01 B-02 --> <!-- index: Engine Room; Admiralty -->
