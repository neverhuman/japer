## Undercurrents and Their Impact on Execution {#sec-9-13}

Every undercurrent acts at tool-call time and cannot be bolted on after exit. Table 9-4 summarizes all six before we unpack the three that bite hardest in Execution: Security, Observability, and Economics. <!-- spine --> <!-- index: undercurrents -->

Table: Table 9-4. How the six undercurrents act on single-worker Execution.

| Undercurrent | Stage pressure | Harness control |
|--------------|-------------------------------------------------|-----------------------------------------------------------|
| Accountability | Pooled tokens hide who authorized a run | Bind every trace to a per-run grant and human issuer |
| Security | Prompt rules lose to injected external text | Enforce blast-radius sandboxes, egress denial, and hooks |
| Provenance | Exit 0 detaches from the inputs that produced it | Stamp the context manifest digest onto every candidate |
| Observability | Worker summaries hide retries and stub exits | Log dual stop verdicts, hook refusals, and observed provider |
| Economics | Full prefixes reread on every turn | Use short pointers, maps, and progressive disclosure |
| Entropy | Wide tool lists inflate turn counts and noise | Ship narrow typed wrappers and canonical maps |

### Accountability: Under Whose Grant the Worker Ran {#sec-9-13-1}

Tie every execution trace to its per-run authority grant and named human issuer rather than a shared service token (Chapter 19). <!-- spine --> <!-- index: Accountability -->

### Security: The Sandbox as the Last Line {#sec-9-13-2}

Instructions and untrusted external payloads share one token stream, leaving prose guardrails strictly advisory. Like hardware interlocks on a wafer fab line, deterministic hooks, process isolation, and default-deny egress hold the real boundary whether a team starts at a `trusted_local` worktree or steps up to containers and microVMs (Section 9.6). <!-- spine --> <!-- index: Security -->

### Provenance: The Manifest of What the Worker Saw {#sec-9-13-3}

Stamp the context manifest SHA-256 digest onto every candidate change so every verdict stays permanently bound to its baseline commit, contract excerpt, maps, and visible tests. <!-- spine --> <!-- index: Provenance -->

### Observability: Traces and Truthful Stops {#sec-9-13-4}

Execution carries primary observability weight alongside Integration. Separating the worker's declared exit code from the independent check's verdict, logging hook refusals, and recording observed provider identity independently of requested names convert silent exit-0 stubs into auditable records for verifiers and on-call engineers. <!-- spine --> <!-- index: Observability -->

### Economics: Context Is the Largest Line Item {#sec-9-13-5}

Even without a universal measured percentage of spend, prefix economics are structural because every turn re-reads the active context window (Run the Numbers). Balance trimming against context starvation: stripping a compact test map on a 25-turn job can save a tiny prefix while burning extra search turns that inflate total tokens and trace length. <!-- illustrative --> <!-- index: Economics -->

### Entropy: Fewer Choices, Shorter Traces {#sec-9-13-6}

Short root pointers, canonical maps, and narrow typed tools trim pre-call branching and shorten traces, balanced explicitly against egress friction and write-time redaction. <!-- spine --> <!-- index: Entropy -->

> **Questions to Ask.** Before leaving a worker alone, ask:
>
> - Which commit, contract excerpt, and visible tests enter its context manifest?
> - Which check stays outside the worker's write path?
> - What is the worst unrecoverable action its grant allows?
> - Which deterministic hook blocks that action if the model ignores prose?
> - If exit code 0 lands on an untouched stub, what refuses acceptance? <!-- spine -->
> - After a crash, which uncertain side effects require reconciliation before retry?
> - Could another engineer reconstruct the run from its trace alone? <!-- index: Questions to Ask -->

> **Try It.** Pick one task you delegated this week and write its context manifest after the fact, flagging every input you cannot reconstruct. Then take one mistake you fixed by hand and write the deterministic hook, map entry, or typed wrapper that blocks it before the next run. <!-- index: Try It -->
