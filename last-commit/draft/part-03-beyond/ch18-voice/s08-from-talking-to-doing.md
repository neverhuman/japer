## From Talking to Doing {#sec-18-8}

Spoken requests compile into the exact same typed contract and cross the exact same independent gate as typed requests, because vocal urgency signals priority without granting permission. Interactive dialogue runs on a sub-second clock while real engineering jobs take seconds or minutes. Split those two speeds deliberately with nested reasoning loops. Let the fast front loop acknowledge intent, confirm arguments against scoped working memory, answer cached lookups, and handle barge-in immediately. Escalate builds, deep root-cause traces, migrations, and queue scans to asynchronous background workers with tracked task handles so the microphone returns to silence cleanly.

*Conversational grounding*{.def} is the process by which speaker and listener verify mutual understanding well enough for the task at hand, distinct from retrieval or symbol grounding. <!-- index: conversational grounding; voice-to-workplan orchestration --> Clark and Brennan mapped how each medium changes grounding costs [@clark1991]. A terminal shows your exact command string before you press Enter. Speech disappears the instant you say it, so voice systems substitute a *read-back*{.def}: a concise spoken restatement of parsed action, target scope, and constraints before dispatch. <!-- index: read-back -->

Voice-to-workplan orchestration turns a spoken instruction into an executable work order across four deterministic steps. First, the turn parser resolves pronouns and service names strictly against delivered audio and the active project's scoped memory, rejecting references to canceled unspoken text. Second, a policy classifier tags blast radius: harmless reads run immediately, bounded repository edits require a spoken read-back naming exact paths and constraints, and production mutations or grant expansions fail closed until confirmed through an authenticated terminal or approval UI. Third, once you confirm the read-back aloud, the cockpit compiles a signed YAML work order (Listing 18-1) pinned to the active session, release digest, and six-lane turn hash. <!-- spine --> Fourth, the work order enters the exact same harness, worktree isolation, and protected oracle as any typed contract from Chapters 7 and 11. <!-- spine --> Speaking louder never widens a read-only grant, and I reject any design where a polite spoken "yes" bypasses the protected oracle. <!-- spine --> <!-- index: contract; oracle -->

```{#lst-18-1 .yaml caption="Listing 18-1. Voice Work-Order Schema (voice-workorder.yaml)."}
# voice-workorder.yaml: compiled from a read-back-confirmed spoken instruction
work_order_id: wo-voice-20261212-0942
origin:
  channel: voice_cockpit
  speaker_session: auth-session-oncall-04
  turn_hash: sha256:6c1e8b4d2a9f70e3c51b8d4a2f9e6c1a7b3d5e8f0a2c4b6d8e1f3a5c7b9d0e2f
  deployed_release_digest: sha256:4a9b1c2d3e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b
memory_scope:
  project: nightly-export-watcher
  isolated_from_other_tasks: true
  pronoun_binding_source: delivered_speech_only
read_back:
  spoken_summary: "Check us-east export lag for order W-17, read-only, queue untouched."
  confirmed_by_speaker: true
  interrupted_prior_buffer_excluded: true
grant:
  allowed_tools: [export_lag_query]
  writable_paths: []
  queue_access: read_only
  escalation_required_for: [queue_write, deploy_activate, grant_widen]
verification:
  oracle: protected-read-only-policy-gate
  dispatch_mode: async_background_worker
```
