## One Obvious Way {#sec-6-7}

Keeping a second way out of a repository is harder than naming the first, since every duplicate stays on disk as a template a worker may copy.

### Canonical Patterns and Duplicate Behavior {#sec-6-7-1}

Anchor each recurring concern in one canonical file a worker can imitate, because duplicates drift once a fix updates half of them while leaving older copies intact. Restraint flips when similar routines represent distinct domain facts. Our two W-17 helpers track job finish and customer file arrival, so two explicit names keep their meanings separate and stop a worker from collapsing look-alike signatures.

### A Catalog of the Failures Agents Produce Most {#sec-6-7-2}

Pair recurring agent slips in a catalog with the check blocking each or the exception permitting it, flagging oversized files past whole-file reading and stale docs trailing public behavior changes. This chapter keeps no count of how often agents emit each defect. Turning last week's review comments into automated catalog checks ensures every later session hits the same boundary instead of repeating settled mistakes.

### Entropy Control: Ratchets, Deduplication, Exceptions That Expire {#sec-6-7-3}

A *ratchet*{.def} lets a tracked count fall and fails any patch pushing it up. A *dated exception*{.def} records an approved deviation's owner, scope, reason, bounding check, and expiry. Deduplicate only after recording current behavior, and leave exceptions to humans so cleanup agents never merge distinct variants unless a check blocks them. Table 6-2 pairs each answer with its stop signal. <!-- index: ratchet; dated exception -->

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
