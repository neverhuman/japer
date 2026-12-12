#!/usr/bin/env python3
"""Draw Figure 8-7: E-2 planner-by-worker (2x2) and single-agent pilot.

Chapter 8 (Section 8.11 Measuring Plan Quality) de-cluttered pure-vector
two-panel empirical figure built strictly with tools/figures/theme.py from
experiments/e02_planner_worker/summary.json (60 sealed runs, Dec 11, 2026):
- Top badge: 2x2 + SINGLE PILOT (60 RUNS)
- Panel A (top): Strict primary pre-registered results ONLY (0% to 100%
  zero-based horizontal bar chart with dedicated capped 95% Wilson CI whiskers
  and crisp strict paired-contrast summary strip beneath):
  1. Frontier plan + Mid work: 10/12 (83.3%, CI [55.2%, 95.3%])
  2. Single-agent (Mid):        9/12 (75.0%, CI [46.8%, 91.1%])
  3. Small plan + Mid work:     7/12 (58.3%, CI [32.0%, 80.7%])
  4. Frontier plan + Small work: 4/12 (33.3%, CI [13.8%, 60.9%])
  5. Small plan + Small work:   2/12 (16.7%, CI [4.7%, 44.8%])
- Panel B (bottom): Explicitly separated Post-Hoc .py Filename Normalization
  Diagnostic on the exact same 0% to 100% horizontal scale, showing how
  normalizing missing-.py JSON output keys shifts small-worker scores from
  4/12 to 10/12 (8 key drops) and from 2/12 to 7/12 (10 key drops), recovering
  an identical +25.0 pp frontier-planner lift on both worker tiers (10/12 vs.
  7/12) while leaving Mid/Single arms unchanged.

Pure vector, Linux Biolinum O only (secondary labels >= 8.2-8.6 pt, strictly
>= 8.0 pt), every non-zero stroke >= 0.85 pt, zero Unicode em dashes, zero
rasters, zero opacity, zero raw model codes, zero ledger IDs inside SVG text.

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
ARROW = "\u2192"

FIG_ID = "fig-08-7"
SLUG = "fig-08-7-planner-worker-pilot"
SUMMARY_PATH = ROOT / "experiments" / "e02_planner_worker" / "summary.json"

TITLE = "Planner by worker (2x2) and single-agent pilot on 12 multi-file parent orders"
DISPLAY_TITLE = "Planner by worker pilot"
SUBTITLE = f"12 unseen multi-file Python orders {TIMES} 5 arms  {MIDDOT}  sealed pytest  {MIDDOT}  Dec 11, 2026"
BADGE = f"2{TIMES}2 + SINGLE PILOT (60 RUNS)"

# (arm_key, display_label, bar_style)
ARM_SPECS: tuple[tuple[str, str, str], ...] = (
    ("frontier_plan__mid_work", "Frontier plan + Mid work", "mid_2x2"),
    ("single_agent_mid", "Single-agent (Mid)", "single"),
    ("small_plan__mid_work", "Small plan + Mid work", "mid_2x2"),
    ("frontier_plan__small_work", "Frontier plan + Small work", "small_2x2"),
    ("small_plan__small_work", "Small plan + Small work", "small_2x2"),
)

A_TICKS: tuple[int, ...] = (0, 25, 50, 75, 100)

CAPTION = (
    "Figure 8-7. Pre-registered E-2 planner-by-worker (2x2) and single-agent pilot "
    "across 12 unseen multi-file Python parent orders (60 sealed integration pytest "
    "runs, December 11, 2026; plan lint 12/12 on both planner tiers). Panel A reports "
    "strict pre-registered parent-order pass rates with 95% Wilson intervals and exact "
    "Newcombe 95% paired contrasts. Panel B separates the post-hoc .py filename "
    "normalization diagnostic, showing that missing-.py JSON key drops caused 8 to 10 "
    "small-worker failures and that underlying code logic gains +25.0 pp from a frontier "
    "planner on both worker tiers (10/12 vs. 7/12). Controlled benchmark pilot only; "
    "production matched-spend fleet evaluation stays pending (E-2, T-03, A-12, A-17, B-04)."
)

# Zero double quotes, zero curly braces, zero em dashes, zero ledger IDs, zero raw model codes.
ALT = (
    "Two-panel pure-vector empirical figure titled Planner by worker pilot with an "
    "inverted black top-right badge reading 2x2 + SINGLE PILOT (60 RUNS) and a subtitle "
    "reading 12 unseen multi-file Python orders times 5 arms, sealed pytest, Dec 11, 2026. "
    "Panel A at the top reports strict pre-registered primary results only on a zero-based "
    "0 to 100 percent horizontal bar chart (n equals 12 orders per arm) with capped 95 "
    "percent Wilson confidence interval whiskers cleanly beneath each bar. Solid dark teal "
    "bars mark 2x2 arms with mid workers, a tinted dashed-border bar marks the single-agent "
    "mid baseline, and diagonally hatched white bars mark 2x2 arms with small workers. "
    "From top to bottom: Frontier plan plus Mid work passes 10 of 12 or 83.3 percent "
    "(interval 55.2 to 95.3 percent); Single-agent (Mid) passes 9 of 12 or 75.0 percent "
    "(interval 46.8 to 91.1 percent); Small plan plus Mid work passes 7 of 12 or 58.3 "
    "percent (interval 32.0 to 80.7 percent); Frontier plan plus Small work passes 4 of 12 "
    "or 33.3 percent (interval 13.8 to 60.9 percent); and Small plan plus Small work passes "
    "2 of 12 or 16.7 percent (interval 4.7 to 44.8 percent). A compact note directly below "
    "Panel A summarizes exact Newcombe 95 percent strict paired contrasts: Frontier plus Mid "
    "minus Small plus Mid is plus 25.0 percentage points (interval minus 5.2 to plus 50.5, "
    "p equals 0.25); Frontier plus Mid minus Single-Mid is plus 8.3 percentage points "
    "(interval minus 15.8 to plus 32.7, p equals 1.00); and small-worker arms trail Single-Mid "
    "by minus 41.7 and minus 58.3 percentage points. Panel B at the bottom separates the "
    "post-hoc .py filename normalization diagnostic on the exact same 0 to 100 percent scale, "
    "plotting each arm's strict score as a solid black dot and its normalized code-logic pass "
    "rate as a hollow white black-rimmed diamond connected by a dashed arrow where key drops "
    "shifted the score. The three Mid and Single arms show zero shift (10 of 12, 9 of 12, "
    "and 7 of 12 with 0, 0, and 2 key drops). Frontier plan plus Small work jumps rightward "
    "from 4 of 12 to 10 of 12 or 83.3 percent across 8 key drops, and Small plan plus Small "
    "work jumps from 2 of 12 to 7 of 12 or 58.3 percent across 10 key drops. A bordered "
    "accent-railed takeaway strip states that missing .py JSON keys drove 8 to 10 small-worker "
    "failures and that post-hoc normalization recovers an identical plus 25.0 percentage point "
    "frontier-planner lift on both worker tiers (10 of 12 versus 7 of 12). An italic footer "
    "notes plan lint 12 of 12 on both planner tiers and that the production matched-spend "
    "cohort stays pending."
)

SPEC = """# Figure 8-7: {title}

- **Figure ID:** {fig_id} (Figure 8-7)
- **Title:** {title}
- **Kind:** De-cluttered two-panel empirical chart separating Panel A strict pre-registered primary outcomes (zero-based horizontal bars, 95% Wilson CI whiskers, and paired Newcombe contrast summary) from Panel B post-hoc `.py` filename normalization diagnostic (aligned 0% to 100% dumbbell shift plot)
- **Section:** 8.11 Measuring Plan Quality (8.11.2 Planner by worker: the experiment; empirical companion to design Figure 8-6; trace `E-2`, `T-03`, `A-12`, `A-17`, `B-04`)
- **Purpose:** Report the December 11, 2026 pre-registered `E-2` five-arm pilot on 12 unseen multi-file Python parent orders (60 sealed runs) with zero visual conflation between strict pre-registered outcomes (Panel A) and the post-hoc `.py` JSON key-drop forensic diagnostic (Panel B).
- **Data:** Pre-registered study `E-2` (`experiments/PREREGISTRATION.md`, preregistration commit `e3902a8`, frozen 12-order suite commit `b9fb88e`, scored per-run ledger `experiments/e02_planner_worker/results.jsonl`, aggregated statistics `experiments/e02_planner_worker/summary.json`, completed December 11, 2026; 12 unseen multi-file Python parent orders x 5 arms = 60 sealed integration `pytest` runs; plan lint `12/12` on both planner tiers). Strict primary outcomes (`n = 12`, 95% Wilson CI) and post-hoc `.py` suffix-normalized logic rates: `frontier_plan__mid_work` `10/12` = `83.3%` (`[55.2%, 95.3%]`, `0` drops, logic `10/12`); `single_agent_mid` `9/12` = `75.0%` (`[46.8%, 91.1%]`, `0` drops, logic `9/12`); `small_plan__mid_work` `7/12` = `58.3%` (`[32.0%, 80.7%]`, `2` drops, logic `7/12`); `frontier_plan__small_work` `4/12` = `33.3%` (`[13.8%, 60.9%]`, `8` drops, logic `10/12` = `83.3%`); `small_plan__small_work` `2/12` = `16.7%` (`[4.7%, 44.8%]`, `10` drops, logic `7/12` = `58.3%`). Exact Newcombe 95% strict paired contrasts (`n = 12`): `Frontier+Mid minus Small+Mid` `+25.0 pp [-5.2, +50.5]` (`p = 0.25`), `Frontier+Mid minus Single-Mid` `+8.3 pp [-15.8, +32.7]` (`p = 1.00`), `Frontier+Small minus Single-Mid` `-41.7 pp [-64.3, -6.4]` (`p = 0.0625`), `Small+Small minus Single-Mid` `-58.3 pp [-78.4, -18.5]` (`p = 0.0156`). Scope boundary: controlled public pilot only; production matched-spend fleet evaluation remains open (`[A-12]`, `[A-17]`, `[B-04]`, `T-03`).
- **Elements:** Opaque white `367.2 x 528.0 pt` backdrop; header with `10.8 pt` bold title, dark top-right badge `2x2 + SINGLE PILOT (60 RUNS)`, `8.4 pt` subtitle, and `1.00 pt` ink rule. **Panel A (top, Strict primary results):** inverted `A` badge and `8.8 pt` bold title `Strict primary results (pre-registered scoring, n = 12/arm)`; clean single-row legend (`2x2 + Mid` solid accent, `Single-agent` tinted dashed, `2x2 + Small` hatched white, `95% Wilson CI` whisker); zero-based `0%` to `100%` bar plot (`px0 = 120.0`, `px1 = 256.0`, `136.0 pt` width) with five spacious rows, single-line `8.5 pt` arm labels, B&W-distinct `11.0 pt` bars, white-haloed capped 95% Wilson CI whiskers beneath each bar, and right-aligned `k/12 (rate%)` + `[lo%, hi%]` readouts; compact tinted paired-contrast summary strip beneath Panel A reporting exact Newcombe 95% intervals. **Panel B (bottom, Post-hoc diagnostic):** light panel divider, inverted `B` badge, `8.8 pt` bold title `Post-hoc diagnostic: .py filename normalization`, and right-aligned dashed-border `POST-HOC ONLY` pill; clean legend pairing solid black dot (`Strict`), dashed arrow (`Recovered via .py stem fix`), and hollow diamond (`Normalized logic rate`); aligned five-row dumbbell shift plot on the exact same `0%` to `100%` scale highlighting the two small-worker schema-drop recoveries (`4/12 -> 10/12`, `8 drops`, and `2/12 -> 7/12`, `10 drops`) alongside unchanged Mid/Single arms; bordered accent-railed harness-lesson takeaway box and italic footer. Every label is horizontal `Linux Biolinum O` at `>= 8.0 pt` (secondary labels `8.2-8.6 pt`), every non-zero stroke is `>= 0.85 pt`, zero rasters, zero opacity.
- **The one thing to see:** Strict scoring penalizes small workers sharply (`4/12` and `2/12` vs. `9/12` single-agent) because bare module keys broke the JSON schema in 8 to 10 runs; separating the post-hoc `.py` normalization diagnostic shows an identical `+25.0 pp` frontier-planner logic lift on both worker tiers (`10/12` vs. `7/12`).
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch08_planner_worker_pilot.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
for _nm, _val in (("TITLE", TITLE), ("DISPLAY_TITLE", DISPLAY_TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_nm}"


def pct_1dp(prop: float) -> str:
    val = (Decimal(str(prop)) * Decimal("100")).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{val}%"


def fmt_signed_pp(prop_diff: float) -> str:
    val = (Decimal(str(prop_diff)) * Decimal("100")).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    if val == Decimal("0.0"):
        return "0.0"
    if val < 0:
        return f"{MINUS}{abs(val):.1f}"
    return f"+{val:.1f}"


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
    size: float = 8.4,
    fill: str = INK,
    anchor: str = "start",
    style: str = "normal",
) -> str:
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
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.85, f"hatch stroke-width below 0.85 pt: {sw}"
    out: list[str] = []
    if w <= 0.6 or h <= 0.6:
        return out
    c = step * 0.5
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if abs(x2 - x1) > 0.30 or abs(y2 - y1) > 0.30:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def panel_tag(x: float, y: float, letter: str) -> list[str]:
    size = 13.5
    return [
        stroked_rect(x, y, size, size, fill=INK, stroke=INK, sw=0.85, rx=1.5),
        text(x + size / 2.0, y + 10.1, letter, size=8.6, weight="bold", fill=PAPER, anchor="middle"),
    ]


def draw_whisker_below(x_lo: float, x_pt: float, x_hi: float, cy: float, cap_half: float = 2.4) -> list[str]:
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
    for arm_key, _, _ in ARM_SPECS:
        arm = by_arm[arm_key]
        ph = post_hoc[arm_key]
        assert int(arm["n"]) == 12
        assert int(arm["passed_k"]) == int(ph["strict_passed_k"])
    return data


def draw(data: dict[str, Any]) -> str:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
    H = 528.0  # <= 545.0 pt KDP single-page ceiling
    mx = 6.0
    right = W - mx  # 361.2 pt
    content_w = right - mx  # 355.2 pt

    # Exact shared 0% to 100% plot window for BOTH Panel A and Panel B
    px0 = 120.0
    px1 = 256.0
    plot_w = px1 - px0  # 136.0 pt

    def sx(pct: float) -> float:
        return px0 + (pct / 100.0) * plot_w

    body: list[str] = [fill_rect(0.0, 0.0, W, H, PAPER)]

    # ------------------------------------------------------------------ Header
    body.append(text(mx, 17.5, DISPLAY_TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))

    badge_w = 132.0
    badge_h = 16.0
    badge_x = right - badge_w
    badge_y = 4.8
    body.append(stroked_rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 11.0,
            BADGE,
            size=8.2,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    body.append(text(mx, 31.4, SUBTITLE, size=8.4, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 38.8, right, 38.8, stroke=INK, sw=1.00))

    # ================================================================ PANEL A
    # STRICT PRIMARY RESULTS ONLY (zero post-hoc diagnostic clutter)
    # ================================================================
    body.extend(panel_tag(mx, 45.0, "A"))
    body.append(
        text(
            mx + 18.0,
            55.2,
            "Strict primary results (pre-registered scoring, n = 12 orders/arm)",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel A single-row legend
    leg_a_y = 70.0
    body.append(stroked_rect(mx, leg_a_y - 6.6, 10.5, 7.0, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(mx + 14.0, leg_a_y, f"2{TIMES}2 + Mid", size=8.3, fill=INK, anchor="start"))

    s2_x = mx + 68.0
    body.append(stroked_rect(s2_x, leg_a_y - 6.6, 10.5, 7.0, fill=TINT, stroke=INK, sw=1.05, dash="3.0,1.6"))
    body.append(text(s2_x + 14.0, leg_a_y, "Single-agent", size=8.3, fill=INK, anchor="start"))

    s3_x = mx + 140.0
    body.append(fill_rect(s3_x, leg_a_y - 6.6, 10.5, 7.0, PAPER))
    body.extend(clip_diag_hatch(s3_x, leg_a_y - 6.6, 10.5, 7.0, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(s3_x, leg_a_y - 6.6, 10.5, 7.0, fill="none", stroke=INK, sw=0.85))
    body.append(text(s3_x + 14.0, leg_a_y, f"2{TIMES}2 + Small", size=8.3, fill=INK, anchor="start"))

    s4_x = mx + 216.0
    wy_a = leg_a_y - 3.1
    body.append(line(s4_x, wy_a, s4_x + 14.0, wy_a, stroke=INK, sw=1.15))
    body.append(line(s4_x, wy_a - 2.6, s4_x, wy_a + 2.6, stroke=INK, sw=1.05))
    body.append(line(s4_x + 14.0, wy_a - 2.6, s4_x + 14.0, wy_a + 2.6, stroke=INK, sw=1.05))
    body.append(dot(s4_x + 7.0, wy_a, 1.9, fill=INK))
    body.append(text(s4_x + 17.5, leg_a_y, "95% Wilson CI", size=8.3, fill=INK, anchor="start"))

    # Column headers
    hdr_a_y = 84.5
    body.append(text(mx + 1.0, hdr_a_y, "Arm", size=8.3, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(right, hdr_a_y, "Strict pass [95% CI]", size=8.3, weight="bold", fill=GRAY_DARK, anchor="end"))

    py0_a = 89.5
    row_pitch_a = 26.5
    bar_h = 10.6
    first_cy_a = py0_a + 13.5  # 103.0
    py1_a = first_cy_a + 4 * row_pitch_a + 13.5  # 222.5

    body.append(line(px0, py0_a, px1, py0_a, stroke=GRAY_LIGHT, sw=0.85))
    for tv in A_TICKS[1:]:
        tx = sx(float(tv))
        body.append(line(tx, py0_a, tx, py1_a, stroke=GRAY_LIGHT, sw=0.85))

    by_arm = data["by_arm"]
    post_hoc = data["post_hoc_forensic_diagnostic"]["by_arm"]

    for idx, (arm_key, arm_label, bar_style) in enumerate(ARM_SPECS):
        arm = by_arm[arm_key]
        n_tot = int(arm["n"])
        passed_k = int(arm["passed_k"])
        rate_prop = float(arm["pass_rate"])
        lo_prop = float(arm["pass_ci95"][0])
        hi_prop = float(arm["pass_ci95"][1])

        cy = first_cy_a + idx * row_pitch_a
        by = cy - 7.8
        cy_whisker = by + bar_h + 4.8

        bw = sx(rate_prop * 100.0) - px0
        x_strict = px0 + bw

        # Clean single-line arm label
        body.append(
            text(
                mx + 1.0,
                cy + 1.2,
                arm_label,
                size=8.5,
                weight="bold" if idx == 0 else "normal",
                fill=INK,
                anchor="start",
            )
        )

        # Strict horizontal bar
        if bar_style == "mid_2x2":
            body.append(stroked_rect(px0, by, bw, bar_h, fill=ACCENT, stroke=INK, sw=0.95))
        elif bar_style == "single":
            body.append(stroked_rect(px0, by, bw, bar_h, fill=TINT, stroke=INK, sw=1.15, dash="3.6,2.0"))
        else:
            body.append(fill_rect(px0, by, bw, bar_h, PAPER))
            body.extend(clip_diag_hatch(px0, by, bw, bar_h, step=5.2, slope=1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0, by, bw, bar_h, fill="none", stroke=INK, sw=0.95))

        # Capped 95% Wilson CI whisker directly beneath the bar
        body.extend(draw_whisker_below(sx(lo_prop * 100.0), x_strict, sx(hi_prop * 100.0), cy_whisker, cap_half=2.3))

        # Right two-line strict readout
        body.append(
            text(
                right,
                cy - 0.8,
                f"{passed_k}/{n_tot} ({pct_1dp(rate_prop)})",
                size=8.5,
                weight="bold" if idx == 0 else "normal",
                fill=INK,
                anchor="end",
            )
        )
        body.append(
            text(
                right,
                cy + 9.4,
                f"[{pct_1dp(lo_prop)}, {pct_1dp(hi_prop)}]",
                size=8.2,
                fill=GRAY_DARK,
                anchor="end",
            )
        )

    # Panel A spines & ticks
    body.append(line(px0, py0_a, px0, py1_a, stroke=INK, sw=1.05))
    body.append(line(px0, py1_a, px1, py1_a, stroke=INK, sw=1.05))
    for tv in A_TICKS:
        tx = sx(float(tv))
        body.append(line(tx, py1_a, tx, py1_a + 3.6, stroke=INK, sw=0.90))
        body.append(text(tx, py1_a + 12.6, f"{tv}%", size=8.3, fill=INK, anchor="middle"))

    # Compact strict paired-contrast summary strip beneath Panel A
    contrasts = data["paired_contrasts"]
    c_fm_sm = contrasts["frontier_plan__mid_work__minus__small_plan__mid_work"]
    c_fm_sg = contrasts["frontier_plan__mid_work__minus__single_agent_mid"]
    c_fs_sg = contrasts["frontier_plan__small_work__minus__single_agent_mid"]
    c_ss_sg = contrasts["small_plan__small_work__minus__single_agent_mid"]

    sc_y = 243.0
    sc_h = 28.0
    body.append(stroked_rect(mx, sc_y, content_w, sc_h, fill=TINT, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        rich_text(
            mx + 6.5,
            sc_y + 11.0,
            [
                ("Strict paired diffs (95% Newcombe CI): ", "bold"),
                (
                    f"Frontier+Mid vs. Small+Mid {fmt_signed_pp(c_fm_sm['diff'])} pp "
                    f"[{fmt_signed_pp(c_fm_sm['newcombe_ci95'][0])}, {fmt_signed_pp(c_fm_sm['newcombe_ci95'][1])}]",
                    "normal",
                ),
            ],
            size=8.1,
        )
    )
    body.append(
        text(
            mx + 6.5,
            sc_y + 22.6,
            (
                f"vs. Single-Mid {fmt_signed_pp(c_fm_sg['diff'])} pp "
                f"[{fmt_signed_pp(c_fm_sg['newcombe_ci95'][0])}, {fmt_signed_pp(c_fm_sg['newcombe_ci95'][1])}]  {MIDDOT}  "
                f"Small workers vs. Single-Mid: {fmt_signed_pp(c_fs_sg['diff'])} and {fmt_signed_pp(c_ss_sg['diff'])} pp (CI < 0)"
            ),
            size=8.1,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Panel divider
    body.append(line(mx, 280.5, right, 280.5, stroke=GRAY_LIGHT, sw=0.90))

    # ================================================================ PANEL B
    # POST-HOC .py FILENAME NORMALIZATION DIAGNOSTIC (strictly separated)
    # ================================================================
    body.extend(panel_tag(mx, 288.5, "B"))
    body.append(
        text(
            mx + 18.0,
            298.7,
            "Post-hoc diagnostic: .py filename normalization",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    # Crisp dashed-border POST-HOC ONLY pill at right
    ph_w, ph_h = 74.0, 14.0
    body.append(stroked_rect(right - ph_w, 288.2, ph_w, ph_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=1.6, dash="2.8,1.8"))
    body.append(text(right - ph_w / 2.0, 298.0, "POST-HOC ONLY", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))

    # Panel B legend row
    leg_b_y = 313.5
    ly_b = leg_b_y - 3.0
    body.append(dot(mx + 4.5, ly_b, 3.2, fill=INK, stroke=INK, sw=0.85))
    body.append(text(mx + 12.0, leg_b_y, "Strict score (Panel A)", size=8.3, fill=INK, anchor="start"))

    lb2 = mx + 102.0
    body.append(line(lb2, ly_b, lb2 + 18.0, ly_b, stroke=ACCENT, sw=1.40, dash="3.2,2.0", marker="arrow-accent"))
    body.append(text(lb2 + 23.0, leg_b_y, "Shift after .py stem fix", size=8.3, fill=INK, anchor="start"))

    lb3 = mx + 225.0
    body.append(diamond(lb3 + 4.5, ly_b, 4.0, fill=PAPER, stroke=INK, sw=1.30))
    body.append(text(lb3 + 13.0, leg_b_y, "Normalized logic rate", size=8.3, fill=INK, anchor="start"))

    # Panel B column headers
    hdr_b_y = 328.0
    body.append(text(mx + 1.0, hdr_b_y, "Arm", size=8.3, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(right, hdr_b_y, "Key drops / logic", size=8.3, weight="bold", fill=GRAY_DARK, anchor="end"))

    py0_b = 333.0
    row_pitch_b = 22.5
    first_cy_b = py0_b + 12.0  # 345.0
    py1_b = first_cy_b + 4 * row_pitch_b + 11.5  # 446.5

    # Subtle tint band behind the two shifted Small-worker rows
    small_band_y = first_cy_b + 2.5 * row_pitch_b
    body.append(fill_rect(mx, small_band_y, content_w, py1_b - small_band_y, TINT))

    body.append(line(px0, py0_b, px1, py0_b, stroke=GRAY_LIGHT, sw=0.85))
    for tv in A_TICKS[1:]:
        tx = sx(float(tv))
        body.append(line(tx, py0_b, tx, py1_b, stroke=GRAY_LIGHT, sw=0.85))

    for idx, (arm_key, arm_label, _bar_style) in enumerate(ARM_SPECS):
        arm = by_arm[arm_key]
        ph = post_hoc[arm_key]
        n_tot = int(arm["n"])
        passed_k = int(arm["passed_k"])
        rate_prop = float(arm["pass_rate"])
        key_drops = int(ph["missing_py_key_runs"])
        norm_k = int(ph["suffix_normalized_passed_k"])
        norm_prop = norm_k / float(n_tot)
        shifted = norm_k > passed_k

        cy = first_cy_b + idx * row_pitch_b
        row_bg = TINT if idx >= 3 else PAPER
        x_strict = sx(rate_prop * 100.0)
        x_norm = sx(norm_prop * 100.0)

        # Dotted horizontal row guide
        body.append(line(px0, cy, px1, cy, stroke=GRAY_LIGHT, sw=0.85, dash="1.5,2.6"))

        # Arm label
        body.append(
            text(
                mx + 1.0,
                cy + 2.8,
                arm_label,
                size=8.4,
                weight="bold" if shifted else "normal",
                fill=INK if shifted else GRAY_DARK,
                anchor="start",
            )
        )

        if shifted:
            # Bold dashed accent arrow bridging strict score -> normalized logic diamond
            body.append(line(x_strict + 3.2, cy, x_norm - 5.0, cy, stroke=row_bg, sw=3.0))
            body.append(line(x_strict + 3.2, cy, x_norm - 5.2, cy, stroke=ACCENT, sw=1.45, dash="3.6,2.0", marker="arrow-accent"))
            body.append(dot(x_strict, cy, 3.4, fill=INK, stroke=INK, sw=0.85))
            body.append(diamond(x_norm, cy, 5.2, fill=row_bg, stroke="none"))
            body.append(diamond(x_norm, cy, 4.2, fill=PAPER, stroke=INK, sw=1.35))
            # Direct delta tag above/inside arrow gap
            mid_x = (x_strict + x_norm) / 2.0
            delta_lbl = f"+{norm_k - passed_k}"
            body.append(fill_rect(mid_x - 8.5, cy - 11.4, 17.0, 8.8, row_bg))
            body.append(text(mid_x, cy - 4.2, delta_lbl, size=8.1, weight="bold", fill=ACCENT, anchor="middle"))

            right_lbl = f"{key_drops} drops {ARROW} {norm_k}/{n_tot} ({pct_1dp(norm_prop)})"
            body.append(text(right, cy + 2.8, right_lbl, size=8.3, weight="bold", fill=ACCENT if idx == 3 else INK, anchor="end"))
        else:
            # Coincident markers (no shift from .py normalization)
            body.append(diamond(x_norm, cy, 4.8, fill=row_bg, stroke="none"))
            body.append(diamond(x_norm, cy, 3.9, fill=PAPER, stroke=GRAY_DARK, sw=1.15))
            body.append(dot(x_strict, cy, 2.0, fill=GRAY_DARK))
            drop_lbl = f"{key_drops} drops" if key_drops != 1 else "1 drop"
            body.append(text(right, cy + 2.8, f"{drop_lbl} {MIDDOT} {norm_k}/{n_tot} (no shift)", size=8.2, fill=GRAY_DARK, anchor="end"))

    # Panel B spines & ticks
    body.append(line(px0, py0_b, px0, py1_b, stroke=INK, sw=1.05))
    body.append(line(px0, py1_b, px1, py1_b, stroke=INK, sw=1.05))
    for tv in A_TICKS:
        tx = sx(float(tv))
        body.append(line(tx, py1_b, tx, py1_b + 3.6, stroke=INK, sw=0.90))
        body.append(text(tx, py1_b + 12.6, f"{tv}%", size=8.3, fill=INK, anchor="middle"))

    body.append(
        text(
            (px0 + px1) / 2.0,
            py1_b + 23.6,
            "Parent-order pass rate (%, aligned scale)",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Bordered Harness Lesson takeaway strip
    cb_y = 476.5
    cb_h = 28.5
    body.append(stroked_rect(mx, cb_y, content_w, cb_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, cb_y, 3.4, cb_h, ACCENT))
    body.append(
        rich_text(
            mx + 8.5,
            cb_y + 11.4,
            [
                ("Harness lesson: ", "bold"),
                ("bare module keys drove 8–10 small-worker fails; normalizing .py", "normal"),
            ],
            size=8.3,
        )
    )
    body.append(
        rich_text(
            mx + 8.5,
            cb_y + 23.0,
            [
                ("stems recovers ", "normal"),
                ("+25.0 pp frontier-planner lift on both worker tiers (10/12 vs. 7/12).", "bold"),
            ],
            size=8.3,
        )
    )

    # ------------------------------------------------------------------ Footer
    body.append(line(mx, 511.0, right, 511.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            522.5,
            "Plan lint 12/12 on both planner tiers; production matched-spend fleet cohort stays pending. See caption.",
            size=8.1,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def validate_svg_source(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert "opacity=" not in src_text.lower(), "Transparency forbidden for KDP print"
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
