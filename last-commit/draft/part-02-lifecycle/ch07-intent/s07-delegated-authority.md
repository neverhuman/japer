## Delegated Authority {#sec-7-7}

Delegated authority defines what a worker may read, expose, spend, and trigger in the world while executing a contract. Unwritten authority defaults to whatever live credentials sit in the runtime. An *authority grant*{.def} is the signed contract block bounding autonomous tool reach, budget ceilings, hard prohibitions, and stop-and-ask triggers. Issued as scoped runtime credentials rather than prompt text, it blocks omitted calls at execution time, as W-17's read-only credential blocks queue mutations (Principle 5). <!-- spine --> Figure 7-4 shows the blank grant form from Appendix B, and Chapter 19 covers identity binding and emergency stop controls. <!-- index: delegated authority; authority grant -->

![Figure 7-4. A blank authority grant: action scope, spending cap, decisions allowed, and when to stop and ask.](../figures/ch07/fig-07-4-authority-grant.svg){#fig-7-4 alt="A blank twelve-line authority grant form excerpted from Appendix B covering contract, signer, worker identity, expiry, action scopes, spend cap, autonomous decisions, prohibitions, stop-and-ask triggers, stop control owner, and signature."}

Never sort permissions with the lazy shortcut that reads are harmless and writes can be rolled back. A read against a customer table can exfiltrate regulated PII, pull secrets into a model context, trigger billing charges, exhaust rate limits, or trip audit logs. Conversely, many writes (an external email, a customer warning, a webhook, or a captured payment) cannot be undone once sent. Classify every granted action across four operational axes instead:

- **Consequences.** What operational, financial, or customer damage follows if the call fires with wrong inputs?
- **Confidentiality and exfiltration exposure.** What sensitive data enters the worker's context, logs, or external egress paths if the read succeeds?
- **Recoverability.** Can the state change be rolled back cleanly, compensated afterward, or never recalled once emitted?
- **Reconciliation.** If the call times out with unknown outcome, how does the worker verify whether the external effect happened before retrying (Principle 6)? <!-- spine -->

On W-17, reading the queue requires a redacted snapshot stripped of raw customer payloads, and sending a subscriber warning sits in the non-recoverable class, requiring uncertainty logging and ledger reconciliation before any retry (Listing 7-2). <!-- spine --> <!-- index: irreversible effects -->

```{#lst-7-2 .yaml caption="Listing 7-2. Four-Axis Authority Grant."}
grant_id: "grt-w17-001"
contract_id: "W-17"
worker_identity: "svc-w17-notifier-ro"
expires_utc: "2026-07-16T00:00:00Z"
action_classification:
  - action: "queue:snapshot"
    consequences: "low_read_only"
    confidentiality: "redacted_no_customer_pii"
    recoverability: "stateless"
    reconciliation: "none_required"
  - action: "sink:notify_once"
    consequences: "high_external_customer_alert"
    confidentiality: "delivery_metadata_only"
    recoverability: "non_recoverable_once_sent"
    reconciliation: "log_pending_then_query_sink_before_retry"
hard_prohibitions: ["queue:write", "queue:pause", "oracle:read", "oracle:write", "deploy:release"]
spend_cap: { max_units: 50000, unit: "tokens", raised_by: "product_owner" }
stop_control_held_by: ["product_owner", "fleet_operator"]
```

Standing orders pin recurring rules across every contract. In October 2026 I issued standing orders across my own fleet requiring every lead to verify finished work against explicit criteria with real evidence and keep one writer per checkout. <!-- R-AD-14 --> The directive against silent gate-loosening reads plainly: "never loosen a criterion's wording to make it pass." <!-- R-AD-14 S-08 --> Standing orders frame policy across sessions, while external checks and scoped credentials enforce them at runtime. <!-- R-AD-14 --> <!-- index: standing orders -->

A clean decision request names the open fork, candidate choices, and what parallel work can proceed meanwhile. Fix three stop triggers before launch: an unsettled contract term, an unconfirmed external effect, or a task requiring wider authority. Decline uncheckable asks openly, because impossible objectives return to Intent and humans hold the stop control. <!-- spine -->

> **The Lab (constructed).** The product owner seals selected acceptance cases for W-17 outside worker read and write paths. <!-- lab -->
>
> Under the forecast obligation, temporal replay cases enforce a minimum 30-minute warning lead time ahead of cutoff using strictly prediction-time queue metrics, penalize false-alert noise past ceiling, test cross-timezone conversion, and score an upstream green job whose file arrives late as a miss. <!-- lab --> Under the notification obligation, a genuine contractual deadline revision after an initial warning requires one fresh alert per tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`, while re-forecasts and polls leave the tuple intact. <!-- lab -->
>
> Under the authority grant, a live check attempts both a raw PII read and a queue mutation through the service credential and requires hard refusal. <!-- lab --> The companion lab encodes these checks inside the W-17 contract and `tests/sealed/` suite. <!-- lab -->
>
> **Artifact:** the executable contract, the protected oracle, and the four-axis authority grant. <!-- lab -->

<!-- index: The Lab -->
