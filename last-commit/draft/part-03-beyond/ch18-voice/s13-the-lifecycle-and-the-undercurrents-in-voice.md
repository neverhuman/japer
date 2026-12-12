## The Lifecycle and the Undercurrents in Voice {#sec-18-13}

Adding speech changes how intent arrives and how results return without adding a lifecycle stage or relaxing any undercurrent. <!-- spine --> Three undercurrents bite hardest here: Accountability, Security, and Economics.

### Where Voice Enters and Leaves the Lifecycle {#sec-18-13-1}

Under the lifecycle-and-undercurrents model [@reis2022], spoken turns enter at Intent and compile outward into typed contracts, while concise read-backs and alerts return from Verification, Integration, and Learning. <!-- L-05 spine --> Observability rides Section 18.9's six-lane record, Provenance rides the release-digest join, and Entropy tightens through Section 18.6's domain biasing. <!-- index: Entropy -->

### Accountability: A Spoken Instruction as a Signed One {#sec-18-13-2}

Treating speech like a signed operational instruction binds four controls: authenticated session ownership, concise read-back on consequential commands, a typed contract, and preservation in the six-lane causal record. <!-- spine --> That chain ties a named owner to every dispatched action without claiming statutory signature equivalence. <!-- index: Accountability -->

### Security: Who Is Speaking and Injected Audio {#sec-18-13-3}

An open microphone exposes an acoustic perception layer upstream of text prompt injection. Carlini and coauthors demonstrated on 2016-era pipelines that audio sounding like noise to nearby humans could transcribe into hidden commands [@carlini2016]. A raw voice waveform is not an authenticator. Session binding, voice-to-contract policy gates, and read-back confirmation scaled to blast radius block manipulated audio from mutating state, while Chapter 19's threat model and bounded worker identities cap what any voice session can reach. <!-- index: Security; injected audio -->

### Economics: Attention Saved Against Energy Spent {#sec-18-13-4}

Weigh the human attention reclaimed at Intent against continuous ASR energy, network transport, reasoning tokens, and synthesis compute [@simon1971]. <!-- L-07 spine --> Speech pays back when saved operator minutes outweigh steady device draw plus repair turns. Table 18-3 summarizes all six undercurrents for voice systems. <!-- index: Economics -->

Table: Table 18-3. How the six undercurrents apply to voice engineering systems.

| Undercurrent | Standing obligation in voice | Primary failure mode |
| -------- | -------- | -------- |
| Accountability | Bind session auth, read-back, and typed contract | Disputed spoken command with no owner |
| Security | Gate voice-to-contract actions and block audio injection | Ambient speech triggers state mutation |
| Provenance | Join six-lane log to deployed release digest | Action cannot be tied to active config |
| Observability | Log spoken versus canceled unspoken text on barge-in | Silent context split after interrupt |
| Economics | Compare reclaimed attention against audio and token cost | Chatter and retries drain attention |
| Entropy | Maintain domain lexicons and grammar-bounded slots | Identifier slips corrupt tool calls |

<!-- spine -->

> **Try It.** Time one spoken request to a voice interface with a stopwatch, from speech end to first audible word. Interrupt it mid-sentence, then inspect the logs to verify whether spoken and canceled unspoken text stay separated and whether any tool call crossed a typed contract gate. <!-- index: Try It -->
