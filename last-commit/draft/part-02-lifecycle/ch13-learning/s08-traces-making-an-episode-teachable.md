## Traces: Making an Episode Teachable {#sec-13-8}

Raw terminal logs pile up legal risk faster than signal because you can't replay or reuse them safely.

### What an Episode Must Contain {#sec-13-8-1}

A *teachable episode*{.def} is a completed execution trace joined to its contract, pinned inputs, deployed release digest, independent receipt, production outcome, and verified reuse rights. Six linked bands separate it from scrollback dumps. Capture the contract and pinned repo revision with its context manifest, the deployed release digest (built artifact plus configuration, matching Part I's join) with harness version and model tier, the ordered action trace (requested versus observed calls, restarts, tokens, duration), the independent receipt and grader version, the observation-window outcome, and a rights envelope. Drop the config digest and replay fails. Drop receipts and false greens enter your dataset.

### Curation: Accepted, Rejected, and Repaired {#sec-13-8-2}

Once joined, cleared episodes split into three operational buckets. Accepted episodes clear the independent oracle and finish their observation window cleanly, feeding positive examples and regression checks. Rejected episodes fail verification, get declined in review, or revert in production, defining negative boundary cases. Repaired episodes pair a failed attempt with the minimal verified diff that passed, isolating the exact branch where decisions diverged. In a log-redaction middleware task, attempt one fails when a nested JSON header emits a bearer token, while attempt two passes with a recursive sanitizer diff and stays clean post-release. <!-- illustrative -->

### Rights and Privacy Before Reuse {#sec-13-8-3}

Run rights screening and secret redaction as an upstream gate ahead of curation, never as a late scrub before training. Late checks let unauthorized payloads spread across fixtures and checkpoints you can't enumerate once permission lapses. Each envelope stores the source license, customer reuse clause, redaction receipt, eval-split assignment, retention expiry, and a stop-use tag keyed by digest, as this JSON record illustrates. <!-- illustrative -->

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

On that middleware repair, the upstream gate replaces the bearer token with a synthetic fixture string and confirms tenant consent for internal eval reuse before saving the pair. <!-- illustrative --> Unknown rights fail closed to quarantine. Keep storage lean by referencing commits by digest, expiring quarantined logs, and sampling routine accepted runs while keeping rejected and repaired failures. Figure 13-4 puts that gate ahead of all three buckets. <!-- index: teachable episode; trace; curation; release digest; data rights -->

![Figure 13-4. Structure of a teachable episode routed through a rights gate into accepted, rejected, and repaired buckets.](../figures/ch13/fig-13-4-teachable-episode.svg){#fig-13-4 alt="A three-stage left-to-right diagram. On the left, a tall box titled Teachable episode record stacks six fields: contract and pinned inputs, release digest and identity referencing the earlier release-digest diagram, action trace, independent receipt, observation outcome, and a shaded bottom band labeled rights and privacy envelope. A solid arrow leads to a center gate labeled Rights and redaction gate, which drops a dashed arrow downward to Quarantine or do not reuse for unknown rights or unredacted personal data. Three solid arrows leave the gate to the right into three stacked boxes: Accepted marked with a plus badge for regression cases, Rejected marked with a minus badge for negative boundary cases, and Repaired marked with a tilde badge and heavier outline for failed attempts paired with verified fixes."}
