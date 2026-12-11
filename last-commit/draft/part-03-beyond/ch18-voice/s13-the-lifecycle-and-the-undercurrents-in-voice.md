## The Lifecycle and the Undercurrents in Voice {#sec-18-13}

Adding a voice channel changes how intent arrives and how results return without creating an extra lifecycle stage or relaxing any standing undercurrents [DECISION: D-12]. <!-- spine -->

### Where Voice Enters and Leaves the Lifecycle {#sec-18-13-1}

Using the lifecycle-and-undercurrents framing borrowed from Reis and Housley, interactive speech attaches cleanly to existing stage boundaries [@reis2022]. <!-- L-05 spine --> Spoken requests enter directly at Intent and compile outward into typed contracts. Concise spoken summaries, alerts, and read-backs return from Verification, Integration, and Learning. Observability lives inside section 18.9's six-lane record, Provenance rides its Asset Note join to the deployed release, and Entropy surfaces wherever section 18.6's domain biasing reduces vocabulary ambiguity. <!-- index: Entropy -->

### Accountability: A Spoken Instruction as a Signed One {#sec-18-13-2}

Accountability poses one question, "Which person answers for this change?" <!-- spine --> In engineering terms, treating speech like a signed instruction binds four controls, authenticated session ownership, concise read-back, a typed contract, and preservation in the causal record. That stack ties an accountable owner to each call without claiming statutory signature equivalence. <!-- index: Accountability -->

### Security: Who Is Speaking and Injected Audio {#sec-18-13-3}

Security asks, "What can this agent reach, and what can reach it?" <!-- spine --> Unlike an email intake bridge carrying persistent authenticated text, an open microphone exposes an acoustic perception layer upstream of text prompt injection. Following Vaidya and coauthors' 2015 proof of concept, Carlini and coauthors showed on 2016-era pipelines that audio sounding like noise to nearby listeners could still transcribe into hidden commands [@carlini2016]. <!-- L-Ch18-8 --> Those classic experiments define an attack class, never a score against JSR or ISR. <!-- L-Ch18-8 --> A raw voice waveform isn't an authenticator. Session binding and gated confirmation stop a manipulated loudspeaker command from mutating state, while tiering friction to blast radius keeps harmless reads quick. Even then, only Chapter 19's threat model, distinct worker identities, and bounded grants cap what an inherited voice session can reach. <!-- index: Security; injected audio -->

### Economics: Attention Saved Against Energy Spent {#sec-18-13-4}

Economics asks, "What did a validated outcome cost in attention, time, tokens, compute and energy?" <!-- spine --> Compare the scarce human attention reclaimed at the front of the loop against continuous recognition energy, wireless transport, reasoning tokens, and synthesis compute [@simon1971]. <!-- L-07 spine --> Speech pays back its footprint when saved operator minutes outweigh steady device draw plus repair turns. <!-- index: Economics -->

> **Try It.** Time one spoken request to a voice interface with a stopwatch, from speech end to its first audible word. Compare that number against the vendor's published latency claim, and list every stage left out. <!-- index: Try It -->
