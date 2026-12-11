## Who Judges the Judge? {#sec-19-9}

Checking an agent's output helps only outside its trust boundary. Shared credentials dissolve that separation.

### Verifier Compromise {#sec-19-9-1}

Extending the verification chapter's oracle failure modes, an identity or toolchain compromise merges judge and doer into one party under Principle 7. <!-- spine --> Thompson's 1983 lecture (published August 1984) showed a subverted compiler compromises checks built with it, and this book extends that lesson to agent verifiers [@thompson1984]. <!-- L-Ch19-4 --> In Jeryu's phase 0 document, one shared service account keeps logs from separating `Jarvi` from a coding session [@jeryu-agent-forge]. <!-- R-JY-09 R-OT-01 --> Every verifier audit still terminates at a root trust anchor that your team has to inspect and re-check periodically.

### Independent Paths {#sec-19-9-2}

Real independence combines a separate identity, a separate context, and a grant blocked from editing the oracle, because checking twice under one credential repeats one failure point (GAP-06). <!-- GAP-06 --> Swapping in a second model doesn't create independence alone, since shared inputs and priors fail together. Run a deterministic schema validator under a dedicated read-only CI principal on a fresh checkout, accepting extra setup and compute spend. <!-- illustrative --> <!-- index: verifier compromise; independent paths; trusting trust; Questions to Ask -->

> **Questions to Ask.** Before you grant an agent any credential:
>
> - Which untrusted texts will this agent read inside the same context?
> - Can it affect anything outside its declared task if every text filter fails?
> - Does it hold a dedicated, revocable identity separate from humans and other services?
> - Are requested and served models recorded in two distinct fields?
> - When does the grant expire, and what stops an active run mid-flight?
> - Can the worker approve its own change or edit its protected oracle?
> - Which single person holds knowledge, power, and time to answer for it?
