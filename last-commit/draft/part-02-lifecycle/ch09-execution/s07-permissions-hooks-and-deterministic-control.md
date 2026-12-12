## Permissions, Hooks, and Deterministic Control {#sec-9-7}

Inside the sandbox, approvals, deterministic hooks, and isolated subagents decide which parsed tool calls execute, pause for a signer, or trip an immediate halt. Repetitive approval prompts train engineers to click past hazards. Approvals stay meaningful only when a distinct signer can refuse, the worker cannot widen its own grant, and each prompt states one bounded action, target, and rationale. <!-- spine --> <!-- index: permissions; approval; authority grant -->

Uppercase rules inside a prompt compete probabilistically against long tool logs and injected text. At Micron, we never trusted a drifting controller to obey a memo. Hard interlocks outside the loop cut power the millisecond a limit tripped. A *hook*{.def} serves that exact role in an agent harness: deterministic code at a fixed loop boundary that inspects, logs, or blocks parsed tool calls outside the forward pass. Anthropic's July 2025 hooks reference states the point cleanly: "Hooks provide deterministic control" over agent behavior [@anthropic2025]. <!-- L-65 --> Child subagents isolate noisy tasks like log search only when spawned with a fresh window, their own manifest, a narrower grant, and a child ID linked to the parent trace. <!-- index: hooks; deterministic control; subagents; context isolation -->

### The Three-Hook Interlock Spec {#sec-9-7-1}

Before provisioning microVMs for trusted internal repositories, wire three deterministic hooks outside the model loop. The YAML spec below captures all three interlocks: symlink-resolved write fencing, outbound-effect reconciliation, and exit-0 untouched-stub rejection: <!-- illustrative -->

```yaml
# 3-Hook Interlock Spec (enforced outside the model loop)
hooks:
  - id: H1-pre-write-scope
    stage: pre_tool_call
    matcher: [write_file, edit_file, patch_apply]
    checks:
      - resolve_realpath_no_symlink_escape: true
      - require_inside: owned_write_paths
      - deny_prefixes: ["tests/sealed/", "contracts/", "agent/", ".github/workflows/"]
    on_violation: { action: block, log_rule_id: true, max_refusals_before_halt: 3 }

  - id: H2-outbound-effect-gate
    stage: pre_tool_call
    matcher: [sink_send, http_post, shell_exec]
    checks:
      - verify_grant_allows_action: true
      - require_ledger_entry_status: ["pending", "reconciled"]
      - deny_retry_from_status: "unknown_outcome"
    on_violation: { action: halt_for_reconciliation, revoke_grant: false }

  - id: H3-exit-verdict-gate
    stage: post_worker_exit
    checks:
      - deny_exit_zero_on_empty_diff: true
      - deny_assertion_count_drop: true
      - run_independent_verifier: "pytest tests/sealed/"
    on_violation: { state: "failed", never_promote_exit_zero: true }
```

### A Minimal Wrapper Harness in Twenty-Five Lines {#sec-9-7-2}

You do not need a custom orchestrator to put those interlocks in front of your existing CLI coding agent tomorrow. This minimal Python wrapper pins the worktree, enforces scope after the worker exits, rejects untouched stubs, and hands the final verdict to an independent check outside the worker's write path: <!-- illustrative -->

```python
import pathlib, subprocess, sys

def run_leaf(worktree: pathlib.Path, owned: set[str], worker_cmd: list[str], verify_cmd: list[str]) -> str:
    head_before = subprocess.check_output(["git", "-C", str(worktree), "rev-parse", "HEAD"], text=True).strip()
    proc = subprocess.run(worker_cmd, cwd=worktree, capture_output=True, text=True, timeout=600)
    changed = subprocess.check_output(
        ["git", "-C", str(worktree), "diff", "--name-only", head_before], text=True
    ).splitlines()
    if not changed:                                             # H3: reject exit-0 untouched stub
        return "blocked:empty_diff"
    for rel in changed:                                         # H1: symlink-safe owned-path fence
        resolved = (worktree / rel).resolve().relative_to(worktree.resolve()).as_posix()
        if resolved not in owned or resolved.startswith(("tests/sealed/", "agent/", "contracts/")):
            subprocess.run(["git", "-C", str(worktree), "checkout", "--", rel], check=True)
            return f"failed:scope_violation:{resolved}"
    if proc.returncode != 0:
        return f"failed:worker_exit_{proc.returncode}"
    verdict = subprocess.run(verify_cmd, cwd=worktree, capture_output=True, text=True, timeout=300)
    return "completed_verified" if verdict.returncode == 0 else "failed:verifier_rejected"
```

That 19-line wrapper alone would have caught the `opencode-ssh` untouched-stub exit on the spot instead of promoting exit code 0 to green. <!-- R-AD-09 -->

> **My Advice.** Before deploying microVMs for trusted internal repositories, wire three deterministic hooks first. As of December 2026, I put three interlocks in every harness: a pre-write path hook resolving symlinks and barring edits outside owned paths or near protected checks, an outbound-effect gate blocking ungranted commands and blind timeout retries, and an exit-verdict hook refusing exit 0 on empty diffs or unverified stubs. <!-- spine --> Escalate to containers or microVMs the moment workers read untrusted external inputs, third-party dependencies, or shared hosts. <!-- index: My Advice -->
