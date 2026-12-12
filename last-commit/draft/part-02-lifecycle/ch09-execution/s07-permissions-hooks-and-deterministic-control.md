## Permissions, Hooks, and Deterministic Control {#sec-9-7}

Inside the sandbox, approvals, deterministic hooks, and isolated subagents decide which parsed tool calls execute, pause for a signer, or trip an immediate halt.

Give each hook an event, a decision and a receipt. This specimen defines the controller’s behavior for one worker.

| Event | Controller decision | Receipt or next state |
| -------- | -------- | -------- |
| Worker opens a file for writing | Confine the open operation itself to its granted directory. Refuse a link that leads outside. | Record the work order and refusal before the worker continues. |
| Notification call times out | Mark the effect unknown. Query the sink by the original idempotency key before deciding whether to retry. | Record the sink result or leave the order pending. |
| Worker exits successfully | Run the independent check on its exact revision. An unchanged stub still fails. | Attach the verifier’s receipt before accepting the order. |

In the W-17 companion, run `make witness`. Inspect the revision in the receipt. A supervisor that records only the worker’s exit status cannot answer the same question.

### Approval That Means Something {#sec-9-7-1}

Repetitive approval dialogs train engineers to click past real hazards. Approvals stay meaningful when a distinct signer can refuse, the worker cannot mint its own grant or switch identities, and each request states one bounded action, target, and rationale. <!-- spine --> <!-- index: permissions; approval; authority grant -->

### Hooks: The Code That Runs Whatever the Model Decides {#sec-9-7-2}

Uppercase warnings inside a prompt compete probabilistically against long logs and injected text. At Micron, we never trusted a drifting tool controller to obey a polite memo. Hard interlocks outside the control loop cut power the millisecond a limit tripped. A *hook*{.def} serves that exact role in an agent harness: deterministic code at a fixed loop step that inspects, logs, or blocks parsed tool calls outside the forward pass. An archived July 2025 document notes that "Hooks provide deterministic control" over agent behavior [@anthropic2025]. <!-- L-65 --> Pre-write hooks resolve symlinks and check owned paths, blocking oracle edits even after turn-30 compaction drops prose rules. <!-- illustrative --> Prefer structural checks over brittle string filters, log each refusal's rule ID, and cap repeat refusals so blocked runs halt instead of spinning. <!-- index: hooks; deterministic control -->

### Subagents and Context Isolation {#sec-9-7-3}

Child workers isolate noisy subtasks like log search when launched with a fresh window, their own manifest, a narrower grant, and a child ID tied to the parent trace. Cloning the parent's full transcript and grant repeats prefix overhead without shrinking blast radius. <!-- index: subagents; context isolation -->

> **My Advice.** Before deploying microVMs for trusted internal repositories, wire three deterministic hooks first. As of December 2026, I put three interlocks in every harness: a pre-write path hook resolving symlinks and barring edits outside owned paths or near protected checks, an outbound-effect gate blocking ungranted commands and blind timeout retries, and an exit-verdict hook refusing exit 0 on empty diffs or unverified stubs. <!-- spine --> Escalate to containers or microVMs the moment workers read untrusted external inputs, third-party dependencies, or shared hosts. <!-- index: My Advice -->
