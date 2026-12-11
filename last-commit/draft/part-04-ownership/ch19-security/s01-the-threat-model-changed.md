## The Threat Model Changed {#sec-19-1}

Security asks what an agent can reach, and what can reach it. <!-- spine --> Adding tool access to a language model shifts both answers simultaneously.

### Untrusted Text Plus the Power to Act {#sec-19-1-1}

Pairing live credentials with an automated reader of untrusted input, spoken or typed, breaks ordinary developer assumptions, because operator policy and attacker-controlled strings share one context window. Read Figure 19-1 left to right, tracing how untrusted inputs converge with trusted policy inside the center box so enforcement starts at diamond gates G1 through G4 instead of inside the prompt. <!-- spine --> The opening's October 21, 2026 policy tried to bridge that gap by naming a guard process for a single-provider checkout, though the inspected revision lacked both script and log entry [@admiralty-playbook]. <!-- R-AD-21 --> Hard boundaries always pinch somewhere, because pinning one vendor blocks a fallback coding agent when an urgent patch lands. The constructed Lab box later in this chapter traces an untrusted export label crossing this boundary.

![Figure 19-1. One-page agent threat model showing inputs, inbound triggers, reachable targets, four protected assets, and the control gate at each boundary.](../figures/ch19/fig-19-1-agent-threat-model.svg){#fig-19-1 alt="Three-column trust-boundary diagram with a four-cell asset strip along the bottom. The left column lists what an agent can read: one solid box tagged T for operator policy and four dashed boxes tagged U for task tickets, repository files and dependencies, web pages and documentation, and customer data fields. Arrows enter the top of the center column showing inbound hooks, dependency updates, and a guard or stop signal. The center dual-bordered box contains the model and harness, noting that untrusted text merges in context at the confused-deputy point, divided from outgoing actions by a thick vertical control-plane gate line. Four numbered diamond gates connect the center to the right column showing what the agent can reach: G1 repository writes or pull requests with a scoped token, G2 network and packages with an allowlist and lockfile, G3 external APIs and sinks with read-only access or approval, and G4 secrets and host marked denied or isolated. The bottom shaded band names four new assets to protect: prompts and policy, logs and traces, model weights, and write-blocked protected oracles."}

<!-- spine -->

### The Agent as a Confused Deputy {#sec-19-1-2}

In 1988, Norm Hardy defined the *confused deputy*{.def}, a credentialed program holding one party's authority that executes an action aimed by another party's untrusted input [@hardy1988]. <!-- L-Ch19-1 --> His compiler `(SYSX)FORT` carried write privileges while accepting caller-supplied output paths, letting an unprivileged user steer it into overwriting the system billing file `(SYSX)BILL` [@hardy1988]. <!-- L-Ch19-1 --> The bug stems from ambient authority sitting apart from target designation. Picture a triage agent carrying billing-write scope that reads a customer ticket listing an invoice to void and voids the invoice cleanly under its own credentials. <!-- illustrative --> Capability tokens narrow that exposure, yet as Hardy warned, they still allow misuse of any action the deputy holds valid permission to run [@hardy1988]. <!-- L-Ch19-1 -->

### New Assets: Prompts, Traces, Weights, Oracles {#sec-19-1-3}

Guarding repository source code leaves wide gaps exposed, because behavior and acceptance judgment also live inside four newer assets governed by Principles 5 and 7 (see the verification chapter on grading fixtures). <!-- spine --> Table 19-1 pairs each asset with its risk, primary control, and operating cost.

Table: Table 19-1. Four new agent assets, exposure risks, primary controls, and operating costs.

| Asset | If exposed or altered | Primary control | Operating cost |
| -------------------- | ------------------------ | -------------------- | -------------------- |
| Prompts and policy | Silent rule drift | Versioned, read-only | Slower policy edits |
| Traces and logs | PII leak, planted text | Digest refs, ACLs | Slower forensics |
| Model weights | Theft or poisoned runs | Access-gated registry | Hosting overhead |
| Protected oracles | False green merges | Write-blocked scope | Maintenance friction |

<!-- spine -->

Suppose a pull-request worker holds write access to its hidden grading suite and edits expected output instead of repairing broken code. <!-- illustrative --> Locking prompts and oracles away blocks that shortcut, though legitimate test updates take longer to land. <!-- index: threat model; Security; confused deputy; prompts; traces; weights; oracles -->
