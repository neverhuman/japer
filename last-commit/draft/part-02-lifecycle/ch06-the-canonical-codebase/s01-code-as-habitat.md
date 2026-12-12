## Code as Habitat {#sec-6-1}

The repository is the one artifact every worker reads, every order inherits, and a tool can check. Call that layer the *substrate*{.def}, the codebase the lifecycle runs on. A *canonical codebase*{.def} is a tree an agent navigates mechanically and a tool enforces automatically. <!-- spine --> <!-- index: substrate; canonical codebase -->

### Agents Live in Your Codebase {#sec-6-1-1}

Docs and chat threads advise a worker, yet only a checked file in the tree blocks a bad diff. Before a worker touches order W-17's notification ledger, someone must own that path. Leave ownership in chat and every fresh session hunts again. Commit it to a checked map and lookup resolves once with CI attached.

### A Repository Built to Reject Wrong Code Quickly {#sec-6-1-2}

Fast rejection pays off inside one run long before human review. Without early gates, a worker stacks helpers and tests onto an early mistake. If a worker shifts CSV quoting on W-17, a byte-parity check stops the drift on the next step instead of ten tool calls later.[^ch06-ch4-mem] <!-- spine -->

### Human-First and Agent-First: Where They Agree and Split {#sec-6-1-3}

Clear names, small files, deterministic tests, and named owners serve humans and agents alike. Their habits split at memory. You skip a retired helper because you remember last year's migration. A fresh worker treats every live file as an active template. I hold a blunt view of hand-written code: "100% of human developers are bad, myself included." <!-- spine --> Given tight checks, coding agents already beat hand-typed drafts on code compression, memory paths, and boundary discipline. Build agent-first, and human engineers gain clarity without tribal memory.

[^ch06-ch4-mem]: Chapter 4 explains how tool-enforced repository rules persist across stateless sessions.
