## Conversation Evals {#sec-18-11}

Unit scores on recognition, reasoning, or synthesis alone miss user-facing breakages, because a voice turn succeeds only when meaning, gated action effect, and interruption timing hold together under load. <!-- index: conversation evals -->

### Meaning, Action, Timing {#sec-18-11-1}

Single-turn text chatbot evals overlook acoustic overlap, premature cutoffs, clipped identifiers, and stale playout cursors completely. Score full voice sessions jointly across three coupled dimensions, whether the pipeline captured intended meaning, whether the gated tool call matched the contract without stray mutations, and whether endpointing and barge-in respected latency budgets. Tightening an endpointing silence timer routinely lowers median delay while slicing the trailing digit off a target identifier. Standalone word error rate barely budges, yet the dispatched call fails silently. Because multi-turn audio replay runs slower and costs more than component checks, run lightweight unit tests on every commit and reserve full turn suites for release gates.

### Sealed Test Sets {#sec-18-11-2}

Real callers repeat phrasing, entity names, and pacing habits across neighboring turns inside one dialogue. Splitting individual utterances at random leaks those shared patterns straight from development tuning into evaluation, inflating offline pass rates without raising reliability in live use. Partition audio corpora by hashing each conversation identity so complete multi-turn sessions stay locked inside one split, guarded behind a protected oracle the tuning loop can't inspect or edit. <!-- spine --> Gate prompt edits, phrase-biasing lists, adapted weights, and endpointing thresholds on those sealed conversations before shipping. <!-- index: sealed test sets -->

> **Questions to Ask.** Before trusting a voice claim:
>
> - Was latency measured acoustically from speech end to first audio?
> - What are median and p95 latencies under network jitter? <!-- L-Ch18-3 -->
> - Was energy metered at battery or wall, or CPU registers only?
> - Which pass mode and named comparator ran on matching hardware?
> - How does energy shift across silence, sparse, and dense speech?
> - Were domain terms and human listening checked beside speed? <!-- index: Questions to Ask -->
