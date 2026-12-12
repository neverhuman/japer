## The Interruption {#sec-18-7}

Halting a speaking agent cleanly and logging the exact syllable where playback stopped prevents downstream turns from acting on words the listener never heard. <!-- index: floor control -->

### Floor Control {#sec-18-7-1}

User speech that cuts across active system playback to reclaim the floor is *barge-in*{.def}. <!-- index: barge-in --> Speakers overlap routinely with brief backchannels like "mm-hmm" to encourage continuation rather than take the turn [@sacks1974]. Treating every microphone spike as a hard stop causes jarring cutoffs on coughs and desk bumps. Reliable floor control layers acoustic echo cancellation to subtract speaker output from capture alongside dynamic hangover timers separating quick backchannels from sustained speech.

### Stopping Mid-Sentence {#sec-18-7-2}

Once a real floor claim confirms, cancellation travels backward across Figure 18-2. Flush the audio playback ring buffer so the speaker drops quiet immediately, abort queued synthesis frames, and halt speculative reasoning streams before they dispatch stale reads. Any tool call already in flight needs explicit lifecycle tracking (completed, canceled safely, or still running asynchronously) so the next turn reads ground-truth state.

### What Was Said and What Was Not {#sec-18-7-3}

Pressing stop on streaming chat leaves a visible line on screen shared by human and agent. Canceled speech leaves zero visible edge unless the runtime maps its playback cursor back onto synthesized tokens. When you interrupt an alert readout mid-list saying "mute that one," splitting delivered audio from buffered unspoken text keeps downstream reasoning from binding "that one" to an unheard item waiting in memory. <!-- illustrative -->

> **The Lab (constructed).** For order W-17, the operator checks nightly exports by voice through a full-duplex runtime. <!-- spine --> "Tell me which exports will miss their deadline." <!-- spine --> "Warn me once. Leave the queue alone." <!-- spine --> Before touching any backend service, the runtime starts a spoken read-back defining "once" as one alert per tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`, unaffected by replayed voice checks, queue polls, or forecast updates. <!-- spine --> Halfway through the read-back, the operator barges in to narrow the check to one region. The playback cursor locks and audio stops immediately. Inside its append-only log, the runtime records what was heard, the spoken text delivered to the room, and the unspoken text canceled mid-buffer. <!-- illustrative --> The policy gate checks the narrowed request against contract authority: spoken urgency cannot widen delegated grants, so it dispatches one read-only query leaving the export queue untouched and restricting future writes to the notification ledger. <!-- spine --> The turn stamps the deployed release digest, joining built artifact and active configuration. <!-- spine --> **Artifact:** one six-lane turn record and latency waterfall. <!-- illustrative --> <!-- index: The Lab (constructed) -->
