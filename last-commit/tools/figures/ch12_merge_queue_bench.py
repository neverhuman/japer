#!/usr/bin/env python3
"""Draw Figure 12-6: Local Git merge-queue integration benchmark (E-10).

Chapter 12 empirical two-panel benchmark figure (Section 12.13, paired with
Section 12.6 Merge Queue) built strictly with tools/figures/theme.py from
verified benchmark output in experiments/e10_merge_queue/summary.json:
- Full-width header banner: LOCAL 120-PR GIT REPLAY · SIMULATED QUEUE WAIT
- Panel A (top): Integration & gate work performed per 108 valid merged PRs
  (zero-based 0 to 400 axis) comparing Eager rebase (ungated refresh), Serial
  queue (exact-head), and Speculative queue (K = 4):
    * Eager rebase:       380 rebases; 375 gates (114 needed + 261 wasted, 69.6%)
    * Serial queue:       119 rebases; 114 gates (114 needed + 0 wasted)
    * Speculative (K=4):  125 rebases; 120 gates (114 needed + 6 wasted, 5.0%)
- Panel B (bottom): Simulated queue wait latency (p50 and p95, all 120 PRs,
  0 to 25 simulated minutes) cleanly separated from Total time to resolution
  (p95 including 4.0m gate run) in an aligned right column:
    * Eager rebase:       p50 6.6m, p95 15.6m  | Total p95: 19.6m
    * Serial queue:       p50 9.6m, p95 23.6m (+8.0m head-of-line) | Total p95: 27.1m
    * Speculative (K=4):  p50 0.0m, p95 0.01m  | Total p95:  4.0m (gate only)
- Compact two-line paired-bootstrap takeaway strip (N = 120 PRs, 5,000
  resamples, 95% CI) and clean scope footer (not live production telemetry).

Pure vector, Linux Biolinum O only (secondary labels 8.2-8.8 pt, strictly
>= 8.0 pt), every non-zero stroke >= 0.85 pt, zero em dashes, zero rasters,
zero opacity.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch12_merge_queue_bench.py
"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    FONT,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    MIN_PT,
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

TITLE = "Local 120-PR Git replay across three merge-queue policies (simulated queue wait)"
DISPLAY_TITLE = "Merge-queue integration benchmark"
BANNER_TEXT = f"LOCAL 120-PR GIT REPLAY  {MIDDOT}  SIMULATED QUEUE WAIT"
DISPLAY_SUBTITLE = (
    f"40-module local Git repo  {MIDDOT}  108 valid + 12 faults  {MIDDOT}  "
    f"real git rebase/merge  {MIDDOT}  t_gate = 4.0m"
)

CAPTION = (
    "Figure 12-6. Local 120-PR Git replay benchmark (E-10, 40-module repository over "
    "8 simulated hours, seed 20261211, t_gate = 4.0m) separating integration and gate "
    "work (Panel A) from simulated queue wait and total p95 time to resolution (Panel B) "
    "across eager ungated rebasing, a serial exact-head queue, and a speculative queue "
    "at depth four."
)

ALT = (
    "Two-panel empirical horizontal chart titled Merge-queue integration benchmark "
    "with a full-width dark header banner reading LOCAL 120-PR GIT REPLAY, SIMULATED "
    "QUEUE WAIT and a subtitle noting a 40-module local Git repo, 108 valid plus 12 "
    "injected faults, real git rebase and merge, and 4.0-minute gate time. Panel A at "
    "the top compares integration and gate work per 108 valid merged PRs on a zero-based "
    "0 to 400 operations axis. Eager rebase (ungated refresh) uses 380 rebases and 375 "
    "gates, consisting of 114 needed gates plus 261 diagonally hatched wasted re-gates "
    "(69.6 percent wasted). Serial queue (exact-head) drops to 119 rebases and 114 needed "
    "gates with 0 wasted. Speculative queue (K equals 4) uses 125 rebases and 120 gates "
    "(114 needed plus 6 wasted, 5.0 percent). Panel B below separates simulated queue "
    "wait latency on a 0 to 25 minute axis (filled teal circle for p50 median, hollow "
    "diamond for p95 tail) from an aligned right column showing total p95 time to "
    "resolution including the 4.0-minute gate run. Eager rebase has p50 6.6 minutes and "
    "p95 15.6 minutes queue wait (total p95 19.6 minutes). Serial queue on a shaded band "
    "slows to p50 9.6 minutes and p95 23.6 minutes queue wait, an 8.0-minute head-of-line "
    "slowdown (total p95 27.1 minutes). Speculative queue at depth 4 drops queue wait to "
    "p50 0.0 minutes and p95 0.01 minutes while total p95 resolution equals 4.0 minutes "
    "(gate time only). A compact paired-bootstrap summary box reports Speculative versus "
    "Eager saves 6.93 minutes mean wait (interval minus 7.93 to minus 5.97) and cuts 2.13 "
    "wasted gates per PR, while Serial versus Eager cuts 2.18 wasted gates per PR but adds "
    "3.84 minutes mean head-of-line wait. A footer notes controlled local Git replay, not "
    "live production forge telemetry, with 108 of 108 valid PRs merged across all arms."
)

SPEC = """# Figure 12-6: {title}

- **Figure ID:** {fig_id} (Figure 12-6)
- **Title:** {title}
- **Kind:** De-cluttered two-panel empirical benchmark chart (controlled local 120-PR Git replay with simulated queue wait)
- **Section:** 12.13 A Thesis You Can Test (paired with 12.6 The Merge Queue; trace `E-10`, `T-05`, `B-06`, `A-04`)
- **Purpose:** Show the `E-10` local Git replay results cleanly: make local replay and simulated timing unmistakable, separate integration/gate work (Panel A) from queue wait latency and total integration time including the 4.0m gate (Panel B), distinguish eager ungated rebasing from serial exact-head queuing, and highlight the `15.6m -> 23.6m vs. 0.01m` p95 queue-wait jump without redundant micro-boxes.
- **Data:** Empirical benchmark output read directly from `experiments/e10_merge_queue/summary.json` (experiment `E-10`, seed `20261211`, 40-module local Git repository, 120 submitted PRs over 480.0 simulated minutes, Zipf alpha `1.2`, `t_gate = 4.0m`, 108 valid PRs, 6 injected conflicts, 6 injected test failures; all three arms merged 108/108 valid PRs): `incumbent_ungated_rebase` (380 rebases, 375 gates = 114 needed + 261 wasted [69.6%]; queue wait p50 `6.6m`, p95 `15.6m`; total resolution p95 `19.6m`); `serial_exact_head` (119 rebases, 114 gates = 114 needed + 0 wasted; queue wait p50 `9.6m`, p95 `23.6m`, `+8.0m` head-of-line slowdown; total resolution p95 `27.1m`); `speculative_batch_queue` (`K = 4`: 125 rebases, 120 gates = 114 needed + 6 wasted [5.0%]; queue wait p50 `0.0m`, p95 `0.01m`; total resolution p95 `4.0m`). Paired 5,000-resample bootstrap 95% CIs (`N = 120`): Speculative vs. Eager `-6.93m [-7.93, -5.97]` mean wait and `-2.125 [-2.40, -1.86]` wasted gates/PR; Serial vs. Eager `+3.84m [+3.11, +4.71]` mean wait and `-2.175 [-2.44, -1.92]` wasted gates/PR. Controlled local Git replay only; not live production forge telemetry.
- **Elements:** Opaque white `367.2 x 478.0 pt` backdrop (`5.10 x 6.64 in`); bold `10.8 pt` title, unmistakable full-width inverted black banner `LOCAL 120-PR GIT REPLAY · SIMULATED QUEUE WAIT`, `8.2 pt` subtitle, and `1.00 pt` ink rule. **Panel A (top):** inverted `A` badge, `8.8 pt` bold title `Integration & gate work (per 108 valid merged PRs)`, single-row three-swatch legend (`Rebases`, `Needed gates (114)`, `Wasted re-gates`), zero-based `0` to `400` count axis comparing `Eager rebase (ungated refresh)`, `Serial queue (exact-head)`, and `Speculative queue (K = 4)`. **Panel B (bottom):** light divider, inverted `B` badge, `8.8 pt` bold title `Simulated queue wait vs. total p95 time (all 120 PRs)`, single-row legend (`p50 wait`, `p95 wait`, `Eager p95 (15.6m)`), aligned `0` to `25` simulated-minute queue-wait plot paired with a cleanly separated right column `Total p95 (incl. 4m gate)` showing `19.6m`, `27.1m`, and `4.0m` so queue wait is never conflated with total integration time; direct bold labels (`15.6m`, `23.6m (+8.0m)`, `0.01m`) without dashed micro-box clutter. Compact two-line accent-railed paired-bootstrap summary strip and italic scope footer. Every label horizontal `Linux Biolinum O` at `>= 8.0 pt` (secondary labels `8.2-8.8 pt`), every non-zero stroke `>= 0.85 pt`, zero rasters, zero opacity.
- **The one thing to see:** Serial exact-head queuing eliminates all 261 wasted re-gates from eager rebasing but pushes p95 queue wait from 15.6m to 23.6m (+8.0m head-of-line blocking), whereas depth-4 speculation keeps wasted re-gates to 6 while dropping p95 queue wait to 0.01m (leaving only the 4.0m gate itself).
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch12_merge_queue_bench.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT
assert "{" not in ALT and "}" not in ALT
assert "[" not in ALT and "]" not in ALT
for _nm, _val in (("TITLE", TITLE), ("DISPLAY_TITLE", DISPLAY_TITLE), ("DISPLAY_SUBTITLE", DISPLAY_SUBTITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_nm}"


def load_summary() -> dict[str, Any]:
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    assert data["experiment_id"] == "E-10"
    assert data["seed"] == 20261211
    arms = data["arms"]
    assert arms["incumbent_ungated_rebase"]["totals"]["rebases"] == 380
    assert arms["incumbent_ungated_rebase"]["totals"]["wasted_gate_runs"] == 261
    assert arms["serial_exact_head"]["totals"]["wasted_gate_runs"] == 0
    assert arms["speculative_batch_queue"]["totals"]["wasted_gate_runs"] == 6
    return data


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def clip_diag_hatch(
    x: float, y: float, w: float, h: float,
    step: float = 5.4, offset_frac: float = 0.45, min_seg: float = 1.4,
    stroke: str = GRAY_DARK, sw: float = 0.88,
) -> list[str]:
    assert step >= 5.0 and sw >= 0.85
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


def circle_marker(cx: float, cy: float, r: float = 3.6, fill: str = ACCENT, stroke: str = INK, sw: float = 1.05) -> str:
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def diamond_marker(cx: float, cy: float, r: float = 4.4, fill: str = PAPER, stroke: str = INK, sw: float = 1.25) -> str:
    d = f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="miter"/>'


def rich_text(x: float, y: float, spans: list[tuple[str, str]], size: float = 8.3, fill: str = INK, anchor: str = "start") -> str:
    assert size >= MIN_PT
    parts = [f'<tspan font-weight="bold">{escape(c)}</tspan>' if w == "bold" else escape(c) for c, w in spans]
    return f'<text x="{x:.2f}" y="{y:.2f}" xml:space="preserve" font-family="{FONT}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{"".join(parts)}</text>'


def fmt_signed(val: float, decimals: int = 2, suffix: str = "") -> str:
    return f"{MINUS if val < 0 else '+'}{abs(val):.{decimals}f}{suffix}"


def fmt_ci(lo: float, hi: float, decimals: int = 2) -> str:
    def _n(v: float) -> str:
        return f"{MINUS}{abs(v):.{decimals}f}" if v < 0 else f"+{v:.{decimals}f}"
    return f"[{_n(lo)}, {_n(hi)}]"


def fmt_min(val: float) -> str:
    if 0.0 < val < 0.05:
        return f"{val:.2f}m"
    return f"{val:.1f}m"


def draw(data: dict[str, Any]) -> str:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt
    H = 478.0
    mx = 6.0
    right = W - mx  # 361.2 pt
    cw = right - mx  # 355.2 pt

    arms = data["arms"]
    inc = arms["incumbent_ungated_rebase"]
    ser = arms["serial_exact_head"]
    spc = arms["speculative_batch_queue"]

    arm_rows = [
        ("Eager rebase", "ungated refresh", inc),
        ("Serial queue", "exact-head", ser),
        ("Speculative", "queue (K = 4)", spc),
    ]

    body: list[str] = [fill_rect(0.0, 0.0, W, H, PAPER)]

    # ── Header with unmistakable full-width dark scope banner ────────────────
    body.append(text(mx, 16.0, DISPLAY_TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))
    body.append(rect(mx, 21.5, cw, 16.0, fill=INK, stroke="none", sw=0, rx=1.8))
    body.append(text(W / 2.0, 32.4, BANNER_TEXT, size=8.4, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx, 48.2, DISPLAY_SUBTITLE, size=8.2, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 54.4, right, 54.4, stroke=INK, sw=1.00))

    # Shared horizontal plot coordinates for Panel A & Panel B
    px0 = 84.0
    px1 = 276.0
    plot_w = px1 - px0  # 192.0 pt

    # ================================================================ PANEL A
    pa_y = 61.5
    body.append(rect(mx, pa_y, 13.5, 13.5, fill=INK, stroke="none", sw=0, rx=1.5))
    body.append(text(mx + 6.75, pa_y + 10.0, "A", size=8.5, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx + 18.5, pa_y + 10.2, "Integration & gate work (per 108 valid merged PRs)", size=8.8, weight="bold", fill=INK, anchor="start"))

    # Panel A legend
    leg_a_y = 82.0
    sw_w, sw_h = 12.0, 7.6
    lx1 = mx + 18.5
    body.append(rect(lx1, leg_a_y, sw_w, sw_h, fill=GRAY_LIGHT, stroke=INK, sw=0.90))
    body.append(text(lx1 + sw_w + 4.5, leg_a_y + 6.8, "Rebases", size=8.3, fill=INK, anchor="start"))

    lx2 = 96.0
    body.append(rect(lx2, leg_a_y, sw_w, sw_h, fill=ACCENT, stroke=INK, sw=0.90))
    body.append(text(lx2 + sw_w + 4.5, leg_a_y + 6.8, "Needed gates (114)", size=8.3, fill=INK, anchor="start"))

    lx3 = 212.0
    body.append(fill_rect(lx3, leg_a_y, sw_w, sw_h, PAPER))
    body.extend(clip_diag_hatch(lx3, leg_a_y, sw_w, sw_h, step=5.0, stroke=GRAY_DARK, sw=0.88))
    body.append(rect(lx3, leg_a_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.95))
    body.append(text(lx3 + sw_w + 4.5, leg_a_y + 6.8, "Wasted re-gates", size=8.3, fill=INK, anchor="start"))

    pa_y0 = 96.5
    pa_row_h = 36.0
    pa_y1 = pa_y0 + 3.0 * pa_row_h  # 204.5
    x_max_a = 400.0
    ticks_a = (0, 100, 200, 300, 400)

    def sxa(count: float) -> float:
        return px0 + (count / x_max_a) * plot_w

    for tv in ticks_a[1:]:
        gx = sxa(tv)
        body.append(line(gx, pa_y0, gx, pa_y1, stroke=GRAY_LIGHT, sw=0.88))
    for r in (1, 2):
        ry = pa_y0 + r * pa_row_h
        body.append(line(mx, ry, right, ry, stroke=GRAY_LIGHT, sw=0.88))

    for idx, (lbl1, lbl2, arm) in enumerate(arm_rows):
        row_top = pa_y0 + idx * pa_row_h
        body.append(text(px0 - 7.0, row_top + 15.0, lbl1, size=8.5, weight="bold", fill=INK, anchor="end"))
        body.append(text(px0 - 7.0, row_top + 25.8, lbl2, size=8.2, fill=GRAY_DARK, anchor="end"))

        rebases = arm["totals"]["rebases"]
        needed = arm["totals"]["decisive_gate_runs"]
        wasted = arm["totals"]["wasted_gate_runs"]
        total_gates = arm["totals"]["total_gate_runs"]
        wasted_pct = arm["ratios"]["wasted_gate_share"] * 100.0

        # Upper bar: Rebases
        rb_y, rb_h = row_top + 4.8, 11.4
        rb_w = sxa(rebases) - px0
        body.append(rect(px0, rb_y, rb_w, rb_h, fill=GRAY_LIGHT, stroke=INK, sw=0.92))
        rb_lx = px0 + rb_w + 4.8
        body.append(fill_rect(rb_lx - 1.5, rb_y + 0.4, 52.0, rb_h - 0.8, PAPER))
        body.append(text(rb_lx, rb_y + 8.6, f"{rebases} rebases", size=8.3, fill=INK, anchor="start"))

        # Lower bar: Needed + Wasted gates
        gt_y, gt_h = row_top + 18.6, 12.6
        nd_w = sxa(needed) - px0
        ws_w = sxa(total_gates) - sxa(needed)
        body.append(rect(px0, gt_y, nd_w, gt_h, fill=ACCENT, stroke=INK, sw=0.92))
        body.append(text(px0 + nd_w / 2.0, gt_y + 9.2, str(needed), size=8.3, weight="bold", fill=PAPER, anchor="middle"))

        if wasted > 0:
            ws_x = px0 + nd_w
            body.append(fill_rect(ws_x, gt_y, ws_w, gt_h, PAPER))
            body.extend(clip_diag_hatch(ws_x, gt_y, ws_w, gt_h, step=5.5 if wasted >= 50 else 5.0, stroke=GRAY_DARK if wasted >= 50 else INK, sw=0.88))
            body.append(rect(ws_x, gt_y, ws_w, gt_h, fill="none", stroke=INK, sw=1.05))
            if wasted >= 50:
                in_cx = ws_x + ws_w / 2.0
                body.append(fill_rect(in_cx - 40.0, gt_y + 1.2, 80.0, gt_h - 2.4, PAPER))
                body.append(text(in_cx, gt_y + 9.2, f"{wasted} wasted ({wasted_pct:.1f}%)", size=8.2, weight="bold", fill=INK, anchor="middle"))

        gt_lx = sxa(total_gates) + 4.8
        if wasted == 0:
            gt_lbl, gt_ko = f"{total_gates} gates (0 wasted)", 82.0
        elif wasted >= 50:
            gt_lbl, gt_ko = f"{total_gates} gates", 44.0
        else:
            gt_lbl, gt_ko = f"{total_gates} gates ({wasted} wasted, {wasted_pct:.1f}%)", 106.0
        body.append(fill_rect(gt_lx - 1.5, gt_y + 0.6, gt_ko, gt_h - 1.2, PAPER))
        body.append(text(gt_lx, gt_y + 9.2, gt_lbl, size=8.3, weight="bold" if wasted >= 50 else "normal", fill=INK, anchor="start"))

    body.append(line(px0, pa_y0, px0, pa_y1, stroke=INK, sw=1.05))
    body.append(line(px0, pa_y1, px1 + 1.0, pa_y1, stroke=INK, sw=1.05))
    for tv in ticks_a:
        tx = sxa(tv)
        body.append(line(tx, pa_y1, tx, pa_y1 + 3.8, stroke=INK, sw=0.88))
        body.append(text(tx, pa_y1 + 13.4, str(tv), size=8.3, fill=INK, anchor="middle"))
    body.append(text((px0 + px1) / 2.0, pa_y1 + 24.4, "Operations across 120 submitted PRs (zero-based)", size=8.3, weight="bold", fill=INK, anchor="middle"))

    # Divider A -> B
    body.append(line(mx, 237.5, right, 237.5, stroke=GRAY_LIGHT, sw=0.90))

    # ================================================================ PANEL B
    # Simulated queue wait cleanly separated from Total p95 integration time
    # ================================================================
    pb_y = 245.0
    body.append(rect(mx, pb_y, 13.5, 13.5, fill=INK, stroke="none", sw=0, rx=1.5))
    body.append(text(mx + 6.75, pb_y + 10.0, "B", size=8.5, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx + 18.5, pb_y + 10.2, "Simulated queue wait vs. total time to resolution (all 120 PRs)", size=8.8, weight="bold", fill=INK, anchor="start"))

    # Panel B legend + aligned right-column header
    leg_b_y = 265.5
    leg_b_mid = leg_b_y + 3.8
    lb1 = mx + 18.5
    body.append(rect(lb1, leg_b_mid - 3.2, 11.5, 6.4, fill=ACCENT, stroke=INK, sw=0.88))
    body.append(circle_marker(lb1 + 11.5, leg_b_mid, r=3.1, fill=ACCENT, stroke=INK, sw=0.95))
    body.append(text(lb1 + 18.5, leg_b_y + 6.8, "p50 wait", size=8.3, fill=INK, anchor="start"))

    lb2 = 96.0
    body.append(rect(lb2, leg_b_mid - 2.4, 11.5, 4.8, fill=GRAY_LIGHT, stroke=INK, sw=0.88))
    body.append(diamond_marker(lb2 + 12.0, leg_b_mid, r=3.7, fill=PAPER, stroke=INK, sw=1.15))
    body.append(text(lb2 + 19.5, leg_b_y + 6.8, "p95 wait", size=8.3, fill=INK, anchor="start"))

    lb3 = 166.0
    body.append(line(lb3 + 4.0, leg_b_mid - 4.4, lb3 + 4.0, leg_b_mid + 4.4, stroke=GRAY_DARK, sw=0.95, dash="2.8,2.0"))
    body.append(text(lb3 + 11.0, leg_b_y + 6.8, "Eager p95 (15.6m)", size=8.3, fill=INK, anchor="start"))

    # Distinct right column header: Total integration time (wait + 4.0m gate)
    tot_col_x = 286.0
    tot_cx = (tot_col_x + right) / 2.0  # 323.6
    body.append(text(tot_cx, leg_b_y + 2.0, "Total p95", size=8.3, weight="bold", fill=INK, anchor="middle"))
    body.append(text(tot_cx, leg_b_y + 11.4, "(wait + 4m gate)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    pb_y0 = 283.0
    pb_row_h = 33.0
    pb_y1 = pb_y0 + 3.0 * pb_row_h  # 382.0
    x_max_b = 25.0
    ticks_b = (0, 5, 10, 15, 20, 25)

    def sxb(minutes: float) -> float:
        return px0 + (minutes / x_max_b) * plot_w

    # Subtle shaded band on Serial row to spotlight the head-of-line slowdown
    ser_row_top = pb_y0 + pb_row_h
    body.append(fill_rect(px0, ser_row_top + 0.5, right - px0, pb_row_h - 1.0, TINT))

    # Vertical gridlines & right-column separator
    for tv in ticks_b[1:]:
        gx = sxb(tv)
        body.append(line(gx, pb_y0, gx, pb_y1, stroke=GRAY_LIGHT, sw=0.88))
    body.append(line(tot_col_x, pb_y0, tot_col_x, pb_y1, stroke=GRAY_DARK, sw=0.90))
    for r in (1, 2):
        ry = pb_y0 + r * pb_row_h
        body.append(line(mx, ry, right, ry, stroke=GRAY_LIGHT, sw=0.88))

    # Vertical dashed Eager p95 reference line (15.6m)
    inc_p95 = inc["queue_wait_min_all_prs"]["p95"]
    inc_p95_x = sxb(inc_p95)
    body.append(line(inc_p95_x, pb_y0 + 23.0, inc_p95_x, ser_row_top + pb_row_h - 1.5, stroke=GRAY_DARK, sw=0.95, dash="3.2,2.2"))

    # Panel B spines
    body.append(line(px0, pb_y0, px0, pb_y1, stroke=INK, sw=1.05))
    body.append(line(px0, pb_y1, px1 + 1.0, pb_y1, stroke=INK, sw=1.05))

    for idx, (lbl1, lbl2, arm) in enumerate(arm_rows):
        row_top = pb_y0 + idx * pb_row_h
        row_mid = row_top + 20.5
        row_bg = TINT if idx == 1 else PAPER

        body.append(text(px0 - 7.0, row_top + 14.0, lbl1, size=8.5, weight="bold", fill=INK, anchor="end"))
        body.append(text(px0 - 7.0, row_top + 24.6, lbl2, size=8.2, fill=GRAY_DARK, anchor="end"))

        p50 = arm["queue_wait_min_all_prs"]["median"]
        p95 = arm["queue_wait_min_all_prs"]["p95"]
        tot_p95 = arm["time_to_resolution_min_all_prs"]["p95"]
        x50, x95 = sxb(p50), sxb(p95)

        if idx == 2:
            # Speculative (K = 4): near-zero wait anchored cleanly on zero spine
            body.append(diamond_marker(x95, row_mid, r=5.0, fill=PAPER, stroke=INK, sw=1.25))
            body.append(circle_marker(x50, row_mid, r=2.5, fill=ACCENT, stroke=INK, sw=0.90))
            lbl_x = px0 + 11.0
            body.append(fill_rect(lbl_x - 1.5, row_mid - 7.2, 166.0, 13.0, PAPER))
            body.append(
                f'<text x="{lbl_x:.2f}" y="{row_mid + 3.0:.2f}" font-family="{FONT}" font-size="8.6" text-anchor="start">'
                f'<tspan font-weight="bold" fill="{ACCENT}">p50 {fmt_min(p50)}, p95 {fmt_min(p95)}</tspan>'
                f'<tspan dx="4.0" font-weight="normal" fill="{GRAY_DARK}">(near-zero wait)</tspan>'
                f"</text>"
            )
            body.append(text(tot_cx, row_top + 15.0, f"{tot_p95:.1f}m", size=8.8, weight="bold", fill=ACCENT, anchor="middle"))
            body.append(text(tot_cx, row_top + 25.4, "(gate only)", size=8.0, fill=GRAY_DARK, anchor="middle"))
        else:
            body.append(rect(x50, row_mid - 2.9, x95 - x50, 5.8, fill=GRAY_LIGHT, stroke=INK, sw=0.90))
            body.append(rect(px0, row_mid - 4.9, x50 - px0, 9.8, fill=ACCENT, stroke=INK, sw=0.92))
            body.append(circle_marker(x50, row_mid, r=3.6, fill=ACCENT, stroke=INK, sw=1.05))
            body.append(diamond_marker(x95, row_mid, r=4.4, fill=PAPER, stroke=INK, sw=1.25))

            # Crisp direct p50 label above circle
            body.append(fill_rect(x50 - 14.0, row_top + 1.8, 28.0, 10.2, row_bg))
            body.append(text(x50, row_top + 10.2, fmt_min(p50), size=8.4, weight="bold", fill=ACCENT, anchor="middle"))

            if idx == 0:
                p95_lx = x95 + 7.5
                body.append(fill_rect(p95_lx - 1.5, row_mid - 6.6, 52.0, 12.2, PAPER))
                body.append(text(p95_lx, row_mid + 3.0, f"p95 {fmt_min(p95)}", size=8.6, weight="bold", fill=INK, anchor="start"))
                body.append(text(tot_cx, row_mid + 3.0, f"{tot_p95:.1f}m", size=8.6, weight="bold", fill=INK, anchor="middle"))
            else:
                delta_p95 = p95 - inc_p95
                # Direct clean annotation right above the Serial tail bar (clears BOTH inc_p95_x and tot_col_x)
                body.append(fill_rect(inc_p95_x + 3.5, row_top + 1.8, 69.0, 10.4, row_bg))
                body.append(
                    text(
                        x95 + 4.0,
                        row_top + 10.2,
                        f"{fmt_min(p95)} (+{delta_p95:.1f}m)",
                        size=8.5,
                        weight="bold",
                        fill=INK,
                        anchor="end",
                    )
                )
                body.append(text(tot_cx, row_mid + 3.0, f"{tot_p95:.1f}m", size=8.6, weight="bold", fill=INK, anchor="middle"))

    for tv in ticks_b:
        tx = sxb(tv)
        body.append(line(tx, pb_y1, tx, pb_y1 + 3.8, stroke=INK, sw=0.88))
        body.append(text(tx, pb_y1 + 13.4, str(tv), size=8.3, fill=INK, anchor="middle"))
    body.append(text((px0 + px1) / 2.0, pb_y1 + 24.6, "Simulated queue wait latency (minutes)", size=8.4, weight="bold", fill=INK, anchor="middle"))

    # ======================================== COMPACT BOOTSTRAP SUMMARY STRIP
    pc = data["paired_comparisons"]
    sp_inc = pc["speculative_vs_incumbent"]["all_prs"]
    sr_inc = pc["serial_vs_incumbent"]["all_prs"]

    sp_w = sp_inc["queue_wait_min_mean_diff"]
    sp_g = sp_inc["wasted_gate_runs_mean_diff"]
    sr_w = sr_inc["queue_wait_min_mean_diff"]
    sr_g = sr_inc["wasted_gate_runs_mean_diff"]

    sb_y, sb_h = 416.5, 31.0
    body.append(rect(mx, sb_y, cw, sb_h, fill=TINT, stroke=GRAY_DARK, sw=0.88))
    body.append(fill_rect(mx, sb_y, 3.4, sb_h, ACCENT))
    body.append(
        rich_text(
            mx + 8.5,
            sb_y + 12.2,
            [
                ("Paired bootstrap (95% CI): ", "bold"),
                (
                    f"Speculative vs. Eager {fmt_signed(sp_w['diff_a_minus_b'], 2, 'm')} "
                    f"{fmt_ci(*sp_w['bootstrap_95_ci'], 2)} wait, "
                    f"{fmt_signed(sp_g['diff_a_minus_b'], 2)} wasted/PR",
                    "normal",
                ),
            ],
            size=8.2,
        )
    )
    body.append(
        text(
            mx + 8.5,
            sb_y + 24.4,
            (
                f"Serial vs. Eager cuts {fmt_signed(sr_g['diff_a_minus_b'], 2)} wasted gates/PR "
                f"but adds {fmt_signed(sr_w['diff_a_minus_b'], 2, 'm')} {fmt_ci(*sr_w['bootstrap_95_ci'], 2)} mean head-of-line wait."
            ),
            size=8.2,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Footer ───────────────────────────────────────────────────────────────
    body.append(line(mx, 454.5, right, 454.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            467.0,
            "Local 40-module Git replay (seed 20261211); not live forge telemetry. All 3 arms merged 108/108 valid PRs.",
            size=8.1,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def self_check_svg(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text, "Raster <image> element forbidden"
    assert "opacity=" not in src_text, "Transparency forbidden for KDP print"
    sizes = [float(m) for m in re.findall(r'font-size="([0-9.]+)"', src_text)]
    assert sizes and min(sizes) >= 8.0, f"Font size below 8.0 pt: {min(sizes)}"
    strokes = [float(m) for m in re.findall(r'stroke-width="([0-9.]+)"', src_text)]
    nonzero_strokes = [s for s in strokes if s > 0.0]
    assert nonzero_strokes and min(nonzero_strokes) >= 0.85, f"Non-zero stroke below 0.85 pt: {min(nonzero_strokes)}"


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
    print(f"ch12_merge_queue_bench: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {spec_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
