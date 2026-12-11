# Fault log

Faults found while producing the manuscript, and what was done about each. When the same fault appears in two chapters, the lead proposes a change to the style or production file (`docs/08-production.md`, step 9) in `records/proposals-for-the-package.md`.

| Date | Where | Fault | Action |
|---|---|---|---|
| 2026-12-10 | Ledger R-AD-18 | "Restricting to events from 05:00Z" has two readings. Dropping earlier events and then taking first judgments gives 145 of 149; keeping whole-day first judgments that fall after 05:00Z gives 144 of 148. Both are 97.3%. | `tools/tally_cohort.py` follows the ledger's wording and records the other reading. Proposed a one-line clarification to the ledger. |
| 2026-12-10 | `tools/style_scan.py` (on `book/last-commit`) | Its "97%" pattern is meant for outline fields. The manuscript's own section title "The 97% Question" would trip it if it were run on prose. | The manuscript check (L12) allows the number only in the chapter title, the section title, the Thesis box and the cohort section, with its count. No change to the outline tool. |
