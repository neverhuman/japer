#!/usr/bin/env python3
"""Draw Figure 12-6: Local Git merge-queue integration friction benchmark (E-10).

Chapter 12 empirical two-panel benchmark figure (Section 12.13, Thesis T-05 /
Experiment E-10, paired with Section 12.6 Merge Queue) built strictly with
tools/figures/theme.py in pure vector SVG coordinates from verified benchmark
output in experiments/e10_merge_queue/summary.json:

- Top badge: LOCAL GIT BENCHMARK (N = 120 PRs)
- Panel A (top): Work performed per 108 valid merged PRs (zero-based count axis,
  0 to 400), comparing paired horizontal bars for rebases (solid light gray) and
  stacked gate runs (solid accent needed gates + pure-vector diagonally hatched
  wasted re-gates) across all three integration arms:
    * Incumbent (ungated rebase): 380 rebases; 375 gates = 114 needed + 261 wasted
      (69.6% wasted).
    * Serial exact-head queue: 119 rebases; 114 gates = 114 needed + 0 wasted.
    * Speculative queue (K = 4): 125 rebases; 120 gates = 114 needed + 6 wasted
      (5.0% wasted).
- Panel B (bottom): Queue wait latency in simulated minutes (p50 median and p95
  tail across all 120 submitted PRs, zero-based 0 to 25 min axis) aligned arm-
  for-arm beneath Panel A:
    * Incumbent (ungated rebase): p50 6.6m, p95 15.6m.
    * Serial exact-head queue: p50 9.6m, p95 23.6m (explicitly highlighted as an
      honest head-of-line slowdown, +8.0m p95 vs. incumbent).
    * Speculative queue (K = 4): p50 0.0m, p95 0.01m (markers anchored on zero).
- Compact readout strip: Paired per-PR differences (N = 120 PRs, 5,000 bootstrap
  resamples, 95% CI) for Speculative vs. Incumbent (-6.93m [-7.93, -5.97];
  -2.125 [-2.40, -1.86] wasted gates/PR), Serial vs. Incumbent (+3.84m
  [+3.11, +4.71]; -2.175 [-2.44, -1.92]), and Speculative vs. Serial (-10.78m
  [-12.09, -9.51]; +0.050 [+0.02, +0.09]).
- Footer note: Controlled local 40-module Git replay (t_gate = 4.0m); not live
  production forge telemetry. See caption.

Run with:
    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch12_merge_queue_bench.py
"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    FONT,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    PAPER,
    PT_PER_IN,
    ROOT,
    TEXT_WIDTH_IN,
    TINT,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

MINUS = "\u2212"
MIDDOT = "\u00b7"

FIG_ID = "fig-12-6"
SLUG = "fig-12-6-merge-queue-benchmark"
SUMMARY_PATH = ROOT / "experiments" / "e10_merge_queue" / "summary.json"

TITLE = "Local Git integration friction benchmark across three merge-queue policies"
DISPLAY_TITLE = "Merge-queue integration benchmark"
BADGE_TEXT = "LOCAL GIT BENCHMARK (N = 120 PRs)"
DISPLAY_SUBTITLE = (
    "120 PRs, 8h Zipf workload (108 valid, 12 injected faults), "
    "real git rebase/merge, seed 20261211"
)

CAPTION = (
    "Figure 12-6. Local Git integration friction benchmark (E-10, 120 PRs across "
    "8 simulated hours on a 40-module repository, seed 20261211) comparing work "
    "performed and queue wait latency across ungated incumbent rebasing, a serial "
    "exact-head queue, and a speculative queue at depth four."
)

ALT = (
    "Two-panel empirical horizontal chart stamped at the top right with a dark badge "
    "reading LOCAL GIT BENCHMARK (N = 120 PRs), comparing three integration policies "
    "on an identical 120-PR, 8-hour Zipf local Git workload with 108 valid PRs, 6 "
    "injected conflicts, 6 injected test failures, and seed 20261211. "
    "Panel A at the top shows work performed per 108 valid merged PRs on a zero-based "
    "axis from 0 to 400 operations, pairing a light gray bar for rebases above a "
    "stacked gate-run bar made of solid teal needed gates and diagonally hatched "
    "wasted re-gates. Incumbent ungated rebase requires 380 rebases and 375 gate "
    "runs, composed of 114 needed gates and 261 hatched wasted re-gates, or 69.6 "
    "percent wasted. Serial exact-head queue drops to 119 rebases and 114 needed "
    "gate runs with 0 wasted re-gates. Speculative queue at depth K equals 4 uses "
    "125 rebases and 120 gate runs, composed of 114 needed gates and 6 hatched "
    "wasted re-gates, or 5.0 percent wasted. "
    "Panel B beneath aligns the exact same three arms on a zero-based queue wait "
    "latency axis from 0 to 25 simulated minutes across all 120 PRs, plotting a "
    "solid teal bar ending in a filled circle for p50 median wait and a light gray "
    "extension ending in a hollow diamond for p95 tail wait. Incumbent ungated "
    "rebase records p50 6.6 minutes and p95 15.6 minutes, marked with a vertical "
    "dashed reference line. Serial exact-head queue sits on a lightly shaded band "
    "and records p50 9.6 minutes and p95 23.6 minutes, with a dashed callout box "
    "highlighting an honest head-of-line slowdown adding 8.0 minutes to p95 wait "
    "compared with incumbent. Speculative queue at depth K equals 4 anchors both "
    "markers at zero with p50 0.0 minutes and p95 0.01 minutes, near-zero wait. "
    "A compact three-row table below Panel B reports paired per-PR differences with "
    "5,000-resample bootstrap 95 percent confidence intervals: speculative versus "
    "incumbent saves 6.93 minutes of mean wait, interval minus 7.93 to minus 5.97, "
    "and cuts 2.125 wasted gates per PR, interval minus 2.40 to minus 1.86; serial "
    "versus incumbent adds 3.84 minutes of mean wait, interval plus 3.11 to plus "
    "4.71, while cutting 2.175 wasted gates per PR, interval minus 2.44 to minus "
    "1.92; speculative versus serial saves 10.78 minutes of mean wait, interval "
    "minus 12.09 to minus 9.51, while adding 0.050 wasted gates per PR, interval "
    "plus 0.02 to plus 0.09. A footer note states that this is a controlled local "
    "40-module Git replay with 4.0-minute gate time, not live production forge "
    "telemetry, and directs readers to the caption."
)

SPEC = """# Figure 12-6: {title}

- **Figure ID:** {fig_id} (Figure 12-6)
- **Title:** {title}
- **Kind:** Two-panel empirical horizontal bar and quantile-range chart with paired bootstrap 95% confidence interval readout table (controlled local Git benchmark)
- **Section:** 12.13 A Thesis You Can Test (12.13.2 The Measurements That Would Show It; paired with 12.6 The Merge Queue; trace `E-10`, `T-05`, `B-06`, `A-04`)
- **Purpose:** Present the empirical `E-10` local Git integration benchmark results comparing ungated incumbent rebasing, a serial exact-head queue, and a depth-4 speculative merge queue on the exact same 120-PR stream, making both the work reduction and the honest serial head-of-line latency slowdown immediately visible in one aligned print-safe exhibit.
- **Data:** Empirical benchmark output read directly from `experiments/e10_merge_queue/summary.json` (experiment `E-10`, manifest SHA-256 `c3341a05d5817a5d2ff2c868439e6ab2e42063770d8fb6744343d6ffcda66020`, seed `20261211`, 40-module local Git repository, 120 submitted PRs over 480.0 simulated minutes with Zipf alpha `1.2`, `t_gate = 4.0m`, 108 valid PRs, 6 injected conflicts, 6 injected test failures, real `git rebase` and `git merge`; all three arms merged 108/108 valid PRs and rejected 6 conflicts plus 6 test failures): `incumbent_ungated_rebase` (380 rebases, 375 gate runs = 114 decisive + 261 wasted [69.6%], all-PR queue wait p50 `6.64m` [6.6m], p95 `15.62m` [15.6m], mean `7.05m`); `serial_exact_head` (119 rebases, 114 gate runs = 114 decisive + 0 wasted [0.0%], all-PR queue wait p50 `9.63m` [9.6m], p95 `23.64m` [23.6m], mean `10.89m`); `speculative_batch_queue` at `K = 4` (125 rebases, 120 gate runs = 114 decisive + 6 wasted [5.0%], all-PR queue wait p50 `0.00m` [0.0m], p95 `0.0096m` [0.01m], mean `0.12m`). Paired 5,000-resample bootstrap 95% CIs across all 120 PRs (seed `20261211`): speculative vs. incumbent mean wait `-6.93m [-7.93, -5.97]` and `-2.125 [-2.40, -1.86]` wasted gates/PR; serial vs. incumbent mean wait `+3.84m [+3.11, +4.71]` and `-2.175 [-2.44, -1.92]` wasted gates/PR; speculative vs. serial mean wait `-10.78m [-12.09, -9.51]` and `+0.050 [+0.02, +0.09]` wasted gates/PR. Addresses `E-10` under `T-05`, `B-06`, and `A-04`; explicitly scoped as controlled local Git replay rather than live production forge telemetry.
- **Elements:** Opaque white `367.2 x 512.0 pt` backdrop (`5.10 x 7.11 in`, fitting one `7 x 10 in` Amazon KDP paperback page with caption); zero raster `<image>` elements, zero opacity/transparency, zero gradients or shadows, single typeface `Linux Biolinum O` with every `<text>` horizontal at `>= 8.0 pt`, every non-zero `stroke-width >= 0.85 pt`, zero em dashes, and zero ledger IDs inside the SVG. Header holds bold `10.0 pt` display title `Merge-queue integration benchmark`, top-right inverted black badge `LOCAL GIT BENCHMARK (N = 120 PRs)`, muted workload subtitle (`120 PRs, 8h Zipf workload (108 valid, 12 injected faults), real git rebase/merge, seed 20261211`), and a `0.95 pt` solid ink rule. Panel A (`A` inverted square badge, bold title `Work performed per 108 valid merged PRs`, italic right tag `Zero-based counts`, single-row three-swatch legend for `Rebases`, `Needed gates (114)`, and `Wasted re-gates`) plots paired horizontal bars starting strictly at `0` on a `0` to `400` count axis (`px0 = 92.0`, `px1 = 282.0`, light-gray `0.88 pt` vertical gridlines every `100` operations) across three aligned arms: `Incumbent (ungated rebase)` (`380` light-gray rebases above `114` solid accent needed gates plus `261` diagonally hatched wasted re-gates at `step = 5.5 pt, sw = 0.88 pt` with centered white knockout `261 wasted (69.6%)` and right-side `375 gates`), `Serial exact-head queue` (`119` rebases above `114` needed gates and `0 wasted`), and `Speculative queue (K = 4)` (`125` rebases above `114` needed gates plus `6` hatched wasted re-gates at `step = 5.0 pt, sw = 0.88 pt` labeled `120 gates (6 wasted, 5.0%)`), with white knockout halos behind bar-end labels crossing gridlines. A `0.88 pt` light-gray divider separates Panel B (`B` inverted square badge, bold title `Queue wait latency (simulated minutes, p50 and p95)`, italic right tag `All 120 PRs`, single-row three-item legend pairing solid accent bar plus filled circle for `p50 median`, light-gray extension plus hollow diamond for `p95 tail`, and dashed vertical line for `Incumbent p95 (15.6m)`). Panel B shares the exact same `px0 = 92.0` zero spine and `px1 = 282.0` plot width (`0` to `25` simulated minutes, vertical gridlines every `5` minutes) across the same three arms: Incumbent (`6.6m` circle, `15.6m` diamond, vertical dashed reference dropping across Serial), Serial on a `#F1F1EE` tint highlight band (`9.6m` circle, `23.6m` diamond linked by a horizontal `0.95 pt` leader to a dashed-border white callout box reading `Head-of-line` / `slowdown (+8.0m)`), and Speculative (`K = 4`) with concentric hollow diamond (`0.01m`) and filled circle (`0.0m`) drawn cleanly atop the zero spine and labeled `p50 0.0m, p95 0.01m (near-zero wait)`. Beneath Panel B sits a ruled four-row paired bootstrap readout strip (`N = 120 PRs, 5,000 bootstrap resamples, 95% CI`) accented by a `3.0 pt` solid accent left bar on `Speculative vs. Incumbent` (`-6.93m [-7.93, -5.97]` wait, `-2.125 [-2.40, -1.86]` wasted gates/PR) and a `3.0 pt` dark-gray left bar on `Serial vs. Incumbent` (`+3.84m [+3.11, +4.71]` wait, `-2.175 [-2.44, -1.92]` wasted gates/PR), followed by `Speculative vs. Serial` (`-10.78m [-12.09, -9.51]` wait, `+0.050 [+0.02, +0.09]` wasted gates/PR). A two-line muted footer states `Controlled local 40-module Git replay (t_gate = 4.0m); not live production forge telemetry.` and `See caption.` balanced with the 108/108 valid-merge outcome summary.
- **The one thing to see:** A serial exact-head queue eliminates all 261 wasted incumbent re-gates but slows p95 wait from 15.6 to 23.6 minutes via head-of-line blocking, whereas depth-4 speculation keeps wasted re-gates to 6 while dropping p95 wait to 0.01 minutes.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch12_merge_queue_bench.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
assert "[" not in ALT and "]" not in ALT, "Alt text must not contain square brackets"
for _name, _val in (
    ("TITLE", TITLE),
    ("DISPLAY_TITLE", DISPLAY_TITLE),
    ("DISPLAY_SUBTITLE", DISPLAY_SUBTITLE),
    ("CAPTION", CAPTION),
    ("ALT", ALT),
    ("SPEC", SPEC),
):
    assert "\u2014" not in _val, f"Em dash found in {_name}"


def load_summary() -> dict[str, Any]:
    """Load and sanity-check E-10 benchmark summary JSON."""
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    assert data["experiment_id"] == "E-10"
    assert data["seed"] == 20261211
    params = data["parameters"]
    assert params["num_prs"] == 120
    assert params["valid_prs"] == 108
    assert params["injected_conflict"] == 6
    assert params["injected_test_fail"] == 6
    assert params["num_modules"] == 40
    assert params["speculative_k"] == 4
    assert math.isclose(params["t_gate_min"], 4.0, abs_tol=1e-9)

    arms = data["arms"]
    inc = arms["incumbent_ungated_rebase"]
    ser = arms["serial_exact_head"]
    spc = arms["speculative_batch_queue"]

    assert inc["totals"]["rebases"] == 380
    assert inc["totals"]["total_gate_runs"] == 375
    assert inc["totals"]["decisive_gate_runs"] == 114
    assert inc["totals"]["wasted_gate_runs"] == 261

    assert ser["totals"]["rebases"] == 119
    assert ser["totals"]["total_gate_runs"] == 114
    assert ser["totals"]["decisive_gate_runs"] == 114
    assert ser["totals"]["wasted_gate_runs"] == 0

    assert spc["totals"]["rebases"] == 125
    assert spc["totals"]["total_gate_runs"] == 120
    assert spc["totals"]["decisive_gate_runs"] == 114
    assert spc["totals"]["wasted_gate_runs"] == 6

    for arm in (inc, ser, spc):
        assert arm["outcomes"]["merged"] == 108
        assert arm["outcomes"]["rejected_conflict"] == 6
        assert arm["outcomes"]["rejected_test_fail"] == 6

    return data


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.5,
    offset_frac: float = 0.45,
    min_seg: float = 1.6,
    stroke: str = GRAY_DARK,
    sw: float = 0.88,
) -> list[str]:
    """Emit analytically clipped 45-degree (/) pure-vector hatch strokes inside (x, y, w, h)."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.85, f"hatch stroke below 0.85 pt: {sw}"
    out: list[str] = []
    if w <= 0.5 or h <= 0.5:
        return out
    c = step * offset_frac
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if math.hypot(x2 - x1, y2 - y1) >= min_seg:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def circle_marker(
    cx: float,
    cy: float,
    r: float = 3.5,
    fill: str = ACCENT,
    stroke: str = INK,
    sw: float = 1.05,
) -> str:
    """Filled circle marker for p50 median wait."""
    assert sw >= 0.85, f"circle stroke below 0.85 pt: {sw}"
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'
    )


def diamond_marker(
    cx: float,
    cy: float,
    r: float = 4.3,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 1.20,
) -> str:
    """Hollow diamond marker for p95 tail wait."""
    assert sw >= 0.85, f"diamond stroke below 0.85 pt: {sw}"
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return (
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw:.2f}" stroke-linejoin="miter"/>'
    )


def fmt_signed(val: float, decimals: int = 2, suffix: str = "") -> str:
    sign = MINUS if val < 0 else "+"
    return f"{sign}{abs(val):.{decimals}f}{suffix}"


def fmt_ci(lo: float, hi: float, decimals: int = 2) -> str:
    def _num(v: float) -> str:
        if v < 0:
            return f"{MINUS}{abs(v):.{decimals}f}"
        return f"+{v:.{decimals}f}"

    return f"[{_num(lo)}, {_num(hi)}]"


def fmt_min_short(val: float) -> str:
    if 0.0 < val < 0.05:
        return f"{val:.2f}m"
    return f"{val:.1f}m"


def draw(data: dict[str, Any]) -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 512.0  # 7.11 in (<= 545.0 pt; fits one 7 x 10 in KDP page with caption)
    mx = 6.0
    right = W - mx  # 361.2 pt
    body: list[str] = []

    arms = data["arms"]
    inc = arms["incumbent_ungated_rebase"]
    ser = arms["serial_exact_head"]
    spc = arms["speculative_batch_queue"]

    arm_rows = [
        ("Incumbent", "(ungated rebase)", inc),
        ("Serial", "exact-head queue", ser),
        ("Speculative", "queue (K = 4)", spc),
    ]

    # Opaque paper backdrop (KDP print compliance)
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ----------------------------------------------------------------- Header
    # Top-right inverted dark benchmark badge
    badge_w, badge_h = 176.0, 15.0
    badge_x, badge_y = right - badge_w, 5.5
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 10.4,
            BADGE_TEXT,
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # Display title and workload subtitle
    body.append(text(mx, 16.2, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 30.8, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 37.2, right, 37.2, stroke=INK, sw=0.95))

    # Shared horizontal plot frame across Panel A and Panel B
    px0 = 92.0
    px1 = 282.0
    plot_w = px1 - px0  # 190.0 pt

    # =============================================================== PANEL A
    pa_hdr_y = 44.0
    body.append(rect(mx, pa_hdr_y, 13.5, 13.5, fill=INK, stroke="none", sw=0))
    body.append(text(mx + 6.75, pa_hdr_y + 9.7, "A", size=8.2, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(
            mx + 18.5,
            pa_hdr_y + 9.9,
            "Work performed per 108 valid merged PRs",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            right,
            pa_hdr_y + 9.9,
            "Zero-based counts",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Panel A single-row monochrome-safe legend
    leg_a_y = 64.5
    sw_w, sw_h = 12.5, 7.6
    # Swatch 1: Rebases
    lx = mx + 18.5
    body.append(rect(lx, leg_a_y, sw_w, sw_h, fill=GRAY_LIGHT, stroke=INK, sw=0.90))
    body.append(text(lx + sw_w + 4.5, leg_a_y + 6.6, "Rebases", size=8.0, fill=INK, anchor="start"))
    # Swatch 2: Needed gates
    lx2 = 96.0
    body.append(rect(lx2, leg_a_y, sw_w, sw_h, fill=ACCENT, stroke=INK, sw=0.90))
    body.append(text(lx2 + sw_w + 4.5, leg_a_y + 6.6, "Needed gates (114)", size=8.0, fill=INK, anchor="start"))
    # Swatch 3: Wasted re-gates (hatched)
    lx3 = 207.0
    body.append(rect(lx3, leg_a_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx3, leg_a_y, sw_w, sw_h, step=5.0, offset_frac=0.45, min_seg=1.5, stroke=GRAY_DARK, sw=0.88))
    body.append(rect(lx3, leg_a_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.95))
    body.append(text(lx3 + sw_w + 4.5, leg_a_y + 6.6, "Wasted re-gates (hatched)", size=8.0, fill=INK, anchor="start"))

    # Panel A Cartesian plot area
    pa_y0 = 79.0
    pa_row_h = 36.0
    pa_y1 = pa_y0 + 3.0 * pa_row_h  # 187.0
    x_max_a = 400.0
    ticks_a = (0, 100, 200, 300, 400)

    def sxa(count: float) -> float:
        return px0 + (count / x_max_a) * plot_w

    # Vertical gridlines
    for tv in ticks_a[1:]:
        gx = sxa(tv)
        body.append(line(gx, pa_y0, gx, pa_y1, stroke=GRAY_LIGHT, sw=0.88))

    # Subtle row separators between arms
    for r in (1, 2):
        ry = pa_y0 + r * pa_row_h
        body.append(line(mx, ry, right, ry, stroke=GRAY_LIGHT, sw=0.88))

    # Bars and labels for all 3 arms
    for idx, (lbl1, lbl2, arm) in enumerate(arm_rows):
        row_top = pa_y0 + idx * pa_row_h
        # Arm label on left (two crisp horizontal lines)
        body.append(text(px0 - 7.5, row_top + 15.2, lbl1, size=8.2, weight="bold", fill=INK, anchor="end"))
        body.append(text(px0 - 7.5, row_top + 25.4, lbl2, size=8.0, fill=GRAY_DARK, anchor="end"))

        rebases = arm["totals"]["rebases"]
        needed = arm["totals"]["decisive_gate_runs"]
        wasted = arm["totals"]["wasted_gate_runs"]
        total_gates = arm["totals"]["total_gate_runs"]
        wasted_pct = arm["ratios"]["wasted_gate_share"] * 100.0

        # Upper bar: Rebases
        rb_y, rb_h = row_top + 5.2, 11.2
        rb_w = sxa(rebases) - px0
        body.append(rect(px0, rb_y, rb_w, rb_h, fill=GRAY_LIGHT, stroke=INK, sw=0.92))
        rb_lbl = f"{rebases} rebases"
        rb_lx = px0 + rb_w + 4.5
        # Opaque white knockout behind bar-end label so vertical gridlines break cleanly
        ko_w = 46.0
        body.append(rect(rb_lx - 1.5, rb_y + 0.4, ko_w, rb_h - 0.8, fill=PAPER, stroke="none", sw=0))
        body.append(text(rb_lx, rb_y + 8.3, rb_lbl, size=8.0, fill=INK, anchor="start"))

        # Lower bar: Stacked gates (needed + wasted hatched)
        gt_y, gt_h = row_top + 18.8, 12.2
        nd_w = sxa(needed) - px0
        ws_w = sxa(total_gates) - sxa(needed)

        # Needed gates segment (solid ACCENT)
        body.append(rect(px0, gt_y, nd_w, gt_h, fill=ACCENT, stroke=INK, sw=0.92))
        body.append(
            text(
                px0 + nd_w / 2.0,
                gt_y + 8.9,
                str(needed),
                size=8.0,
                weight="bold",
                fill=PAPER,
                anchor="middle",
            )
        )

        # Wasted gates segment (diagonally hatched)
        if wasted > 0:
            ws_x = px0 + nd_w
            body.append(rect(ws_x, gt_y, ws_w, gt_h, fill=PAPER, stroke="none", sw=0))
            h_step = 5.5 if wasted >= 50 else 5.0
            h_col = GRAY_DARK if wasted >= 50 else INK
            body.extend(
                clip_diag_hatch(
                    ws_x,
                    gt_y,
                    ws_w,
                    gt_h,
                    step=h_step,
                    offset_frac=0.45,
                    min_seg=1.2,
                    stroke=h_col,
                    sw=0.88,
                )
            )
            body.append(rect(ws_x, gt_y, ws_w, gt_h, fill="none", stroke=INK, sw=1.05))
            if wasted >= 50:
                # White knockout callout centered inside large wasted hatch block
                in_lbl = f"{wasted} wasted ({wasted_pct:.1f}%)"
                in_ko_w = 72.0
                in_cx = ws_x + ws_w / 2.0
                body.append(
                    rect(
                        in_cx - in_ko_w / 2.0,
                        gt_y + 1.3,
                        in_ko_w,
                        gt_h - 2.6,
                        fill=PAPER,
                        stroke="none",
                        sw=0,
                    )
                )
                body.append(text(in_cx, gt_y + 8.9, in_lbl, size=8.0, weight="bold", fill=INK, anchor="middle"))

        # Gate total label at bar end
        gt_lx = sxa(total_gates) + 4.5
        if wasted == 0:
            gt_lbl = f"{total_gates} gates (0 wasted)"
            gt_ko_w = 76.0
        elif wasted >= 50:
            gt_lbl = f"{total_gates} gates"
            gt_ko_w = 40.0
        else:
            gt_lbl = f"{total_gates} gates ({wasted} wasted, {wasted_pct:.1f}%)"
            gt_ko_w = 96.0
        body.append(rect(gt_lx - 1.5, gt_y + 0.8, gt_ko_w, gt_h - 1.6, fill=PAPER, stroke="none", sw=0))
        body.append(
            text(
                gt_lx,
                gt_y + 8.9,
                gt_lbl,
                size=8.0,
                weight="bold" if wasted >= 50 else "normal",
                fill=INK,
                anchor="start",
            )
        )

    # Panel A spines and ticks
    body.append(line(px0, pa_y0, px0, pa_y1, stroke=INK, sw=1.05))
    body.append(line(px0, pa_y1, px1 + 1.0, pa_y1, stroke=INK, sw=1.05))
    for tv in ticks_a:
        tx = sxa(tv)
        body.append(line(tx, pa_y1, tx, pa_y1 + 3.8, stroke=INK, sw=0.88))
        body.append(text(tx, pa_y1 + 13.4, str(tv), size=8.0, fill=INK, anchor="middle"))

    body.append(
        text(
            (px0 + px1) / 2.0,
            pa_y1 + 24.4,
            "Total operations across 120 submitted PRs (108 valid merged)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Panel separator
    sep_y = 220.5
    body.append(line(mx, sep_y, right, sep_y, stroke=GRAY_LIGHT, sw=0.88))

    # =============================================================== PANEL B
    pb_hdr_y = 228.0
    body.append(rect(mx, pb_hdr_y, 13.5, 13.5, fill=INK, stroke="none", sw=0))
    body.append(text(mx + 6.75, pb_hdr_y + 9.7, "B", size=8.2, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(
            mx + 18.5,
            pb_hdr_y + 9.9,
            "Queue wait latency (simulated minutes, p50 and p95)",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            right,
            pb_hdr_y + 9.9,
            "All 120 PRs",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Panel B single-row legend
    leg_b_y = 248.5
    leg_b_mid = leg_b_y + 3.8
    # Item 1: p50 median
    lb1 = mx + 18.5
    body.append(rect(lb1, leg_b_mid - 3.2, 11.5, 6.4, fill=ACCENT, stroke=INK, sw=0.88))
    body.append(circle_marker(lb1 + 11.5, leg_b_mid, r=3.1, fill=ACCENT, stroke=INK, sw=0.95))
    body.append(text(lb1 + 18.5, leg_b_y + 6.6, "p50 median wait", size=8.0, fill=INK, anchor="start"))

    # Item 2: p95 tail
    lb2 = 123.0
    body.append(rect(lb2, leg_b_mid - 2.4, 11.5, 4.8, fill=GRAY_LIGHT, stroke=INK, sw=0.88))
    body.append(diamond_marker(lb2 + 12.0, leg_b_mid, r=3.7, fill=PAPER, stroke=INK, sw=1.10))
    body.append(text(lb2 + 19.5, leg_b_y + 6.6, "p95 tail wait", size=8.0, fill=INK, anchor="start"))

    # Item 3: Incumbent p95 reference line
    lb3 = 212.0
    body.append(line(lb3 + 4.0, leg_b_mid - 4.4, lb3 + 4.0, leg_b_mid + 4.4, stroke=GRAY_DARK, sw=0.95, dash="2.8,2.0"))
    body.append(text(lb3 + 11.0, leg_b_y + 6.6, "Incumbent p95 (15.6m)", size=8.0, fill=INK, anchor="start"))

    # Panel B Cartesian plot area
    pb_y0 = 264.0
    pb_row_h = 34.0
    pb_y1 = pb_y0 + 3.0 * pb_row_h  # 366.0
    x_max_b = 25.0
    ticks_b = (0, 5, 10, 15, 20, 25)

    def sxb(minutes: float) -> float:
        return px0 + (minutes / x_max_b) * plot_w

    # Serial highlight row tint band (drawn beneath gridlines and bars)
    ser_row_top = pb_y0 + pb_row_h
    body.append(rect(px0, ser_row_top + 0.5, right - px0, pb_row_h - 1.0, fill=TINT, stroke="none", sw=0))

    # Vertical gridlines
    for tv in ticks_b[1:]:
        gx = sxb(tv)
        body.append(line(gx, pb_y0, gx, pb_y1, stroke=GRAY_LIGHT, sw=0.88))

    # Subtle row separators
    for r in (1, 2):
        ry = pb_y0 + r * pb_row_h
        body.append(line(mx, ry, right, ry, stroke=GRAY_LIGHT, sw=0.88))

    # Vertical dashed reference line from Incumbent p95 diamond bottom down across Serial row
    inc_p95 = inc["queue_wait_min_all_prs"]["p95"]
    inc_p95_x = sxb(inc_p95)
    body.append(
        line(
            inc_p95_x,
            pb_y0 + 25.2,
            inc_p95_x,
            ser_row_top + pb_row_h - 1.5,
            stroke=GRAY_DARK,
            sw=0.95,
            dash="3.2,2.2",
        )
    )

    # Panel B spines drawn beneath zero-anchored markers so Speculative markers read unbroken
    body.append(line(px0, pb_y0, px0, pb_y1, stroke=INK, sw=1.05))
    body.append(line(px0, pb_y1, px1 + 1.0, pb_y1, stroke=INK, sw=1.05))

    # Plot each arm's p50 and p95
    for idx, (lbl1, lbl2, arm) in enumerate(arm_rows):
        row_top = pb_y0 + idx * pb_row_h
        row_mid = row_top + 20.5
        row_bg = TINT if idx == 1 else PAPER

        body.append(text(px0 - 7.5, row_top + 14.2, lbl1, size=8.2, weight="bold", fill=INK, anchor="end"))
        body.append(text(px0 - 7.5, row_top + 24.4, lbl2, size=8.0, fill=GRAY_DARK, anchor="end"))

        p50 = arm["queue_wait_min_all_prs"]["median"]
        p95 = arm["queue_wait_min_all_prs"]["p95"]
        x50 = sxb(p50)
        x95 = sxb(p95)

        if idx == 2:
            # Speculative (K = 4): p50 = 0.0m, p95 = 0.01m anchored cleanly atop zero spine
            # Draw hollow diamond first, then smaller filled circle centered inside
            body.append(diamond_marker(x95, row_mid, r=4.8, fill=PAPER, stroke=INK, sw=1.20))
            body.append(circle_marker(x50, row_mid, r=2.3, fill=ACCENT, stroke=INK, sw=0.90))
            lbl_x = px0 + 10.5
            body.append(rect(lbl_x - 1.5, row_mid - 6.8, 134.0, 12.0, fill=PAPER, stroke="none", sw=0))
            body.append(
                f'<text x="{lbl_x:.2f}" y="{row_mid + 2.7:.2f}" font-family="{FONT}" '
                f'font-size="8.0" text-anchor="start">'
                f'<tspan font-weight="bold" fill="{ACCENT}">'
                f'p50 {fmt_min_short(p50)}, p95 {fmt_min_short(p95)}</tspan>'
                f'<tspan dx="3.2" font-weight="normal" fill="{GRAY_DARK}">(near-zero wait)</tspan>'
                f"</text>"
            )
        else:
            # Tail extension bar (p50 -> p95)
            body.append(rect(x50, row_mid - 2.8, x95 - x50, 5.6, fill=GRAY_LIGHT, stroke=INK, sw=0.90))
            # Median bar (0 -> p50)
            body.append(rect(px0, row_mid - 4.8, x50 - px0, 9.6, fill=ACCENT, stroke=INK, sw=0.92))
            # Endpoint markers
            body.append(circle_marker(x50, row_mid, r=3.5, fill=ACCENT, stroke=INK, sw=1.05))
            body.append(diamond_marker(x95, row_mid, r=4.3, fill=PAPER, stroke=INK, sw=1.20))

            # Direct value labels cleanly above markers with row-matched knockout halos
            # p50 label
            body.append(rect(x50 - 13.0, row_top + 2.2, 26.0, 9.6, fill=row_bg, stroke="none", sw=0))
            body.append(
                text(
                    x50,
                    row_top + 10.0,
                    fmt_min_short(p50),
                    size=8.0,
                    weight="bold",
                    fill=ACCENT,
                    anchor="middle",
                )
            )

            if idx == 0:
                # Incumbent p95 label directly to the right of diamond
                p95_lx = x95 + 7.5
                body.append(rect(p95_lx - 1.5, row_mid - 6.0, 42.0, 11.4, fill=PAPER, stroke="none", sw=0))
                body.append(
                    text(
                        p95_lx,
                        row_mid + 2.8,
                        f"p95 {fmt_min_short(p95)}",
                        size=8.0,
                        weight="bold",
                        fill=INK,
                        anchor="start",
                    )
                )
            else:
                # Serial p95 label directly above diamond + dashed head-of-line callout box on right
                body.append(rect(x95 - 13.0, row_top + 2.2, 26.0, 9.6, fill=row_bg, stroke="none", sw=0))
                body.append(
                    text(
                        x95,
                        row_top + 10.0,
                        fmt_min_short(p95),
                        size=8.0,
                        weight="bold",
                        fill=INK,
                        anchor="middle",
                    )
                )
                delta_p95 = p95 - inc_p95
                box_x, box_w = 287.0, right - 287.0  # 74.2 pt wide
                box_y, box_h = row_top + 4.5, 25.0
                # Horizontal leader from right tip of diamond to callout box
                body.append(line(x95 + 5.2, row_mid, box_x - 0.8, row_mid, stroke=INK, sw=0.95))
                body.append(
                    rect(
                        box_x,
                        box_y,
                        box_w,
                        box_h,
                        fill=PAPER,
                        stroke=INK,
                        sw=1.05,
                        dash="3.5,2.2",
                    )
                )
                body.append(
                    text(
                        box_x + box_w / 2.0,
                        box_y + 10.6,
                        "Head-of-line",
                        size=8.0,
                        weight="bold",
                        fill=INK,
                        anchor="middle",
                    )
                )
                body.append(
                    text(
                        box_x + box_w / 2.0,
                        box_y + 20.6,
                        f"slowdown (+{delta_p95:.1f}m)",
                        size=8.0,
                        fill=GRAY_DARK,
                        anchor="middle",
                    )
                )

    # Panel B ticks and axis title
    for tv in ticks_b:
        tx = sxb(tv)
        body.append(line(tx, pb_y1, tx, pb_y1 + 3.8, stroke=INK, sw=0.88))
        body.append(text(tx, pb_y1 + 13.4, str(tv), size=8.0, fill=INK, anchor="middle"))

    body.append(
        text(
            (px0 + px1) / 2.0,
            pb_y1 + 24.4,
            "Queue wait latency (simulated minutes)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # =========================================== PAIRED BOOTSTRAP READOUT STRIP
    pc = data["paired_comparisons"]
    sp_inc = pc["speculative_vs_incumbent"]["all_prs"]
    sr_inc = pc["serial_vs_incumbent"]["all_prs"]
    sp_sr = pc["speculative_vs_serial"]["all_prs"]

    tbl_title_y = 407.5
    body.append(
        text(
            mx,
            tbl_title_y,
            "Paired per-PR differences (N = 120 PRs, 5,000 bootstrap resamples, 95% CI)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    tbl_top = 413.0
    row_h = 15.6
    col1_x = 132.0
    col2_x = 249.0

    # Header band fill
    body.append(rect(mx, tbl_top, right - mx, row_h, fill=TINT, stroke="none", sw=0))
    # Horizontal rules
    body.append(line(mx, tbl_top, right, tbl_top, stroke=INK, sw=1.05))
    body.append(line(mx, tbl_top + row_h, right, tbl_top + row_h, stroke=INK, sw=0.90))
    body.append(line(mx, tbl_top + row_h * 2.0, right, tbl_top + row_h * 2.0, stroke=GRAY_LIGHT, sw=0.88))
    body.append(line(mx, tbl_top + row_h * 3.0, right, tbl_top + row_h * 3.0, stroke=GRAY_LIGHT, sw=0.88))
    body.append(line(mx, tbl_top + row_h * 4.0, right, tbl_top + row_h * 4.0, stroke=INK, sw=1.05))
    # Subtle column dividers
    body.append(line(col1_x, tbl_top, col1_x, tbl_top + row_h * 4.0, stroke=GRAY_LIGHT, sw=0.88))
    body.append(line(col2_x, tbl_top, col2_x, tbl_top + row_h * 4.0, stroke=GRAY_LIGHT, sw=0.88))

    hy = tbl_top + 10.6
    c1_mid = (col1_x + col2_x) / 2.0
    c2_mid = (col2_x + right) / 2.0
    body.append(text(mx + 6.0, hy, "Paired contrast", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(c1_mid, hy, "Mean queue wait diff", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c2_mid, hy, "Wasted gates / PR diff", size=8.0, weight="bold", fill=INK, anchor="middle"))

    strip_rows = [
        ("Speculative vs. Incumbent", sp_inc, ACCENT, "bold", ACCENT),
        ("Serial vs. Incumbent", sr_inc, GRAY_DARK, "bold", INK),
        ("Speculative vs. Serial", sp_sr, None, "normal", INK),
    ]

    for r_idx, (contrast_lbl, comp, rail_col, wait_wt, wait_col) in enumerate(strip_rows, start=1):
        ry = tbl_top + r_idx * row_h
        ry_txt = ry + 10.6
        if rail_col is not None:
            body.append(rect(mx, ry + 0.6, 3.2, row_h - 1.2, fill=rail_col, stroke="none", sw=0))

        w_mean = comp["queue_wait_min_mean_diff"]["diff_a_minus_b"]
        w_lo, w_hi = comp["queue_wait_min_mean_diff"]["bootstrap_95_ci"]
        g_mean = comp["wasted_gate_runs_mean_diff"]["diff_a_minus_b"]
        g_lo, g_hi = comp["wasted_gate_runs_mean_diff"]["bootstrap_95_ci"]

        wait_str = f"{fmt_signed(w_mean, 2, 'm')} {fmt_ci(w_lo, w_hi, 2)}"
        gate_str = f"{fmt_signed(g_mean, 3)} {fmt_ci(g_lo, g_hi, 2)}"

        body.append(
            text(
                mx + 6.5,
                ry_txt,
                contrast_lbl,
                size=8.0,
                weight="bold" if r_idx == 1 else "normal",
                fill=INK,
                anchor="start",
            )
        )
        body.append(text(c1_mid, ry_txt, wait_str, size=8.0, weight=wait_wt, fill=wait_col, anchor="middle"))
        body.append(
            text(
                c2_mid,
                ry_txt,
                gate_str,
                size=8.0,
                weight="bold" if r_idx == 1 else "normal",
                fill=ACCENT if r_idx == 1 else INK,
                anchor="middle",
            )
        )

    # ================================================================ FOOTER
    foot_y = tbl_top + row_h * 4.0 + 13.0  # 488.4
    body.append(
        text(
            mx,
            foot_y,
            "Controlled local 40-module Git replay (t_gate = 4.0m); not live production forge telemetry.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            foot_y + 11.2,
            "See caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            right,
            foot_y + 11.2,
            "All 3 arms: 108/108 valid PRs merged (6 conflicts, 6 test fails rejected).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def self_check_svg(src_text: str) -> None:
    """Enforce KDP vector, font, stroke, and punctuation invariants before rendering."""
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text, "Raster <image> element forbidden"
    assert "opacity=" not in src_text, "Transparency forbidden for KDP print"
    sizes = [float(m) for m in re.findall(r'font-size="([0-9.]+)"', src_text)]
    assert sizes and min(sizes) >= 8.0, f"Font size below 8.0 pt: {min(sizes)}"
    strokes = [float(m) for m in re.findall(r'stroke-width="([0-9.]+)"', src_text)]
    nonzero_strokes = [s for s in strokes if s > 0.0]
    assert nonzero_strokes and min(nonzero_strokes) >= 0.85, (
        f"Non-zero stroke below 0.85 pt: {min(nonzero_strokes)}"
    )


def main() -> int:
    data = load_summary()
    dest = FIGURES / "ch12" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw(data)
    self_check_svg(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    spec_path = dest.with_name(dest.name + ".spec.md")
    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    spec_path.write_text(spec_text, encoding="utf-8")
    print(
        f"ch12_merge_queue_bench: wrote {src.name}, {dest.name}.svg, "
        f"{dest.name}.pdf, {spec_path.name}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
