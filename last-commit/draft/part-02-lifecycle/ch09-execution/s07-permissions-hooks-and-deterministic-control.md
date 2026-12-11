## Permissions, Hooks, and Deterministic Control {#sec-9-7}

Inside the sandbox, approvals, hooks, and isolated subagents decide which parsed tool calls run, pause for a signer, or halt.

### Approval That Means Something {#sec-9-7-1}

Endlessly clicking approve breeds rubber-stamp fatigue until you skim past real risk. Under a scoped authority grant, approvals stay meaningful when a distinct signer can refuse, the worker stays barred from minting its own approval or switching identity, and each request names one bounded action with its target and reason. <!-- spine --> Keep permanent approval gates inside the forge, linked to the credential rules in the Engine Room and the security chapter. <!-- index: permissions; approval; authority grant -->

### Hooks: The Code That Runs Whatever the Model Decides {#sec-9-7-2}

Uppercase warnings inside a prompt compete probabilistically against fresh logs and untrusted text. A *hook*{.def} is deterministic harness code registered at a fixed loop step that inspects, edits, logs, or blocks a parsed tool call outside the forward pass. An archived July 2025 document states that "Hooks provide deterministic control" over agent behavior [@anthropic2025]. <!-- L-65 --> Pre-write hooks resolve symlinks and verify membership inside owned paths, blocking oracle edits even after turn-30 compaction drops prose rules. <!-- illustrative --> Replace brittle substring rules (which trip over variables named `token`) with structural checks tested on benign fixtures, log every refusal's rule ID, and cap repeat refusals so your blocked job stops cleanly instead of spinning. <!-- index: hooks; deterministic control -->

### Subagents and Context Isolation {#sec-9-7-3}

Child workers isolate noisy subtasks like log search when launched with a fresh window, their own manifest, a narrower grant, and a child ID linked to the parent trace. Cloning the parent's full transcript and grant repeats the full context overhead and keeps the same blast radius under a second name. No measured accuracy gains are established for subagent splits here, because isolation bounds context noise without raising task success on its own. <!-- index: subagents; context isolation -->

> **My Advice.** Before investing in microVMs for trusted internal repositories, deploy three deterministic hooks first. As of December 2026, I start every coding harness with a pre-write path hook that resolves symlinks and blocks edits outside owned paths or near hidden oracles, an outbound-effect gate that rejects ungranted commands and blocks blind retries after timeouts, and an exit-verdict hook that refuses exit 0 on empty diffs or unverified stubs [AUTHOR: approve]. <!-- spine --> Those three checks stop routine loop failures right away. Move up to container or microVM isolation the moment workers touch untrusted external inputs, untrusted dependencies, or multi-tenant hosts. <!-- index: My Advice -->
