## Undercurrents and Their Impact on Architecture and Technology Choice {#sec-5-9}

All six undercurrents shape how your team evaluates a tool or platform before signing a contract. <!-- spine --> Table 5-2 maps each concern to its adoption check, while the subsections below go deepest on the three that bite hardest in vendor and architecture decisions: Security, Economics, and Entropy.

Table: Table 5-2. How each undercurrent constrains architecture and vendor adoption.

| Undercurrent | Adoption check before approval |
| -------------- | ------------------------------------------------------------ |
| Accountability | Named engineer able to revoke the tool's grant and halt work |
| Security | Least-privilege token scope verified inside your trust boundary |
| Provenance | Clear data, model, and trace retention terms signed upfront |
| Observability | End-to-end refusal traced from candidate revision to release |
| Economics | Verified data export and migration cost priced before lock-in |
| Entropy | Named legacy tool retired, or explicit selection rule enforced |

### Accountability: Who Signs a Choice That Is Expensive to Reverse {#sec-5-9-1}

Name the engineer authorized to disable the tool's credential and own work in progress, never leaving adoption accountability solely with a vendor-contract manager. <!-- index: accountability -->

### Security: What a Vendor or Tool Can Reach {#sec-5-9-2}

Security bites first because convenience integrations routinely ask for repository-wide write tokens. Audit every resource, secret, and external endpoint the tool can reach, placing any review agent holding write privileges strictly inside your trust boundary and cutting its configured scopes down to the minimum needed to inspect a candidate patch. <!-- index: security -->

### Provenance: License and Terms for Models, Tools and Data {#sec-5-9-3}

Confirm model provenance, evaluation data terms, and trace-retention rules with your owner before relying on vendor logs as long-term release evidence. <!-- index: provenance -->

### Observability: Whether You Can Trace Through the Tool {#sec-5-9-4}

During evaluation, trace one intentional refusal from the originating commit through the tool and back to your release record so on-call engineers never face opaque pass/fail badges. <!-- index: observability -->

### Economics: Total Cost, and the Cost of Leaving {#sec-5-9-5}

Economics bites when low per-seat subscription pricing hides steep exit costs. Demand a live export during your trial to verify you can recover contracts, grants, and acceptance receipts in a portable format, pricing full migration labor before letting one vendor hold your sole verification history. <!-- index: economics -->

### Entropy: Every New Tool Is Variety an Agent Must Resolve {#sec-5-9-6}

Entropy bites every time a team adds a shiny tool without retiring its predecessor. Name the old workflow the new tool replaces, or codify an unambiguous selection rule at the repository boundary so future workers never waste context guessing which runner or gate governs their change. <!-- index: entropy -->

> **Questions to Ask.** Before you approve the design of an agent system: <!-- index: Questions to Ask -->
>
> - Which check decides that a change is done, and could the agent that wrote the change have edited it?
> - What is the worst action each agent's credential allows if the text it reads is hostile?
> - Whose name is on each change, and can that person revoke the grant?
> - Which decisions in this design cannot be taken back, and who signs each one?
> - If tonight's run fails, which record lets someone other than its author rebuild it?
> - For each tool or platform in this design, which choice makes wrong code cheapest to reject, and where does the rejection happen?
> - Which layers of the stack are perishable, and on what date is each one reviewed?
> - What would leaving each platform cost, and who has priced it?

> **Try It.** Choose an agent system you operate and walk its most recent change through the twelve principles. <!-- spine --> Alternatively, review the proposed W-17 design in the Lab. Write down the first violation you can demonstrate. <!-- spine --> Then list the layers of the chosen system, mark each durable or perishable, and set a date to re-evaluate it. For the first broken principle, record the check, grant, or decision you would change and the person who can authorize that change. <!-- index: Try It -->
