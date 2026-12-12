## A Reference Stack, with Its Gaps {#sec-5-7}

Every production stack needs five durable architectural capabilities: a codebase auditor, a scoped harness controller, an exact-head forge, a sealed training pipeline, and a causal voice layer. Figure 5-4 maps my public reference stack onto those five layers, putting each component's largest open edge beside its working pattern [@jankurai-github; @admiralty-github; @jeryu-github]. <!-- spine -->

![Figure 5-4. The reference stack, with each part's largest open edge given the same space as its working support (December 10, 2026). <!-- spine R-AD-01 R-JY-01 R-JY-02 -->](../figures/ch05/fig-05-4-reference-stack.svg){#fig-5-4 alt="Five rows give equal space to the supporting record and the largest open item for each role as of December 10, 2026. Jankurai, the canon, has a standard and a static audit. The inspected sources establish no controlled link between conformance and agent outcomes. Admiralty, the harness and fleet controller, has a source preview, plan lint and a routing playbook. General native execution remains unqualified, and the pass labels are the fleet's own. Jeryu, the forge, supports a tested client and checks the exact revision. Compatibility across surfaces and client versions remains open. DOPE, the data compiler, has a selection-exposed development-panel result whose interval includes zero. The work is on hold pending sealed downstream confirmation. JSR, XSR and ISR provide a speech record across six lanes. Whole-device power, acoustic end-to-end performance and the listening panel remain unmeasured in this record. Filled squares mark supported items, half-filled squares mark qualified items or proposals, and open circles mark gaps."}

<!-- spine R-AD-01 R-JY-01 R-JY-02 -->

Table 5-2 records the live public URLs, reconciled versions, working patterns, and open edges across all five layers so you can inspect or install each public component directly. <!-- spine R-JK-01 R-JK-11 R-AD-01 R-JY-01 R-JY-13 -->

Table: Table 5-2. Reference stack public URLs, reconciled versions, working patterns, and open edges. <!-- spine R-JK-01 R-JK-11 R-AD-01 R-JY-01 R-JY-13 -->

| Component | Control role | Public URL and version | Working pattern | Open edge |
| --------- | ------------ | ---------------------- | --------------- | --------- |
| Jankurai | Plant canon | `https://github.com/neverhuman/jankurai` (`v1.7.6` auditor, `0.9.0` standard, `1.9.0` schema, floor `85`) | 48 static rules, owner/test maps, PR ratchet | Live canon-to-outcome cohort |
| Admiralty | Controller | `https://github.com/neverhuman/admiralty` (`v0.1.0` preview, Rust, SQLite, React) | Plan lint, worktrees, merge train, offline fault suite | Native execution qualification, container runner |
| Jeryu | Actuator forge | `https://github.com/neverhuman/jeryu` (Apache-2.0 Rust, hosted Jeryu forge authority) | Exact-head gate, governed auditor, 14-day scorecard | Hosted releases (HTTP 501), mirror, full client matrix |
| DOPE | Data compiler | v3.0.0 tabular binary | Fit-only synthetic rows under 2 KiB | Sealed private panel, formal privacy |
| JSR/XSR/ISR | Voice spine | Rust speech stack | Causal 6-lane log, barge-in tracking | Wall-plug power, acoustic loopback |

Listing 5-1 gives the local install and diagnostic commands for the three public repositories. <!-- spine -->

```{#lst-5-1 .bash caption="Listing 5-1. Reference Stack Local Install and Diagnostic Commands."}
# 1. Jankurai static auditor (v1.7.6, default pass floor 85)
curl --proto "=https" --tlsv1.2 -fsSL \
  https://github.com/neverhuman/jankurai/releases/download/v1.7.6/jankurai-installer.sh |
  bash -s -- --tag v1.7.6
jankurai audit . && jankurai diff-audit --base-ref origin/main

# 2. Admiralty local-first fleet console and doctor (v0.1.0 source preview)
git clone https://github.com/neverhuman/admiralty.git && cd admiralty
pnpm demo && cargo run -p admiralty-cli --locked -- doctor

# 3. Jeryu local-first Rust forge (see portal README for hosted Jeryu forge authority)
git clone https://github.com/neverhuman/jeryu.git
```

Because I helped build these components, I read their open edges first and ask you to hold every vendor or internal stack to the same bar. A working plan linter or grant controller never certifies unattended execution on its own. Print every missing qualification straight beside the autonomy decision it blocks so your architecture sheet stays honest. <!-- index: qualification; reference stack -->
