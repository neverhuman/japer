## What Is Agentic Architecture? {#sec-5-1}

When you replace a component, ask which decisions the next team inherits. A team can try another model on a branch without asking anybody to reinterpret an old receipt. Changing the meaning of a passing check is harder, especially if every release receipt already depends on its old meaning.

### Decisions That Are Expensive to Change {#sec-5-1-1}

Martin Fowler describes architecture as the things people perceive as hard to change [@fowler2003]. <!-- L-34 --> An *agentic architecture*{.def} is the set of decisions in an agent system that will be expensive to change. Start with the checks that admit work, the reach of each worker, and the signatures that authorize release. List what your team had to carry forward at its last model change. If the new worker inherited the same access to production and the same unchecked route to the default branch, those are better subjects for an architecture review than the name of the model it replaced. <!-- index: agentic architecture -->

### Deterministic Scaffolds Around Probabilistic Engines {#sec-5-1-2}

A worker trying the same task again might produce a different edit while the rule about which paths it may write stays fixed. A gate can also insist on checking the exact revision under review, however the worker arrived at its answer. Open a recent task prompt and find an instruction beginning with "only." If compliance depends on the worker remembering the instruction, identify the narrow tool or gate that could enforce it. Keep the instruction where it explains the reason and give the check enough authority to refuse any write outside the allowed paths. <!-- index: deterministic scaffold -->

### "Good" Agentic Architecture Defined {#sec-5-1-3}

A good design makes a mistake visible while there is still an inexpensive decision to make. A proposed change that fails a protected check can be returned to its worker. The same defect found after release requires someone to identify the affected release and decide how far to go back. For your last failed change, mark the earliest point at which evidence of the fault existed. Compare that mark with the first point at which anybody looked at the evidence and ask what it would take to bring those points together.
