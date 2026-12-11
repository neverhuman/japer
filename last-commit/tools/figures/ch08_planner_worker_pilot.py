#!/usr/bin/env python3
"""Draw Figure 8-7: E-2 planner-by-worker (2x2) and single-agent pilot.

Chapter 8 (Section 8.11 Measuring Plan Quality) pure-vector two-panel empirical
figure built strictly with tools/figures/theme.py from
experiments/e02_planner_worker/summary.json (60 sealed runs, Dec 11, 2026):
- Top badge: 2x2 + SINGLE PILOT (60 RUNS)
- Panel A (top): Zero-based horizontal bar chart (0% to 100%) comparing all 5
  arms on Strict Pre-Registered Parent-Order Pass Rate (with dedicated capped
  95% Wilson CI whiskers beneath each bar) PLUS distinct hollow-diamond markers
  connected by dashed bridge lines showing the Post-Hoc Suffix-Normalized Logic
  Pass Rate (separating small-worker missing-.py JSON key drops from code logic):
  1. Frontier plan + Mid work: 10/12 (83.3%, CI [55.2%, 95.3%]), logic 10/12 (0 drops)
  2. Single-agent (Mid): 9/12 (75.0%, CI [46.8%, 91.1%]), logic 9/12 (0 drops)
  3. Small plan + Mid work: 7/12 (58.3%, CI [32.0%, 80.7%]), logic 7/12 (2 drops)
  4. Frontier plan + Small work: 4/12 (33.3%, CI [13.8%, 60.9%]) -> norm 10/12 (83.3%, 8 drops)
  5. Small plan + Small work: 2/12 (16.7%, CI [4.7%, 44.8%]) -> norm 7/12 (58.3%, 10 drops)
- Panel B (bottom): Paired-contrast forest strip (strict pre-registered Newcombe
  95% CIs, bold vertical dashed 0 pp null line) plotting the 4 decisive contrasts:
  1. Frontier+Mid minus Small+Mid: +25.0 pp [-5.2, +50.5 pp] (p = 0.25)
  2. Frontier+Mid minus Single-Mid: +8.3 pp [-15.8, +32.7 pp] (p = 1.00)
  3. Frontier+Small minus Single-Mid: -41.7 pp [-64.3, -6.4 pp] (p = 0.0625)
  4. Small+Small minus Single-Mid: -58.3 pp [-78.4, -18.5 pp] (p = 0.0156)
  Plus a bordered Harness Lesson callout strip and two-line italic footer.

Pure vector, Linux Biolinum O only (every label >= 8.0 pt), every non-zero
stroke >= 0.85 pt, zero Unicode em dashes, zero rasters, zero raw model codes,
zero ledger IDs inside the SVG artwork.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch08_planner_worker_pilot.py
"""

from __future__ import annotations

import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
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
TIMES = "\u00d7"
MIDDOT = "\u00b7"

FIG_ID = "fig-08-7"
SLUG = "fig-08-7-planner-worker-pilot"
SUMMARY_PATH = ROOT / "experiments" / "e02_planner_worker" / "summary.json"

TITLE = "Planner by worker (2x2) and single-agent pilot on 12 multi-file parent orders"
DISPLAY_TITLE = "Planner by worker pilot"
SUBTITLE = f"12 unseen multi-file Python orders {TIMES} 5 arms  {MIDDOT}  sealed integration pytest  {MIDDOT}  Dec 11, 2026"
BADGE = "2x2 + SINGLE PILOT (60 RUNS)"

# (arm_key, display_label, bar_style)
ARM_SPECS: tuple[tuple[str, str, str], ...] = (
    ("frontier_plan__mid_work", "Frontier plan + Mid work", "mid_2x2"),
    ("single_agent_mid", "Single-agent (Mid)", "single"),
    ("small_plan__mid_work", "Small plan + Mid work", "mid_2x2"),
    ("frontier_plan__small_work", "Frontier plan + Small work", "small_2x2"),
    ("small_plan__small_work", "Small plan + Small work", "small_2x2"),
)

# (contrast_key, display_label)
CONTRAST_SPECS: tuple[tuple[str, str], ...] = (
    ("frontier_plan__mid_work__minus__small_plan__mid_work", "Frontier+Mid minus Small+Mid"),
    ("frontier_plan__mid_work__minus__single_agent_mid", "Frontier+Mid minus Single-Mid"),
    ("frontier_plan__small_work__minus__single_agent_mid", "Frontier+Small minus Single-Mid"),
    ("small_plan__small_work__minus__single_agent_mid", "Small+Small minus Single-Mid"),
)

A_TICKS: tuple[int, ...] = (0, 25, 50, 75, 100)
B_X_MIN = -90.0
B_X_MAX = 60.0
B_TICKS: tuple[int, ...] = (-90, -60, -30, 0, 30, 60)

CAPTION = (
    "Figure 8-7. Pre-registered E-2 planner-by-worker (2x2) and single-agent pilot "
    "across 12 unseen multi-file Python parent orders (60 sealed integration pytest "
    "runs, December 11, 2026; plan lint 12/12 on both planner tiers). Panel A shows "
    "strict pre-registered parent-order pass rates with 95% Wilson intervals alongside "
    "post-hoc .py suffix-normalized logic pass rates (hollow diamonds, diagnostic only) "
    "isolating missing-.py JSON key drops on small workers. Panel B plots the four "
    "decisive strict paired contrasts with exact Newcombe 95% intervals and exact "
    "McNemar p-values. Controlled benchmark pilot only; production matched-spend fleet "
    "evaluation stays pending (E-2, T-03, A-12, A-17, B-04)."
)

# Zero double quotes, zero curly braces, zero em dashes, zero ledger IDs, zero raw model codes.
ALT = (
    "Two-panel pure-vector empirical figure titled Planner by worker pilot with an "
    "inverted black top-right badge reading 2x2 + SINGLE PILOT (60 RUNS) and a subtitle "
    "reading 12 unseen multi-file Python orders times 5 arms, sealed integration pytest, "
    "Dec 11, 2026. Panel A at the top is a zero-based horizontal bar chart from 0 to 100 "
    "percent comparing all five arms on strict pre-registered parent-order pass rate "
    "(n equals 12 orders per arm), with capped 95 percent Wilson confidence interval "
    "whiskers drawn cleanly beneath each bar and hollow white black-rimmed diamonds "
    "marking post-hoc .py suffix-normalized logic pass rates, joined by dashed bridge "
    "lines where schema key drops shifted the score. Solid dark teal bars encode 2x2 "
    "arms with mid workers, a tinted dashed-border bar encodes the single-agent mid "
    "baseline, and diagonally hatched white bars encode 2x2 arms with small workers. "
    "From top to bottom: Frontier plan plus Mid work achieves 10 of 12 or 83.3 percent "
    "(95 percent Wilson interval 55.2 to 95.3 percent, 0 key drops, normalized logic "
    "10 of 12); Single-agent (Mid) achieves 9 of 12 or 75.0 percent (interval 46.8 to "
    "91.1 percent, 0 key drops, normalized logic 9 of 12); Small plan plus Mid work "
    "achieves 7 of 12 or 58.3 percent (interval 32.0 to 80.7 percent, 2 key drops, "
    "normalized logic 7 of 12); Frontier plan plus Small work achieves 4 of 12 or 33.3 "
    "percent strict (interval 13.8 to 60.9 percent, 8 key drops) with a dashed bridge "
    "extending right to a hollow diamond at 10 of 12 or 83.3 percent matching Frontier "
    "plus Mid; and Small plan plus Small work achieves 2 of 12 or 16.7 percent strict "
    "(interval 4.7 to 44.8 percent, 10 key drops) with a dashed bridge extending right "
    "to a hollow diamond at 7 of 12 or 58.3 percent matching Small plus Mid. Panel B at "
    "the bottom is a paired-contrast forest strip spanning minus 90 to plus 60 percentage "
    "points with a bold dashed vertical null line at 0 percentage points separating a "
    "hatched tinted negative zone on the left from a white positive zone on the right, "
    "plotting exact Newcombe 95 percent intervals and exact McNemar p-values for four "
    "strict contrasts. Frontier plus Mid minus Small plus Mid uses a filled teal circle "
    "on a dashed interval bar crossing zero at plus 25.0 percentage points (interval minus "
    "5.2 to plus 50.5 percentage points, 3 wins and 0 losses, p equals 0.25). Frontier "
    "plus Mid minus Single-Mid uses a filled teal circle on a dashed interval bar "
    "crossing zero at plus 8.3 percentage points (interval minus 15.8 to plus 32.7 "
    "percentage points, 1 win and 0 losses, p equals 1.00). Frontier plus Small minus "
    "Single-Mid uses a solid black square on a heavy solid interval bar wholly below zero "
    "at minus 41.7 percentage points (interval minus 64.3 to minus 6.4 percentage points, "
    "0 wins and 5 losses, p equals 0.0625). Small plus Small minus Single-Mid uses a "
    "solid black square on a heavy solid interval bar wholly below zero at minus 58.3 "
    "percentage points (interval minus 78.4 to minus 18.5 percentage points, 0 wins and "
    "7 losses, p equals 0.0156). Below Panel B sits a bordered accent-railed callout "
    "box stating the harness lesson that strict JSON key drops drove 8 to 10 small-worker "
    "fails and post-hoc normalization recovers a plus 25.0 percentage point frontier-planner "
    "lift on both worker tiers (10 of 12 versus 7 of 12). An italic footer notes 12 unseen "
    "multi-file Python orders with plan lint 12 of 12 on both tiers, states that the "
    "production matched-spend cohort stays pending, and refers to the caption."
)

SPEC = """# Figure 8-7: {title}

- **Figure ID:** {fig_id} (Figure 8-7)
- **Title:** {title}
- **Kind:** Two-panel empirical chart (Panel A zero-based horizontal bar chart with dedicated 95% Wilson confidence interval whiskers and post-hoc hollow-diamond bridge diagnostic; Panel B aligned strict paired-contrast forest strip with vertical 0 pp dashed null line, exact Newcombe 95% intervals, and harness-lesson callout)
- **Section:** 8.11 Measuring Plan Quality (8.11.2 Planner by worker: the experiment; empirical companion to design Figure 8-6; trace `E-2`, `T-03`, `A-12`, `A-17`, `B-04`)
- **Purpose:** Report the complete December 11, 2026 pre-registered `E-2` five-arm pilot on 12 unseen multi-file Python parent orders (60 sealed runs), displaying honest strict pre-registered outcomes and exact Newcombe 95% paired contrasts while visually isolating the post-hoc JSON `.py` key-drop harness lesson on small workers without conflating it with primary scores.
- **Data:** Pre-registered study `E-2` (`experiments/PREREGISTRATION.md`, preregistration commit `e3902a8`, frozen 12-order suite commit `b9fb88e`, scored per-run ledger `experiments/e02_planner_worker/results.jsonl`, aggregated statistics `experiments/e02_planner_worker/summary.json`, completed December 11, 2026; 12 unseen multi-file Python parent orders across 3 task classes x 5 arms = 60 sealed integration `pytest` runs; plan lint pass `12/12` with `0` violations on both planner tiers; `0` blocking questions raised across all 60 runs). Strict pre-registered parent-order pass rates (`n = 12` per arm, 95% Wilson CI) and post-hoc `.py` suffix-normalized logic pass rates (diagnostic only, isolating missing-`.py` JSON output key drops): `frontier_plan__mid_work` strict `10/12` = `83.3%` (CI `[55.2%, 95.3%]`, exact `[0.552, 0.953]`, median wall `103.52 s`, `0` key drops, normalized logic `10/12` = `83.3%`); `single_agent_mid` strict `9/12` = `75.0%` (CI `[46.8%, 91.1%]`, exact `[0.4677, 0.9111]`, median wall `39.54 s`, `0` key drops, normalized logic `9/12` = `75.0%`); `small_plan__mid_work` strict `7/12` = `58.3%` (CI `[32.0%, 80.7%]`, exact `[0.3195, 0.8067]`, median wall `43.12 s`, `2` key drops, normalized logic `7/12` = `58.3%`); `frontier_plan__small_work` strict `4/12` = `33.3%` (CI `[13.8%, 60.9%]`, exact `[0.1381, 0.6094]`, median wall `95.58 s`, `8` key drops, normalized logic `10/12` = `83.3%`); `small_plan__small_work` strict `2/12` = `16.7%` (CI `[4.7%, 44.8%]`, exact `[0.047, 0.448]`, median wall `21.40 s`, `10` key drops, normalized logic `7/12` = `58.3%`). Strict pre-registered paired contrasts (`n = 12` pairs, exact Newcombe method-10 95% CI, exact two-sided McNemar p-value): plotted four decisive contrasts are `Frontier+Mid minus Small+Mid` `+25.0 pp [-5.2, +50.5 pp]` (`3W/0L`, `p = 0.25`), `Frontier+Mid minus Single-Mid` `+8.3 pp [-15.8, +32.7 pp]` (`1W/0L`, `p = 1.00`), `Frontier+Small minus Single-Mid` `-41.7 pp [-64.3, -6.4 pp]` (`0W/5L`, `p = 0.0625`), and `Small+Small minus Single-Mid` `-58.3 pp [-78.4, -18.5 pp]` (`0W/7L`, `p = 0.0156`); fifth recorded contrast in `summary.json` is `Frontier+Small minus Small+Small` `+16.7 pp [-10.5, +42.1 pp]` (`2W/0L`, `p = 0.50`). Post-hoc diagnostic implication: normalizing bare module stems recovers an identical `+25.0 pp` frontier-planner lift on both worker tiers (`10/12` vs `7/12`). Scope boundary: controlled public multi-file benchmark pilot (`60` runs); production matched-spend fleet evaluation remains open (`[A-12]`, `[A-17]`, `[B-04]`, `T-03`). Model tiers are strictly anonymized as `frontier`, `mid`, and `small`.
- **Elements:** Opaque white `367.2 x 538.0 pt` backdrop (`stroke="none"`); header with bold `10.8 pt` display title `Planner by worker pilot`, top-right inverted monochrome `INK` pill badge `2x2 + SINGLE PILOT (60 RUNS)`, `8.1 pt` subtitle naming 12 unseen multi-file Python orders x 5 arms, sealed integration pytest, and Dec 11, 2026, above a `1.00 pt` ink divider rule. **Panel A (top):** inverted `A` badge and bold title `Strict pre-registered parent pass rate vs. post-hoc .py logic diagnostic`; two-line legend separating Row 1 strict primary bar styles (`Strict: 2x2 + Mid` solid accent, `Single-agent` tinted dashed border, `2x2 + Small` diagonally hatched white with pure-vector hatch `step = 5.2 pt, sw = 0.85 pt`, and capped `95% Wilson CI` whisker) from Row 2 post-hoc diagnostic swatch (dashed bridge into hollow white ink-rimmed diamond: `Post-hoc .py suffix-normalized logic rate (diagnostic; dashed bridge where shifted)`); aligned column headers (`Arm (key drops · logic)`, `Strict [95% CI]`); zero-based `0%` to `100%` horizontal bar chart (`px0 = 136.0` to `px1 = 294.0`, `158.0 pt` plot width, `0.85 pt` vertical gridlines at `25%`, `50%`, `75%`, `100%`) with five `29.0 pt` rows pairing two-line left arm and key-drop labels, B&W-distinct `10.2 pt` strict bars, dedicated white-haloed capped `INK` 95% Wilson CI whiskers with strict point dots placed cleanly `4.6 pt` beneath each bar (zero bridge/whisker overlap), white-haloed hollow diamonds (`r = 4.2`) marking post-hoc normalized logic pass rates on every row connected by dashed bridges (`sw = 1.30`, dash `3.4,2.2`) with white-backed `10/12` and `7/12` direct tags on the two small-worker rows, and two-line right readouts (`k/12 (rate%)` and `CI [lo%, hi%]`); bottom axis, ticks, and bold axis title `Parent-order pass rate (%, n = 12 orders/arm)`. Light horizontal divider separates Panel A from Panel B. **Panel B (bottom):** inverted `B` badge and bold title `Strict paired contrasts (exact Newcombe 95% CIs, n = 12 pairs)`; single-row legend pairing filled accent circle on dashed whisker (`95% CI spans 0`), solid ink square on heavy solid whisker (`95% CI < 0`), and hatched tint box with vertical dashed rule (`0 pp null & deficit zone`); aligned column and zone headers (`Strict paired contrast`, `2nd ahead (< 0)`, bold `0 pp`, `1st ahead (> 0)`, `Diff [95% CI]`); paired-contrast forest strip on the exact same `158.0 pt` plot frame spanning `-90` to `+60 pp` (`30 pp` ticks every `31.6 pt`), with upward-hatched tinted negative region (`x < 0`, `step = 6.8 pt, sw = 0.85 pt`), white positive region (`x > 0`), bold white-haloed vertical dashed `0 pp` null line (`sw = 1.45, dash = 4.4,2.6`), subtle dotted horizontal row guides, two-line left labels showing contrast names and discordant `W/L · McNemar p`, white-haloed capped Newcombe 95% CI whiskers with redundant B&W markers (filled accent ink-rimmed circles on dashed bars for the two Mid-work contrasts crossing zero; solid ink squares on heavy solid bars for the two Small-work deficits wholly below zero), and two-line right readouts (`diff pp` and `[lo, hi pp]`); bottom axis with true minus signs and taller bold zero tick, bold axis title `Strict paired pass-rate difference (percentage points, pp)`, and a bordered `TINT` callout box anchored by a `3.4 pt` solid `ACCENT` left bar stating the harness lesson (`strict JSON key drops drove 8-10 small-worker fails; post-hoc normalization recovers +25.0 pp frontier-planner lift on BOTH worker tiers (10/12 vs 7/12)`). Light horizontal divider and two-line italic footer complete the figure. Every text label uses horizontal `Linux Biolinum O` at `>= 8.0 pt`, every non-zero stroke is `>= 0.85 pt`, and redundant fill, hatch, border dash, marker shape, and bridge encodings stay fully legible in monochrome KDP print.
- **The one thing to see:** Under strict pre-registered scoring, small-tier workers lose sharply to the single-agent mid baseline (4/12 and 2/12 vs. 9/12, deficits of -41.7 and -58.3 pp), but post-hoc normalization reveals that missing-.py JSON key drops caused 8 to 10 small-worker failures and that a frontier planner lifts underlying code logic by an identical +25.0 pp on both mid and small worker tiers (10/12 vs. 7/12).
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch08_planner_worker_pilot.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
for _nm, _val in (("TITLE", TITLE), ("DISPLAY_TITLE", DISPLAY_TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_nm}"


def pct_1dp(prop: float) -> str:
    """Format a [0, 1] proportion as a percentage with 1 decimal place (half-up)."""
    val = (Decimal(str(prop)) * Decimal("100")).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{val}%"


def fmt_signed_pp(prop_diff: float) -> str:
    """Format a proportion difference as signed percentage points with 1 decimal (half-up)."""
    val = (Decimal(str(prop_diff)) * Decimal("100")).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    if val == Decimal("0.0"):
        return "0.0"
    if val < 0:
        return f"{MINUS}{abs(val):.1f}"
    return f"+{val:.1f}"


def fmt_tick_pp(val: int) -> str:
    if val < 0:
        return f"{MINUS}{abs(val)}"
    if val > 0:
        return f"+{val}"
    return "0"


def fmt_p(p_val: float) -> str:
    if p_val >= 0.1 or abs(round(p_val, 2) - p_val) < 1e-9:
        return f"{p_val:.2f}"
    return f"{p_val:.4f}"


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def stroked_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 0.90,
    rx: float = 0.0,
    dash: str = "",
) -> str:
    assert sw >= 0.85, f"stroke-width below 0.85 pt: {sw}"
    return rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash)


def dot(cx: float, cy: float, r: float, fill: str = INK, stroke: str = "none", sw: float = 0.0) -> str:
    if stroke == "none":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    assert sw >= 0.85, f"stroke-width below 0.85 pt: {sw}"
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def diamond(cx: float, cy: float, r: float, fill: str, stroke: str = INK, sw: float = 1.25) -> str:
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    if stroke == "none":
        return f'<path d="{d}" fill="{fill}" stroke="none"/>'
    assert sw >= 0.85, f"stroke-width below 0.85 pt: {sw}"
    return path(d, stroke=stroke, sw=sw, fill=fill)


def rich_text(
    x: float,
    y: float,
    spans: list[tuple[str, str]],
    size: float = 8.0,
    fill: str = INK,
    anchor: str = "start",
    style: str = "normal",
) -> str:
    """Emit a <text> element containing mixed regular/bold <tspan> runs in Linux Biolinum O."""
    assert size >= MIN_PT, f"text below {MIN_PT} pt: {spans!r}"
    parts: list[str] = []
    for content, weight in spans:
        if weight == "bold":
            assert style == "normal", "Do not combine bold + italic in Linux Biolinum O"
            parts.append(f'<tspan font-weight="bold">{escape(content)}</tspan>')
        else:
            parts.append(escape(content))
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" xml:space="preserve" font-family="{FONT}" font-size="{size}" '
        f'font-style="{style}" fill="{fill}" text-anchor="{anchor}">{"".join(parts)}</text>'
    )


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.2,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped pure-vector diagonal hatch segments inside (x, y, w, h)."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.85, f"hatch stroke-width below 0.85 pt: {sw}"
    out: list[str] = []
    if w <= 0.6 or h <= 0.6:
        return out
    if slope == 1:
        c = step * 0.5
        while c < w + h:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
            if abs(x2 - x1) > 0.30 or abs(y2 - y1) > 0.30:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if abs(x2 - x1) > 0.30 or abs(y2 - y1) > 0.30:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def panel_tag(x: float, y: float, letter: str) -> list[str]:
    """Draw a compact inverted monochrome panel badge (A / B)."""
    size = 13.0
    return [
        stroked_rect(x, y, size, size, fill=INK, stroke=INK, sw=0.85, rx=1.5),
        text(x + size / 2.0, y + 9.8, letter, size=8.5, weight="bold", fill=PAPER, anchor="middle"),
    ]


def draw_whisker_below(x_lo: float, x_pt: float, x_hi: float, cy: float, cap_half: float = 2.4) -> list[str]:
    """Draw a white-haloed capped 95% Wilson CI whisker with aligned strict point dot."""
    return [
        line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=2.60),
        line(x_lo, cy - cap_half - 0.5, x_lo, cy + cap_half + 0.5, stroke=PAPER, sw=2.30),
        line(x_hi, cy - cap_half - 0.5, x_hi, cy + cap_half + 0.5, stroke=PAPER, sw=2.30),
        line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.15),
        line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.05),
        line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.05),
        dot(x_pt, cy, 2.7, fill=PAPER),
        dot(x_pt, cy, 1.9, fill=INK),
    ]


def load_summary() -> dict[str, Any]:
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    assert data["experiment"] == "E-2", f"Unexpected experiment: {data['experiment']}"
    assert int(data["n_orders"]) == 12, f"Expected 12 orders, got {data['n_orders']}"
    assert int(data["total_runs"]) == 60, f"Expected 60 runs, got {data['total_runs']}"
    by_arm = data["by_arm"]
    post_hoc = data["post_hoc_forensic_diagnostic"]["by_arm"]
    strict_rates: list[float] = []
    for arm_key, _, _ in ARM_SPECS:
        arm = by_arm[arm_key]
        ph = post_hoc[arm_key]
        assert int(arm["n"]) == 12, f"Expected n=12 for {arm_key}"
        assert int(arm["passed_k"]) == int(ph["strict_passed_k"]), f"Strict mismatch for {arm_key}"
        if arm["plan_lint_pass_k"] is not None:
            assert int(arm["plan_lint_pass_k"]) == 12, f"Expected 12/12 plan lint for {arm_key}"
        strict_rates.append(float(arm["pass_rate"]))
    assert strict_rates == sorted(strict_rates, reverse=True), f"Arms not sorted descending: {strict_rates}"
    contrasts = data["paired_contrasts"]
    for ckey, _ in CONTRAST_SPECS:
        assert ckey in contrasts, f"Missing contrast: {ckey}"
    return data


def draw(data: dict[str, Any]) -> str:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
    H = 538.0  # <= 545.0 pt KDP single-page ceiling
    mx = 6.0
    right = W - mx  # 361.2 pt
    content_w = right - mx  # 355.2 pt

    # Exact shared horizontal plot window for Panel A (0-100%) and Panel B (-90 to +60 pp)
    px0 = 136.0
    px1 = 294.0
    plot_w = px1 - px0  # 158.0 pt

    def sx_a(pct: float) -> float:
        return px0 + (pct / 100.0) * plot_w

    def sx_b(pp: float) -> float:
        return px0 + ((pp - B_X_MIN) / (B_X_MAX - B_X_MIN)) * plot_w

    body: list[str] = []

    # Opaque white KDP backdrop (no stroke)
    body.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # ------------------------------------------------------------------ Header
    body.append(text(mx, 17.5, DISPLAY_TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))

    badge_w = 128.0
    badge_h = 15.6
    badge_x = right - badge_w
    badge_y = 5.2
    body.append(stroked_rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 10.6,
            BADGE,
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    body.append(text(mx, 31.0, SUBTITLE, size=8.1, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 38.4, right, 38.4, stroke=INK, sw=1.00))

    # ------------------------------------------------------------------ Panel A
    body.extend(panel_tag(mx, 44.0, "A"))
    body.append(
        text(
            mx + 17.5,
            53.8,
            "Strict pre-registered parent pass rate vs. post-hoc .py logic diagnostic",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel A Legend Row 1: Strict primary bar encodings + Wilson CI
    leg_a1_y = 67.8
    # Swatch 1: 2x2 + Mid (solid accent)
    body.append(stroked_rect(mx, leg_a1_y - 6.4, 10.0, 6.8, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(mx + 13.5, leg_a1_y, "Strict: 2x2 + Mid", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Single-agent (tint + dashed border)
    s2_x = mx + 79.0
    body.append(stroked_rect(s2_x, leg_a1_y - 6.4, 10.0, 6.8, fill=TINT, stroke=INK, sw=1.05, dash="3.0,1.6"))
    body.append(text(s2_x + 13.5, leg_a1_y, "Single-agent", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: 2x2 + Small (hatched white)
    s3_x = mx + 145.0
    body.append(fill_rect(s3_x, leg_a1_y - 6.4, 10.0, 6.8, PAPER))
    body.extend(clip_diag_hatch(s3_x, leg_a1_y - 6.4, 10.0, 6.8, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(s3_x, leg_a1_y - 6.4, 10.0, 6.8, fill="none", stroke=INK, sw=0.85))
    body.append(text(s3_x + 13.5, leg_a1_y, "2x2 + Small", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: 95% Wilson CI whisker
    s4_x = mx + 208.0
    wy_a = leg_a1_y - 3.0
    body.append(line(s4_x, wy_a, s4_x + 14.0, wy_a, stroke=INK, sw=1.15))
    body.append(line(s4_x, wy_a - 2.6, s4_x, wy_a + 2.6, stroke=INK, sw=1.05))
    body.append(line(s4_x + 14.0, wy_a - 2.6, s4_x + 14.0, wy_a + 2.6, stroke=INK, sw=1.05))
    body.append(dot(s4_x + 7.0, wy_a, 1.9, fill=INK))
    body.append(text(s4_x + 17.5, leg_a1_y, "95% Wilson CI", size=8.0, fill=INK, anchor="start"))

    # Panel A Legend Row 2: Post-hoc hollow diamond + dashed bridge
    leg_a2_y = 80.2
    dy_leg = leg_a2_y - 3.0
    body.append(line(mx, dy_leg, mx + 12.5, dy_leg, stroke=INK, sw=1.25, dash="3.2,2.0"))
    body.append(diamond(mx + 16.5, dy_leg, 3.8, fill=PAPER, stroke=INK, sw=1.25))
    body.append(
        text(
            mx + 24.0,
            leg_a2_y,
            "Post-hoc .py suffix-normalized logic rate (diagnostic; dashed bridge where shifted)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Panel A column headers
    hdr_a_y = 93.8
    body.append(text(mx + 1.0, hdr_a_y, f"Arm (key drops {MIDDOT} logic)", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(right, hdr_a_y, "Strict [95% CI]", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel A plot frame & vertical gridlines
    py0_a = 98.8
    row_pitch_a = 29.0
    bar_h = 10.2
    first_cy_a = py0_a + 14.5  # 113.3
    py1_a = first_cy_a + 4 * row_pitch_a + 14.5  # 243.8

    body.append(line(px0, py0_a, px1, py0_a, stroke=GRAY_LIGHT, sw=0.85))
    for tv in A_TICKS:
        if tv == 0:
            continue
        tx = sx_a(float(tv))
        body.append(line(tx, py0_a, tx, py1_a, stroke=GRAY_LIGHT, sw=0.85))

    by_arm = data["by_arm"]
    post_hoc = data["post_hoc_forensic_diagnostic"]["by_arm"]

    for idx, (arm_key, arm_label, bar_style) in enumerate(ARM_SPECS):
        arm = by_arm[arm_key]
        ph = post_hoc[arm_key]
        n_tot = int(arm["n"])
        passed_k = int(arm["passed_k"])
        rate_prop = float(arm["pass_rate"])
        lo_prop = float(arm["pass_ci95"][0])
        hi_prop = float(arm["pass_ci95"][1])
        key_drops = int(ph["missing_py_key_runs"])
        norm_k = int(ph["suffix_normalized_passed_k"])
        norm_prop = norm_k / float(n_tot)

        cy = first_cy_a + idx * row_pitch_a
        by = cy - 8.2
        cy_bar = by + bar_h / 2.0
        cy_whisker = by + bar_h + 4.8

        bw = sx_a(rate_prop * 100.0) - px0
        x_strict = px0 + bw
        x_norm = sx_a(norm_prop * 100.0)

        # Left two-line arm label & diagnostic key-drop / logic subline
        body.append(
            text(
                mx + 1.0,
                cy - 1.4,
                arm_label,
                size=8.1,
                weight="bold" if idx == 0 else "normal",
                fill=INK,
                anchor="start",
            )
        )
        drop_word = "drop" if key_drops == 1 else "drops"
        if norm_k != passed_k:
            sub_lbl = f"{key_drops} key {drop_word} {MIDDOT} logic {norm_k}/{n_tot} ({pct_1dp(norm_prop)})"
        else:
            sub_lbl = f"{key_drops} key {drop_word} {MIDDOT} logic {norm_k}/{n_tot}"
        body.append(text(mx + 1.0, cy + 9.0, sub_lbl, size=8.0, fill=GRAY_DARK, anchor="start"))

        # Strict pre-registered horizontal bar starting strictly at 0%
        if bar_style == "mid_2x2":
            body.append(stroked_rect(px0, by, bw, bar_h, fill=ACCENT, stroke=INK, sw=0.95))
        elif bar_style == "single":
            body.append(stroked_rect(px0, by, bw, bar_h, fill=TINT, stroke=INK, sw=1.15, dash="3.6,2.0"))
        else:
            body.append(fill_rect(px0, by, bw, bar_h, PAPER))
            body.extend(clip_diag_hatch(px0, by, bw, bar_h, step=5.2, slope=1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0, by, bw, bar_h, fill="none", stroke=INK, sw=0.95))

        # Dedicated capped 95% Wilson CI whisker directly beneath the bar
        body.extend(draw_whisker_below(sx_a(lo_prop * 100.0), x_strict, sx_a(hi_prop * 100.0), cy_whisker, cap_half=2.4))

        # Post-hoc .py suffix-normalized logic marker (hollow diamond) + dashed bridge where shifted
        if norm_k > passed_k:
            bridge_x1 = x_strict + 0.5
            bridge_x2 = x_norm - 4.4
            body.append(line(bridge_x1, cy_bar, bridge_x2, cy_bar, stroke=PAPER, sw=2.70))
            body.append(line(bridge_x1, cy_bar, bridge_x2, cy_bar, stroke=INK, sw=1.30, dash="3.4,2.2"))
            body.append(diamond(x_norm, cy_bar, 5.4, fill=PAPER, stroke="none"))
            body.append(diamond(x_norm, cy_bar, 4.2, fill=PAPER, stroke=INK, sw=1.35))
            # Crisp white-backed direct fraction label right of shifted diamond
            tag_lbl = f"{norm_k}/{n_tot}"
            tag_x = x_norm + 5.2
            tag_w = 19.2 if norm_k >= 10 else 15.6
            body.append(fill_rect(tag_x - 0.9, cy_bar - 4.8, tag_w + 1.4, 9.4, PAPER))
            body.append(text(tag_x, cy_bar + 2.8, tag_lbl, size=8.0, weight="bold", fill=INK, anchor="start"))
        else:
            body.append(diamond(x_norm, cy_bar, 4.9, fill=PAPER, stroke="none"))
            body.append(diamond(x_norm, cy_bar, 3.7, fill=PAPER, stroke=INK, sw=1.25))

        # Right two-line strict readout
        body.append(
            text(
                right,
                cy - 1.4,
                f"{passed_k}/{n_tot} ({pct_1dp(rate_prop)})",
                size=8.1,
                weight="bold" if idx == 0 else "normal",
                fill=INK,
                anchor="end",
            )
        )
        body.append(
            text(
                right,
                cy + 9.0,
                f"CI [{pct_1dp(lo_prop)}, {pct_1dp(hi_prop)}]",
                size=8.0,
                fill=GRAY_DARK,
                anchor="end",
            )
        )

    # Panel A solid 0% y-axis spine (drawn after bars so dashed single-agent border never breaks it)
    body.append(line(px0, py0_a, px0, py1_a, stroke=INK, sw=1.05))

    # Panel A bottom x-axis, ticks, and axis title
    body.append(line(px0, py1_a, px1, py1_a, stroke=INK, sw=1.05))
    for tv in A_TICKS:
        tx = sx_a(float(tv))
        body.append(line(tx, py1_a, tx, py1_a + 3.6, stroke=INK, sw=0.90))
        body.append(text(tx, py1_a + 12.2, f"{tv}%", size=8.0, fill=INK, anchor="middle"))

    body.append(
        text(
            (px0 + px1) / 2.0,
            py1_a + 22.8,
            "Parent-order pass rate (%, n = 12 orders/arm)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Divider between Panel A and Panel B
    body.append(line(mx, 274.2, right, 274.2, stroke=GRAY_LIGHT, sw=0.85))

    # ------------------------------------------------------------------ Panel B
    body.extend(panel_tag(mx, 281.0, "B"))
    body.append(
        text(
            mx + 17.5,
            290.8,
            "Strict paired contrasts (exact Newcombe 95% CIs, n = 12 pairs)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel B legend row
    leg_b_y = 305.5
    # Swatch 1: CI spans 0 (filled accent circle on dashed bar)
    body.append(line(mx, leg_b_y - 3.0, mx + 14.0, leg_b_y - 3.0, stroke=INK, sw=1.35, dash="3.4,2.0"))
    body.append(dot(mx + 7.0, leg_b_y - 3.0, 3.5, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(text(mx + 17.5, leg_b_y, "95% CI spans 0", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: CI < 0 (solid ink square on heavy solid bar)
    sb2_x = mx + 82.0
    body.append(line(sb2_x, leg_b_y - 3.0, sb2_x + 14.0, leg_b_y - 3.0, stroke=INK, sw=1.60))
    body.append(stroked_rect(sb2_x + 3.8, leg_b_y - 6.2, 6.4, 6.4, fill=INK, stroke=INK, sw=0.90))
    body.append(text(sb2_x + 17.5, leg_b_y, "95% CI < 0", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: 0 pp null & negative zone
    sb3_x = mx + 148.0
    body.append(fill_rect(sb3_x, leg_b_y - 7.0, 14.0, 8.2, TINT))
    body.extend(clip_diag_hatch(sb3_x, leg_b_y - 7.0, 14.0, 8.2, step=5.0, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(sb3_x + 7.0, leg_b_y - 7.2, sb3_x + 7.0, leg_b_y + 1.4, stroke=INK, sw=1.30, dash="3.0,2.0"))
    body.append(text(sb3_x + 18.0, leg_b_y, "0 pp null & deficit zone", size=8.0, fill=INK, anchor="start"))

    # Panel B column & zone headers
    x_zero = sx_b(0.0)
    hdr_b_y = 320.5
    body.append(text(mx + 1.0, hdr_b_y, "Strict paired contrast", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(px0 + 1.5, hdr_b_y, "2nd ahead (< 0)", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(x_zero, hdr_b_y, "0 pp", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(px1 - 1.5, hdr_b_y, "1st ahead (> 0)", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(right, hdr_b_y, "Diff [95% CI]", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel B plot frame
    py0_b = 326.0
    row_pitch_b = 27.0
    first_cy_b = py0_b + 14.5  # 340.5
    py1_b = first_cy_b + 3 * row_pitch_b + 14.5  # 436.0

    # Negative half-plane (x < 0): tint + upward diagonal pure-vector hatch
    body.append(fill_rect(px0, py0_b, x_zero - px0, py1_b - py0_b, TINT))
    body.extend(clip_diag_hatch(px0, py0_b, x_zero - px0, py1_b - py0_b, step=6.8, slope=1, stroke=GRAY_LIGHT, sw=0.85))

    # Plot boundaries and vertical gridlines
    body.append(line(px0, py0_b, px1, py0_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px0, py0_b, px0, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px1, py0_b, px1, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    for tv in B_TICKS:
        if tv in (int(B_X_MIN), 0, int(B_X_MAX)):
            continue
        tx = sx_b(float(tv))
        body.append(line(tx, py0_b, tx, py1_b, stroke=GRAY_LIGHT, sw=0.85))

    # Bold white-haloed vertical dashed 0 pp null reference line
    body.append(line(x_zero, py0_b - 1.8, x_zero, py1_b, stroke=PAPER, sw=2.70))
    body.append(line(x_zero, py0_b - 1.8, x_zero, py1_b, stroke=INK, sw=1.45, dash="4.4,2.6"))

    contrasts = data["paired_contrasts"]
    for idx, (ckey, clabel) in enumerate(CONTRAST_SPECS):
        item = contrasts[ckey]
        _, wins, losses, _ = (int(v) for v in item["table_abcd"])
        diff_prop = float(item["diff"])
        lo_prop = float(item["newcombe_ci95"][0])
        hi_prop = float(item["newcombe_ci95"][1])
        p_val = float(item["mcnemar_p"])
        ci_below_zero = hi_prop < 0.0

        cy = first_cy_b + idx * row_pitch_b

        # Subtle dotted horizontal guide
        body.append(line(px0, cy, px1, cy, stroke=GRAY_LIGHT, sw=0.85, dash="1.6,2.8"))

        # Two-line left contrast label + discordant W/L and McNemar p
        body.append(
            text(
                mx + 1.0,
                cy - 1.4,
                clabel,
                size=8.0,
                weight="bold" if ci_below_zero else "normal",
                fill=INK,
                anchor="start",
            )
        )
        body.append(
            text(
                mx + 1.0,
                cy + 9.0,
                f"{wins}W/{losses}L {MIDDOT} McNemar p = {fmt_p(p_val)}",
                size=8.0,
                fill=GRAY_DARK,
                anchor="start",
            )
        )

        # Horizontal exact Newcombe 95% CI whisker with crisp white halo
        x_lo = sx_b(lo_prop * 100.0)
        x_hi = sx_b(hi_prop * 100.0)
        x_pt = sx_b(diff_prop * 100.0)
        cap_half = 3.6

        body.append(line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=3.10))
        body.append(line(x_lo, cy - cap_half - 0.6, x_lo, cy + cap_half + 0.6, stroke=PAPER, sw=2.60))
        body.append(line(x_hi, cy - cap_half - 0.6, x_hi, cy + cap_half + 0.6, stroke=PAPER, sw=2.60))

        if ci_below_zero:
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.65))
        else:
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.40, dash="3.8,2.2"))
        body.append(line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.20))
        body.append(line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.20))

        # Redundant B&W point estimate marker with white halo
        if ci_below_zero:
            ms = 7.2
            body.append(fill_rect(x_pt - ms / 2.0 - 1.1, cy - ms / 2.0 - 1.1, ms + 2.2, ms + 2.2, PAPER))
            body.append(stroked_rect(x_pt - ms / 2.0, cy - ms / 2.0, ms, ms, fill=INK, stroke=INK, sw=0.90))
        else:
            body.append(dot(x_pt, cy, 5.0, fill=PAPER))
            body.append(dot(x_pt, cy, 3.8, fill=ACCENT, stroke=INK, sw=1.10))

        # Two-line right readout
        body.append(
            text(
                right,
                cy - 1.4,
                f"{fmt_signed_pp(diff_prop)} pp",
                size=8.1,
                weight="bold" if ci_below_zero else "normal",
                fill=INK,
                anchor="end",
            )
        )
        body.append(
            text(
                right,
                cy + 9.0,
                f"[{fmt_signed_pp(lo_prop)}, {fmt_signed_pp(hi_prop)} pp]",
                size=8.0,
                fill=GRAY_DARK,
                anchor="end",
            )
        )

    # Panel B bottom x-axis, ticks, and axis title
    body.append(line(px0, py1_b, px1, py1_b, stroke=INK, sw=1.05))
    for tv in B_TICKS:
        tx = sx_b(float(tv))
        tick_h = 4.8 if tv == 0 else 3.6
        tick_sw = 1.25 if tv == 0 else 0.90
        body.append(line(tx, py1_b, tx, py1_b + tick_h, stroke=INK, sw=tick_sw))
        body.append(
            text(
                tx,
                py1_b + 12.6,
                fmt_tick_pp(tv),
                size=8.0,
                weight="bold" if tv == 0 else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    body.append(
        text(
            (px0 + px1) / 2.0,
            py1_b + 23.6,
            "Strict paired pass-rate difference (percentage points, pp)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Bordered Harness Lesson callout strip
    cb_y = 468.2
    cb_h = 30.0
    body.append(stroked_rect(mx, cb_y, content_w, cb_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, cb_y, 3.4, cb_h, ACCENT))
    body.append(
        rich_text(
            mx + 8.5,
            cb_y + 11.8,
            [
                ("Harness lesson: ", "bold"),
                ("strict JSON key drops drove 8-10 small-worker fails; post-hoc normalization", "normal"),
            ],
            size=8.0,
        )
    )
    body.append(
        rich_text(
            mx + 8.5,
            cb_y + 23.8,
            [
                ("recovers ", "normal"),
                ("+25.0 pp frontier-planner lift on BOTH worker tiers (10/12 vs 7/12).", "bold"),
            ],
            size=8.0,
        )
    )

    # ------------------------------------------------------------------ Footer
    body.append(line(mx, 506.0, right, 506.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            518.0,
            "12 unseen multi-file Python orders (plan lint 12/12 both tiers); production matched-spend",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            529.0,
            "cohort stays pending. See caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def validate_svg_source(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert not re.search(
        r"\b(?:GAP-\d+|[ARXBL]-\d+|E-\d+|T-\d+|EX\d+|COUNSEL)\b",
        src_text,
    ), "Ledger or experiment ID leaked into source SVG"
    for m in re.finditer(r'font-family="([^"]+)"', src_text):
        assert m.group(1) == FONT, f"Non-Biolinum font found: {m.group(1)}"
    for m in re.finditer(r'font-size="([0-9.]+)"', src_text):
        fs = float(m.group(1))
        assert fs >= 8.0, f"Font size below 8.0 pt: {fs}"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', src_text):
        sw = float(m.group(1))
        assert sw == 0.0 or sw >= 0.85, f"Non-zero stroke-width below 0.85 pt: {sw}"


def main() -> int:
    data = load_summary()
    dest = FIGURES / "ch08" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw(data)
    validate_svg_source(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch08_planner_worker_pilot: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
