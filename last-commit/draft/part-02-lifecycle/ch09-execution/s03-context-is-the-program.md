## Context Is the Program {#sec-9-3}

During an execution run, model weights stay frozen. That turns the input window into the live program delivered to the worker, echoing this book's principle to treat context as a budget. <!-- spine --> <!-- index: context budget -->

### Context as a Budget {#sec-9-3-1}

Define *context*{.def} as the bounded set of instructions, maps, repository excerpts, tool schemas, and prior turn outputs assembled inside a worker's model window for one turn. Because every autoregressive turn conditions on the full active prefix, bloated prose repeats its token cost on every step and invites the context rot you've seen earlier. Prefix caching trims billing, yet it doesn't shrink window occupancy or free attention. Run the Numbers below works out an illustrative reread comparison, since this book's ledger holds no measured spend share for context. <!-- spine --> <!-- index: context; context rot -->

### Instruction Files as Pointers {#sec-9-3-2}

Omnibus repository handbooks fill the fixed base of every turn with rules irrelevant to the leaf at hand. Root instruction files belong as tight routing tables pointing down to deeper documents. Jankurai, the reference coding standard, states in section 16 that root instruction files should act as short pointers, not full manuals [@jankurai-standard]. <!-- R-JK-17 --> Treat that clause as a normative design rule, since it states a standard instead of measuring deployed repositories. <!-- R-JK-17 --> <!-- index: instruction files; Jankurai -->

### Maps Beat Prose {#sec-9-3-3}

Structured owner maps and test maps outperform narrative path guides. A lookup table stays compact, drops synonym ambiguity, and ties straight to the directory tree so your lint fails when files move, unlike prose tutorials that drift quietly [@jankurai-standard]. <!-- R-JK-17 --> Those lookup maps stay compact enough for every turn while feeding the constructed station you examine after Section 9.9. <!-- index: owner map; test map -->

### Retrieval and Progressive Disclosure {#sec-9-3-4}

Spend the window in slices through scoped search and map lookups so secondary detail arrives when a step calls for it. Call that pattern *progressive disclosure*{.def}, loading task detail on demand instead of stuffing the opening window. The term goes back at least to 1982, when the Xerox Star designers used and defined it as "hiding complexity until it is needed" [@smith1982, p. 262]. <!-- L-63 --> Applying that interface rule to agent context loading is this book's extension. Watch the opposite edge, context starvation, because withholding a cross-module invariant forces extra search turns that burn more tokens than preloading, and retrieval falters wherever directory naming is inconsistent. <!-- index: progressive disclosure; Smith, David Canfield; Xerox Star -->

### Managing the Window over a Long Task {#sec-9-3-5}

Multi-step loops quickly flood the window with test logs and raw file reads, forcing truncation, disk offloading, or lossy compaction. Pin structural invariants, namely the baseline commit, contract excerpt, and active authority grant, as non-evictable entries. Log every compaction cut with what dropped and at which turn, because a summary that strips the baseline silently rewrites the world you assigned. <!-- index: compaction -->

### Memory, and What Should Not Be Remembered {#sec-9-3-6}

Separate within-task context from cross-task memory. Apply a strict exclusion list to memory by dropping secrets, one-time credentials, raw bodies of untrusted external text, and unverified guesses from failed attempts. If you do not need a fact to resume the leaf and it lacks governed canon status, drop it at exit. Table 9-1 contrasts all five context layers by lifecycle cost and cut boundary. <!-- spine --> <!-- index: memory; Table 9-1 -->

Table: Table 9-1. Five context layers compared by load time, reread cost, cut rule, and retention boundary.

| Layer | When loaded | Reread cost | Safe to cut mid-run? | Cross-task retention |
| -------- | -------- | -------- | -------- | -------- |
| Root pointer file | Every turn | Fixed base | Never | Versioned in repo |
| Owner and test maps | On demand | Remaining turns | Reloadable by path | Versioned in repo |
| Contract excerpt and baseline | Task start | Fixed base | Never (changes world) | Pinned in manifest |
| Prior turn tool output | After each call | Remaining turns | Summarize and keep tail | Archived in trace |
| Persistent memory | Task start | Fixed base | Drop if unneeded | No secrets or raw text |

> **Run the Numbers.** Input-token reread cost across one work order (illustrative, since no spend share exists in this book's ledger): <!-- illustrative -->
>
> - Order length: 40 turns. <!-- illustrative -->
> - Full root manual: 4,000 tokens per turn. <!-- illustrative -->
> - Short pointer file plus one map for the final 15 turns: 300 tokens on 40 turns, and 500 tokens on 15 turns. <!-- illustrative -->
> - Cached comparison: unchanged repeat tokens billed at 1 of 10 tokens (10%, a 9 of 10 discount). <!-- illustrative -->
>
> Uncached, the manual rereads 160,000 tokens (40 turns at 4,000 tokens). <!-- illustrative --> Pointer plus map read 19,500 tokens (12,000 plus 7,500), saving 140,500 of 160,000 tokens (87.8%). <!-- illustrative --> With 1 of 10 repeat billing, billed-equivalent input drops from 19,600 to 2,670 tokens, saving 16,930 of 19,600 tokens (86.4%). <!-- illustrative --> Caching cuts billing, not window occupancy. <!-- index: Run the Numbers -->
