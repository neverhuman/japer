#!/usr/bin/env python3
"""Draw Figure 3-3: Day-0 multi-class cheapest-tier routing pilot (E-1).

Chapter 3 pure-vector two-panel empirical figure built strictly with
tools/figures/theme.py from experiments/e01_cheapest_tier/summary.json:
- Top badge: DAY-0 ROUTING PILOT (N = 30)
- Panel A (top): Zero-based horizontal bar chart (0% to 100%) with capped 95%
  Wilson CI whiskers showing Stage-1 (small tier) first-pass rate across five
  unseen Python task classes (n = 6 each, sorted high to low: parser_edge 5/6,
  bugfix 4/6, refactor 3/6, test_authoring 3/6, data_transform 1/6), with k/6
  printed clearly on each bar, exact rate and 95% Wilson CI aligned on the
  right, and a vertical dashed overall reference line at 53.3% (16/30, 95% CI
  [36.1%, 69.8%]) centered in its shaded CI band.
- Panel B (bottom): Compact scaled two-stage escalation waterfall aligned to
  the same horizontal axis (0 to 30 tasks, 0% to 100%) plus a structured
  summary strip tracing 30 tasks -> 16/30 small first-pass (53.3%, median
  9.25s) + 14/30 escalated to mid -> 14/14 recovered -> 30/30 final validated
  (100.0%, 95% Wilson CI [88.7%, 100.0%]; 0 unresolved), contrasting solid
  dark fill for small first-pass against pure-vector diagonal hatching for
  escalated mid recovery.
- Footer note: Day-0 sealed verification pilot (small -> mid); 14-day
  production survival and live billing stay pending. See caption.

Pure vector, Linux Biolinum O only (every label >= 8.0 pt), every non-zero
stroke >= 0.85 pt, zero Unicode em dashes, zero rasters, zero raw model codes,
zero ledger IDs inside the SVG artwork.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch03_cheapest_tier_pilot.py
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
    rect,
    svg,
    text,
)

ARROW = "\u2192"
TIMES = "\u00d7"
MIDDOT = "\u00b7"

FIG_ID = "fig-03-3"
SLUG = "fig-03-3-cheapest-tier-pilot"
SUMMARY_PATH = ROOT / "experiments" / "e01_cheapest_tier" / "summary.json"

TITLE = "Day-0 multi-class cheapest-tier routing pilot"
DISPLAY_TITLE = "Cheapest-tier routing pilot"
SUBTITLE = f"30 unseen Python tasks {TIMES} 5 classes  {MIDDOT}  small {ARROW} mid escalation  {MIDDOT}  Dec 11, 2026"
BADGE = "DAY-0 ROUTING PILOT (N = 30)"

CLASS_ORDER: tuple[str, ...] = (
    "parser_edge",
    "bugfix",
    "refactor",
    "test_authoring",
    "data_transform",
)

X_TICKS_PCT: tuple[int, ...] = (0, 25, 50, 75, 100)
X_TICKS_TASKS: tuple[int, ...] = (0, 5, 10, 15, 20, 25, 30)

CAPTION = (
    "Figure 3-3. Pre-registered E-1 Day-0 multi-class cheapest-tier routing pilot across "
    "30 unseen Python tasks in five classes (n = 6 each, sealed pytest verification, "
    "December 11, 2026), showing Stage-1 (small tier) first-pass rates with 95% Wilson "
    "intervals against the 53.3% overall baseline (Panel A) and retrospective small-to-mid "
    "escalation gating over paired runs reaching 30/30 validated outcomes (Panel B). Day-0 "
    "sealed verification only; 14-day production survival and live runtime-gated billing "
    "stay pending (A-01, A-10, B-01, B-02, GAP-02, GAP-17)."
)

# Zero double quotes, zero curly braces, zero em dashes, zero ledger IDs, zero raw model codes.
ALT = (
    "Two-panel pure-vector empirical figure titled Cheapest-tier routing pilot with an "
    "inverted dark top-right badge reading DAY-0 ROUTING PILOT (N = 30) and a subtitle "
    "stating 30 unseen Python tasks times 5 classes, small to mid escalation, Dec 11, 2026. "
    "Panel A at the top is a zero-based horizontal bar chart running from 0 percent to 100 "
    "percent showing Stage-1 small-tier first-pass rates across five task classes (n equals "
    "6 per class), sorted high to low, with solid dark teal bars carrying bold white k of 6 "
    "counts inside each bar, capped horizontal 95 percent Wilson confidence interval whiskers "
    "placed directly beneath each bar, and exact rates and intervals aligned on the right. "
    "A vertical dashed ink reference line marks the overall Stage-1 first-pass rate of 53.3 "
    "percent (16 of 30) inside a light shaded 95 percent Wilson interval band spanning 36.1 "
    "percent to 69.8 percent. From top to bottom, parser_edge achieves 5 of 6 or 83.3 percent "
    "(interval 43.7 to 97.0 percent), bugfix achieves 4 of 6 or 66.7 percent (interval 30.0 "
    "to 90.3 percent), refactor achieves 3 of 6 or 50.0 percent (interval 18.8 to 81.2 "
    "percent), test_authoring achieves 3 of 6 or 50.0 percent (interval 18.8 to 81.2 "
    "percent), and data_transform achieves 1 of 6 or 16.7 percent (interval 3.0 to 56.4 "
    "percent). Panel B at the bottom is a scaled two-stage escalation waterfall aligned to "
    "the same 0 to 30 task (0 to 100 percent) horizontal scale, contrasting solid dark teal "
    "fill for small first-pass against diagonally hatched fill for escalated mid recovery. "
    "Row 1 shows Eligible intake of 30 of 30 tasks routed to the small tier (100 percent "
    "coverage). Row 2 shows small first-pass clearing 16 of 30 tasks (53.3 percent, median "
    "9.25 seconds) in a solid dark bar alongside a dashed remainder box marking 14 failed "
    "tasks escalated to mid. Row 3 shows a floating diagonally hatched waterfall bar from "
    "task 16 to task 30 labeled plus 14 of 14, indicating all 14 escalated tasks recovered "
    "on the mid tier. Row 4 joins the solid 16 small segment and hatched 14 mid segment into "
    "a full 30 of 30 Final validated bar (100.0 percent), with a capped 95 percent Wilson "
    "interval whisker underneath spanning 88.7 percent to 100.0 percent and 0 unresolved "
    "tasks. A bordered summary strip below Panel B recaps the full routing chain from 30 "
    "tasks through 16 of 30 small first-pass and 14 of 14 mid recovery to 30 of 30 final "
    "validated. An italic footer notes that this is a Day-0 sealed verification pilot "
    "(small to mid) and that 14-day production survival and live billing stay pending, "
    "referring to the caption."
)

SPEC = """# Figure 3-3: {title}

- **Figure ID:** {fig_id} (Figure 3-3)
- **Title:** {title}
- **Kind:** Two-panel empirical chart (Panel A zero-based horizontal bar chart with capped 95% Wilson confidence interval whiskers and overall reference line; Panel B aligned scaled two-stage escalation waterfall with summary strip)
- **Section:** 3.8 The Road to 100% (pre-registered E-1 Day-0 cheapest-tier routing pilot companion to Figures 3-1 and 3-2; cross-referenced in Chapter 10 and Appendix C.1)
- **Purpose:** Report the pre-registered December 11, 2026 Day-0 multi-class cheapest-tier routing pilot across 30 unseen Python tasks (5 classes x 6 tasks), separating Stage-1 small-tier first-pass heterogeneity across task classes from Stage-2 mid-tier escalation recovery while explicitly preserving the pending 14-day production survival and live billing scope boundaries.
- **Data:** Pre-registered study `E-1` (`experiments/PREREGISTRATION.md`, preregistration commit `e3902a8`, frozen task suite commit `bd78404`, scored per-task telemetry `experiments/e01_cheapest_tier/results.jsonl`, aggregated statistics `experiments/e01_cheapest_tier/summary.json`, completed December 11, 2026; N = 30 unseen Python tasks across 5 classes x 6 tasks, 0 missing telemetry rows, independent sealed `pytest` verification). Overall Stage-1 (`small` tier) coverage: 30/30 = 100.0%; Stage-1 first-pass rate: 16/30 = 53.3% (95% Wilson CI [36.1%, 69.8%], median Stage-1 wall time 9.25 s); Stage-1 failures escalated strictly once to `mid`: 14/30 = 46.7% (95% Wilson CI [30.2%, 63.9%]); Stage-2 (`mid` tier) recovery: 14/14 = 100.0%; final validated outcomes: 30/30 = 100.0% (95% Wilson CI [88.7%, 100.0%]), 0 unresolved; total wall time 1,296.36 s; total output 264,512 chars (8,817.1 chars per validated outcome). Stage-1 first-pass rate by class (n = 6 each, 95% Wilson CI, sorted high to low): `parser_edge` 5/6 = 83.3% [43.7%, 97.0%] (1 escalation), `bugfix` 4/6 = 66.7% [30.0%, 90.3%] (2 escalations), `refactor` 3/6 = 50.0% [18.8%, 81.2%] (3 escalations), `test_authoring` 3/6 = 50.0% [18.8%, 81.2%] (3 escalations), and `data_transform` 1/6 = 16.7% [3.0%, 56.4%] (5 escalations). All 5 classes reached 6/6 = 100.0% [61.0%, 100.0%] after single-step `mid` escalation. Scope boundary: Day-0 sealed verification pilot only; 14-calendar-day production survival window and live production billing stay pending (`[A-01]`, `[A-10]`, `[B-01]`, `[B-02]`, `GAP-02`, `GAP-17`, `T-04`). Model tiers are strictly anonymized as `small` and `mid`.
- **Elements:** Opaque white `367.2 x 486.0 pt` backdrop; header with bold display title `Cheapest-tier routing pilot`, subtitle naming 30 unseen Python tasks x 5 classes, `small -> mid` escalation, and Dec 11, 2026, top-right inverted dark badge `DAY-0 ROUTING PILOT (N = 30)`, and a `1.00 pt` horizontal ink rule. Panel A (top) opens with an inverted `A` badge and bold panel title, a three-item horizontal legend pairing solid accent bar (`small first-pass`), capped whisker with point dot (`95% Wilson CI`), and tinted vertical dashed reference swatch (`Overall 53.3% [36.1%, 69.8%]`), followed by aligned column headers (`Task class`, `Overall 53.3% (16/30)`, `Rate [95% CI]`). Five zero-based horizontal bars on a 0% to 100% axis (gridlines at 0%, 25%, 50%, 75%, 100%) plot each task class sorted high to low in solid accent fill with ink border, bold white `k/6` counts printed cleanly inside each bar, capped ink 95% Wilson CI whiskers with aligned point dots placed directly beneath each bar for full B&W contrast, exact right-aligned rate and 95% CI readouts, and a vertical dashed ink overall reference line at 53.3% centered over a light tinted 95% CI band (`36.1%` to `69.8%`) bounded by dotted dark-gray rails. A light horizontal divider separates Panel A from Panel B. Panel B (bottom) opens with an inverted `B` badge, bold panel title, and two-swatch legend pairing solid accent fill (`small first-pass (16/30)`) with pure-vector diagonal hatching (`step = 5.4 pt`, `sw = 0.85 pt`, `mid escalation recovery (14/14)`). Aligned to the exact same 0 to 30 task (0% to 100%) horizontal coordinate frame (ticks every 5 tasks), four scaled waterfall rows trace: (1) `Eligible intake` (30/30 routed to `small`, 100% coverage), (2) `small first-pass` (solid bar 0 to 16 labeled `16/30 (53.3%)`, paired with a dashed remainder box `14 failed -> mid` and right readout `16/30 · med 9.25s`), (3) `mid recovery` (floating diagonally hatched bar 16 to 30 joined by vertical dashed waterfall drop-lines with a white knockout label `+14/14` and white-backed left flow label `14 escalated ->`), and (4) `Final validated` (composite 0 to 30 bar uniting `16 small` solid and `14 mid` hatched inside a heavy `1.20 pt` ink frame, paired cleanly beneath with its capped 95% Wilson CI whisker `[88.7%, 100.0%]` and `0 unresolved` axis note). Beneath the Panel B axis sits an accent-railed tinted summary strip recapping the full `30 -> 16/30 small + 14/30 escalated to mid -> 14/14 recovered -> 30/30 final validated` chain, above a light divider and two-line italic footer stating the Day-0 sealed verification scope and pending 14-day production survival and live billing. Every text element uses `Linux Biolinum O` at `>= 8.0 pt`, every non-zero stroke is `>= 0.85 pt`, and redundant fill, hatch, dash, and label encodings remain fully legible in monochrome KDP print.
- **The one thing to see:** Starting all 30 tasks on the cheapest `small` tier clears just over half on the first pass (53.3%, ranging steeply from 5/6 on `parser_edge` down to 1/6 on `data_transform`), while single-step escalation of the 14 failures to `mid` recovers 14/14 to reach 30/30 validated outcomes in Day-0 sealed verification.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch03_cheapest_tier_pilot.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
for _nm, _val in (("TITLE", TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_nm}"


def pct_1dp(prop: float) -> str:
    """Format a [0, 1] proportion as a percentage with 1 decimal place (half-up)."""
    val = (Decimal(str(prop)) * Decimal("100")).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{val}%"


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


def dot(cx: float, cy: float, r: float, fill: str = INK) -> str:
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'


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
    step: float = 5.4,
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
            if abs(x2 - x1) > 0.25 or abs(y2 - y1) > 0.25:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if abs(x2 - x1) > 0.25 or abs(y2 - y1) > 0.25:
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


def draw_whisker(x_lo: float, x_pt: float, x_hi: float, cy: float, cap_half: float = 2.6) -> list[str]:
    """Draw a crisp white-haloed capped 95% Wilson CI whisker with an aligned point dot."""
    out: list[str] = [
        line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=2.60),
        line(x_lo, cy - cap_half - 0.5, x_lo, cy + cap_half + 0.5, stroke=PAPER, sw=2.30),
        line(x_hi, cy - cap_half - 0.5, x_hi, cy + cap_half + 0.5, stroke=PAPER, sw=2.30),
        line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.20),
        line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.10),
        line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.10),
        dot(x_pt, cy, 2.9, fill=PAPER),
        dot(x_pt, cy, 2.1, fill=INK),
    ]
    return out


def load_summary() -> dict[str, Any]:
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    assert data["n_tasks"] == 30, f"Expected 30 tasks, got {data['n_tasks']}"
    assert data["missing_telemetry_rows"] == 0, "Expected 0 missing telemetry rows"
    ov = data["overall"]
    assert ov["first_pass_k"] == 16
    assert ov["escalations_k"] == 14
    assert ov["escalation_recovery_k"] == 14
    assert ov["final_validated_k"] == 30
    assert ov["unresolved_k"] == 0
    rates = [float(data["by_class"][c]["first_pass_rate"]) for c in CLASS_ORDER]
    assert rates == sorted(rates, reverse=True), f"Classes not sorted high-to-low: {rates}"
    assert sum(int(data["by_class"][c]["n"]) for c in CLASS_ORDER) == 30
    assert sum(int(data["by_class"][c]["first_pass_k"]) for c in CLASS_ORDER) == 16
    return data


def draw(data: dict[str, Any]) -> str:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
    H = 486.0  # <= 545.0 pt KDP single-page height ceiling
    mx = 6.0
    right = W - mx  # 361.2 pt
    content_w = right - mx  # 355.2 pt

    # Shared horizontal plot coordinates for Panel A (0-100%) and Panel B (0-30 tasks)
    px0 = 80.0
    px1 = 266.0
    plot_w = px1 - px0  # 186.0 pt (1.86 pt per 1%, 6.20 pt per task)

    def sx_pct(pct: float) -> float:
        return px0 + (pct / 100.0) * plot_w

    def sx_tasks(n: float) -> float:
        return px0 + (n / 30.0) * plot_w

    ov = data["overall"]
    ov_k = int(ov["first_pass_k"])
    ov_n = int(data["n_tasks"])
    ov_esc = int(ov["escalations_k"])
    ov_rec = int(ov["escalation_recovery_k"])
    ov_fin = int(ov["final_validated_k"])
    ov_unres = int(ov["unresolved_k"])
    ov_med_s = float(ov["median_stage1_wall_s"])

    ov_rate = float(ov["first_pass_rate"])
    ov_lo, ov_hi = float(ov["first_pass_ci95"][0]), float(ov["first_pass_ci95"][1])
    fin_lo, fin_hi = float(ov["final_validated_ci95"][0]), float(ov["final_validated_ci95"][1])

    ov_rate_s = pct_1dp(ov_rate)
    ov_lo_s, ov_hi_s = pct_1dp(ov_lo), pct_1dp(ov_hi)
    fin_rate_s = pct_1dp(float(ov["final_validated_rate"]))
    fin_lo_s, fin_hi_s = pct_1dp(fin_lo), pct_1dp(fin_hi)

    body: list[str] = []

    # Opaque white KDP backdrop (no stroke)
    body.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # =========================================================================
    # HEADER
    # =========================================================================
    body.append(text(mx, 17.2, DISPLAY_TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 30.2, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))

    badge_w = 136.0
    badge_h = 15.6
    badge_x = right - badge_w
    badge_y = 5.4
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
    body.append(line(mx, 37.5, right, 37.5, stroke=INK, sw=1.00))

    # =========================================================================
    # PANEL A: Stage-1 (small) first-pass rate by task class
    # =========================================================================
    body.extend(panel_tag(mx, 44.0, "A"))
    body.append(
        text(
            mx + 17.5,
            53.8,
            "Stage-1 (small) first-pass rate by task class (n = 6 each)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel A legend row
    leg_a_y = 67.5
    # Swatch 1: solid accent bar (small first-pass)
    body.append(stroked_rect(mx, leg_a_y - 6.4, 10.5, 6.8, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(mx + 14.0, leg_a_y, "small first-pass", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: capped 95% Wilson CI whisker with point dot
    sw2_x = mx + 86.0
    wy = leg_a_y - 3.0
    body.append(line(sw2_x, wy, sw2_x + 14.0, wy, stroke=INK, sw=1.20))
    body.append(line(sw2_x, wy - 2.6, sw2_x, wy + 2.6, stroke=INK, sw=1.10))
    body.append(line(sw2_x + 14.0, wy - 2.6, sw2_x + 14.0, wy + 2.6, stroke=INK, sw=1.10))
    body.append(dot(sw2_x + 7.0, wy, 2.0, fill=INK))
    body.append(text(sw2_x + 18.0, leg_a_y, "95% Wilson CI", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: overall reference line + shaded CI band
    sw3_x = mx + 170.0
    body.append(fill_rect(sw3_x, leg_a_y - 7.0, 14.0, 8.2, TINT))
    body.append(line(sw3_x, leg_a_y - 7.0, sw3_x, leg_a_y + 1.2, stroke=GRAY_DARK, sw=0.85, dash="1.5,1.8"))
    body.append(line(sw3_x + 14.0, leg_a_y - 7.0, sw3_x + 14.0, leg_a_y + 1.2, stroke=GRAY_DARK, sw=0.85, dash="1.5,1.8"))
    body.append(line(sw3_x + 7.0, leg_a_y - 7.2, sw3_x + 7.0, leg_a_y + 1.4, stroke=INK, sw=1.25, dash="3.0,2.0"))
    body.append(
        text(
            sw3_x + 18.0,
            leg_a_y,
            f"Overall {ov_rate_s} [{ov_lo_s}, {ov_hi_s}]",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Panel A column headers + reference line tag
    hdr_a_y = 80.5
    ov_x = sx_pct(ov_rate * 100.0)  # 179.2 pt
    ov_x0 = sx_pct(ov_lo * 100.0)
    ov_x1 = sx_pct(ov_hi * 100.0)
    body.append(text(px0 - 5.5, hdr_a_y, "Task class", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))
    body.append(
        text(
            ov_x,
            hdr_a_y,
            f"Overall {ov_rate_s} ({ov_k}/{ov_n})",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(text(right, hdr_a_y, "Rate [95% CI]", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel A plot frame
    py0_a = 86.5
    row_pitch_a = 25.0
    bar_h_a = 12.0
    first_by_a = py0_a + 6.0  # 92.5
    py1_a = first_by_a + 4 * row_pitch_a + 25.0  # 217.5

    # Shaded Overall 95% Wilson CI band (behind gridlines & bars) with subtle dotted bounds
    body.append(fill_rect(ov_x0, py0_a, ov_x1 - ov_x0, py1_a - py0_a, TINT))
    body.append(line(ov_x0, py0_a, ov_x0, py1_a, stroke=GRAY_DARK, sw=0.85, dash="1.6,2.8"))
    body.append(line(ov_x1, py0_a, ov_x1, py1_a, stroke=GRAY_DARK, sw=0.85, dash="1.6,2.8"))

    # Top hairline and vertical gridlines
    body.append(line(px0, py0_a, px1, py0_a, stroke=GRAY_LIGHT, sw=0.85))
    for tv in X_TICKS_PCT:
        tx = sx_pct(float(tv))
        if tv == 0:
            body.append(line(tx, py0_a, tx, py1_a, stroke=INK, sw=1.05))
        else:
            body.append(line(tx, py0_a, tx, py1_a, stroke=GRAY_LIGHT, sw=0.85))

    # Draw Panel A horizontal bars first, then vertical overall reference line, then whiskers & text
    by_class = data["by_class"]
    row_meta: list[tuple[float, str, int, int, float, float, float, str, str, str]] = []
    for idx, cls in enumerate(CLASS_ORDER):
        c = by_class[cls]
        k = int(c["first_pass_k"])
        n_c = int(c["n"])
        rate = float(c["first_pass_rate"])
        lo = float(c["first_pass_ci95"][0])
        hi = float(c["first_pass_ci95"][1])
        by = first_by_a + idx * row_pitch_a
        row_meta.append((by, cls, k, n_c, rate, lo, hi, pct_1dp(rate), pct_1dp(lo), pct_1dp(hi)))

        bw = sx_pct(rate * 100.0) - px0
        body.append(stroked_rect(px0, by, bw, bar_h_a, fill=ACCENT, stroke=INK, sw=0.85))

    # Vertical dashed overall reference line (white-backed so it reads cleanly over dark bars & band)
    body.append(line(ov_x, py0_a + 0.4, ov_x, py1_a - 0.5, stroke=PAPER, sw=2.40))
    body.append(line(ov_x, py0_a, ov_x, py1_a, stroke=INK, sw=1.35, dash="4.2,2.6"))

    # Panel A labels, on-bar k/6 counts, capped 95% Wilson CI whiskers, and right readouts
    for by, cls, k, n_c, rate, lo, hi, rate_s, lo_s, hi_s in row_meta:
        text_y = by + 8.8
        # Left task class label
        body.append(text(px0 - 5.5, text_y, cls, size=8.0, fill=INK, anchor="end"))
        # Bold white k/6 count clearly inside each solid bar (left-aligned, clear of 53.3% line & bar end)
        body.append(text(px0 + 5.5, text_y, f"{k}/{n_c}", size=8.2, weight="bold", fill=PAPER, anchor="start"))
        # Capped 95% Wilson CI whisker directly beneath the bar (100% crisp black-on-white contrast)
        yw = by + bar_h_a + 4.2
        body.extend(draw_whisker(sx_pct(lo * 100.0), sx_pct(rate * 100.0), sx_pct(hi * 100.0), yw, cap_half=2.5))
        # Right exact rate and 95% CI readout
        body.append(text(right, text_y, f"{rate_s} [{lo_s}, {hi_s}]", size=8.0, fill=INK, anchor="end"))

    # Panel A bottom x-axis, ticks, and axis title
    body.append(line(px0, py1_a, px1, py1_a, stroke=INK, sw=1.05))
    for tv in X_TICKS_PCT:
        tx = sx_pct(float(tv))
        body.append(line(tx, py1_a, tx, py1_a + 3.8, stroke=INK, sw=0.90))
        body.append(text(tx, py1_a + 12.6, f"{tv}%", size=8.0, fill=INK, anchor="middle"))

    body.append(
        text(
            (px0 + px1) / 2.0,
            py1_a + 24.0,
            "Stage-1 (small) first-pass rate (%)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # =========================================================================
    # PANEL DIVIDER
    # =========================================================================
    body.append(line(mx, 250.0, right, 250.0, stroke=GRAY_LIGHT, sw=0.85))

    # =========================================================================
    # PANEL B: Two-stage escalation waterfall + summary strip
    # =========================================================================
    body.extend(panel_tag(mx, 257.0, "B"))
    body.append(
        text(
            mx + 17.5,
            266.8,
            f"Two-stage escalation waterfall (small {ARROW} mid, N = {ov_n} tasks)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel B legend row + right column header
    leg_b_y = 281.0
    body.append(stroked_rect(mx, leg_b_y - 6.4, 10.5, 6.8, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(mx + 14.0, leg_b_y, f"small first-pass ({ov_k}/{ov_n})", size=8.0, fill=INK, anchor="start"))

    sw_b2_x = mx + 114.0
    body.append(fill_rect(sw_b2_x, leg_b_y - 6.4, 10.5, 6.8, TINT))
    body.extend(clip_diag_hatch(sw_b2_x, leg_b_y - 6.4, 10.5, 6.8, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(sw_b2_x, leg_b_y - 6.4, 10.5, 6.8, fill="none", stroke=INK, sw=0.85))
    body.append(
        text(
            sw_b2_x + 14.0,
            leg_b_y,
            f"mid escalation recovery ({ov_rec}/{ov_esc})",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(text(right, leg_b_y, "Outcome", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel B waterfall plot frame (0 to 30 tasks, exact alignment with Panel A)
    py0_b = 288.5
    py1_b = 387.5
    bar_h_b = 13.0
    x_16 = sx_tasks(float(ov_k))  # 179.2 pt (aligned with Panel A's 53.3% line)

    body.append(line(px0, py0_b, px1, py0_b, stroke=GRAY_LIGHT, sw=0.85))
    for tv in X_TICKS_TASKS:
        tx = sx_tasks(float(tv))
        if tv == 0:
            body.append(line(tx, py0_b, tx, py1_b, stroke=INK, sw=1.05))
        else:
            body.append(line(tx, py0_b, tx, py1_b, stroke=GRAY_LIGHT, sw=0.85))

    # Row 1: Eligible intake (0 -> 30)
    y_r1 = 294.0
    body.append(text(px0 - 5.5, y_r1 + 9.2, "Eligible intake", size=8.0, fill=INK, anchor="end"))
    body.append(stroked_rect(px0, y_r1, plot_w, bar_h_b, fill=TINT, stroke=GRAY_DARK, sw=0.90))
    body.append(
        text(
            (px0 + px1) / 2.0,
            y_r1 + 9.2,
            f"{ov_n} unseen Python tasks {ARROW} small tier",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(text(right, y_r1 + 9.2, f"{ov_n}/{ov_n} (100% cov.)", size=8.0, fill=INK, anchor="end"))

    # Row 2: Stage-1 small first-pass (0 -> 16 solid dark + 16 -> 30 dashed escalated remainder)
    y_r2 = 315.0
    w_small = x_16 - px0  # 99.2 pt
    w_mid = px1 - x_16    # 86.8 pt
    body.append(text(px0 - 5.5, y_r2 + 9.2, "small first-pass", size=8.0, fill=INK, anchor="end"))
    body.append(stroked_rect(px0, y_r2, w_small, bar_h_b, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(
        text(
            px0 + w_small / 2.0,
            y_r2 + 9.2,
            f"{ov_k}/{ov_n} ({ov_rate_s})",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(stroked_rect(x_16, y_r2, w_mid, bar_h_b, fill=PAPER, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.2"))
    body.append(
        text(
            x_16 + w_mid / 2.0,
            y_r2 + 9.2,
            f"{ov_esc} failed {ARROW} mid",
            size=8.0,
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    body.append(text(right, y_r2 + 9.2, f"{ov_k}/{ov_n} {MIDDOT} med {ov_med_s:.2f}s", size=8.0, fill=INK, anchor="end"))

    # Vertical dashed waterfall connector between Row 2 and Row 3 at x = 16 tasks
    y_r3 = 336.0
    body.append(line(x_16, y_r2 + bar_h_b, x_16, y_r3, stroke=INK, sw=1.00, dash="2.4,1.8"))

    # Row 3: Stage-2 mid escalation recovery (floating hatched bar 16 -> 30)
    body.append(text(px0 - 5.5, y_r3 + 9.2, "mid recovery", size=8.0, fill=INK, anchor="end"))
    # White-backed flow annotation in open space 0 -> 16 so vertical gridlines never cut through text
    body.append(fill_rect(x_16 - 62.0, y_r3 + 1.4, 59.0, 10.2, PAPER))
    body.append(text(x_16 - 5.0, y_r3 + 9.2, f"{ov_esc} escalated {ARROW}", size=8.0, fill=GRAY_DARK, anchor="end"))
    # Floating diagonally hatched bar (16 -> 30)
    body.append(fill_rect(x_16, y_r3, w_mid, bar_h_b, TINT))
    body.extend(clip_diag_hatch(x_16, y_r3, w_mid, bar_h_b, step=5.4, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(x_16, y_r3, w_mid, bar_h_b, fill="none", stroke=INK, sw=0.90))
    # Crisp white knockout pill inside hatched bar so hatching remains clear on both flanks
    ko_w, ko_h = 34.0, 10.4
    ko_cx = x_16 + w_mid / 2.0
    body.append(fill_rect(ko_cx - ko_w / 2.0, y_r3 + (bar_h_b - ko_h) / 2.0, ko_w, ko_h, PAPER))
    body.append(text(ko_cx, y_r3 + 9.2, f"+{ov_rec}/{ov_esc}", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(right, y_r3 + 9.2, f"{ov_rec}/{ov_esc} recovered", size=8.0, fill=INK, anchor="end"))

    # Vertical dashed waterfall connectors from Row 3 down to Row 4 at x = 16 and x = 30
    y_r4 = 357.0
    body.append(line(x_16, y_r3 + bar_h_b, x_16, y_r4, stroke=INK, sw=1.00, dash="2.4,1.8"))
    body.append(line(px1, y_r3 + bar_h_b, px1, y_r4, stroke=INK, sw=1.00, dash="2.4,1.8"))

    # Row 4: Final validated composite bar (0 -> 16 solid + 16 -> 30 hatched) + 95% Wilson CI whisker
    body.append(text(px0 - 5.5, y_r4 + 9.2, "Final validated", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.append(fill_rect(px0, y_r4, w_small, bar_h_b, ACCENT))
    body.append(fill_rect(x_16, y_r4, w_mid, bar_h_b, TINT))
    body.extend(clip_diag_hatch(x_16, y_r4, w_mid, bar_h_b, step=5.4, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(line(x_16, y_r4, x_16, y_r4 + bar_h_b, stroke=INK, sw=0.95))
    body.append(stroked_rect(px0, y_r4, plot_w, bar_h_b, fill="none", stroke=INK, sw=1.20))

    # Labels inside Row 4 segments
    body.append(
        text(
            px0 + w_small / 2.0,
            y_r4 + 9.2,
            f"{ov_k} small",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    ko4_w = 34.0
    body.append(fill_rect(ko_cx - ko4_w / 2.0, y_r4 + (bar_h_b - ko_h) / 2.0, ko4_w, ko_h, PAPER))
    body.append(text(ko_cx, y_r4 + 9.2, f"{ov_rec} mid", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Right bold readout for Final validated
    body.append(
        text(
            right,
            y_r4 + 9.2,
            f"{ov_fin}/{ov_n} ({fin_rate_s})",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="end",
        )
    )

    # Capped 95% Wilson CI whisker for Final validated cleanly beneath Row 4's bottom border
    yw_b = y_r4 + bar_h_b + 7.2  # 377.2 (leaves crisp air below Row 4's 1.20 pt bottom rule at 370.6)
    x_fin_lo = sx_pct(fin_lo * 100.0)  # 244.9 pt
    x_fin_hi = sx_pct(fin_hi * 100.0)  # 266.0 pt
    body.extend(draw_whisker(x_fin_lo, x_fin_hi, x_fin_hi, yw_b, cap_half=2.5))
    # Tight white knockout behind CI label strictly below Row 4's bottom border (top = 372.4 > 370.6)
    body.append(fill_rect(x_fin_lo - 96.0, yw_b - 4.8, 92.0, 9.6, PAPER))
    body.append(
        text(
            x_fin_lo - 5.0,
            yw_b + 2.8,
            f"95% CI [{fin_lo_s}, {fin_hi_s}]",
            size=8.0,
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Panel B bottom x-axis, ticks, axis title, and zero-unresolved note
    body.append(line(px0, py1_b, px1, py1_b, stroke=INK, sw=1.05))
    for tv in X_TICKS_TASKS:
        tx = sx_tasks(float(tv))
        body.append(line(tx, py1_b, tx, py1_b + 3.8, stroke=INK, sw=0.90))
        body.append(text(tx, py1_b + 12.6, str(tv), size=8.0, fill=INK, anchor="middle"))

    body.append(
        text(
            right,
            py1_b + 12.6,
            f"{ov_unres} unresolved",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )
    body.append(
        text(
            (px0 + px1) / 2.0,
            py1_b + 24.0,
            f"Validated tasks out of N = {ov_n} (0% to 100%)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Panel B structured two-line summary strip
    sum_y = 419.0
    sum_h = 28.0
    body.append(stroked_rect(mx, sum_y, content_w, sum_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, sum_y, 3.2, sum_h, ACCENT))
    body.append(
        rich_text(
            mx + 8.5,
            sum_y + 11.4,
            [
                (f"Stage 1 {ARROW} 2: ", "bold"),
                (
                    f"{ov_n} tasks {ARROW} {ov_k}/{ov_n} small first-pass ({ov_rate_s}, "
                    f"median {ov_med_s:.2f}s) + {ov_esc}/{ov_n} escalated to mid",
                    "normal",
                ),
            ],
            size=8.0,
        )
    )
    body.append(
        rich_text(
            mx + 8.5,
            sum_y + 22.8,
            [
                ("Final result: ", "bold"),
                (
                    f"{ov_rec}/{ov_esc} recovered {ARROW} {ov_fin}/{ov_n} final validated "
                    f"({fin_rate_s}, CI [{fin_lo_s}, {fin_hi_s}]).",
                    "normal",
                ),
            ],
            size=8.0,
        )
    )

    # =========================================================================
    # FOOTER
    # =========================================================================
    body.append(line(mx, 454.5, right, 454.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            466.0,
            f"Day-0 retrospective escalation (small {ARROW} mid over paired runs); 14-day",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            476.8,
            "production survival and live billing stay pending. See caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def validate_svg_source(src_text: str) -> None:
    """Enforce KDP typography, stroke, zero-raster, zero-em-dash, and anonymization invariants."""
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert not re.search(r"\b(?:GAP-\d+|[ABEFRXL]-\d+|COUNSEL)\b", src_text), "Ledger ID leaked into source SVG"
    assert not re.search(r"\b(?:flash_lite|flash|pro)\b", src_text, re.I), "Raw internal model name leaked into SVG"
    for bad in ("351", "216", "223", "96.8", "96.9"):
        assert bad not in src_text, f"Forbidden cohort number {bad} leaked into SVG"
    for m in re.finditer(r'font-size="([0-9.]+)"', src_text):
        fs = float(m.group(1))
        assert fs >= MIN_PT, f"Font size below {MIN_PT} pt: {fs}"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', src_text):
        sw = float(m.group(1))
        assert sw == 0.0 or sw >= 0.85, f"Non-zero stroke-width below 0.85 pt: {sw}"


def main() -> int:
    data = load_summary()
    dest = FIGURES / "ch03" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")

    src_text = draw(data)
    validate_svg_source(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    assert not re.search(r"\b(?:flash_lite|flash|pro)\b", spec_text, re.I), "Raw model name leaked into spec.md"
    for bad in ("351", "216", "223", "96.8", "96.9"):
        assert bad not in spec_text, f"Forbidden cohort number {bad} leaked into spec.md"
    spec_path = dest.with_name(dest.name + ".spec.md")
    spec_path.write_text(spec_text, encoding="utf-8")

    print(f"ch03_cheapest_tier_pilot: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {spec_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
