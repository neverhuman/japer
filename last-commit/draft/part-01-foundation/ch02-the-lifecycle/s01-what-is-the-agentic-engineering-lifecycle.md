## The Lifecycle as an Industrial Control Loop {#sec-2-1}

The *agentic engineering lifecycle*{.def} is a closed industrial control loop running across six stages: Intent, Planning, Execution, Verification, Integration, and Learning. <!-- spine --> It rests on the canonical codebase substrate, with six undercurrents running beneath it, borrowing the visual band layout and undercurrent device from Joe Reis and Matt Housley's *Fundamentals of Data Engineering* [@reis2022]. <!-- spine L-05 --> Figure 2-1 shows the forward flow, return loops, and both lower bands, and Chapters 6 through 18 highlight each stage as it arrives. <!-- spine --> <!-- index: agentic engineering lifecycle; control loop; substrate; Intent; Planning; Execution; Verification; Integration; Learning -->

![Figure 2-1. The agentic engineering lifecycle, its substrate, its undercurrents, and its ways back.](../figures/ch02/fig-02-1-lifecycle.svg){#fig-2-1 alt="Six equal boxes in a row, Intent, Planning, Execution, Verification, Integration, and Learning, joined by solid forward arrows. A solid arrow runs above them from Learning back to Intent, labeled learning feeds the next intent. Below them, two dashed arrows leave Verification: one, labeled failed check, returns to Execution; the other, labeled impossible objective, returns to Intent. A dotted line leaves Integration and runs back beneath every stage, labeled an escaped defect reopens the stage that let it through. Beneath the stages a band reads substrate, the canonical codebase, and beneath that a band holds the six undercurrents: Accountability, Security, Provenance, Observability, Economics, and Entropy."}

Treating software automation as process control replaces vague intuition with seven explicit control-system roles (Table 2-1). In 1970, Winston W. Royce drew large software development as a one-shot project sequence and warned that "the implementation described above is risky and invites failure" [@royce1970; @royce1987, 329]. <!-- L-01 --> Because an agent's "done" arrives in seconds, this control loop executes continuously for every delegated change, combining pre-action *guides* with post-action *sensors* that Birgitta Böckeler defines as checks meant to "observe *after* the agent acts and help it self-correct" [@bockeler2026]. <!-- L-02 -->

Table: Table 2-1. Control-system roles in the software factory and their governing pillars. <!-- spine -->

| Control-system part | Role in the software factory | Governing pillar |
| --------------------- | ------------------------------------------------------ | ------------------ |
| Plant | Canonical codebase, observable and tool-checkable | Canonical audits |
| Setpoint | Executable contract: intent plus a check | Intent |
| Controller | Harness and fleet controller | Harness |
| Independent sensor | Protected oracles, receipts, and merge witness | Verification |
| Interlock | Deterministic hooks, authority grants, hard caps, auto-holds | Harness and forge |
| Actuator and historian | Forge: admission, queue, release, rollback, record | Forge |
| Outer optimization loop | Evals, tuning, and bounded search | Innovation cycles |

The same lifecycle governs every scale from a tool call to a company (Figure 2-2), operating as six nested loops ordered by their time constants. <!-- spine --> The **turn loop** runs in seconds (observe, decide, act, check), nested inside the **task loop** over minutes (one work order to a truthful stop). Tasks feed the **merge loop** over hours (admission to exact-head gate) and the **release loop** over days (rollout, observation window, rollback). Above operations sit the **learning loop** over weeks (traces to evals to a changed standard) and the **innovation loop** across campaigns (objective to evaluator to bounded search). Each loop owns its own setpoint, independent sensor, interlock, and accountable human. <!-- index: scale; nested control loops; guides; sensors; Royce, Winston W.; Böckeler, Birgitta -->

![Figure 2-2. One lifecycle at four scales, from a company to a tool call.](../figures/ch02/fig-02-2-scales.svg){#fig-2-2 alt="Four rows of six small boxes, one row for each scale, labeled from top to bottom a company, a project, a work order, and a tool call. Each row repeats the six stages in order: Intent, Planning, Execution, Verification, Integration, and Learning. In each of the top three rows, the Execution box opens downward into the whole row beneath it, labeled made of whole lifecycles one scale down. The tool call row is the smallest and has nothing beneath it."}

Failed work travels along a *return path*{.def} to the exact stage that can fix it rather than restarting blindly. A failed check returns to Execution, an impossible objective returns to Intent, and an escaped defect reopens the stage that let it through. <!-- spine --> When diagnosing an excursion, walk Table 2-2 from top to bottom and stop at the first missing or wrong product. A contract counts as wrong only when the observed failure runs through one of its gaps. Part III extends Execution, Learning, and Intent with search and voice without adding stages. <!-- spine --> <!-- index: return paths; stage failure, reading a -->

Table: Table 2-2. Each stage asks one question and leaves an inspectable product. <!-- spine -->

| Stage | Question | Product | Typical failure | Ch. |
|--------------|------------------------------|--------------------------|--------------------------|---------|
| Intent | What outcome, under what limits, on whose authority? | A contract | Ambiguity found after the work is done | 7 |
| Planning | How is it divided so that each piece can be checked? | A workplan | Overlapping writers, a leaf with no check | 8 |
| Execution | Did a worker with the right context do the piece and stop? | A change and a trace | Premature "done," wrong world, no recovery | 9, 10 |
| Verification | Is it correct, according to someone other than the doer? | Receipts and a decision | False green, a check the worker could edit | 11 |
| Integration | Did it reach users, and can it be taken back? | A release and an observation record | Merged but not shipped, no way back | 12 |
| Learning | What does the system keep from this? | Eval cases, traces, harness, canon, model, or solver | Lessons kept nowhere, or kept without rights | 13, 14 |
