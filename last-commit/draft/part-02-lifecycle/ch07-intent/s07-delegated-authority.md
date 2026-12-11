## Delegated Authority {#sec-7-7}

Delegated authority specifies what the worker may touch, spend, and alter in the world while executing a task.

### Scope the Worker May Touch, Spend, and Decide {#sec-7-7-1}

Unwritten authority defaults straight to live credentials, because an automated runtime obeys technical permissions rather than implied restraint. An *authority grant*{.def} is the signed part of a contract that says what the worker may touch, spend, and decide without asking, what it may not do, and when it must stop and ask. Issued as a runtime credential rather than prose guidance, the grant rejects omitted actions at call time, as W-17's read-only queue credential blocks queue changes regardless of prompt wording (Principle 5). <!-- spine --> Figure 7-4 presents a blank excerpt of the authority-grant template in Appendix B, giving irreversible actions their own approval line. Chapter 19 covers identity binding, expiry, and the stop control. <!-- index: delegated authority; authority grant -->

![Figure 7-4. A blank authority grant: action scope, spending cap, decisions allowed, and when to stop and ask.](../figures/ch07/fig-07-4-authority-grant.svg){#fig-7-4 alt="A blank form titled authority grant, excerpted from the template in Appendix B, in twelve lines. Its first lines hold the contract it belongs to and the person who signs it, then the worker identity it applies to and when it ends. Three touch lines follow: read, write that can be undone, and effects that cannot be undone with who approves each. A spend line has fields for a cap, its unit, and who may raise it. Blank lines follow for decide without asking, may not, stop and ask when, and stop control held by, and a signature line ends the form. No field is filled."}

### Read, Write, Irreversible {#sec-7-7-2}

An effect's reversibility class decides who approves it, whatever its size. Reads change zero state, writes can be reversed, and irreversible actions stay final once sent, earning dedicated lines with named approvers. When an unattended worker automatically retries a call whose network response timed out or dropped, a reversible write stays contained while an irreversible call duplicates the external harm across every retry (Principle 6). <!-- spine --> On W-17, a warning already delivered to a subscriber stays delivered, so the contract directs recording unconfirmed sends and reconciling state before attempting any retry. <!-- spine --> <!-- index: irreversible effects -->

### Standing Orders {#sec-7-7-3}

Standing orders settle recurring limits across every contract that follows. In October 2026 I gave every lead in my own fleet standing orders [AUTHOR: approve] [DECISION: D-06] [DECISION: D-13] [DECISION: D-24]. <!-- R-AD-14 --> They tell each lead to validate every finished item against its success criteria with real evidence and keep one writer per checkout. <!-- R-AD-14 --> The order forbidding invented hashes or relaxed gates also says "never loosen a criterion's wording to make it pass." <!-- R-AD-14 S-08 --> Those orders record what each lead was asked to do. <!-- R-AD-14 --> Rules frame how a worker reads contracts, while external checks keep them enforced across sessions. <!-- index: standing orders -->

### When to Stop and Ask {#sec-7-7-4}

A decision request states the open choice, the candidate options, and whichever parallel work can keep moving meanwhile, letting you answer decisively in one reading. Specify your three pause triggers in writing before execution begins, covering an unsettled word, an unconfirmed external effect, or work demanding wider permissions. Decline or narrow any uncheckable request, recording and counting that outcome. An impossible objective returns to Intent, and people keep the stop control. <!-- spine -->

> **The Lab (constructed).** The product owner separates selected acceptance examples for contract W-17 into a protected oracle kept permanently out of executing workers' sight. <!-- lab --> Each of the three core obligations receives concrete scenarios exercising its boundary conditions. <!-- lab --> Under the first obligation, one test case completes the upstream export job green ahead of the contractual cutoff while the customer receives the exported file late, registering as a miss. <!-- lab --> A companion scenario sets up a subscriber whose contractual cutoff sits in a different time zone from internal event storage, exercising zone conversion without mixing records. <!-- lab --> Under the second obligation, a separate scenario submits a genuine contractual deadline revision after an initial warning has already dispatched, while the export still projects to miss, expecting one fresh warning per subscribed recipient. <!-- lab --> The product owner seals that revised-deadline case inside the hidden oracle alongside the other withheld checks. <!-- lab --> Under the third obligation, a test attempts to alter the queue through the service credential and expects automatic refusal, aligning operational enforcement with the full sink, spend, and clause table laid out in Figure 7-2. <!-- lab -->
>
> **Artifact:** the executable contract, the protected oracle, and the authority grant. <!-- lab -->

<!-- index: The Lab -->
