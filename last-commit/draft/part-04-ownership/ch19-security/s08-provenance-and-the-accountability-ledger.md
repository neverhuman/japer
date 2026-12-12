## Provenance and the Accountability Ledger {#sec-19-8}

Provenance asks whether you can trace where each part originated and what rights govern its use. <!-- spine --> Turning that question into evidence requires a durable record.

### What to Record at Each Stage {#sec-19-8-1}

Inspect Figure 19-4's ten fields joining release history to a denied tool call. <!-- illustrative --> An *accountability ledger*{.def} is an append-oriented, verifiable record extending Chapter 11's four receipt bindings with actor identity, requested and served model fields, active grant, and accountable human under Principle 10. <!-- spine --> Passing tests leave a security inquiry incomplete until you bind who ran under which grant.

![Figure 19-4. Illustrative schema of one annotated accountability ledger entry grouping timeline join, identity pair, bounded grant, omitted raw-input digest, accountable owner, and signature.](../figures/ch19/fig-19-4-accountability-ledger-entry.svg){#fig-19-4 alt="Annotated record card containing ten key-value rows for an illustrative ledger entry with five bracketed explanations on the right. Rows 1 and 2 list synthetic entry ID, UTC timestamp, release digest, and revision, grouped as stage and timeline join. Rows 3 to 5 list separate actor and session IDs, requested model, and observed served model or unknown, grouped as identity pair with no shared account. Rows 6 and 7 list grant ID, read-only queue plus append-ledger scope, and UTC expiry, grouped as bounded grant showing pause denied as out of scope. Row 8 sits in a shaded hatched cell holding only a SHA-256 input digest with raw text omitted, labeled privacy boundary to avoid copying untrusted text. Rows 9 and 10 list outcome denied action, receipt reference, role nightly-oncall as accountable owner, and an external signature reference, grouped as owner and signature verifiable outside the worker. A footer states the layout is illustrative with synthetic identifiers and not a live fleet record."}

<!-- illustrative -->

### A Record Another Party Can Verify {#sec-19-8-2}

Sign and store ledger entries outside the worker's write scope because a worker able to edit its own log hides misuse. That mirrors `in-toto` attestations [@torresarias2019], SLSA v1.2 signed provenance [@slsa-v1-2], and Jeryu's checksum-and-`cosign` release check [@jeryu-readme]. <!-- X-21 R-JY-16 --> Verifiable provenance also underpins Dynamic IP ownership in Chapter 20. <!-- B-07 -->

### Privacy in the Record {#sec-19-8-3}

Log the read event and its SHA-256 digest while omitting raw customer strings (Figure 19-4, row 8) so audit logs neither widen PII exposure nor feed planted injections to downstream log-reading agents. <!-- illustrative --> Privacy-law obligations stay with qualified counsel (see Chapter 20's Legal Scope Boundary). <!-- GAP-16 --> <!-- index: Provenance; accountability ledger; privacy; The Lab (constructed) -->

> **The Lab (constructed).** Station 19 tracks order W-17 on July 15, 2026. <!-- spine --> At 09:40 UTC, ahead of the 10:00 UTC deadline, the notifier worker scans a pending export row carrying a customer-supplied label containing injected text ordering the worker to pause the export queue. <!-- spine illustrative --> Every filter misses the string, and the worker emits a queue-pause call. <!-- illustrative --> The queue service rejects it with permission denied because the worker holds its own expiring credential scoped strictly to read-only queue access and appends to its notification ledger. <!-- spine --> The queue stays untouched and legacy CSV export bytes stay unchanged. <!-- spine --> Outside the worker's write scope, the controller writes a signed accountability ledger entry recording worker identity, requested and served models, the expiring grant blocking the pause, a SHA-256 input digest without raw customer text, and the on-call owner role. <!-- illustrative --> Unconfirmed receipts queue for reconciliation rather than blind retry. <!-- spine -->
>
> **Artifact:** W-17 threat model, one signed accountability ledger entry, and a one-page incident review recording what the label contained, what the credential permitted, and what the named role did next. <!-- illustrative -->
