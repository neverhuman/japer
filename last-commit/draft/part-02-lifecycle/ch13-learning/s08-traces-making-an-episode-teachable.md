## Traces: Making an Episode Teachable {#sec-13-8}

Raw terminal logs pile up security and legal liability faster than signal because you cannot safely replay or reuse them.

### What an Episode Must Contain {#sec-13-8-1}

A *teachable episode*{.def} joins one execution trace to six bands: contract and context manifest, deployed release digest (`D1`) with harness version and tier, action trace, independent receipt, observation outcome, and verified reuse rights. <!-- spine --> Drop the config digest and replay breaks. Drop receipts and false greens enter your dataset.

### Curation: Accepted, Rejected, and Repaired {#sec-13-8-2}

Cleared episodes split into three operational buckets. Accepted episodes pass independent checks and clear observation cleanly, supplying positive regression cases. Rejected episodes fail checks, decline in review, or revert in production, supplying negative boundaries. Repaired episodes pair a failed attempt with the minimal verified fix, isolating the exact branch where behavior diverged (such as replacing a leaky JSON header logger with a recursive sanitizer). <!-- illustrative -->

### Rights and Privacy Before Reuse {#sec-13-8-3}

Screen reuse rights and redact secrets upstream ahead of curation rather than scrubbing late before training, because unauthorized payloads spread quickly across fixtures and checkpoints. Attach a digest-keyed rights envelope holding license, tenant consent, redaction receipt, split tag, expiry, and stop-use tag (Figure 13-4), failing closed to quarantine whenever consent is unknown. <!-- illustrative -->

```json
{
  "episode_id": "ep-w17-20260715-014",
  "release_digest": "sha256:<d1-composite-hash>",
  "source_license": "internal-proprietary",
  "customer_consent": "eval_only_no_external_weights",
  "pii_scrub_status": "redacted_verified",
  "redaction_receipt": "sha256:<scrub-audit-hash>",
  "eval_split": "visible",
  "retention_expires_utc": "2027-07-15T00:00:00Z",
  "stop_use_tag": "grant-export-ops-v1"
}
```

<!-- index: teachable episode; trace; curation; release digest; data rights -->

![Figure 13-4. Structure of a teachable episode routed through a rights gate into accepted, rejected, and repaired buckets.](../figures/ch13/fig-13-4-teachable-episode.svg){#fig-13-4 alt="Three-stage diagram routing six-band episode records through a rights and redaction gate into quarantine or into accepted, rejected, and repaired buckets."}
