## How Security, Observability, and Economics Bind the Controller {#sec-9-13}

Every undercurrent acts at tool-call time and cannot be bolted on after exit. Table 9-4 summarizes all six controls before turning to the three undercurrents that bite hardest in Execution: Security, Observability, and Economics. <!-- spine --> <!-- index: undercurrents -->

Table: Table 9-4. How the six undercurrents act on single-worker Execution.

| Undercurrent | Stage pressure | Harness control |
|--------------|-------------------------------------------------|-----------------------------------------------------------|
| Accountability | Pooled tokens hide who authorized a run | Bind every trace to a per-run grant and human issuer |
| Security | Prompt rules lose to injected external text | Enforce blast-radius sandboxes, egress denial, and hooks |
| Provenance | Exit 0 detaches from the inputs that produced it | Stamp the context manifest digest onto every candidate |
| Observability | Worker summaries hide retries and stub exits | Log dual stop verdicts, hook refusals, and observed provider |
| Economics | Full prefixes reread on every turn | Use short pointers, maps, and progressive disclosure |
| Entropy | Wide tool lists inflate turn counts and noise | Ship narrow typed wrappers and canonical maps |

**Security** treats the sandbox and hooks as the real boundary. Instructions and untrusted payloads share one token stream, leaving prose guardrails strictly advisory. Like hardware interlocks on a wafer fab line, deterministic hooks, process isolation, and default-deny egress hold the line whether a team starts on a `trusted_local` worktree or steps up to containers and microVMs (Section 9.6). <!-- spine --> <!-- index: Security -->

**Observability** carries primary weight alongside Integration. Separating the worker's declared exit code from the independent check's verdict, logging hook refusals, and recording observed provider identity independently of requested names convert silent exit-0 stubs into auditable records for verifiers and on-call engineers. <!-- spine --> <!-- index: Observability -->

**Economics** is governed by prefix rereads across long loops. Because every turn re-reads the active context window, short pointer files and on-demand maps cut token spend dramatically (Run the Numbers). Balance trimming against context starvation: stripping a compact test map on a 25-turn job can save a tiny prefix while burning extra search turns that inflate total tokens and trace length. <!-- illustrative --> <!-- index: Economics -->

> **Questions to Ask.** Before leaving a worker alone, ask:
>
> - Which commit, contract excerpt, and visible tests enter its context manifest?
> - Which check stays outside the worker's write path?
> - What is the worst unrecoverable action its grant allows?
> - Which deterministic hook blocks that action if the model ignores prose?
> - If exit code 0 lands on an untouched stub, what refuses acceptance? <!-- spine -->
> - After a crash, which uncertain side effects require reconciliation before retry?
> - Could another engineer reconstruct the run from its trace alone? <!-- index: Questions to Ask -->

> **Try It.** Pick one task you delegated this week and write its context manifest after the fact, flagging every input you cannot reconstruct. Then wrap your CLI coding agent with the three-hook interlock spec and minimal wrapper from Section 9.7 to block one mistake you fixed by hand this week. <!-- illustrative --> <!-- index: Try It -->
