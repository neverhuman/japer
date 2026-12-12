## Repair, Trust, and Proactivity {#sec-18-10}

Uninvited speech spends more human attention than an unread message because hearing runs in series and preempts whatever thought you hold.

### Correcting a Misunderstanding {#sec-18-10-1}

Forcing an engineer to repeat a multi-clause command after one misheard token destroys trust quickly. Build targeted slot repair into turn management so correcting a region, window, or service overwrites only the disputed field while keeping settled constraints intact. Append every correction as a new log event rather than overwriting prior turns so both the initial slip and the repair feed future eval packs. <!-- index: conversational repair -->

### When the System Should Speak First {#sec-18-10-2}

Mixed-initiative interaction traces back to Carbonell in 1970, and Horvitz formalized decision-theoretic rules for proactive assistance under uncertainty [@horvitz1999]. An open voice agent breaks straight into room attention with nowhere to look away, so speak first only when expected value beats interruption cost: an imminent deadline breach, a blocked release gate, or an irreversible action awaiting approval. <!-- index: proactivity -->

### When It Should Stay Silent {#sec-18-10-3}

Route routine heartbeats, low-urgency summaries, uncertain parses, and recoverable retries to an asynchronous text feed. Pair quiet defaults with explicit escalation rules so a slow-burning outage still breaks silence once severity crosses a threshold. I prefer scanning ten quiet text notifications to losing focus over one premature spoken alert. <!-- illustrative -->
