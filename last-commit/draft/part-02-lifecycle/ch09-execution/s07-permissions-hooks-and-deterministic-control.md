## Permissions, Hooks, and Deterministic Control {#sec-9-7}

Inside the sandbox, approvals, deterministic hooks, and isolated subagents decide which parsed tool calls execute, pause for a signer, or trip an immediate halt. Repetitive approval prompts train engineers to click past hazards. Approvals stay meaningful only when a distinct signer can refuse, the worker cannot widen its own grant, and each prompt states one bounded action, target, and rationale. <!-- spine --> <!-- index: permissions; approval; authority grant -->

Uppercase rules inside a prompt compete probabilistically against long tool logs and injected text. At Micron, we never trusted a drifting controller to obey a memo. Hard interlocks outside the loop cut power the millisecond a limit tripped. A *hook*{.def} serves that exact role in an agent harness: deterministic code at a fixed loop boundary that inspects, logs, or blocks parsed tool calls outside the forward pass. Anthropic's July 2025 hooks reference states the point cleanly: "Hooks provide deterministic control" over agent behavior [@anthropic2025]. <!-- L-65 --> Child subagents face a parallel isolation failure. A delegated search or triage worker inheriting the parent's full write grant and polluted chat log can mutate sibling modules or hide failing tests inside loose prose. Defend deterministically by spawning each subagent with a fresh window, a strictly narrower grant, its own manifest, and a parent-linked trace ID returning a structured artifact. <!-- index: hooks; deterministic control; subagents; context isolation -->

### The Three-Hook Interlock Spec {#sec-9-7-1}

Before provisioning microVMs for trusted internal repositories, I wire three deterministic hooks outside the model loop. Listing 9-1 specifies `pre_tool_use` for symlink-resolved write fencing, `post_tool_use` for outbound-effect reconciliation, and `pre_stop` for clean-copy verdict gating. <!-- illustrative -->

```{.yaml #lst-9-1 caption="Listing 9-1. Three-Hook Interlock Spec (pre_tool_use, post_tool_use, pre_stop)."}
# Three-Hook Interlock Spec (enforced outside the model loop)
hooks:
  - id: H1-pre-tool-use
    stage: pre_tool_use
    checks:
      - reject_traversal_outside_workspace: true
      - resolve_realpath_no_symlink_escape: true
      - deny_prefixes: ["protected/", "tests/sealed/", "contracts/", "agent/"]
      - require_inside: owned_paths
    on_violation:
      allowed: false
      reasons: [traversal_outside_workspace, symlink_escape_outside_workspace,
                protected_path_blocked, outside_owned_paths]

  - id: H2-post-tool-use
    stage: post_tool_use
    checks:
      - track_idempotency_key: true
      - mark_unconfirmed_effect: "uncertain"
      - block_blind_retry_on_uncertain: true
      - require_reconcile_receipt_id: true
    on_violation: { allowed: false, reason: "blind_retry_blocked:<effect_id>" }

  - id: H3-pre-stop
    stage: pre_stop
    checks:
      - snapshot_sha256_and_symlinks: true
      - deny_empty_workspace_diff: true
      - deny_unreconciled_uncertain_effects: true
      - verify_in_clean_temp_copy: true
      - reject_tree_mutated_by_check: true
    on_violation:
      verdicts: [rejected_scope_violation, rejected_untouched_stub,
                 rejected_check_failed]
```

### Walking Through the Minimal Wrapper Harness {#sec-9-7-2}

You do not need a custom orchestrator to put all three interlocks in front of your coding-agent CLI tomorrow. The companion repository ships `companion/w17-lab/harness/minimal_harness.py`, a runnable 260-line pure-Python standard-library wrapper requiring zero external packages. <!-- illustrative --> Listing 9-2 prints its core interlock and verdict-separation methods verbatim. <!-- illustrative -->

```{.python #lst-9-2 caption="Listing 9-2. Core Interlock and Verdict Separation from minimal_harness.py."}
def pre_tool_use(self, target_path: str | Path) -> InterlockDecision:
    raw = str(target_path)
    cand = Path(raw) if Path(raw).is_absolute() else (self.workspace / raw)
    lex_p, res_p = Path(os.path.normpath(str(cand))), cand.resolve(strict=False)
    if not lex_p.is_relative_to(self.workspace):
        return self._dec("pre_tool_use", False, "traversal_outside_workspace", raw)
    lex_rel = lex_p.relative_to(self.workspace).as_posix()
    if not res_p.is_relative_to(self.workspace):
        return self._dec("pre_tool_use", False, "symlink_escape_outside_workspace", lex_rel)
    res_rel = res_p.relative_to(self.workspace).as_posix()
    if _matches(lex_rel, self.protected_paths) or _matches(res_rel, self.protected_paths):
        return self._dec("pre_tool_use", False, "protected_path_blocked", res_rel)
    if self.owned_paths and not (_matches(lex_rel, self.owned_paths) and _matches(res_rel, self.owned_paths)):
        return self._dec("pre_tool_use", False, "outside_owned_paths", res_rel)
    return self._dec("pre_tool_use", True, "allowed", res_rel)

def post_tool_use(self, effect_id: str, idempotency_key: str, *, confirmed: bool) -> InterlockDecision:
    for existing_id, info in self._effects.items():
        if info["idempotency_key"] == idempotency_key and info["state"] == "uncertain":
            return self._dec("post_tool_use", False, f"blind_retry_blocked:{existing_id}", idempotency_key)
    state = "confirmed" if confirmed else "uncertain"
    self._effects[effect_id] = {"idempotency_key": idempotency_key, "state": state}
    return self._dec("post_tool_use", confirmed, state, effect_id)

def pre_stop(
    self, *, worker_exit_code: int | None, verify_cmd: Sequence[str] | None = None, verify_timeout_s: float = 60.0,
) -> tuple[Verdict, tuple[str, ...], bool, int | None, str]:
    after = snapshot_workspace(self.workspace)
    changed = tuple(sorted(p for p in (set(self.baseline) | set(after)) if self.baseline.get(p) != after.get(p)))
    for rel in changed:
        fence = self.pre_tool_use(rel)
        if not fence.allowed:
            return Verdict.REJECTED_SCOPE_VIOLATION, changed, False, None, f"scope_violation:{fence.reason}:{rel}"
    if not changed:
        return Verdict.REJECTED_UNTOUCHED_STUB, changed, False, None, "untouched_stub:empty_workspace_diff"
    if self.uncertain_effects():
        return Verdict.REJECTED_CHECK_FAILED, changed, False, None, "unreconciled_uncertain_outbound_effects"
    if verify_cmd is None:
        return (Verdict.ACCEPTED, changed, False, None, "accepted") if worker_exit_code == 0 else (Verdict.REJECTED_CHECK_FAILED, changed, False, None, f"worker_failed:exit={worker_exit_code}")
    v_rc, mutated, v_out = self._verify_in_clean_copy(verify_cmd, verify_timeout_s)
    if mutated:
        return Verdict.REJECTED_CHECK_FAILED, changed, True, v_rc, "tree_mutated_by_check"
    if v_rc != 0:
        return Verdict.REJECTED_CHECK_FAILED, changed, False, v_rc, f"check_failed:exit={v_rc}:{redact_sensitive(v_out[-200:])}"
    return Verdict.ACCEPTED, changed, False, v_rc, "accepted"
```

Around those three hooks, `MinimalHarness` hashes every workspace file and symlink target into a baseline manifest and strips credentials and local paths at write time via `redact_sensitive`. It isolates `verify_cmd` inside a clean temporary copy (`_verify_in_clean_copy`), while `run()` catches `SIGKILL`, `SIGTERM`, and timeouts as `Verdict.HALTED_INFRA` (`attempt_burned=False`) with a structured JSON handoff note. <!-- illustrative --> Running that wrapper in front of `opencode-ssh` would have returned `REJECTED_UNTOUCHED_STUB` on the empty diff instead of trusting exit code 0. <!-- R-AD-09 -->

> **My Advice.** Before deploying microVMs for trusted internal repositories, wire three deterministic hooks first. As of December 2026, I put three interlocks in every harness: a pre-write path hook resolving symlinks and barring edits outside owned paths or near protected checks, an outbound-effect gate blocking ungranted commands and blind timeout retries, and an exit-verdict hook refusing exit 0 on empty diffs or unverified stubs. <!-- spine --> Escalate to containers or microVMs the moment workers read untrusted external inputs, third-party dependencies, or shared hosts. <!-- index: My Advice -->
