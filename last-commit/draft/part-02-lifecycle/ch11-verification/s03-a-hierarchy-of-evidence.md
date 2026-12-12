## A Hierarchy of Evidence {#sec-11-3}

Weak signals and strong ones share the same green icon. Ranking checks purely by whether a file is hidden misleads as badly as trusting raw exit codes.

### Claims, Exit Codes, and Visible Checks {#sec-11-3-1}

Grading verification draws on clinical medicine: in 1979, the Canadian Task Force on the Periodic Health Examination ruled that evidence be "graded according to the quality of the evidence obtained" [@ctfphe1979, 1195]. <!-- L-74 --> Here, a *hierarchy of evidence*{.def} orders verification signals by how cleanly each bounds wrong behavior across Chapter 7's six verification dimensions: obligation validity, immutability to the worker, execution on the target artifact, behavioral coverage, resistance to iterative optimization, and environment fidelity. <!-- spine -->

Figure 11-3 places worker claims, raw exit codes, and worker-editable visible checks beneath the trust boundary. Admiralty's README notes that clean exits or green subsets leave executed and accepted work unestablished [@admiralty-readme]. <!-- R-AD-02 --> Yet do not misread that line as claiming secrecy alone creates authority. A visible, immutable property test or differential suite that runs on the exact candidate artifact scores high on obligation validity, immutability, execution, and coverage even though the worker can read its rules. Conversely, a hidden test that encodes the wrong requirement fails axis one despite perfect secrecy. <!-- index: hierarchy of evidence; verification -->

![Figure 11-3. Five rungs of verification evidence with the trust boundary and static-audit scope on the left, beside the four bound fields of one receipt.](../figures/ch11/fig-11-3-evidence-hierarchy-receipt.svg){#fig-11-3 alt="Two-panel diagram showing five verification rungs split by a trust boundary on the left beside a four-field receipt card binding Check, Revision, Result, and Identity on the right."}

<!-- spine R-AD-02 R-JK-11 -->

### Hidden Checks and Independent Verifiers {#sec-11-3-2}

Crossing the trust boundary in Figure 11-3 means moving execution onto an independent metrology station the worker cannot modify, combining immutable visible property or differential checks with withheld holdouts that close axis five (optimization exposure). <!-- spine --> Static auditors sit below behavioral execution: Jankurai "reads the code and its configuration without running anything" [@jankurai-hub-readme], enforcing structural floors (default 85) and hard caps while leaving runtime behavior to dynamic checks. <!-- R-JK-11 --> <!-- index: static audit; protected oracle; independent verifier; Jankurai -->

### Production Behavior over a Window {#sec-11-3-3}

Rung five watches the shipped release under live traffic across a declared observation window, closing axis six (environment fidelity) where real clocks and partner payloads arrive. <!-- spine --> Even live traffic stays quiet on paths no request has triggered yet, so pair strong rung-four checks across all six dimensions with post-release observation. <!-- index: observation window -->
