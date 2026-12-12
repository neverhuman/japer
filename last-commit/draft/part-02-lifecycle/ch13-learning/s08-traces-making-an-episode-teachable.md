## Traces: Making an Episode Teachable {#sec-13-8}

Raw terminal logs pile up security and legal liability faster than signal because you cannot replay or reuse them safely. A *teachable episode*{.def} joins one execution trace to six bands: contract and context manifest, deployed release digest (`D1`) with harness version and tier, action trace, independent receipt, observation outcome, and verified reuse rights. <!-- spine --> Drop the configuration digest and replay breaks. Drop independent receipts and false greens poison your dataset.

Cleared episodes sort into three operational buckets. Accepted episodes clear independent checks and survive observation cleanly, yielding positive regression cases. Rejected episodes fail checks, decline in review, or revert in production, defining hard negative boundaries. Repaired episodes pair a failed attempt with the minimal verified fix, pinpointing the exact branch where behavior diverged, such as swapping a leaky header logger for a recursive sanitizer. <!-- illustrative -->

Screen reuse rights and redact secrets upstream before curation rather than scrubbing late ahead of training. Unauthorized payloads propagate fast across fixtures and checkpoints. Attach a digest-keyed rights envelope recording license, tenant consent, redaction receipt, split tag, expiry, and stop-use tag (Figure 13-4 and Listing 13-1), failing closed to quarantine whenever consent is unknown: <!-- illustrative -->

```{#lst-13-1 .json caption="Listing 13-1. Digest-Keyed Episode Rights Envelope (JSON)."}
{
  "episode_id": "ep-w17-20260805-014",
  "release_digest": "sha256:<d1-composite-hash>",
  "source_license": "internal-proprietary",
  "customer_consent": "eval_only_no_external_weights",
  "pii_scrub_status": "redacted_verified",
  "redaction_receipt": "sha256:<scrub-audit-hash>",
  "eval_split": "visible",
  "retention_expires_utc": "2027-08-05T00:00:00Z",
  "stop_use_tag": "grant-export-ops-v1"
}
```

<!-- index: teachable episode; trace; curation; release digest; data rights -->

![Figure 13-4. Structure of a teachable episode routed through a rights gate into accepted, rejected, and repaired buckets.](../figures/ch13/fig-13-4-teachable-episode.svg){#fig-13-4 alt="Three-stage diagram routing six-band episode records through a rights and redaction gate into quarantine or into accepted, rejected, and repaired buckets."}
