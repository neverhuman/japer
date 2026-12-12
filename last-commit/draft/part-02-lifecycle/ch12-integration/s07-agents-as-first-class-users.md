## Agents as First-Class Users {#sec-12-7}

Platforms enforce policy on credentials rather than prose intent, so every machine contributor needs its own bounded identity and isolated workcell.

### One Identity per Agent {#sec-12-7-1}

Four controls define a first-class agent account: a distinct revocable identity, short-lived least-privilege tokens restricted to task branches, code-enforced non-approval preventing self-merge, and explicit owner attribution. Where per-run minting feels heavy on hosted platforms, begin with one non-approving principal per workflow while logging its shared blast radius, then tighten toward ephemeral identities (Chapter 19). <!-- index: agent identity; service account; composite identity -->

### Workcells {#sec-12-7-2}

A *workcell*{.def} is an isolated, unprivileged editing boundary that fails closed and emits output strictly as a proposed change to the forge. If containment fails to initialize, launch aborts with a logged denial instead of falling back to the host. When a dependency-bump worker reads a poisoned release note, blocked egress holds, the scoped branch token returns `403`, and revoking that identity leaves sibling workers running. <!-- illustrative --> <!-- index: workcell -->

### Two Routes to the Same Gate: Fleet and Person {#sec-12-7-3}

Changes arrive either from an autonomous fleet controller or from an interactive engineer-agent pair. Route both through identical admission, review, exact-head gating, and merge endpoints with zero interactive shortcuts. <!-- index: fleet -->
