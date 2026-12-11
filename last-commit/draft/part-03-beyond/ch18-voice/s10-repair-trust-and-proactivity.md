## Repair, Trust, and Proactivity {#sec-18-10}

Uninvited speech spends more human attention than an unread message, because hearing runs strictly in series and preempts whatever thought currently holds the listener.

### Correcting a Misunderstanding {#sec-18-10-1}

Forcing someone to repeat an entire multi-clause instruction after one misheard token erodes trust immediately. Build targeted slot repair directly into turn management instead. Changing a region name, lookback window, or target service should overwrite only the disputed argument in working intent while preserving every settled constraint intact. Append each correction as a new event inside the conversation record instead of mutating or erasing the prior entry. Keeping both the flawed initial parse and the follow-up repair reveals how drift entered and supplies realistic failure pairs for later evaluation suites. <!-- index: conversational repair -->

### When the System Should Speak First {#sec-18-10-2}

Early mixed-initiative interaction dates back to Carbonell in 1970, and Horvitz later published decision-theoretic principles for guiding proactive user interfaces under uncertainty [@horvitz1999]. <!-- L-Ch18-7 --> Horvitz evaluated those ideas on a visual desktop scheduling interface, whereas an open-microphone voice agent breaks straight into live room attention with nowhere to glance away. Speak first only when expected value beats interruption cost. Three triggers clear that bar, an imminent deadline breach, a blocked gate, or an irreversible action awaiting approval. <!-- index: proactivity -->

### When It Should Stay Silent {#sec-18-10-3}

A desktop notification badge sits harmlessly inside peripheral vision until you finish your current step. Spoken status chatter seizes attention on the spot. Route routine heartbeat updates, low-urgency summaries, uncertain parses, and recoverable background retries to an asynchronous text feed. Total silence carries an opposite failure mode whenever nobody watches a screen during a slow-burning outage. Pair quiet defaults with escalation thresholds that speak once urgency crosses a line. I prefer scanning ten silent text notes to losing focus over one premature spoken alert [AUTHOR: approve]. <!-- illustrative -->
