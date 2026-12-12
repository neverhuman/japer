## One Obvious Way {#sec-6-7}

Keeping a second pattern out of a repository is harder than writing the first. Every leftover duplicate acts as a live template a fresh worker will imitate on its next task. Anchor each recurring concern in one canonical module an agent can copy mechanically. Duplicates drift once a bug fix patches one copy and leaves its twin behind. Exercise care before merging look-alike helpers that encode distinct domain rules. On W-17, internal job completion and customer file arrival govern separate contractual promises, so explicit names stop cleanup workers from collapsing them into one helper.

A canon improves through a closed **failure-to-rule loop** that turns last week's review comments into next week's static checks. When a reviewer catches a recurring defect (an unowned directory, a swallowed sink timeout, or a hand-edited generated client), do not stop at a pull-request comment. Add a minimal failing fixture, encode the rule under a permanent ID with an `agent_fix` and `rerun_command`, and snapshot existing occurrences into the baseline. Every later session hits the boundary inside its own turn loop while active releases keep shipping.

Two controls keep variety from creeping back. A *ratchet*{.def} lets a defect count drop freely and fails any diff pushing it up. A *dated exception*{.def} records an approved deviation's human owner, scope, reason, bounding check, and expiry. Always record current behavior before deduplicating legacy helpers, and reserve exception files for humans so cleanup workers cannot grant themselves waivers. Table 6-3 pairs each answer with its stop signal. <!-- index: ratchet; dated exception -->

Table: Table 6-3. Three answers to a source of variety, and the signal that says the answer was wrong.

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
