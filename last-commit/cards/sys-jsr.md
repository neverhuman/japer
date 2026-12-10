---
id: G-VX
name: JSR (Isosyll)
claim_class: Project-reported
chapters: [18]
source: `tips/07-evidence-ledger.md`, copied into `docs/05-evidence-ledger.md`, final edition 10 December 2026. The trees were not re-read for this card. R-VX-01 to R-VX-05 and R-VX-11. Section 9 sentence for the ear.
---

# JSR (Isosyll)

What the ledger says it is: A streaming recognizer. In the project's paired runs on one desktop CPU core, live mode used 57% of the CPU energy per audio-second of the nearest efficient streaming baseline, at 2.2 times its throughput. The accuracy difference in that mode was inconclusive.

## Inspected wins

Paired runs against 12 public CPU recognizers on one core (R-VX-01 to R-VX-03). Accuracy printed with intervals, including the inconclusive ones. A pure-Rust engine whose README numbers come from pinned evidence rows (R-VX-05).

## Inspected gaps

The energy figure is CPU-register energy, not whole-device power. One hardware family. The final pass uses more energy per audio-second than the comparator row (R-VX-02). R-VX-11, carried and not re-read: live mode was released by owner override after missing gates the project had registered. No domain-term, accent, or noisy-room panel in the README.

## What would close the gap

E-6a (B-11). A blinded listening comparison is a separate gap in G-VX and is not part of the 57% sentence.

Not established: Whole-device power. That the 57% ratio holds for the final pass. That the override release met the registered gates. Any superlative.
