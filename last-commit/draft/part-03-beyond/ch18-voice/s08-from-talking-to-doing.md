## From Talking to Doing {#sec-18-8}

Spoken requests must compile into the same typed contract and cross the same independent gate as typed requests, because fluent dialogue signals urgency without supplying permission.

### Two Speeds: Fast Talk, Slow Work {#sec-18-8-1}

Interactive speech runs on a tight synchronous clock, while real engineering jobs take seconds or minutes. Separate those two speeds deliberately. Let the front loop acknowledge intent, confirm parameters, answer cached lookups, and handle interruptions without waiting on builds, migrations, or queue scans. Dispatch slower work onto asynchronous background jobs with explicit task handles so the agent can report progress later while returning the microphone to silence right away.

### Grounding and Read-Back {#sec-18-8-2}

In dialogue research, *conversational grounding*{.def} is the coordination by which speaker and listener establish mutual belief that an utterance was understood well enough for current purposes, a distinct meaning from retrieval grounding or symbol grounding. <!-- index: conversational grounding --> Building on earlier grounding work by Clark and Schaefer in 1989, Clark and Brennan mapped how each medium changes grounding constraints and costs [@clark1991]. <!-- L-Ch18-5 --> A command line holds a persistent text string right before you press Enter. Speech disappears the instant it leaves your mouth, so voice interfaces substitute a *read-back*{.def}, a concise spoken restatement of parsed intent, scope, and constraints offered for confirmation before dispatch. <!-- index: read-back --> Reading back recipient, scope, and read-only mode catches slips cheaply before launching an asynchronous backlog report.

### The Same Contract and the Same Gate {#sec-18-8-3}

Read-back checks shared understanding, while delegated authority and verification still follow the rules of Chapter 7 and Chapter 11. <!-- spine --> Every actionable utterance resolves to a typed contract checked by an independent gate, so speaking louder or more urgently can't widen a read-only grant like the one enforced in the lab box. <!-- spine --> Irreversible effects still demand explicit human approval in place of a rehearsed way back. <!-- spine --> Scale read-back weight to blast radius, because heavy confirmation on harmless reads burns the attention you wanted to save. I reject any design where a polite voice confirmation skips the protected oracle [AUTHOR: approve]. <!-- spine --> <!-- index: contract; oracle -->
