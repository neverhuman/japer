## From Talking to Doing {#sec-18-8}

Spoken requests compile into the exact same typed contract and cross the exact same independent gate as typed requests, because vocal urgency signals priority without granting permission.

Imagine saying “prepare the rollback,” then interrupting with “only for staging.” Save the work order as a draft with its environment unresolved until the correction arrives. Read back the target and the proposed action together. An approval applies to that revision alone. The next session can recover the agreed target, who approved it and whether execution started. A transcript by itself cannot tell a fresh worker whether it should resume, reconcile, or wait.

### Two Speeds: Fast Talk, Slow Work {#sec-18-8-1}

Interactive dialogue runs on a sub-second clock while real engineering jobs take seconds or minutes. Split those two speeds deliberately with nested reasoning loops. Let the fast front loop acknowledge intent, confirm arguments, recall session memory, answer cached lookups, and handle barge-in immediately. Escalate builds, deep root-cause traces, migrations, and queue scans to asynchronous background workers with tracked task handles so the microphone returns to silence cleanly.

### Grounding and Read-Back {#sec-18-8-2}

*Conversational grounding*{.def} is the process by which speaker and listener verify mutual understanding well enough for the task at hand, distinct from retrieval or symbol grounding. <!-- index: conversational grounding --> Clark and Brennan mapped how each medium changes grounding costs [@clark1991]. A terminal shows your exact command string before you press Enter. Speech disappears the instant you say it, so voice systems substitute a *read-back*{.def}: a concise spoken restatement of parsed action, target scope, and constraints before dispatch. <!-- index: read-back --> Reading back target environment, scope, and read-only mode catches costly misparses before any consequential command runs.

### The Same Contract and the Same Gate {#sec-18-8-3}

Read-back checks shared intent, while delegated authority and verification enforce Chapter 7 and Chapter 11's rules. <!-- spine --> Every actionable utterance compiles to a typed contract inspected by an independent gate, so speaking louder never widens a read-only grant. <!-- spine --> Scale read-back weight to blast radius: keep harmless reads frictionless, require concise read-back on mutating commands, and enforce explicit human approval on irreversible actions. I reject any design where a polite spoken "yes" bypasses the protected oracle. <!-- spine --> <!-- index: contract; oracle -->
