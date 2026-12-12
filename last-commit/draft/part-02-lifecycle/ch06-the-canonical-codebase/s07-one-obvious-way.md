## One Obvious Way {#sec-6-7}

Keeping a second pattern out of a repository is harder than naming the first, because every leftover duplicate acts as a live template a fresh worker can copy.

### Canonical Patterns and Duplicate Behavior {#sec-6-7-1}

Anchor each recurring concern in one canonical file a worker can imitate. Duplicates drift once a fix updates half of them while leaving older copies intact. Exercise restraint when look-alike helpers represent distinct domain facts. On W-17, job finish and customer file arrival carry different contractual meanings, so explicit names stop a worker from collapsing them into one routine.

### A Catalog of the Failures Agents Produce Most {#sec-6-7-2}

Pair recurring agent mistakes in a failure catalog with the check blocking each or the exception permitting it, flagging oversized files and stale interface docs. Turning last week's review comments into automated catalog checks ensures every later session hits the same boundary instead of repeating settled errors.

### Entropy Control: Ratchets, Deduplication, Exceptions That Expire {#sec-6-7-3}

A *ratchet*{.def} lets a tracked defect count fall freely and fails any patch pushing it up. A *dated exception*{.def} records an approved deviation's owner, scope, reason, bounding check, and expiry. Deduplicate only after recording current behavior, and reserve exceptions for humans so cleanup workers cannot collapse distinct domain logic unchecked. Table 6-2 pairs each response with its stop signal. <!-- index: ratchet; dated exception -->

Table: Table 6-2. Three answers to a source of variety, and the signal that says the answer was wrong.

| Answer | When it fits | What the canon requires | Stop signal |
|------------|--------------|------------------------|-------------|
| Standardize | Two ways do one job and mean the same | One way, a blocking check, old behavior recorded first | A test recording old behavior fails after merge |
| Wrap | Variety stays behind one interface | One owner, one test-map entry, no bypass calls | Workers keep calling around it |
| Retain | Difference carries domain meaning | Dated exception with owner and bounding check | Exception expires with no decision |

> **Questions to Ask.** Before adding a language, framework, or pattern, ask:
>
> - What will it reject before a test runs?
> - Who owns its toolchain, upgrades, and security notices?
> - Which CI lane runs it, and what delay does each change add?
> - Which check blocks a worker from adding a rival way unapproved?
> - What must every worker touching it read first?
> - Does the difference carry meaning, or only habit?
> - What makes you remove it, and which check tells you? <!-- index: Questions to Ask -->
