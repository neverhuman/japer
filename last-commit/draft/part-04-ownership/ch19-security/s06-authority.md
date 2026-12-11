## Authority {#sec-19-6}

Identity tells you who knocked. Authority governs which door opens and when it latches shut.

### Grants with Scope and Expiry {#sec-19-6-1}

Building on the contract chapter's authority grant, bind each credential to a narrow action list and an expiry timestamp, because open-ended tokens harden into standing credentials after work finishes. <!-- GAP-06 --> For illustration, your release job holds a 15-minute write token scoped to one tag branch. <!-- illustrative --> Short windows raise renewal overhead when slow builds overrun expiry.

### Revocation and the Stop Control {#sec-19-6-2}

Exit-time cleanup isn't a stop control, because halting an active run requires cutting capability mid-flight and reconciling uncertain external writes afterward (B-03). <!-- B-03 --> Admiralty's `trusted_local` profile revokes per-run worker tools at exit [@admiralty-harness]. <!-- R-AD-03 --> B-03's closure test stays open, requiring blocked new effects after stop, reconciled receipts upon resume, and accepted state kept through rollback. <!-- B-03 --> Abrupt mid-flight cuts therefore demand idempotent external reconciliation so partial sinks settle safely.

### Separation of Duties Among Agents {#sec-19-6-3}

Workers proposing edits stay barred from approving or merging them under Principle 7. <!-- spine --> Building on accounting controls in 1987, David Clark and David Wilson anchored commercial integrity in well-formed transactions checked by Integrity Verification Procedures (`IVPs`) across distinct roles [@clark1987]. <!-- L-Ch19-6 --> A language-model reviewer falls short of a formal IVP, and separation of privilege reinforces splitting keys [@saltzer1975]. <!-- L-Ch19-6 L-52 --> Jeryu states that rule flatly, writing, "Agents never submit approvals or switch identity to approve." [@jeryu-agent-forge] <!-- R-JY-09 --> Adding an approval principal raises latency, so remove an unstaffed gate instead of faking it. <!-- index: authority grant; expiry; revocation; stop control; separation of duties; Failure File -->

> **Failure File.** On October 21, 2026, a repository owner deleted a required second-reviewer check from a merge policy instead of letting workflows fabricate sign-off or swap accounts to mimic another reviewer [@admiralty-playbook]. <!-- R-AD-21 --> Chapter 11 recounts the full episode beside oracle failures and receipt bindings. Removing an unstaffed review gate narrows your governance posture and falls short of SLSA v1.2 Source Track L4 two-party review [@slsa-v1-2]. <!-- X-21 --> Yet keeping an unhonored gate on paper quietly corrupts confidence in every audit downstream. An honest removal beats a simulated badge because reviewers can inspect, document, and price a visible gap. <!-- R-AD-21 -->
