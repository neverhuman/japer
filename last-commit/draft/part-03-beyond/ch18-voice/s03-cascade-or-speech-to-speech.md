## Cascade or Speech-to-Speech? {#sec-18-3}

Architects split over chaining separate recognition, reasoning, and synthesis stages versus feeding raw waveforms straight through one native audio model. <!-- index: cascade architecture; speech-to-speech -->

### What Each Gives Up {#sec-18-3-1}

Direct speech-to-speech models make a strong engineering case. Collapsing three services into one removes intermediate serialization hops, avoids transcription lag on trailing words, and preserves acoustic cues that plain text strips away. Hesitation, sharp urgency, rising irony, and emphatic stress all travel intact into the same weights that plan the answer. A cascaded pipeline surrenders those non-lexical signals at the text boundary unless auxiliary tags carry them across. Worse, an early recognition error hardens into prose that the reasoning stage treats as ground truth.

### Where a Text Boundary Helps Verification {#sec-18-3-2}

Cascades survive in agent systems because an explicit text seam lets independent checkers intervene before any side effect fires. Think of inspectable intermediate bytecode standing ahead of an opaque runtime blob. Checking a spoken request to flush a production cache against a typed allowlist stays straightforward when words sit as text between ear and dispatcher. Replay, diffing, regression tracking, and deterministic filtering all hook cleanly onto that border. Native audio systems can emit parallel transcripts, yet the waveform pathway itself remains harder to audit and block reliably. Table 18-1 compares five structural properties across both designs.

Table: Table 18-1. Architectural trade-offs between a cascaded pipeline and direct speech-to-speech.

| Property | Cascade (ASR to model to TTS) | Direct speech-to-speech |
| ------------ | --------------------------------- | --------------------------------- |
| Intermediate boundary | Inspectable text seam | Latent audio tokens |
| Interrupt logging | Exact spoken versus unspoken text | Needs post-hoc alignment |
| Latency hops | Extra chunking and handoffs | Fewer serialization hops |
| Prosody cues | Dropped unless tagged separately | Preserved directly in audio |
| Deterministic gates | Native typed policy hooks | Harder pre-dispatch filtering |

> **My Advice.** Dated December 11, 2026. <!-- spine --> Voice is the final frontier, and three concrete architectural problems unlock the Jarvis-style cockpit engineers want: durable conversational memory across sessions, nested reasoning loops that answer quick operational questions instantly while escalating complex ones cleanly, and compact reasoning models that map directly from internal acoustic and phoneme representations to structured responses instead of bottlenecking through plain speech-to-text transcription. Until native audio models expose deterministically gateable intermediates, I still default to a cascade with an explicit text boundary whenever speech triggers gated tools. Revisit that gate once direct speech-to-response models expose inspectable pre-dispatch receipts. <!-- spine --> <!-- index: My Advice -->
