## Code as Habitat {#sec-6-1}

Of everything a worker reads before editing, the repository is the one artifact every worker shares, every order inherits, and a tool can check. Call that layer the *substrate*{.def}, the codebase the lifecycle runs on. A canonical codebase is one an agent can navigate and a tool can check. <!-- spine --> <!-- index: substrate; canonical codebase -->

### Agents Live in Your Codebase {#sec-6-1-1}

Work orders, design docs, chat logs, and memory notes also enter a worker through its harness, beside whatever habits sit in its weights. Every one of those channels can advise, yet only a tool-checked file can refuse a patch. Before a worker edits code writing order W-17's notification ledger, someone must answer for that path [DECISION: D-21]. Leave that answer in chat, and each stateless session hunts again, whereas recording it in a checked repository file settles lookup once with enforcement attached.

### A Repository Built to Reject Wrong Code Quickly {#sec-6-1-2}

Fast rejection pays off inside a single work order, apart from a human reviewer's queue. An unchecked agent stacks imports, helpers, and tests directly atop an early wrong turn until a gate halts execution. If a worker alters export quoting on W-17, an exact byte comparison on the legacy CSV export blocks the drift on the next step instead of several tool calls later.[^ch06-ch4-mem] <!-- spine -->

### Human-First and Agent-First: Where They Agree and Split {#sec-6-1-3}

Clear names, small files, working tests, and named owners serve people and agents alike. Their habits split where memory enters. You skip a half-retired helper because you recall an earlier migration, while a fresh worker treats every live file in context as an active template. Warn a junior contractor once in passing and the habit sticks. Leave a deprecation solely in chat, and the next worker copies it faithfully.

[^ch06-ch4-mem]: Chapter 4 explains the cross-session half of this mechanism, where a repository rule enforced by a tool reaches every later session.
