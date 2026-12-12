## Fix the Harness, Not the Output {#sec-9-11}

Hand-fixing a three-line diff rescues one branch and leaves tomorrow's stateless worker ready to repeat the slip. Harden the harness first. <!-- spine -->

### From a Failed Task to a Harness Change {#sec-9-11-1}

Audit your maps, tool schemas, sandbox, hooks, and recovery gate before buying a larger model. Chapter 8's E-2 pilot gave a sharp receipt: small workers dropped `.py` from JSON keys in 18 of 24 runs, pulling `frontier+small` down to 4 of 12. <!-- E-2 --> When we restored the suffix in saved outputs and rescored them, 10 of 12 passed. <!-- E-2 --> That diagnostic used the original runs. To test a harness repair, freeze the new parser and send fresh orders through it. <!-- E-2 --> Our October 18 `opencode-ssh` post-mortem showed the same leverage when pinning a baseline commit and contract cleared all 80 cases [@admiralty-opencode-ssh]. <!-- R-AD-09 --> As Mitchell Hashimoto puts it, "engineer a solution such that the agent never makes that mistake again" [@hashimoto2026]. <!-- L-67 --> Target repeat failures and high blast radius so the harness stays lean. <!-- index: fix the harness; Hashimoto, Mitchell -->

### Building to Delete {#sec-9-11-2}

Once a hook, map, or grant enforces a rule, delete the duplicate prose warning from your root pointer file so prefix cost stays flat. Tag temporary model workarounds (parser shims, suffix normalizers) with retirement evals so you remove them once newer models pass natively. That honors Philipp Schmid's January 2026 discipline to "build to delete" while keeping durable governance permanent [@schmid2026]. <!-- L-68 --> <!-- index: building to delete; Schmid, Philipp -->

> **Asset Note.** Every hook, tool boundary, and recovery check turns one failed run into permanent operational machinery that survives model upgrades. Unlike a single task diff, a hardened harness compounds across every future work order and shrinks human supervision per run. <!-- index: Asset Note -->
