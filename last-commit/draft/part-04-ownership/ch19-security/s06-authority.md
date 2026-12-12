## Authority {#sec-19-6}

Identity tells you who knocked. Authority governs which door opens and when it latches shut.

### Grants with Scope and Expiry {#sec-19-6-1}

Bind every credential to a narrow action list and hard expiry timestamp so temporary task grants never harden into standing access. <!-- GAP-06 --> A release job carrying a 15-minute token scoped to one tag branch limits drift while adding renewal work when slow builds overrun expiry. <!-- illustrative -->

### Revocation and the Stop Control {#sec-19-6-2}

Exit-time cleanup is not a stop control: halting a live worker demands revoking capability mid-flight and reconciling uncertain external writes afterward. <!-- B-03 --> Admiralty revokes worker tools on exit [@admiralty-harness], while full mid-run stop, receipt reconciliation, and rollback tests remain open. <!-- R-AD-03 B-03 -->

### Separation of Duties Among Agents {#sec-19-6-3}

Workers proposing changes never approve or merge them under Principle 7. <!-- spine --> Clark and Wilson anchored commercial integrity in verified transactions checked across distinct roles [@clark1987], reinforced by separation of privilege [@saltzer1975]. Jeryu encodes that boundary flatly: "Agents never submit approvals or switch identity to approve." [@jeryu-agent-forge] <!-- R-JY-09 --> If an approval gate goes unstaffed, remove it visibly instead of simulating sign-off. <!-- index: authority grant; expiry; revocation; stop control; separation of duties; Failure File -->

> **Failure File.** On October 21, 2026, a repository owner deleted a required second-reviewer check rather than letting workflows fabricate sign-off or swap accounts [@admiralty-playbook]. <!-- R-AD-21 --> Chapter 11 covers the episode beside oracle receipts. Dropping an unstaffed gate narrows posture below SLSA v1.2 two-party review [@slsa-v1-2], yet keeping a fake gate on paper corrupts every downstream audit. <!-- X-21 R-AD-21 -->
