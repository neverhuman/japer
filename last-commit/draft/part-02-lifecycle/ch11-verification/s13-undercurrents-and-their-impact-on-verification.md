## Undercurrents and Their Impact on Verification {#sec-11-13}

Six undercurrents cut beneath every Verification gate [DECISION: D-12]. <!-- spine --> Calibrate depth from your risk tiers so doc edits skip heavy hardening.

### Accountability: Who Owns the Gate {#sec-11-13-1}

One named person owns the gate logic, the protected oracle, and the risk-tier table. While a witness records one revision's verdict, the owner answers for the rules making that verdict possible. Echoing Admiralty's October 21, 2026 policy edit, when a control turns unmeetable, retire it openly instead of faking an approval [@admiralty-playbook]. <!-- spine R-AD-21 --> <!-- index: accountability -->

### Security: The Verifier as a Target {#sec-11-13-2}

Every check guarding `main` is a high-value attack target. A worker granted edit rights over oracle fixtures or allowed to switch identities grades its own submission, which Admiralty's October 21, 2026 order explicitly forbids [@admiralty-playbook]. <!-- spine R-AD-21 --> Chapter 19 builds the full threat model across credentials, sandboxes, and runner isolation. <!-- spine --> <!-- index: security -->

### Provenance: Receipts {#sec-11-13-3}

Four-field receipts weld check identity, exact commit revision, outcome digest, and pinned verifier key into one unbroken chain of custody. Dropping any link erases downstream release auditability immediately. Standing orders banning invented hashes protect the record layer from synthetic shortcuts that look complete at a glance. <!-- spine R-AD-14 --> <!-- index: provenance -->

### Observability: Seeing Why a Change Was Refused {#sec-11-13-4}

Every refusal must stay readable without worker narration. Contrast exit code 1 with the failed-receipt digest on W-17's witness (Figure 11-4). <!-- spine illustrative --> Still, redact held-out expected payloads from returned logs, because an agent actively probes rich error output to extract hidden fixtures. <!-- spine --> <!-- index: observability -->

### Economics: The Price of a Check Against the Price of a Miss {#sec-11-13-5}

Weigh compute and oracle upkeep against the rework cost of an escape. This book prints zero measured prices or savings. Cheap worker-editable checks fail once one escape hits users. <!-- spine --> <!-- index: economics -->

### Entropy: A Canon Makes Checks Cheaper {#sec-11-13-6}

Canonical repository structure cuts the cost of repeated static verification, because an auditor like Jankurai scans uniform files without executing the program [@jankurai-hub-readme]. <!-- spine R-JK-11 --> Keep that mechanism squarely inside its lane. Structural consistency speeds scanning while leaving runtime behavior unverified under open blocker `B-01`. <!-- spine B-01 --> <!-- index: entropy -->

> **Try It.** On a throwaway branch, inject three faults one at a time: a flipped boundary comparison, a deleted test assertion, and a check that skips execution completely (a mismatched filter returning exit zero). Record whether your pipeline marks each run as a block or a pass, and log the exact mechanism that allowed any green slip through unchecked. To inspect a working model first, run the executable W-17 verification gate (`companion/w17-lab/verification/`), which issues a 4-field HMAC-signed receipt, evaluates the closed 5-value witness, and catches 5 of 5 seeded mutants. <!-- illustrative --> <!-- index: Try It -->
