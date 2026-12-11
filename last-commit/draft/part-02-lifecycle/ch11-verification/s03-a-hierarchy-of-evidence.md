## A Hierarchy of Evidence {#sec-11-3}

Weak signals and strong ones share the same green badge, so mixing them lets faulty code ride past reassuring checks.

### Claims, Exit Codes, and Visible Checks {#sec-11-3-1}

Grading verification draws on medicine. In 1979, the Canadian Task Force on the Periodic Health Examination ruled that interventions be "graded according to the quality of the evidence obtained" across grades I, II-1, II-2, and III, without using the word hierarchy [@ctfphe1979, 1195]. <!-- L-74 --> Here, a *hierarchy of evidence*{.def} orders verification artifacts by how strictly each bounds wrong behavior, from a worker's claim to production behavior over an observation window. <!-- spine --> Figure 11-3's left panel stacks all five rungs. Three weak rungs sit below the trust boundary: claims, exit codes, and visible checks. They still pay off in edit loops, catching typos cheaply. Admiralty's README warns that task records, routing proposals, clean exits, or green check subsets leave execution and acceptance unestablished [@admiralty-readme]. <!-- R-AD-02 --> An invoice rounding refactor can pass lint and visible unit tests while breaking half-to-even ties. <!-- illustrative --> Unlike a human commit note, a worker summary flows from the tokens holding the defect, at zero social cost. <!-- index: hierarchy of evidence; verification -->

![Figure 11-3. Five rungs of verification evidence with the trust boundary and static-audit scope on the left, beside the four bound fields of one receipt.](../figures/ch11/fig-11-3-evidence-hierarchy-receipt.svg){#fig-11-3 alt="Two-panel diagram. The left panel stacks five verification rungs from weakest at the bottom to strongest at the top: 1 worker claim, 2 exit code, 3 visible check, a bold horizontal trust boundary separating doer from judge, 4 hidden check or independent verifier, and 5 production over a window. A vertical bracket beside rungs 2 and 3 marks static audit as reading code and configuration without running the program. Leader lines connect rung 4 to the right panel, which shows a four-part receipt card binding Check, Revision, Result, and Identity, with a footer noting that dropping any field makes the receipt unverifiable."}

<!-- spine R-AD-02 R-JK-11 -->

### Hidden Checks and Independent Verifiers {#sec-11-3-2}

Crossing that trust boundary opens rung four, hosting hidden checks and independent verifiers. <!-- spine --> There, a held-out half-to-even invoice case catches the rounding bug, because the worker couldn't mirror assertions it lacked access to. <!-- illustrative --> Static tools stay below this behavioral line. Jankurai, the reference coding standard and static auditor from Chapter 6, "reads the code and its configuration without running anything" [@jankurai-hub-readme]. <!-- R-JK-11 --> Its default gate enforces floor 85, blocks serious findings, and applies score-capping patterns, leaving running apps, cloud accounts, and runtime authorization outside its view [@jankurai-hub-readme]. <!-- R-JK-11 --> Static scanning guards structure. Behavioral checks require execution. <!-- index: static audit; protected oracle; independent verifier; Jankurai -->

### Production Behavior over a Window {#sec-11-3-3}

Rung five watches the deployed release under live traffic across a declared observation window. <!-- spine --> Your rounding patch can clear held-out fixtures yet break on a multi-currency credit memo three days post-launch. <!-- illustrative --> Live traffic exposes real clocks and partner quirks. Even so, rung five covers solely inputs arriving during the window, leaving dormant paths untested. Map every required check to its rung, and gate behavioral paths at rung four or above. <!-- index: observation window -->
