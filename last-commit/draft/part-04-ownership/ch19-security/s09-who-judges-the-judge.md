## Who Judges the Judge? {#sec-19-9}

Checking an agent's work helps only outside its trust boundary. Shared credentials dissolve that separation.

### Verifier Compromise {#sec-19-9-1}

An identity or toolchain compromise merges judge and doer into one party under Principle 7. <!-- spine --> Ken Thompson showed how a subverted compiler compromises checks built with it [@thompson1984], and agent verifiers face the same root-of-trust problem. Under Jeryu's phase 0 shared account, logs cannot distinguish `Jarvi` from a coding session [@jeryu-agent-forge]. <!-- R-JY-09 R-OT-01 --> Every verifier chain still ends at a trust anchor your team must inspect periodically.

### Independent Paths {#sec-19-9-2}

Real independence combines a separate identity, a separate context, and a grant blocked from editing the oracle because checking twice under one credential repeats one failure point (GAP-06). <!-- GAP-06 --> Swapping in a second model creates no independence on its own when shared inputs and priors fail together. Run deterministic validators under a dedicated read-only CI principal on a fresh checkout. <!-- illustrative --> <!-- index: verifier compromise; independent paths; trusting trust; Questions to Ask -->

> **Questions to Ask.** Before granting an agent any credential:
>
> - Which untrusted texts will this agent read inside the same context?
> - Can it affect anything outside its declared task if every text filter fails?
> - Does it hold a dedicated, revocable identity separate from humans and other services?
> - Are requested and served models recorded in two distinct fields?
> - When does the grant expire, and what stops an active run mid-flight?
> - Can the worker approve its own change or edit its protected oracle?
> - Which single person holds knowledge, power, and time to answer for it?
