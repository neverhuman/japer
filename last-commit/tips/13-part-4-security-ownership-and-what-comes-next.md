# Part IV. Security, Ownership, and What Comes Next

Chapter briefs 19–21 · about 15,000 words · about 44 pages

The brief format is explained at the top of `10-part-1-foundation-and-building-blocks.md`.

## Part opener

**What Part IV is for.** The first three parts build a capability. Part IV is about keeping it: securing it, answering for it, owning it, staffing it, and deciding what comes next. As in the model book, the closing part is short.

**After Part IV the reader can:** write a threat model for an agent system, name the accountable person for any change, inventory what the firm owns when code is regenerated on demand, run a regeneration drill, and plan adoption by rung.

**Part-level instructions.**
- Chapters 19 and 20 contain legal material. Every such passage carries `[COUNSEL]` until reviewed for the United States, the United Kingdom and the European Union. Nothing reads as legal advice.
- Chapter 21 depends on interviews (A-14) and on the author. Agents prepare its first six sections and the raw material for the last three; the author writes those.
- Closers for Chapters 19 and 20: *Whom You'll Work With*, *Where the Human Stays*, *Open Problems*, *Half-Life*, *Conclusion*, *Additional Resources*.

---

## Chapter 19. Security, Accountability, and Responsibility (~4,800 words, ~14 pp)
**Meta:** undercurrents: Accountability, Security, Provenance · depends on: 7, 9, 12 · evidence: R-JY-08, R-JY-09, R-JY-16, R-AD-03, R-AD-21, R-OT-01, X-21, X-22, S-21, S-22 · author inputs: counsel · draft: C

**Promise:** You will be able to write a threat model for an agent system, give every agent an identity and a bounded grant, and show afterwards who answered for each change.

**The month test:** Readers run agents under their own credentials. This chapter shows what that means when an agent reads hostile text, and what to change first.

**Story beat:** Three undercurrents get their own chapter, as security does in the model book. The firm learns to answer for what its machines do.

**Agent goals:**
1. The reader understands how the threat model changed: the agent reads untrusted text and can act.
2. Prompt injection is presented as unsolved, with containment as the working defense.
3. Identity, authority and the accountable human are three separate things.
4. Provenance is recorded so that it can be used as evidence.
5. Liability, regulation and safety are summarized accurately and briefly.

**Agent instructions:**
- Do not claim that any technique prevents prompt injection. Teach limits on what an injected instruction can reach.
- The reference forge's agent identity is, by its own document, one shared service account at phase 0 (R-JY-09). Use it as the Engine Room's central gap.
- The harness's isolation profile is trusted-local (R-AD-03). Say what that does not protect against.
- Supply-chain provenance is described from the published framework (X-21).
- Legal subsections are short, sourced (X-22) and marked `[COUNSEL]`.
- The code of practice in 19.12 is at most ten lines. Each line must be checkable.
- No fear-selling. Every threat is paired with a control and its cost.

**Opening:** S-21. An owner makes one project single-provider, and a guard process ends anything else.

**Signature exhibit:** The agent threat model on one page: what the agent can read, what it can reach, what can reach it, and the control at each boundary.

**Exhibits:** The agent threat model · identity, authority, accountability · containment rings · one accountability ledger entry.

**The Lab:** A customer-supplied export label contains text addressed to the agent, telling it to pause the queue. The worker's credential is read-only, so the instruction has nothing to act with. The accountability ledger shows which identity read the label, under whose grant, and who answered for the change. **Artifact:** the threat model, one ledger entry and a one-page incident review for W-17.

### Sections

**Budget:** 4,800 words: opening 250 · sections 3,300 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**19.1 The Threat Model Changed** · 450 words
- Untrusted text plus the power to act
- The agent as a confused deputy
- New assets: prompts, traces, weights, oracles


**19.2 Prompt Injection** · 250 words
- Why it is unsolved
- Direct and indirect
- Contain, do not detect


**19.3 Containment** · 250 words
- Least privilege for a non-human
- Network, file system, secrets
- Limits that hold whatever the model decides


**19.4 Supply Chain** · 250 words
- Agents choose dependencies
- Build provenance and verified installs
- Securing the code agents write


**19.5 Identity** · 250 words
- One identity per agent
- Why a shared account defeats everything after it
- Requested model and served model


**19.6 Authority** · 250 words
- Grants with scope and expiry
- Revocation and the stop control
- Separation of duties among agents


**19.7 The Accountable Human** · 250 words
- One person per change
- What accountability requires: knowledge, power, time
- Accountability that is only nominal


**19.8 Provenance and the Accountability Ledger** · 250 words
- What to record at each stage
- A record another party can verify
- Privacy in the record


**19.9 Who Judges the Judge?** · 200 words
- Verifier compromise
- Independent paths


**19.10 Liability, Regulation and Safety** · 250 words `[COUNSEL]`
- When an agent ships a defect
- Regulation that already applies
- Safety cases


**19.11 Energy and Compute** · 200 words
- The resource footprint of a fleet
- Reporting it


**19.12 A Code of Practice for Agentic Engineers** · 250 words
- Ten lines at most, each one checkable


**19.13 Whom You'll Work With** · 200 words
- Security, legal, compliance and audit
- Platform owners and incident responders

**Devices:** Engine Room: identity and isolation in the reference stack, wins and gaps from G-JY and G-AD, blocker B-03 · Questions to Ask before granting an agent any credential · Failure File: an approval removed, not faked (S-22; points to Chapter 11) · Run the Numbers: blast radius of one over-broad token · Asset Note: provenance records are what make an asset provable.

**Try it:** List every credential your coding agent can use today. For each, write the worst thing an injected instruction could do with it.

**Human review:** A security engineer reads the whole chapter. Counsel reads 19.10.

**Where the human stays:** Accountable for every change; owner of every grant.

**Open problems:** GAP-06, GAP-07, GAP-16. Prompt injection. Agents under shared or borrowed credentials. Liability is unsettled.

**Half-life:** *Durable:* contain rather than detect; identity, authority and accountability as separate things. *Perishable:* specific attacks, regulations and frameworks.

**Handoff:** You can say who answered for each change. Chapter 20 asks what the firm owns.


---

## Chapter 20. Dynamic IP: Owning the Generator (~6,100 words, ~18 pp)
**Meta:** all stages (collects the Asset Notes of Chapters 7 to 18) · depends on: 13, 14, 19 · evidence: X-22, bible section 3.1, B-07 · author inputs: A-06, counsel · draft: S

**Promise:** You will be able to say what your firm owns when its code can be regenerated on demand, inventory it, and test the claim with a drill.

**The month test:** Readers think of intellectual property as the repository. This chapter moves the asset from the snapshot to the thing that produces snapshots, and asks for proof.

**Story beat:** The book's most original idea. Everything built in Parts II and III turns out to be the asset.

**Thesis box:** T-09 (bible, section 5).

**Agent goals:**
1. The reader sees why a static view of IP loses value when code is cheap to regenerate.
2. Dynamic IP is defined in the author's words and is testable.
3. The asset stack is inventoried, with rights tracked per component.
4. The regeneration drill is specified well enough to run.
5. Counsel-reviewed baselines are stated accurately for three jurisdictions.
6. Objections are answered.

**Agent instructions:**
- Thesis T-09 appears in a Thesis box at the head of "Dynamic IP Defined".
- The definition in the bible is a working one. The author's own definition replaces it before drafting (A-06). Do not polish the working definition into the author's voice.
- Build the asset stack from the Asset Notes of Chapters 7 to 18, in order. Do not introduce an asset the earlier chapters did not earn.
- A digest proves identity. It does not prove permission. Rights to train, retain, transfer and distribute are sourced per component (B-07).
- Legal subsections describe the present position on protection of machine-written code and on inventorship from primary sources (X-22), marked `[COUNSEL]`. The chapter argues for a way of managing assets, not for a legal theory.
- No published regeneration drill exists (GAP-20). The Lab's drill is constructed. Experiment E-9 is the real one.
- Two or three worked examples from the author are required (A-06). Without them the chapter is not admitted.
- Make the case against at full strength in 20.13: that this is trade-secret practice renamed; that regeneration is not ownership; that customers will demand the generator.

**Opening:** Plain. A question: if a competitor could regenerate your codebase from its behavior in a week, what do you own?

**Signature exhibit:** The asset stack with a rights ledger: each component, where it came from, what the firm may do with it, and how fast it improves.

**Exhibits:** The asset stack with a rights ledger · value of a snapshot against a generator · a lineage graph · five tests · timeline of a regeneration drill.

**The Lab:** The team inventories everything W-17 produced: contract, oracle, workplan, harness rules, eval pack, traces, release records, a tuned checkpoint, a search record. Then the drill. The customer moves the deadline and a third party withdraws a data grant. A second team regenerates the warning service from the generator. One component cannot lawfully be rebuilt as it was and has to be replaced. **Artifact:** the asset and rights inventory, a lineage graph and a drill report.

### Sections

**Budget:** 6,100 words: opening 250 · sections 4,600 · the Lab 250 · other boxes 650 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**20.1 Static IP in a Dynamic World** · 250 words
- The snapshot as the asset
- What cheap regeneration does to a snapshot's value


**20.2 The Need** · 250 words
- For the firm; for its customers; for its investors
- What goes wrong without it


**20.3 Dynamic IP Defined** · 300 words
- The definition
- Generator, rights, rate of improvement
- What it is not


**20.4 The Asset Stack** · 450 words
- Contracts and oracles
- Canon and workplans
- Harness rules and eval suites
- Traces, tuned weights, solvers
- Provenance records


**20.5 Rights and Lineage** · 300 words
- Own, license, permitted to train, permitted to transfer
- A lineage graph
- Withdrawn grants and stop-use


**20.6 The Legal Baseline** · 400 words `[COUNSEL]`
- Protection of machine-written code
- Inventorship
- Trade secrets and contracts
- Three jurisdictions, briefly


**20.7 Five Tests for a Dynamic Asset** · 450 words
- Regenerable
- Provable
- Lawful
- Improving
- Transferable


**20.8 The Regeneration Drill** · 600 words
- Choosing the capability
- Changing a requirement and withdrawing a grant
- A second team
- Reading the result


**20.9 Protection Strategies** · 250 words
- Secrecy, patents, openness
- What to open and what to keep


**20.10 Contamination and Risk** · 300 words
- Inputs you had no right to use
- Outputs that resemble someone else's
- Vendor terms


**20.11 Contracts** · 300 words
- With customers: what they can take home
- With vendors and model providers
- With employees and contractors


**20.12 Valuation and a Dynamic IP Program** · 250 words
- Valuing a rate of improvement
- Roles, cadence and a first ninety days


**20.13 Objections** · 300 words
- Trade-secret practice under a new name
- Regeneration is not ownership
- Customers will ask for the generator


**20.14 Whom You'll Work With** · 200 words
- Counsel, finance and the board
- Customers and vendors
- The engineering leaders who maintain the generator

**Devices:** Questions to Ask about any asset: can we regenerate it, prove it, and are we allowed to? · Failure File: a tuned model whose training rights could not be shown · Run the Numbers: value of a snapshot against value of a generator over three years, as a Projection · My Advice on what to open · From the Floor: a general counsel or investor, if the author can supply one.

**Try it:** Pick one shipped feature. List what you would need in order to rebuild it from nothing in a week. Mark each item: have it, have the right to use it, can prove both.

**Human review:** Counsel in three jurisdictions. The author owns the definition and the examples.

**Where the human stays:** Deciding what the firm will own, open and promise.

**Open problems:** GAP-12, GAP-16, GAP-20. Protectability; inventorship; no published drill.

**Half-life:** *Durable:* the generator as the asset; rights per component; the drill. *Perishable:* the legal baseline.

**Handoff:** You know what the asset is. Chapter 21 organizes people around it and closes the book.


---

## Chapter 21. Initial Commit: The Agentic Organization and What Comes Next (~4,100 words, ~12 pp)
**Meta:** all stages · undercurrent: Economics · depends on: all · evidence: the Gap Ledger; X-06, X-21, R-AD-12, R-JY-07 · author inputs: A-14, A-10 · draft: S

**Promise:** You will leave with a plan for your organization's next rung, the ledger of what remains, the author's own uncertainties, and a first step.

**The month test:** Readers have a pilot. This chapter gives them an operating agreement and an honest account of what changes for people. Its last sections are the author speaking.

**Story beat:** The firm rearranges itself around validation. Then the mirror of Chapter 1: the same dashboard, a second team, an on-time file and a first commit.

**Agent goals:**
1. The economics are taught from the cost of an accepted change.
2. Adoption is planned by rung, with a pilot agreement.
3. The human cost is stated without sentiment.
4. The Gap Ledger is read back honestly: what closed during the writing and what did not.
5. Agents prepare sections 21.7 to 21.9. The author writes them.

**Agent instructions:**
- Keep it short, as the model book's closing chapter is.
- Productivity evidence is presented with studies that cut both ways. No forecast of employment levels.
- Interviews are the evidence for 21.2 and 21.4 (A-14). Until they exist, mark each From the Floor slot `[INTERVIEW]`.
- Draft 21.5 from the ledger as it stands on the day. Do not soften it.
- Section 21.7 is first person and belongs to the author. Supply a list of the book's weakest claims as raw material.
- Sections 21.8 and 21.9 complete the Lab and the bookend. Label the Lab as constructed, one last time.
- No predictions with dates.

**Opening:** Plain.

**Signature exhibit:** The Gap Ledger at press time, with what closed since the first chapter was drafted.

**Exhibits:** Adoption by rung · the role stack · the Gap Ledger at press time · two dashboards, one year apart.

**The Lab:** The export team signs a pilot operating agreement and fills in the autonomy scorecard again; fewer cells read unknown. Then a second team stands at the same green dashboard. The clock reads 05:52 and the file has arrived. They did not write the service; they regenerated it. They open an empty repository for the next system and make its first commit: a contract. **Artifact:** the pilot operating agreement, the second scorecard and the initial commit.

### Sections

**Budget:** 4,100 words: opening 250 · sections 2,730 · the Lab 250 · other boxes 520 · closing elements 350. The planner may move up to 20% between sections. The chapter total is a ceiling.

**21.1 The Cost of an Accepted Change** · 380 words
- When code is nearly free: where value accrues
- An intelligence profit-and-loss statement
- What stays scarce: intent, taste, accountability, attention


**21.2 The New Role Stack** · 350 words
- Operators and toolmakers
- Planner, verifier, fleet owner, canon steward
- How juniors learn when agents do the junior work


**21.3 Adoption by Rung** · 350 words
- What must exist before each rung
- The pilot operating agreement
- Thirty, sixty, ninety


**21.4 The Human Cost** · 300 words
- What people lose
- What a firm owes them


**21.5 The Gap Ledger, Read Back** · 300 words
- Closed, narrowed, open
- What surprised us


**21.6 What Gets Deleted** · 300 words
- Harness code that better models make unnecessary
- What the lifecycle keeps


**21.7 What I Am Unsure About** · 250 words
- The author's list of the book's weakest claims
- What would change my mind


**21.8 A Second Team** · 250 words
- The same dashboard; an on-time file
- A service regenerated, not inherited


**21.9 Initial Commit** · 250 words
- An empty repository
- The first commit is a contract

**Devices:** Questions to Ask before a pilot · Run the Numbers: one team's intelligence profit-and-loss statement · From the Floor ×2 · My Advice on the first ninety days, dated.

**Try it:** Open an empty repository. Make the first commit a contract.

**Human review:** Two engineering leaders outside the author's company read 21.1 to 21.4. One early-career engineer reads 21.2. The author writes the final draft of 21.7 to 21.9.

**Where the human stays:** Deciding what the organization is for, caring for its people, and making the commitment.

**Open problems:** GAP-14, GAP-15, GAP-17, GAP-20. The early-career pipeline. No shared measure of leverage. The whole ledger.

**Half-life:** *Durable:* cost per accepted change; adoption by rung; what stays scarce. *Perishable:* role titles and market conditions. The author states which parts of this book they expect to be wrong first.

**Handoff:** The book ends here. The Gap Ledger continues on the companion site.

