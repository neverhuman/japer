## Six Undercurrents Shaping Architecture and Vendor Choices {#sec-5-9}

All six undercurrents constrain how your team evaluates a tool or platform before signing a contract. <!-- spine --> Table 5-3 maps each concern to its pre-approval check, while the paragraphs below target the three that bite hardest in vendor and architecture reviews: Security, Economics, and Entropy.

Table: Table 5-3. How each undercurrent constrains architecture and vendor adoption.

| Undercurrent | Adoption check before approval |
| -------------- | ------------------------------------------------------------ |
| Accountability | Named engineer able to revoke the tool's grant and halt work |
| Security | Least-privilege token scope verified inside your trust boundary |
| Provenance | Clear data, model, and trace retention terms signed upfront |
| Observability | End-to-end refusal traced from candidate revision to release |
| Economics | Verified data export and migration cost priced before lock-in |
| Entropy | Named legacy tool retired, or explicit selection rule enforced |

**Security** bites first because convenience integrations routinely demand repository-wide write tokens. Audit every secret, file path, and network endpoint a tool can touch. Place any write-capable review agent inside your trust boundary, and cut token scopes down to the minimum needed to inspect a patch. <!-- index: security -->

**Economics** bites when modest per-seat pricing hides steep exit costs. Demand a live data export during your trial to verify that contracts, grants, and acceptance receipts round-trip cleanly into portable formats. Price full migration labor before letting one vendor hold your sole verification history. <!-- index: economics -->

**Entropy** bites whenever a team bolts on a shiny new tool without retiring its predecessor. Name the legacy workflow the new tool replaces, or pin one explicit selection rule at the repository boundary. Fresh workers should never burn context guessing which runner governs their change. <!-- index: entropy -->

**Accountability, Provenance, and Observability** lock down the remaining three adoption checks. Name the engineer authorized to revoke the tool's credential and own in-flight work rather than leaving ownership with a vendor-contract manager. Confirm model provenance, evaluation data rights, and trace-retention rules upfront. Then trace one intentional refusal end to end from candidate commit through release record before putting any vendor in the merge path. <!-- index: accountability; provenance; observability -->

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
