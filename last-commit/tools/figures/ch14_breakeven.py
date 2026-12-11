#!/usr/bin/env python3
"""Draw Figure 14-6: Illustrative amortized cost per accepted leaf versus monthly volume.

Chapter 14 deterministic illustrative chart (Section 14.14.5 Economics, paired
with Run the Numbers in Section 14.10), built strictly with tools/figures/theme.py
in pure vector SVG coordinates (no matplotlib, no raster images, zero em dashes,
every non-zero stroke >= 0.82 pt, every text element >= 8.0 pt in Linux Biolinum O):

- Illustrative assumptions (not actual vendor pricing or measured fleet data):
    * Tune, evaluation, and qualification including failed trials: $3,600 per tune
    * Reserved inference GPU hosting: $600 per month
    * Tuned-tier variable serving plus retry and escalation: $0.06 per accepted leaf
    * Hosted cheapest tier reference line: $0.18 per accepted leaf (flat; $0.12 saved)
- Unit cost formula (x = eligible accepted leaves per month):
    * Tuned tier, 3-month useful life:   $0.06 + ($3,600 / 3 + $600) / x   = $0.06 + $1,800 / x
      Crosses $0.18 at x = 15,000 eligible accepted leaves per month.
    * Tuned tier, 1.5-month useful life: $0.06 + ($3,600 / 1.5 + $600) / x = $0.06 + $3,000 / x
      Crosses $0.18 at x = 25,000 eligible accepted leaves per month.
- Both axes start at zero (x: 0 to 40 thousand leaves/month, ticks every 5;
  y: $0.00 to $0.50 per accepted leaf, ticks every $0.10). Hyperbolas enter the
  frame cleanly at y = $0.50 (4.09k leaves/month for 3-month life and 6.82k
  leaves/month for 1.5-month life) and run through 40k leaves/month.
- Redundant monochrome-safe visual encodings (distinct line patterns, stroke
  weights, marker shapes, direct labels, and pure-vector diagonal hatching over
  the 15k-to-25k break-even shift zone) ensure full legibility in KDP black-ink
  print as well as digital editions.
- Compact readout table below the x-axis records fixed monthly overhead and
  exact illustrative unit cost at 5k, 10k, 15k, 20k, 25k, 30k, and 40k leaves
  per month, boxing the two break-even cells ($0.180 at 15k and 25k).

    python3 tools/figures/ch14_breakeven.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    TINT,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

# Plan-approved 10% tonal fill for KDP black-ink print legibility
SHADE = "#E6E6E2"

FIG_ID = "fig-14-6"
TITLE = "Illustrative amortized cost per accepted leaf versus monthly volume"
DISPLAY_TITLE = "Illustrative cost per accepted leaf vs. monthly volume"
SUBTITLE = "Amortized tuning plus reserved hosting vs. flat hosted tier  \u00b7  Illustrative arithmetic only"
CAPTION = (
    "Figure 14-6. Illustrative amortized cost per accepted leaf versus monthly "
    "eligible volume across two tune lifetimes."
)
ALT = (
    "An illustrative line chart whose axes start at zero, comparing amortized "
    "cost per accepted leaf against monthly eligible volume across two tune "
    "lifetimes. The horizontal axis shows eligible accepted leaves per month "
    "from 0 to 40 thousand in steps of 5 thousand, with 15 and 25 bolded. The "
    "vertical axis shows illustrative cost per accepted leaf in US dollars "
    "from 0.00 to 0.50 in steps of 0.10. A flat dotted black horizontal line "
    "at 0.18 dollars represents the hosted cheapest tier. A long-dash-dot "
    "dark-gray horizontal line at 0.06 dollars marks the variable serving "
    "floor. A solid teal curve with filled circle markers represents a tuned "
    "tier with a 3-month useful life and 1,800 dollars per month fixed cost; "
    "it enters the chart top at 4.1 thousand leaves, slopes downward to cross "
    "the 0.18-dollar hosted line at 15 thousand leaves per month where a large "
    "filled circle marks break-even, and ends at 0.105 dollars at 40 thousand "
    "leaves. A medium-dashed dark-gray curve with open white square markers "
    "represents a tuned tier with a 1.5-month useful life and 3,000 dollars "
    "per month fixed cost; it enters the chart top at 6.8 thousand leaves, "
    "lies higher across the full range, crosses the 0.18-dollar hosted line at "
    "25 thousand leaves per month where a large open square marks break-even, "
    "and ends at 0.135 dollars at 40 thousand leaves. Vertical dashed "
    "drop-lines descend from both crossings to 15 and 25 on the horizontal "
    "axis, framing a diagonally hatched region labeled plus 10k per month with "
    "a rightward arrow showing the break-even shift. A framed inset box in the "
    "upper right lists illustrative assumptions of 3,600 dollars for tuning, "
    "evaluation, and failed trials, 600 dollars per month for reserved "
    "hosting, 0.06 dollars per leaf variable serving cost, and 0.18 dollars "
    "per leaf hosted cost saving 0.12 dollars per leaf. Below the chart, a "
    "compact table prints fixed monthly overhead and exact illustrative dollar "
    "costs per leaf at 5, 10, 15, 20, 25, 30, and 40 thousand leaves per month "
    "for all three series, boxing 0.180 dollars at 15 thousand for the 3-month "
    "life and at 25 thousand for the 1.5-month life. Footer notes state that "
    "all numbers are illustrative arithmetic rather than actual pricing and "
    "note where each curve crosses the 0.50-dollar top border."
)

SPEC = """# Figure 14-6: {title}

- **Figure ID:** {fig_id} (Figure 14-6)
- **Title:** {title}
- **Kind:** Pure-vector line chart (two hyperbolas against a flat reference line and variable floor asymptote) with break-even shift band, assumptions inset, and plotted-value readout table (deterministic illustrative arithmetic)
- **Section:** 14.14 Undercurrents and Their Impact on Specialization (14.14.5 Economics; pairs with Run the Numbers in 14.10)
- **Purpose:** Show how amortized tuning cost plus reserved hosting rent declines hyperbolically with monthly volume and why shortening a tune's useful life from 3 months to 1.5 months raises break-even volume from 15,000 to 25,000 eligible accepted leaves per month.
- **Data:** `illustrative` (deterministic arithmetic only, pairing with Run the Numbers in Section 14.10; no repository records, measured vendor pricing, training runs, or observed fleet data). Parameters: tune, evaluation, and qualification including failed trials = `$3,600` per tune; reserved inference hosting = `$600/month`; tuned-tier variable serving plus retry/escalation = `$0.06/accepted leaf`; hosted cheapest tier = `$0.18/accepted leaf` flat (`$0.12/leaf` marginal savings). Formulas for monthly eligible accepted leaves `x`: 3-month useful life = `$0.06 + ($3,600 / 3 + $600) / x = $0.06 + $1,800 / x` (fixed `$1,800/month`, break-even `15,000` leaves/month; crosses `$0.50` at `45/11` approx. `4.09k`; exact values at `5k, 10k, 15k, 20k, 25k, 30k, 40k` are `$0.420, $0.240, $0.180, $0.150, $0.132, $0.120, $0.105`); 1.5-month useful life = `$0.06 + ($3,600 / 1.5 + $600) / x = $0.06 + $3,000 / x` (fixed `$3,000/month`, break-even `25,000` leaves/month; crosses `$0.50` at `75/11` approx. `6.82k`; exact values at `5k, 10k, 15k, 20k, 25k, 30k, 40k` are `$0.660, $0.360, $0.260, $0.210, $0.180, $0.160, $0.135`).
- **Elements:** Opaque white `367.2 x 421.0 pt` backdrop; header with bold display title, subtitle identifying amortized tuning plus hosting versus flat hosted tier as illustrative arithmetic, an inverted black `ILLUSTRATIVE` pill badge at top right, and a `0.90 pt` solid ink rule; single-row horizontal legend pairing color, stroke weight, dash style, and marker shape for `Tuned, 3-mo life` (solid accent, filled circle), `Tuned, 1.5-mo life` (dashed dark gray, open white square), and `Hosted cheapest ($0.18 flat)` (dotted black line); horizontal bold y-axis title `Illustrative cost per accepted leaf (USD)` paired with a right-aligned italic note explaining the top border crossings (`4.1k` and `6.8k`); Cartesian plot starting at `(0, $0.00)` spanning `0` to `40` thousand eligible accepted leaves per month (ticks every `5`, bold `15` and `25`) and `$0.00` to `$0.50` per accepted leaf (ticks and solid light-gray `0.82 pt` horizontal gridlines every `$0.10`); tinted pure-vector diagonally hatched vertical strip (`step = 6.2 pt`, `sw = 0.82 pt`) between `15k` and `25k` below `$0.18` bounded by `0.85 pt` vertical dashed drop-lines, carrying a white-haloed `+10k / mo` label above a rightward ink arrow spanning `15k` to `25k`; long-dash-dot dark-gray variable floor asymptote at `$0.06` labeled `Variable floor ($0.06)` and `$0.06` at right; dotted black reference line at `$0.18` labeled `Hosted cheapest / $0.18 flat` on the left and `$0.18` on the right; medium-dashed dark-gray curve (`1.45 pt`, dash `5.2,2.8`) for 1.5-month useful life with open white square anchor markers at `10k, 15k, 20k, 30k, 40k`, prominent enlarged open white square (`7.6 pt`, `1.25 pt` ink rim) at break-even `(25k, $0.18)`, upper-slope tag `1.5-mo`, direct white-haloed callout with leader (`Tuned, 1.5-month life / Break-even: 25k`), and right-edge value `$0.135`; solid accent curve (`1.90 pt` over white gridline knockout halo) for 3-month useful life with filled ink-rimmed circle anchor markers at `5k, 10k, 20k, 25k, 30k, 40k`, prominent enlarged filled circle (`r = 4.1 pt`, `1.15 pt` ink rim) at break-even `(15k, $0.18)`, upper-slope tag `3-mo`, direct white-haloed callout with leader (`Tuned, 3-month life / Break-even: 15k`), and right-edge value `$0.105`; upper-right framed assumptions box (`0.85 pt` ink border, `#E6E6E2` shaded header band) reporting `$3,600` per tune (including eval and failed trials), `$600 / mo` reserved hosting, `$0.06 / leaf` variable serving cost, and `$0.18 / leaf` hosted tier (`$0.12 saved`); compact readout table below the x-axis listing fixed monthly overhead and exact illustrative USD/leaf costs at `5k, 10k, 15k, 20k, 25k, 30k, 40k` with shaded, ink-framed highlight cells on both `$0.180` break-even entries (`15k` for 3-month life, `25k` for 1.5-month life); two-line footer restating illustrative status (no actual pricing) and noting the `$0.50` top-border crossings.
- **The one thing to see:** Cutting a tune's useful life from 3 months to 1.5 months shifts break-even volume from 15,000 to 25,000 eligible accepted leaves per month.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch14_breakeven.py`. Do not redraw or relabel; change the generator.
"""

# Illustrative arithmetic parameters (USD)
TUNE_COST = 3600.0
HOSTING_PER_MO = 600.0
VAR_COST = 0.06
HOSTED_COST = 0.18
FIXED_3MO = TUNE_COST / 3.0 + HOSTING_PER_MO    # $1,800 / month
FIXED_15MO = TUNE_COST / 1.5 + HOSTING_PER_MO   # $3,000 / month
BREAKEVEN_3MO_K = FIXED_3MO / (HOSTED_COST - VAR_COST) / 1000.0    # 15.0k
BREAKEVEN_15MO_K = FIXED_15MO / (HOSTED_COST - VAR_COST) / 1000.0  # 25.0k

X_MIN_K = 0.0
X_MAX_K = 40.0
Y_MIN = 0.0
Y_MAX = 0.50
X_TICKS_K = (0, 5, 10, 15, 20, 25, 30, 35, 40)
Y_TICKS = (0.00, 0.10, 0.20, 0.30, 0.40, 0.50)
TABLE_KS = (5, 10, 15, 20, 25, 30, 40)

# Guardrails checked at import time
for forbidden in ('"', "\u201c", "\u201d", "{", "}", "[", "]"):
    assert forbidden not in ALT, f"Forbidden character {forbidden!r} in Alt text"
for label_name, value in (
    ("TITLE", TITLE),
    ("DISPLAY_TITLE", DISPLAY_TITLE),
    ("SUBTITLE", SUBTITLE),
    ("CAPTION", CAPTION),
    ("ALT", ALT),
):
    assert "\u2014" not in value, f"Em dash found in {label_name}"


def unit_cost(k_thousands: float, fixed_per_mo: float) -> float:
    """Amortized illustrative cost per accepted leaf (USD) at volume k_thousands * 1,000."""
    return VAR_COST + fixed_per_mo / (k_thousands * 1000.0)


def curve_k_samples(fixed_per_mo: float, y_cap: float, k_end: float, steps: int = 140) -> list[float]:
    """Return dense sorted volume values (thousands) starting cleanly where unit_cost == y_cap."""
    k_start = fixed_per_mo / (y_cap - VAR_COST) / 1000.0
    ks = [k_start + (k_end - k_start) * (i / steps) for i in range(steps + 1)]
    for anchor in TABLE_KS:
        if k_start < anchor < k_end:
            ks.append(float(anchor))
    ks.sort()
    dedup: list[float] = [ks[0]]
    for val in ks[1:]:
        if val - dedup[-1] > 1e-6:
            dedup.append(val)
    return dedup


def polyline_d(pts: list[tuple[float, float]]) -> str:
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    tail = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    return f"{head} {tail}" if tail else head


def diag_hatch(x0: float, y0: float, w: float, h: float, step: float = 6.2,
               stroke: str = GRAY_LIGHT, sw: float = 0.82) -> str:
    """Clip 45-degree upward-right hatch segments (x + y = c) directly to rectangle bounds."""
    assert step >= 5.0 and sw >= 0.80, "KDP hatch density/stroke floor"
    x1, y1 = x0 + w, y0 + h
    dc = step * math.sqrt(2.0)
    c = x0 + y0 + dc * 0.55
    segs: list[str] = []
    while c < x1 + y1:
        pts: list[tuple[float, float]] = []
        # Intersect x + y = c with the four sides of [x0, x1] x [y0, y1]
        for x_side in (x0, x1):
            y_val = c - x_side
            if y0 <= y_val <= y1:
                pts.append((x_side, y_val))
        for y_side in (y0, y1):
            x_val = c - y_side
            if x0 <= x_val <= x1:
                pts.append((x_val, y_side))
        # Deduplicate corners
        uniq: list[tuple[float, float]] = []
        for px, py in pts:
            if not any(abs(px - qx) < 1e-4 and abs(py - qy) < 1e-4 for qx, qy in uniq):
                uniq.append((px, py))
        if len(uniq) == 2:
            (ax, ay), (bx, by) = sorted(uniq)
            if math.hypot(bx - ax, by - ay) >= 1.2:
                segs.append(f"M{ax:.2f},{ay:.2f} L{bx:.2f},{by:.2f}")
        c += dc
    return path(" ".join(segs), stroke=stroke, sw=sw) if segs else ""


def circle_marker(cx: float, cy: float, r: float = 2.4, rim_sw: float = 0.85,
                  halo: bool = False) -> str:
    out = ""
    if halo:
        out += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r + 1.8:.2f}" fill="{PAPER}" stroke="none" stroke-width="0"/>'
    out += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{ACCENT}" stroke="{INK}" stroke-width="{rim_sw:.2f}"/>'
    return out


def square_marker(cx: float, cy: float, side: float = 4.6, rim_sw: float = 0.90,
                  halo: bool = False) -> str:
    out = ""
    if halo:
        hs = side / 2.0 + 1.8
        out += rect(cx - hs, cy - hs, hs * 2.0, hs * 2.0, fill=PAPER, stroke="none", sw=0)
    half = side / 2.0
    out += rect(cx - half, cy - half, side, side, fill=PAPER, stroke=INK, sw=rim_sw)
    return out


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 421.0                      # 5.85 in (<= 545.0 pt; fits 7 x 10 in page with caption)
    mx = 6.0
    right = W - mx                 # 361.2 pt
    body: list[str] = []

    # Opaque paper backdrop for KDP print compliance
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # Header block with explicit inverted monochrome ILLUSTRATIVE badge
    body.append(text(mx, 15.8, DISPLAY_TITLE, size=9.8, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 69.0, 14.2
    badge_x, badge_y = right - badge_w, 5.8
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke="none", sw=0, rx=1.8))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 9.9,
            "ILLUSTRATIVE",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(text(mx, 27.6, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 34.4, right, 34.4, stroke=INK, sw=0.90))

    # Single-row legend with redundant color + stroke weight + dash + marker shape encodings
    leg_y = 47.6
    lx1 = mx
    body.append(line(lx1, leg_y, lx1 + 22.0, leg_y, stroke=ACCENT, sw=1.90))
    body.append(circle_marker(lx1 + 11.0, leg_y, r=2.6, rim_sw=0.85))
    body.append(text(lx1 + 26.2, leg_y + 2.7, "Tuned, 3-mo life", size=8.0, fill=INK, anchor="start"))

    lx2 = 104.0
    d_leg2 = (
        f"M{lx2:.2f},{leg_y:.2f} L{lx2 + 4.8:.2f},{leg_y:.2f} "
        f"M{lx2 + 7.2:.2f},{leg_y:.2f} L{lx2 + 14.8:.2f},{leg_y:.2f} "
        f"M{lx2 + 17.2:.2f},{leg_y:.2f} L{lx2 + 22.0:.2f},{leg_y:.2f}"
    )
    body.append(path(d_leg2, stroke=GRAY_DARK, sw=1.45))
    body.append(square_marker(lx2 + 11.0, leg_y, side=4.8, rim_sw=0.90))
    body.append(text(lx2 + 26.2, leg_y + 2.7, "Tuned, 1.5-mo life", size=8.0, fill=INK, anchor="start"))

    lx3 = 209.0
    body.append(line(lx3, leg_y, lx3 + 22.0, leg_y, stroke=INK, sw=1.40, dash="1.5,2.4"))
    body.append(text(lx3 + 26.2, leg_y + 2.7, "Hosted cheapest ($0.18 flat)", size=8.0, fill=INK, anchor="start"))

    # Horizontal y-axis title and subtle top-border clipping disclosure
    body.append(
        text(
            mx,
            66.8,
            "Illustrative cost per accepted leaf (USD)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            327.0,
            66.8,
            "Above $0.50 below 4.1k / 6.8k leaves",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Main Cartesian frame (both axes start cleanly at zero)
    px0, px1 = 39.0, 327.0    # width = 288.0 pt (7.20 pt per 1k leaves; 36.0 pt per 5k tick)
    py0, py1 = 78.0, 278.0    # height = 200.0 pt (40.0 pt per $0.10; 4.0 pt per $0.01)
    plot_w = px1 - px0
    plot_h = py1 - py0

    def sx(k: float) -> float:
        return px0 + (k / X_MAX_K) * plot_w

    def sy(usd: float) -> float:
        return py1 - (usd / Y_MAX) * plot_h

    # Plot backdrop
    body.append(rect(px0, py0, plot_w, plot_h, fill=PAPER, stroke="none", sw=0))

    # Diagonally hatched shift band between break-even volumes (15k to 25k, below $0.18)
    x_be3 = sx(BREAKEVEN_3MO_K)    # 147.0 pt
    x_be15 = sx(BREAKEVEN_15MO_K)  # 219.0 pt
    y_hosted = sy(HOSTED_COST)     # 206.0 pt
    y_floor = sy(VAR_COST)         # 254.0 pt
    body.append(rect(x_be3, y_hosted, x_be15 - x_be3, py1 - y_hosted, fill=TINT, stroke="none", sw=0))
    body.append(diag_hatch(x_be3, y_hosted, x_be15 - x_be3, py1 - y_hosted, step=6.2, stroke=GRAY_LIGHT, sw=0.82))

    # Horizontal major gridlines ($0.10 through $0.50)
    for yv in Y_TICKS[1:]:
        gy = sy(yv)
        body.append(line(px0, gy, px1, gy, stroke=GRAY_LIGHT, sw=0.82))

    # Vertical dashed drop-lines marking the two break-even crossings
    body.append(line(x_be3, y_hosted + 4.4, x_be3, py1, stroke=INK, sw=0.85, dash="3.0,2.4"))
    body.append(line(x_be15, y_hosted + 4.4, x_be15, py1, stroke=INK, sw=0.85, dash="3.0,2.4"))

    # Variable serving floor asymptote ($0.06, distinct long-dash-dot rhythm)
    body.append(line(px0, y_floor, px1, y_floor, stroke=GRAY_DARK, sw=0.85, dash="7.6,2.8,1.5,2.8"))

    # Flat reference line: hosted cheapest tier ($0.18, dotted black)
    body.append(line(px0, y_hosted, px1, y_hosted, stroke=INK, sw=1.40, dash="1.5,2.4"))

    # Axes drawn over background guides
    body.append(line(px0, py0, px0, py1, stroke=INK, sw=1.0))
    body.append(line(px0, py1, px1 + 0.8, py1, stroke=INK, sw=1.0))

    # Y-axis ticks and labels
    for yv in Y_TICKS:
        ty = sy(yv)
        body.append(line(px0 - 3.6, ty, px0, ty, stroke=INK, sw=0.85))
        body.append(text(px0 - 5.8, ty + 2.7, f"${yv:.2f}", size=8.0, fill=INK, anchor="end"))

    # X-axis ticks and labels (bold 15 and 25 break-even volumes)
    for xv in X_TICKS_K:
        tx = sx(xv)
        is_be = xv in (15, 25)
        tlen = 5.2 if is_be else 3.8
        tsw = 1.05 if is_be else 0.85
        body.append(line(tx, py1, tx, py1 + tlen, stroke=INK, sw=tsw))
        body.append(text(tx, py1 + 14.6, str(xv), size=8.0, weight="bold" if is_be else "normal", fill=INK, anchor="middle"))

    # Hyperbola paths clipped mathematically at exact y = $0.50 entry points
    ks_15 = curve_k_samples(FIXED_15MO, Y_MAX, X_MAX_K)
    pts_15 = [(sx(k), sy(unit_cost(k, FIXED_15MO))) for k in ks_15]
    d_15 = polyline_d(pts_15)

    ks_3 = curve_k_samples(FIXED_3MO, Y_MAX, X_MAX_K)
    pts_3 = [(sx(k), sy(unit_cost(k, FIXED_3MO))) for k in ks_3]
    d_3 = polyline_d(pts_3)

    # Series 2: 1.5-month useful life (white break-halo along curve, then medium-dashed dark gray)
    body.append(path(d_15, stroke=PAPER, sw=2.7))
    body.append(path(d_15, stroke=GRAY_DARK, sw=1.45, dash="5.2,2.8"))

    # Series 1: 3-month useful life (white knockout halo breaks gridlines cleanly beneath solid accent)
    body.append(path(d_3, stroke=PAPER, sw=3.3))
    body.append(path(d_3, stroke=ACCENT, sw=1.90))

    # Secondary anchor markers at every plotted table count (excluding enlarged crossings below)
    for k in (10, 15, 20, 30, 40):
        body.append(square_marker(sx(k), sy(unit_cost(k, FIXED_15MO)), side=4.5, rim_sw=0.88))
    for k in (5, 10, 20, 25, 30, 40):
        body.append(circle_marker(sx(k), sy(unit_cost(k, FIXED_3MO)), r=2.35, rim_sw=0.85))

    # Enlarged focal markers at the two break-even intersections with crisp white halos
    body.append(circle_marker(x_be3, y_hosted, r=4.1, rim_sw=1.15, halo=True))
    body.append(square_marker(x_be15, y_hosted, side=7.6, rim_sw=1.25, halo=True))

    # Right-edge terminal price values aligned cleanly past px1 = 327.0
    rx_lbl = px1 + 5.2  # 332.2 pt
    body.append(text(rx_lbl, y_hosted + 2.6, "$0.18", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(rx_lbl, sy(unit_cost(40.0, FIXED_15MO)) + 2.6, "$0.135", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(rx_lbl, sy(unit_cost(40.0, FIXED_3MO)) + 2.6, "$0.105", size=8.0, weight="bold", fill=ACCENT, anchor="start"))
    body.append(text(rx_lbl, y_floor + 2.6, "$0.06", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Upper-slope quick curve identifiers (centered in empty strip between $0.40 and $0.50, clear of 5k marker)
    body.append(text(66.5, 97.6, "3-mo", size=8.0, weight="bold", fill=ACCENT, anchor="end"))
    body.append(text(99.5, 97.6, "1.5-mo", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))

    # Direct series label: hosted cheapest tier (left bay, directly above dotted line at y = 206.0)
    body.append(rect(42.5, 182.2, 62.5, 20.6, fill=PAPER, stroke="none", sw=0))
    body.append(text(44.2, 190.8, "Hosted cheapest", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(44.2, 200.4, "$0.18 flat", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Direct series label: tuned 3-month life and 15k break-even (lower-left bay below hosted line)
    c3_x, c3_y, c3_w, c3_h = 46.5, 214.0, 81.0, 21.2
    body.append(rect(c3_x, c3_y, c3_w, c3_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(c3_x + c3_w - 2.0, c3_y + 8.9, "Tuned, 3-month life", size=8.0, weight="bold", fill=ACCENT, anchor="end"))
    body.append(text(c3_x + c3_w - 2.0, c3_y + 18.6, "Break-even: 15k", size=8.0, fill=INK, anchor="end"))
    # Bare leader length ~18.6 pt stopping clear of label box and break-even circle rim
    body.append(line(c3_x + c3_w + 0.8, c3_y + 6.5, x_be3 - 4.4, y_hosted + 4.4, stroke=ACCENT, sw=0.90))

    # Direct series label: tuned 1.5-month life and 25k break-even (middle-right bay above curve)
    c15_x, c15_y, c15_w, c15_h = 230.0, 163.5, 88.0, 21.2
    body.append(rect(c15_x, c15_y, c15_w, c15_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(c15_x + 2.0, c15_y + 8.9, "Tuned, 1.5-month life", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(c15_x + 2.0, c15_y + 18.6, "Break-even: 25k", size=8.0, fill=GRAY_DARK, anchor="start"))
    # Bare leader length ~18.7 pt stopping cleanly clear of label text and break-even square rim
    body.append(line(c15_x + 5.0, c15_y + c15_h + 0.7, x_be15 + 4.8, y_hosted - 5.8, stroke=GRAY_DARK, sw=0.90))

    # Break-even shift callout inside the 15k-to-25k hatched zone (below $0.06 asymptote)
    shift_cx = (x_be3 + x_be15) / 2.0  # 183.0 pt
    body.append(rect(shift_cx - 22.8, 256.8, 45.6, 10.6, fill=PAPER, stroke="none", sw=0))
    body.append(text(shift_cx, 264.8, "+10k / mo", size=8.0, weight="bold", fill=INK, anchor="middle"))
    # Horizontal rightward arrow: total length 70.0 pt (bare visible shaft ~63.0 pt >> 12 pt)
    body.append(line(x_be3 + 1.0, 271.2, x_be15 - 1.0, 271.2, stroke=INK, sw=0.95, marker="arrow"))

    # Variable floor asymptote label (lower-right open strip below y = 254.0)
    body.append(text(px1 - 2.5, 266.8, "Variable floor ($0.06)", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # Upper-right framed inset box: illustrative assumptions (KDP-safe 10% gray header bar)
    bx, by, bw, bh = 176.0, 83.5, 148.0, 66.0
    bhdr = 14.8
    body.append(rect(bx, by, bw, bh, fill=PAPER, stroke=INK, sw=0.85))
    body.append(rect(bx, by, bw, bhdr, fill=SHADE, stroke=INK, sw=0.85))
    body.append(text(bx + 6.0, by + 10.2, "Illustrative assumptions", size=8.0, weight="bold", fill=INK, anchor="start"))
    assumptions = (
        ("Tune, eval, failed trials: $3,600", INK),
        ("Reserved hosting: $600 / mo", INK),
        ("Variable serving: $0.06 / leaf", INK),
        ("Hosted: $0.18 / leaf ($0.12 saved)", GRAY_DARK),
    )
    for idx, (aline, acolor) in enumerate(assumptions):
        body.append(text(bx + 6.0, by + bhdr + 10.8 + idx * 11.4, aline, size=8.0, fill=acolor, anchor="start"))

    # X-axis title
    body.append(
        text(
            (px0 + px1) / 2.0,
            py1 + 28.8,
            "Eligible accepted leaves per month (thousands)",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Compact exact-value readout strip pairing cleanly with Run the Numbers
    tbl_top = 326.0
    row_h = 15.8
    lbl_w = 114.0
    fix_w = 45.2
    num_w = 28.0  # 114.0 + 45.2 + 7 * 28.0 = 355.2 pt == right - mx
    fix_x = mx + lbl_w
    nums_x = fix_x + fix_w

    body.append(
        text(
            mx,
            tbl_top - 4.8,
            "Illustrative cost per accepted leaf (USD) = $0.06 + fixed / x",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Header shading and break-even cell emphasis (#E6E6E2 >= 10% fill + ink border below)
    body.append(rect(mx, tbl_top, right - mx, row_h, fill=SHADE, stroke="none", sw=0))

    def col_x(idx: int) -> float:
        return nums_x + idx * num_w

    def col_cx(idx: int) -> float:
        return nums_x + (idx + 0.5) * num_w

    be3_col = TABLE_KS.index(15)
    be15_col = TABLE_KS.index(25)
    body.append(rect(col_x(be3_col), tbl_top + row_h, num_w, row_h, fill=SHADE, stroke="none", sw=0))
    body.append(rect(col_x(be15_col), tbl_top + row_h * 2.0, num_w, row_h, fill=SHADE, stroke="none", sw=0))

    # Horizontal rules and vertical dividers separating series, fixed overhead, and volumes
    body.append(line(mx, tbl_top, right, tbl_top, stroke=INK, sw=1.0))
    body.append(line(mx, tbl_top + row_h, right, tbl_top + row_h, stroke=INK, sw=0.85))
    body.append(line(mx, tbl_top + row_h * 2.0, right, tbl_top + row_h * 2.0, stroke=GRAY_LIGHT, sw=0.82))
    body.append(line(mx, tbl_top + row_h * 3.0, right, tbl_top + row_h * 3.0, stroke=GRAY_LIGHT, sw=0.82))
    body.append(line(mx, tbl_top + row_h * 4.0, right, tbl_top + row_h * 4.0, stroke=INK, sw=1.0))
    body.append(line(fix_x, tbl_top, fix_x, tbl_top + row_h * 4.0, stroke=GRAY_DARK, sw=0.82))
    body.append(line(nums_x, tbl_top, nums_x, tbl_top + row_h * 4.0, stroke=GRAY_DARK, sw=0.85))

    # Bold monochrome frames around the two break-even table cells
    body.append(rect(col_x(be3_col) + 0.5, tbl_top + row_h + 0.5, num_w - 1.0, row_h - 1.0, fill="none", stroke=INK, sw=1.0))
    body.append(rect(col_x(be15_col) + 0.5, tbl_top + row_h * 2.0 + 0.5, num_w - 1.0, row_h - 1.0, fill="none", stroke=INK, sw=1.0))

    hy = tbl_top + 10.7
    body.append(text(mx + 4.0, hy, "Series", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(fix_x + fix_w / 2.0, hy, "Fixed/mo", size=8.0, weight="bold", fill=INK, anchor="middle"))
    for i, kv in enumerate(TABLE_KS):
        wt = "bold" if kv in (15, 25) else "normal"
        body.append(text(col_cx(i), hy, f"{kv}k", size=8.0, weight=wt, fill=INK, anchor="middle"))

    table_rows = (
        ("c3", "Tuned, 3-mo life", "$1,800", [unit_cost(k, FIXED_3MO) for k in TABLE_KS], 15),
        ("c15", "Tuned, 1.5-mo life", "$3,000", [unit_cost(k, FIXED_15MO) for k in TABLE_KS], 25),
        ("hosted", "Hosted cheapest", "$0", [HOSTED_COST for _ in TABLE_KS], -1),
    )
    for r_idx, (kind, label, fixed_str, vals, be_k) in enumerate(table_rows, start=1):
        ry_mid = tbl_top + r_idx * row_h + row_h / 2.0
        ry_txt = tbl_top + r_idx * row_h + 10.7
        sx0_sw = mx + 4.2
        if kind == "c3":
            body.append(line(sx0_sw, ry_mid, sx0_sw + 14.0, ry_mid, stroke=ACCENT, sw=1.65))
            body.append(circle_marker(sx0_sw + 7.0, ry_mid, r=2.15, rim_sw=0.82))
        elif kind == "c15":
            d_sw = (
                f"M{sx0_sw:.2f},{ry_mid:.2f} L{sx0_sw + 4.4:.2f},{ry_mid:.2f} "
                f"M{sx0_sw + 9.6:.2f},{ry_mid:.2f} L{sx0_sw + 14.0:.2f},{ry_mid:.2f}"
            )
            body.append(path(d_sw, stroke=GRAY_DARK, sw=1.35))
            body.append(square_marker(sx0_sw + 7.0, ry_mid, side=4.2, rim_sw=0.85))
        else:
            body.append(line(sx0_sw, ry_mid, sx0_sw + 14.0, ry_mid, stroke=INK, sw=1.30, dash="1.4,2.2"))
        body.append(text(mx + 22.0, ry_txt, label, size=8.0, fill=INK, anchor="start"))
        body.append(text(fix_x + fix_w / 2.0, ry_txt, fixed_str, size=8.0, fill=INK, anchor="middle"))
        for i, val in enumerate(vals):
            is_hit = TABLE_KS[i] == be_k
            col = ACCENT if (is_hit and kind == "c3") else INK
            body.append(text(col_cx(i), ry_txt, f"${val:.3f}", size=8.0, weight="bold" if is_hit else "normal", fill=col, anchor="middle"))

    # Two-line footer notes (plain text, zero ledger IDs)
    foot_y = tbl_top + row_h * 4.0 + 12.2  # 401.4 pt
    body.append(
        text(
            mx,
            foot_y,
            "Note: Illustrative arithmetic paired with Run the Numbers, not actual vendor pricing.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            foot_y + 10.6,
            "Curves cross $0.50 at 4.1k (3-mo) and 6.8k (1.5-mo); boxed cells mark break-even.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    # Sanity-check exact illustrative break-even arithmetic before writing outputs
    assert math.isclose(FIXED_3MO, 1800.0, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(FIXED_15MO, 3000.0, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(BREAKEVEN_3MO_K, 15.0, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(BREAKEVEN_15MO_K, 25.0, rel_tol=0.0, abs_tol=1e-12)
    expected_3 = [0.420, 0.240, 0.180, 0.150, 0.132, 0.120, 0.105]
    expected_15 = [0.660, 0.360, 0.260, 0.210, 0.180, 0.160, 0.135]
    for k, e3, e15 in zip(TABLE_KS, expected_3, expected_15):
        assert math.isclose(unit_cost(k, FIXED_3MO), e3, abs_tol=1e-12)
        assert math.isclose(unit_cost(k, FIXED_15MO), e15, abs_tol=1e-12)

    dest = FIGURES / "ch14" / "fig-14-6-breakeven-volume"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text, "Raster image tag found in source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec Markdown"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch14_breakeven: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
