## Key Engineering Considerations for the Codebase {#sec-6-2}

Put five questions to the repository you already own before moving a file. You can verify every failure sign below by hand today.

### How Many Ways Can the Same Thing Be Written Here, and Who Decided? {#sec-6-2-1}

Each extra pattern adds a branch every fresh worker must resolve, driving up entropy until a canon picks one. When you need a search to tell how many ways your service reads configuration, or who picked the newest one, variation already runs unmanaged.

### Can an Agent Find the Owner and the Proof for Any Path Without Asking? {#sec-6-2-2}

Here "proof" means a repository-local receipt showing that a path's checks ran, not formal proof of full program semantics [@jankurai-mission]. <!-- R-JK-03 --> If finding an owner or check sends you to ask whoever wrote the file, your maps still live inside people's heads.

### Which Rules Are Enforced by a Tool, and Which Are Only Written Down? {#sec-6-2-3}

Reading prose alone, a worker treats a hard requirement like a polite tip unless a failing check intervenes. Any rule in your instructions file that breaks silently when ignored is an unenforced wish waiting for a check.

### What Does One More Language Cost Across a Fleet-Month? {#sec-6-2-4}

Every extra runtime bills a team across each fleet-month, one month of everything the fleet runs.[^ch06-fleet-month] Whenever nobody can name who absorbs the second toolchain's upgrade hours, Run the Numbers lays out the bill.

### What Must Be Characterized Before Anything Changes? {#sec-6-2-5}
<!-- [VERIFY: heading s02:56 uses 'characterized' before 6.9.3 credits Feathers; see owner ask] -->

Editing old code before capturing its live output strips workers of a baseline for regressions. The sequence is inverted if a worker's opening edit to legacy logic lands as a fix before anything records what the code outputs today.

[^ch06-fleet-month]: The unit echoes the classic man-month metaphor; Chapter 10 gives the lineage credit to Brooks.
