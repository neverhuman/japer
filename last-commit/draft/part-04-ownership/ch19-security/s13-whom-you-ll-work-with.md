## Governance Partners and Incident Handoffs {#sec-19-13}

Governance works as a shared reading habit rather than competing slide decks when one signed ledger entry serves six partner roles. Four governance teams inspect distinct columns of the same record in Table 19-2, aligning retention windows and read scopes before an incident tests the handoff. <!-- spine -->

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

Platform owners run workcells, installer signers, and per-agent principal lifecycles. Incident responders triage from a one-page review stating what was read, what the credential permitted, and who answered, never re-querying a suspect worker during an outage. Using Figure 19-4, I can revoke `grt-771` and inspect `rcp-00419` in minutes. <!-- illustrative --> An unowned ledger entry stays unfinished and unready for asset valuation. <!-- index: incident response; Try It -->

> **Try It.** List every credential your coding agent can reach today: SSH keys, API tokens, Git config, cloud profiles, and environment variables. Next to each item, write the worst action an injected instruction could run, record its expiry (or "none"), and note the narrowest scope that still completes your next task.
