## Cascade or Speech-to-Speech? {#sec-18-3}

Architects choose between cascading separate recognition, reasoning, and synthesis stages versus direct voice-to-reasoning paths operating straight on internal audio representations. <!-- index: cascade architecture; speech-to-speech -->

### What Each Gives Up {#sec-18-3-1}

Direct voice-to-reasoning paths cut serialization hops, avoid trailing transcription lag, and preserve prosody cues like hesitation, urgency, and stress that plain text strips away. Mapping internal acoustic and phoneme representations directly into structured reasoning also avoids cascading errors where an early ASR slip hardens into false ground truth.

### Where a Text Boundary Helps Verification {#sec-18-3-2}

Cascades remain the practical default for gated engineering tools because an inspectable text seam lets deterministic checkers block risky commands before dispatch. Replay, diffing, allowlists, and exact spoken-versus-unspoken logging all hook cleanly onto that boundary, whereas raw latent audio paths stay harder to audit reliably. Table 18-1 compares both designs.

Table: Table 18-1. Architectural trade-offs between a cascaded pipeline and direct speech-to-speech.

| Property | Cascade (ASR to model to TTS) | Direct voice-to-reasoning |
| ------------ | --------------------------------- | --------------------------------- |
| Intermediate boundary | Inspectable text seam | Latent acoustic or phoneme tokens |
| Interrupt logging | Exact spoken versus unspoken text | Needs post-hoc alignment |
| Latency hops | Extra chunking and handoffs | Fewer serialization hops |
| Prosody cues | Dropped unless tagged separately | Preserved directly in audio |
| Deterministic gates | Native typed policy hooks | Harder pre-dispatch filtering |

> **My Advice.** Dated December 11, 2026. <!-- spine --> Voice is the frontier interface, and three systems problems unlock a true Jarvis-style cockpit: durable conversational memory across sessions, nested reasoning loops that pair a fast operational reflex with deep background escalation, and compact reasoning models that map directly from internal acoustic and phoneme representations to structured responses without bottlenecking through plain transcription. Until direct audio-to-reasoning models expose inspectable pre-dispatch receipts, keep a deterministic contract seam ahead of every tool call. <!-- spine --> <!-- index: My Advice -->
