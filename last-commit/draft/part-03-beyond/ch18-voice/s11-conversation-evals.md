## Conversation Evals {#sec-18-11}

Isolated component scores on ASR, reasoning, or TTS miss real breakages because a voice turn passes only when meaning, gated action, and barge-in timing hold together under load. <!-- index: conversation evals -->

### Meaning, Action, Timing {#sec-18-11-1}

Text evals miss acoustic overlap, clipped identifiers, and stale playback cursors. Score voice sessions jointly across three axes: captured meaning, contract-compliant tool calls without stray mutations, and endpointing plus barge-in latency. Tightening a silence timer drops median delay while slicing the trailing digit off a cluster ID: aggregate word error barely moves, yet dispatch fails silently. Run lightweight unit checks on every commit and full multi-turn audio suites at release gates.

### Sealed Test Sets {#sec-18-11-2}

Speakers repeat phrasing and entity names across turns in one dialogue, so splitting utterances randomly leaks patterns into evaluation. Partition test suites by complete conversation ID behind a protected oracle the tuning loop cannot inspect or edit. <!-- spine --> Gate prompt edits, phrase-biasing lists, memory policies, and endpointing thresholds on those sealed conversations before release. <!-- index: sealed test sets -->

> **Questions to Ask.** Before trusting a voice system claim:
>
> - Was latency measured acoustically from speech end to first audible word?
> - What are median and p95 latencies under network jitter? [@dean2013]
> - Does every hard interrupt log spoken text separately from canceled unspoken text?
> - Does every spoken command cross a typed contract and policy gate?
> - Was energy metered at battery or wall, or CPU registers only?
> - Were domain identifiers and barge-in actions tested on sealed multi-turn sessions? <!-- index: Questions to Ask -->
