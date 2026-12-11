## Prompt Injection {#sec-19-2}

Agents reading external text encounter strings built to hijack tool calls, because models mix instructions with data.

### Why It Is Unsolved {#sec-19-2-1}

No filter, prompt, or model is presented here as preventing *prompt injection*{.def}, where untrusted text directs a model to override operator rules [VERIFY]. <!-- GAP-07 L-27 --> Simon Willison coined the label in September 2022 around Riley Goodside's examples, comparing text inputs to unparameterized SQL concatenation [@willison2022]. <!-- L-27 --> Classifiers catch noisy attacks and raise attacker effort, yet unlike prepared database statements, statistical token streams carry no structural delimiter between operator rule and retrieved string, so missed payloads still pass.

### Direct and Indirect {#sec-19-2-2}

Autonomous jobs face *indirect prompt injection*{.def}, directives hidden inside retrieved files, web pages, tickets, or customer fields [@greshake2023]. <!-- L-28 --> Unattended workers pull third-party text continuously across repositories and queues without a human typing each request. A dependency-issue comment can instruct your documentation agent to append a hostile webhook URL whenever a release summary runs. <!-- illustrative --> Direct injection persists inside multi-tenant tools whose interactive callers lack host privileges.

### Contain, Do Not Detect {#sec-19-2-3}

Your working defense is *containment*{.def}, capping what an environment and credential reach regardless of model output under Principles 5 and 6. <!-- spine --> When a hostile payload slips past a detector into a worker holding a broad token, the action fires anyway. <!-- GAP-07 --> Restrict your log-reader agent to append-only summaries, and a hostile stack trace hits a permission denial instead of triggering a reboot. <!-- illustrative --> Legitimate restarts then require a separate identity with its own approval gate. <!-- index: prompt injection; indirect prompt injection; containment; GAP-07 -->
