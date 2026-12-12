## Context Is the Program {#sec-9-3}

During execution, model weights stay frozen, turning the input window into the live program delivered to the worker (Principle 4). <!-- spine --> Define *context*{.def} as the bounded set of instructions, maps, repository excerpts, tool schemas, and prior turn outputs assembled inside the model window for one turn. Because every turn re-reads the active prefix, bloated manuals repeat their token tax on every step and accelerate context rot. Prefix caching lowers billing without shrinking window occupancy or freeing model attention. <!-- spine --> <!-- index: context budget; context; context rot -->

Fat repository handbooks flood every turn with rules irrelevant to the leaf at hand. Keep root instruction files short routing pointers down to deeper docs, matching Jankurai Section 16's layout rule [@jankurai-standard]. <!-- R-JK-17 --> Machine-checked owner maps and test maps outperform prose guides because a lookup table stays compact, eliminates synonym drift, and fails lint the instant files move [@jankurai-standard]. <!-- R-JK-17 --> Load secondary detail on demand through scoped search and map lookups. Call that pattern *progressive disclosure*{.def}, traced to Xerox Star designers in 1982 as "hiding complexity until it is needed" [@smith1982, p. 262]. <!-- L-63 --> Watch the opposite hazard, context starvation: hiding a core invariant forces extra search turns that burn more tokens than preloading. <!-- index: instruction files; Jankurai; owner map; test map; progressive disclosure; Smith, David Canfield; Xerox Star -->

Long loops fill the context window with test logs and raw reads, forcing truncation or compaction. Pin three entries as non-evictable: baseline commit, contract excerpt, and active authority grant. Log every compaction cut with turn number and dropped sections so summaries never silently rewrite the assigned world. Keep within-task context strictly separate from cross-task memory, barring secrets, one-time credentials, raw untrusted external text, and unverified guesses from persistent memory. Table 9-1 compares all five context layers by reread cost and cut rule. <!-- spine --> <!-- index: compaction; memory; Table 9-1 -->

Table: Table 9-1. Five context layers compared by load time, reread cost, cut rule, and retention boundary.

| Layer | When loaded | Reread cost | Safe to cut mid-run? | Cross-task retention |
|------------|----------------|----------------|------------------------|------------------------|
| Root pointer file | Every turn | Fixed base | Never | Versioned in repo |
| Owner and test maps | On demand | Remaining turns | Reloadable by path | Versioned in repo |
| Contract excerpt and baseline | Task start | Fixed base | Never (changes world) | Pinned in manifest |
| Prior turn tool output | After each call | Remaining turns | Summarize and keep tail | Archived in trace |
| Persistent memory | Task start | Fixed base | Drop if unneeded | No secrets or raw text |

> **Run the Numbers.** [MODEL] Input-token reread cost across one 40-turn work order: <!-- illustrative -->
>
> - Full root manual: 4,000 tokens per turn. <!-- illustrative -->
> - Short pointer file plus one map for the final 15 turns: 300 tokens on 40 turns and 500 tokens on 15 turns. <!-- illustrative -->
> - Cached billing: unchanged repeat tokens billed at 1 of 10 tokens (10%, a 9 of 10 discount). <!-- illustrative -->
>
> Without caching, the uncached full manual reads 160,000 tokens versus 19,500 tokens for the uncached pointer plus map, saving 140,500 of 160,000 tokens (87.8%). <!-- illustrative --> With prefix caching, billed input drops from 19,600 tokens (the cached full manual: 4,000 base plus 39 cached turns at 400 each) to 2,670 tokens (the cached pointer plus map), saving 16,930 of 19,600 tokens (86.4%) while leaving window occupancy unchanged. <!-- illustrative --> <!-- index: Run the Numbers -->
