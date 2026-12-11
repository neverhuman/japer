## One Obvious Way {#sec-6-7}

Keeping a second way out of a repository is harder than naming the first, because every duplicate stays live on disk as a pattern a worker may copy.

### Canonical Patterns and Duplicate Behavior {#sec-6-7-1}

Anchor each recurring concern in one canonical live file a worker can imitate, since duplicated routines drift once a fix updates half of them. Restraint flips when two similar routines represent distinct domain facts. Return to our two W-17 helpers from earlier in the thread, where one records job finish and the other logs customer file arrival. Merging them corrupts meaning, so two explicit names keep them separate and stop a worker from collapsing look-alike signatures.

### A Catalog of the Failures Agents Produce Most {#sec-6-7-2}

Pair recurring agent slips in a short catalog with the check blocking each or the exception permitting it. Typical entries flag oversized files past whole-file reading and stale docs trailing public behavior changes. This chapter keeps no count of how often agents emit each defect. Unlike you, stateless workers miss last week's code review, so a catalog turns past review notes into checks every session hits.

### Entropy Control: Ratchets, Deduplication, Exceptions That Expire {#sec-6-7-3}

A *ratchet*{.def} lets a tracked count fall and fails any patch pushing it past the last recorded mark. A *dated exception*{.def} records an approved deviation's owner, scope, reason, bounding check, and expiry. Deduplicate only after recording what each copy does now. A worker must leave exception writing and removal of justified entries to humans, because an unsupervised cleanup agent will merge distinct variants unless a check or active exception blocks it. In Table 6-2, read the rightmost stop signal identifying when each answer has failed. <!-- index: ratchet; dated exception -->

Table: Table 6-2. Three answers to a source of variety, and the signal that says the answer was wrong.

| Answer | When it fits | What the canon requires | Stop signal |
|------------|--------------|------------------------|-------------|
| Standardize | Two ways do one job and mean the same | One way, a check against the other, the old behavior recorded first | A test that recorded the old behavior fails after the merge |
| Wrap | The variety must stay but can sit behind one interface | One owner, one test-map entry, no calls around the wrapper | Workers keep calling around it |
| Retain | The variety carries meaning or buys a capability | A dated exception with an owner and a bounding check | The exception expires with no decision |

> **Questions to Ask.** Before adding a language, framework, or pattern, ask:
>
> - What will it reject before a test runs?
> - Who owns its toolchain, upgrades, and security notices?
> - Which CI lane runs it, and what delay does each change add?
> - Which check blocks a worker from adding a rival way unapproved?
> - What must every worker touching it read first?
> - Does the difference carry meaning, or only habit?
> - What makes you remove it, and which check tells you? <!-- index: Questions to Ask -->
