## Whom You'll Work With {#sec-19-13}

Governance succeeds as a shared reading habit instead of competing status decks. One ledger entry feeds six partner roles.

### Security, Legal, Compliance, and Audit {#sec-19-13-1}

Four governance teams inspect distinct columns of the same entry in Table 19-2, avoiding slide-deck drift from what executed. <!-- spine --> Legal treats every statement in this book as non-advisory [COUNSEL]. <!-- GAP-16 -->

Table: Table 19-2. Six partner roles, the ledger column each inspects, and the handoff artifact.

| Partner role | Column inspected | Handoff artifact |
| -------------------- | ------------------------ | ------------------------ |
| Security | Grant and reach | Threat model, logs |
| Legal | Scope flags for review | Escalation memo |
| Compliance | Control executed | Signed ledger entry |
| Audit | External signature | Verifiable bundle |
| Platform owner | Identity and workcell | Revocation runbook |
| Incident responder | Input digest, owner | One-page review |

<!-- spine -->

One shared schema demands upfront agreement on retention and read scopes across those four teams.

### Platform Owners and Incident Responders {#sec-19-13-2}

Platform owners run workcells, installer signers, and service-account lifecycles. Responders triage from a one-page review stating what was read, what the credential permitted, and who answered, skipping fresh narratives from the suspect model during an outage. Using Figure 19-4, you revoke `grt-771` and inspect `rcp-00419` in minutes without re-querying the worker. <!-- illustrative --> Sample routine denied injections to protect on-call hours. An unowned entry stays unfinished and unready for valuation. <!-- index: incident response; Try It -->

> **Try It.** List every credential your coding agent can reach today: SSH keys, API tokens, Git configuration, cloud profiles, and environment variables. Next to each item, write the worst action an injected instruction could run, record its expiry timestamp (or "none"), and note the narrowest scope that still completes your next task.
