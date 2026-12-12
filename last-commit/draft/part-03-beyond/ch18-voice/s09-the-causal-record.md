## The Causal Record {#sec-18-9}

A bare transcript cannot explain why a voice agent acted because it drops retrieved memory, canceled speech, tool dispatch, and the deployed release configuration. <!-- index: Observability -->

### Six Lanes {#sec-18-9-1}

A *causal conversation record*{.def} is a single-writer, append-only, hash-chained multi-lane log joining every signal behind a spoken turn. <!-- index: causal conversation record; hash chain --> In ISR, the six lanes are `heard`, `known`, `thought`, `did`, `said`, and `meta` [@isr-readme]. <!-- R-VX-07 --> Haber and Stornetta introduced hash-chaining for tamper-evident timestamping so retroactive edits break downstream digests [@haber1991]. Anchoring a head hash externally gives tamper-evident ordering without verifying speaker identity or ensuring transcript accuracy. Separate revocable raw audio from structural metadata governed by explicit consent and redaction flags.

### Joining a Conversation to a Release {#sec-18-9-2}

Following Chapter 12's identity rule, two timelines intersect whenever speech triggers work: engineering history and live operator dialogue. <!-- spine --> Stamp each turn's `meta` lane with the deployed release digest, hashing both built artifact and active runtime configuration. <!-- spine --> Figure 18-6 traces an interrupted turn across all six lanes down to that join key, showing entry three splitting spoken audio from canceled text ahead of the narrowing interrupt. <!-- index: release digest -->

![Figure 18-6. Illustrative interrupted turn across the six lanes of a single-writer hash-chained conversation record, joined to the digest of the deployed release.](../figures/ch18/fig-18-6-six-lane-record.svg){#fig-18-6 alt="A structured timeline diagram showing five sequential log entries labeled e1 through e5 connected along the top by hash-chain arrows h0 to h4 across six horizontal lanes labeled heard, known, thought, did, said, and meta. Entry e1 logs a generic spoken status request in heard and a local-only consent flag in meta. Entry e2 logs read-only scope in known and a drafted read-back in thought. Entry e3 splits the said lane into a shaded spoken text delivered box and a hatched unspoken text canceled at hard interrupt box. Entry e4 logs the narrowing interrupt in heard and an interrupt event with redaction slot note in meta. Entry e5 logs a gated read-only call with zero writes in did and links downward through a highlighted vertical join line labeled shared identity key to a bottom band reading engineering history deployed release digest, built artifact plus configuration."}

### Reconstructing an Action {#sec-18-9-3}

Call-center logs keep only `heard` and `said`, leaving agent decisions opaque. Walking backward from `did` through split `said`, `thought`, `known`, `heard`, and the deployed release digest separates a silent config drift from a misheard identifier [@haber1991].

> **Asset Note.** Spoken words vanish unless captured beside what the system recalled, left unspoken, and dispatched. Joining the six-lane causal log to the deployed release digest turns live dialogue into auditable intent provenance that the organization retains after the call ends. <!-- spine --> <!-- index: Provenance; Asset Note -->

### What Survives the Conversation? {#sec-18-9-4}

Remember the operator’s preferred report format. Save the queue snapshot with a timestamp. Preserve the record of the interrupted turn. Keep permission in a separate service that can revoke it while the assistant is speaking. A perfectly recalled approval can be dangerously out of date.

Run the correction test in `audit-v5/rehearsal.py`. <!-- R-JK-31 --> It cancels a pending status read, refuses a queue change and checks the grant again on a fresh request. Once a confirmation has been consumed, a replay cannot use it a second time. The exercise serializes typed turns in memory. <!-- R-JK-31 illustrative -->

Now crash the real controller between dispatch and acknowledgment. If the receiver already acted, stopping playback cannot undo the effect. Look up the original request key before retrying. If the receiver cannot establish what happened, show the uncertainty and hold the action for review. Appendix E gives the next shift a test for that boundary. <!-- illustrative -->
