## What the Platform Is For {#sec-12-1}

Integration moves verified code into live use and back again. Read Figure 12-1 from Verification into Integration, across to Learning, and along its dotted return line beneath every earlier stage, where any escaped defect reopens the stage that let it pass. <!-- spine --> <!-- index: Integration -->

### System of Record for Change {#sec-12-1-1}

A *forge*{.def} is the authoritative system of record for changes: where they are admitted, gated, merged, released, and traced. <!-- spine --> Chapter 11 sends receipts and a merge witness here. Your forge keeps branch tips, gate verdicts, and release pointers aligned at one origin, leaving mirrors downstream as readable copies. Because ephemeral agents terminate when a task closes, laptops and chat lose any decision the forge skipped. Small solo repositories shipping occasional edits rarely suffer for informal history, because one developer's local clone and working memory still hold it. At agent volume, continuous parallel merges break informal recall, so it's the forge's permanent job. <!-- index: forge; system of record -->

### What It Must Prove Afterwards {#sec-12-1-2}

Your record must reconstruct four facts without memory, naming which contract authorized the change, which exact revision and pinned checks passed, which person activated which deployed digest, and how observation or rollback closed. <!-- spine --> Suppose an overnight patch alters billing-tax rounding while three packages rebuild, and an invoice mismatch surfaces four days later. <!-- illustrative --> Only the authoritative forge identifies the running revision, live configuration hash, and pinned auditor. Unlike a human contractor recalling an earlier terminal command, a closed agent leaves stored records alone. Inspect your latest merged agent pull request to verify you could answer all four questions tonight if chat vanished. <!-- index: release record -->
