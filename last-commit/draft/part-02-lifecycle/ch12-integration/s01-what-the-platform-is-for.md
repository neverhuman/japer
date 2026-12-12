## What the Platform Is For {#sec-12-1}

Integration moves verified code into live traffic and back again. In Figure 12-1, follow verified diffs from Verification into Integration, forward to Learning, and along the dotted return line underneath every earlier stage where an escaped defect reopens whichever gate missed it. <!-- spine --> <!-- index: Integration -->

### System of Record for Change {#sec-12-1-1}

A *forge*{.def} is the authoritative system of record for changes: where they are admitted, gated, merged, released, and traced. <!-- spine --> Chapter 11 sends receipts and a merge witness here. Your forge pins branch tips, gate verdicts, and release pointers at one origin while mirrors stay downstream copies. Ephemeral coding agents terminate when a task closes, erasing any context left outside the forge. <!-- index: forge; system of record -->

### What It Must Prove Afterwards {#sec-12-1-2}

Your release record must reconstruct four facts cold without chat memory: which contract authorized the change, which exact revision and pinned checks passed, which human activated which deployed digest, and how observation or rollback closed. <!-- spine --> If a tax-rounding defect surfaces four days after an overnight merge, only the forge pinpoints the live binary, config hash, and pinned auditor. <!-- illustrative --> <!-- index: release record -->
