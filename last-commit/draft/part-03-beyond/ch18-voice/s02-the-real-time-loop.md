## The Real-Time Loop {#sec-18-2}

A *real-time speech loop*{.def} overlaps streaming recognition, turn control, nested reasoning with memory, and streaming synthesis because sequential stage waits stack pause delay past natural conversation. <!-- spine --> <!-- index: speech loop; streaming recognition -->

### The Ear: Streaming Recognition {#sec-18-2-1}

Streaming speech recognition ingests short audio frames and emits partial hypotheses while you are still talking. You trade upfront certainty for conversational speed. Explicit stability flags separate locked prefixes from tentative trailing words so downstream stages receive early context without firing premature tool calls.

### The Turn: Who Has the Floor {#sec-18-2-2}

Deciding when a speaker has yielded the floor rather than pausing mid-thought is *endpointing*{.def}. <!-- index: endpointing --> Sacks, Schegloff, and Jefferson showed that human speakers coordinate around transition-relevance places so gaps and overlaps stay brief [@sacks1974]. Cut the pause timer too tight and the agent interrupts mid-clause. Stretch it too wide and every reply drags. Push-to-talk switches remove endpointing ambiguity at the cost of hands-free flow.

### The Mind: Reasoning Under a Deadline {#sec-18-2-3}

A production voice cockpit relies on **nested reasoning loops** paired with durable **conversational memory** across sessions. A fast reflex loop answers quick operational lookups, recalls active incidents and prior decisions from memory, and streams an immediate spoken confirmation inside your latency budget. When a request demands multi-file planning, deep log correlation, or code generation, that reflex layer escalates cleanly to asynchronous background workers rather than freezing the speaking channel.

### The Voice: Streaming Synthesis {#sec-18-2-4}

Streaming text-to-speech pulls opening phrase chunks directly from incremental reasoning tokens and plays audio before the full reply finishes generating. <!-- index: streaming synthesis --> Figure 18-2 maps all seven runtime stages from capture to playback alongside component bounds, open end-to-end targets, and a six-lane interrupted turn slice. Watch the vertical interrupt cut splitting spoken audio from buffered unspoken text.

![Figure 18-2. Stages of the real-time voice loop with project-reported component timings, unrun end-to-end targets, and an illustrative interrupted six-lane turn slice, from records dated December 4 to 10, 2026.](../figures/ch18/fig-18-2-loop-latency-record.svg){#fig-18-2 alt="Two stacked panels connected by a vertical interrupt line. The top panel shows seven boxes left to right for capture, transport, streaming ASR, turn control, reasoning, streaming TTS, and playback, with solid forward arrows and a dashed return arrow labeled barge-in cancels output. Badges under the boxes mark reported component bounds, including 160 ms ASR chunks, 160 to 900 ms turn hangover, and 82.9 ms M4 or 87.0 ms Zen 2 TTS time to first audible audio, while transport, reasoning, and acoustic playback carry target or unrun tags and a legend states no measured end-to-end acoustic bar exists because E-6b is not run. The bottom panel shows six aligned horizontal lanes labeled heard, known, thought, did, said, and meta for one illustrative interrupted turn, where the vertical interrupt line splits the said lane into a solid spoken segment and a hatched unspoken segment while meta marks interrupt logged and did holds a read-only query."}
