## Agents as First-Class Users {#sec-12-7}

Platforms enforce policy against credentials instead of operator intent, so every machine contributor needs its own bounded account and isolated workspace.

### One Identity per Agent {#sec-12-7-1}

Four controls define a first-class agent principal. Assign a distinct revocable identity instead of a borrowed login or fleet-wide token. Issue short-lived, least-privilege credentials limited to task branches and barred from direct mainline pushes or signing keys. Block self-approval in code, because an agent can't approve or merge its own change and the requester shouldn't act as sole approver. Finally, tie every session log to an accountable owner.

Current hosted platforms often provide app-level or per-flow composite identities paired with the triggering user instead of per-instance ephemeral accounts. When per-task minting overhead feels heavy, start with one principal per workflow while recording its shared blast radius and preserving code-enforced non-approval. That gives teams clear audit ownership and bounded revocation before introducing ephemeral per-run accounts. Chapter 19 covers threat modeling and containment. <!-- index: agent identity; service account; composite identity -->

### Workcells {#sec-12-7-2}

A *workcell*{.def} is an isolated, unprivileged editing boundary that fails closed and lets agent output leave solely as a proposed change sent to the forge. It confines filesystem visibility, host privileges, secrets, and network egress before execution starts. If isolation fails to boot, launch terminates with a logged denial instead of falling back silently to the host. Picture a dependency-bump agent reading a hostile release note and trying to steal signing keys or push straight to mainline. Unlike human staff working on corporate laptops, autonomous agents parse untrusted repository text at wire speed, so every edit starts inside a disposable boundary. Blocked egress contains it, the branch token draws `403`, and revoking that identity leaves sibling agents untouched. <!-- illustrative --> <!-- index: workcell -->

### Two Routes to the Same Gate: Fleet and Person {#sec-12-7-3}

Changes reach you through two routes. An autonomous fleet uses a controller dispatching workers from a queue onto branches under an accountable owner. Interactive work pairs you with one agent holding a scoped token. Both paths must cross identical admission, review, exact-head gating, and merge endpoints, leaving zero shortcut for interactive sessions. Test this in staging by revoking one workflow's token and verifying pushes stop, sibling workflows run on, and approval returns `403`. <!-- illustrative --> <!-- index: fleet -->
