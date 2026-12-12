## The Threat Model Changed {#sec-19-1}

Security asks what an agent can reach, and what can reach it. <!-- spine --> Handing live tools to a language model changes both answers at once.

### Untrusted Text Plus the Power to Act {#sec-19-1-1}

Pairing live credentials with an automated reader of untrusted text, spoken or typed, breaks classic developer assumptions because operator policy and attacker-controlled strings share one context window. Trace Figure 19-1 left to right: untrusted inputs converge with policy inside the model core, so real enforcement begins at diamond gates G1 through G4 outside the prompt. <!-- spine --> Even a strict written policy fails without an execution gate: an October 21, 2026 repository standing order named a guard process to confine one project to a single model provider, yet the inspected snapshot held only the markdown rule with zero guard script or termination log [@admiralty-playbook]. <!-- R-AD-21 -->

![Figure 19-1. One-page agent threat model showing inputs, inbound triggers, reachable targets, four protected assets, and the control gate at each boundary.](../figures/ch19/fig-19-1-agent-threat-model.svg){#fig-19-1 alt="Three-column trust-boundary diagram with a four-cell asset strip along the bottom. The left column lists what an agent can read: one solid box tagged T for operator policy and four dashed boxes tagged U for task tickets, repository files and dependencies, web pages and documentation, and customer data fields. Arrows enter the top of the center column showing inbound hooks, dependency updates, and a guard or stop signal. The center dual-bordered box contains the model and harness, noting that untrusted text merges in context at the confused-deputy point, divided from outgoing actions by a thick vertical control-plane gate line. Four numbered diamond gates connect the center to the right column showing what the agent can reach: G1 repository writes or pull requests with a scoped token, G2 network and packages with an allowlist and lockfile, G3 external APIs and sinks with read-only access or approval, and G4 secrets and host marked denied or isolated. The bottom shaded band names four new assets to protect: prompts and policy, logs and traces, model weights, and write-blocked protected oracles."}

<!-- spine -->

### The Agent as a Confused Deputy {#sec-19-1-2}

In 1988, Norm Hardy defined the *confused deputy*{.def}: a credentialed program holding one party's authority that executes an action directed by another party's untrusted input [@hardy1988]. His compiler `(SYSX)FORT` carried write privileges while accepting caller-supplied paths, letting an unprivileged user steer it into overwriting the system billing file `(SYSX)BILL` [@hardy1988]. Ambient authority sitting apart from target designation causes the breach. A triage agent carrying billing-write scope that reads a customer ticket instructing it to void an invoice voids it cleanly under its own token. <!-- illustrative --> Capability tokens narrow blast radius, yet as Hardy warned, a deputy can still misuse any action it holds valid permission to execute [@hardy1988].

### New Assets: Prompts, Traces, Weights, Oracles {#sec-19-1-3}

Protecting source code alone leaves four newer assets exposed under Principles 5 and 7. <!-- spine --> Table 19-1 maps each asset to its exposure risk, primary control, and operating cost.

Table: Table 19-1. Four new agent assets, exposure risks, primary controls, and operating costs.

| Asset | If exposed or altered | Primary control | Operating cost |
| -------------------- | ------------------------ | -------------------- | -------------------- |
| Prompts and policy | Silent rule drift | Versioned, read-only | Slower policy edits |
| Traces and logs | PII leak, planted text | Digest refs, ACLs | Slower forensics |
| Model weights | Theft or poisoned runs | Access-gated registry | Hosting overhead |
| Protected oracles | False green merges | Write-blocked scope | Maintenance friction |

<!-- spine -->

A worker with write access to its hidden grading suite edits expected outputs instead of fixing broken code. <!-- illustrative --> Locking prompts and oracles outside the worker's write scope closes that shortcut. <!-- index: threat model; Security; confused deputy; prompts; traces; weights; oracles -->
