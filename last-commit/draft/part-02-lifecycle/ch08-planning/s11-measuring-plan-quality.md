## Measuring Plan Quality {#sec-8-11}

Never grade a plan by green leaves alone. Judge integrated parent outcomes alongside repair friction (Principle 12) and early blocking questions. <!-- spine --> <!-- index: plan quality; E-2; B-04; A-17 -->

Figure 8-6 outlines the five-arm factorial design across frozen unseen parent orders [@admiralty-seeded-manifest; @admiralty-harness], and Figure 8-7 plots the initial 60-run benchmark across 12 unseen multi-file Python orders (`experiments/e02_planner_worker/`, `12/12` lint-clean). <!-- R-AD-05 B-04 E-2 -->

![Figure 8-6. Pre-collection design of the five-arm planner-by-worker benchmark: two planner tiers crossed with two worker tiers plus a single-agent baseline arm (initial 60-run pilot in Figure 8-7).](../figures/ch08/fig-08-6-planner-by-worker-e2.svg){#fig-8-6 alt="Experimental factorial design for E-2 crossing two planner tiers with two worker tiers beside a single-agent baseline control, scored on integrated parent outcome, repair cost, and blocking questions."}

![Figure 8-7. Initial five-arm planner-by-worker benchmark (12 multi-file orders, 60 sealed runs, December 11, 2026), separating strict primary pass rates (bars) from the post-hoc .py filename key-normalization diagnostic (diamonds) with 95% intervals.](../figures/ch08/fig-08-7-planner-worker-pilot.svg){#fig-8-7 alt="Two-panel empirical chart for the 60-run E-2 pilot across 12 unseen multi-file Python orders. Panel A separates strict pre-registered pass rates from post-hoc .py suffix-normalized logic pass rates, and Panel B plots paired Newcombe 95 percent intervals for strict contrasts."}

Initial strict pass counts ran 10 of 12 (`83.3%`) for `frontier+mid`, 9 of 12 (`75.0%`) for `single-agent mid`, and 7 of 12 (`58.3%`) for `small+mid`, dropping to 4 of 12 (`33.3%`) on `frontier+small` and 2 of 12 (`16.7%`) on `small+small`. <!-- E-2 --> Because 18 of 24 small-worker traces dropped `.py` from JSON keys, post-hoc rescoring extrapolated `10/12` and `7/12`. <!-- E-2 --> To test that live, I pre-registered 24 fresh runs (`PREREGISTRATION_V4.md`, commit `bff3fc4`) wiring `normalize_output_keys` (`experiments/e02_planner_worker/harness_seam_v2.py`, Listing 8-1) into the harness with unchanged weights, prompts, and sealed tests. <!-- E-2 -->

```{#lst-8-1 .python caption="Listing 8-1. Deterministic Output-Key Normalization Seam (harness_seam_v2.py)."}
def normalize_output_keys(raw_files, owned_paths):
    allowed, index = set(owned_paths), {}
    for p in sorted(allowed):
        if p.endswith(".py"):
            for key in (PurePosixPath(p).stem, p[:-3], p[:-3].replace("/", ".")):
                index.setdefault(key, []).append(p)
    out, renamed, rejected = {}, {}, []
    for raw_k, body in raw_files.items():
        k = raw_k.strip().lstrip("./").replace("\\", "/")
        if k in allowed:
            out[k] = body; continue
        hits = sorted(set(index.get(k, [])))
        if len(hits) == 1 and hits[0] not in out:
            out[hits[0]], renamed[raw_k] = body, hits[0]
        else: rejected.append(raw_k)
    return out, {"normalized_keys": renamed, "rejected_keys": rejected}
```

The deterministic seam fired on `20/24` live runs (`11/12` `frontier+small`, `9/12` `small+small`), normalizing 48 extensionless keys cleanly. <!-- E-2 --> On `small+small`, strict passes rose from `2/12` (`16.7%`) to `6/12` (`50.0%`, `+33.3 pp`, Newcombe 95% interval `+0.35` to `+58.19`, `4W/0L`), showing deterministic harness seams recover real capability. <!-- E-2 --> Yet `frontier+small` moved only from `4/12` (`33.3%`) to `5/12` (`41.7%`, `+8.3 pp`, interval `-21.54` to `+36.07`), still `-33.3 pp` (interval `-56.74` to `-0.82`) below `single-agent mid` (`9/12`) and far below `frontier+mid` (`10/12`, `83.3%`). <!-- E-2 -->

That outcome triggered the pre-registered disconfirming rule and refuted the post-hoc `10/12` extrapolation. <!-- E-2 --> Two durable laws follow. Never promote post-hoc rescoring to a headline without a fresh pre-registered rerun. On multi-file integration orders without test-retry loops, pair your strongest planner with a capable mid-tier worker (`10/12`) and assign tiny workers to narrow, independently tested leaves with automatic escalation (Chapter 10). <!-- E-2 B-04 -->
