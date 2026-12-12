## Prompt Injection {#sec-19-2}

Agents reading external text encounter strings crafted to hijack tool calls because models process instructions and data on one shared token stream.

### Why It Is Unsolved {#sec-19-2-1}

No filter, prompt, or model prevents *prompt injection*{.def}, where untrusted text directs a model to override operator rules [@willison2022]. <!-- GAP-07 --> Simon Willison named the failure in September 2022 around Riley Goodside's examples, comparing it to unparameterized SQL concatenation [@willison2022]. Detectors raise attacker effort and catch noisy probes, yet without a structural boundary separating policy from retrieved tokens, missed payloads still cross.

### Direct and Indirect {#sec-19-2-2}

Autonomous pipelines face *indirect prompt injection*{.def}: hostile directives planted inside retrieved repository files, web pages, tickets, or customer fields [@greshake2023]. Unattended workers ingest third-party text continuously without a human reviewing each input. A dependency-issue comment can instruct a release-notes worker to call an attacker webhook whenever a summary runs. <!-- illustrative -->

### Contain, Do Not Detect {#sec-19-2-3}

Your reliable defense is *containment*{.def}: capping what credentials and sandboxes can reach regardless of what the model emits under Principles 5 and 6. <!-- spine --> When a hostile payload slips past every filter into a broad token, the action executes anyway. <!-- GAP-07 --> Restrict a log-reader agent to append-only summaries, and a poisoned stack trace hits permission denied instead of rebooting a node. <!-- illustrative --> <!-- index: prompt injection; indirect prompt injection; containment; GAP-07 -->
