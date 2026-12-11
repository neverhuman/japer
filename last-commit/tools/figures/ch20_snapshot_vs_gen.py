#!/usr/bin/env python3
"""Draw Figure 20-1: Illustrative three-year utility projection, snapshot vs. generator.

Chapter 20 deterministic illustrative chart (Section 20.1.2, cross-referenced in
Section 20.12.1 and paired with Run the Numbers), built strictly with
tools/figures/theme.py in pure vector SVG coordinates (no matplotlib, no raster
images, zero em dashes, every non-zero stroke >= 0.82 pt, every text element
>= 8.0 pt in Linux Biolinum O):

- Illustrative projection assumptions (zero empirical measurement or valuation):
    * Year 0 baseline capability: 100.0 illustrative index units
    * Maintained generator (net): -20.0 Year 0 setup penalty, +10%/yr gross gain
      compounded from 100.0, and -15.0/yr upkeep in Years 1 to 3
      -> Y0: 80.0, Y1: 95.0, Y2: 106.0, Y3: 118.1 (Y1 to Y3 sum: 319.1)
    * Frozen snapshot (-5%/yr drift, retaining 0.95/yr):
      -> Y0: 100.0, Y1: 95.0, Y2: 90.25 (shown 90.3), Y3: 85.7375 (shown 85.7)
         (Y1 to Y3 sum: 270.9875, shown 271.0 rounded half-up)
    * Frozen snapshot (-30%/yr drift, retaining 0.70/yr):
      -> Y0: 100.0, Y1: 70.0, Y2: 49.0, Y3: 34.3 (Y1 to Y3 sum: 153.3)
- Linear crossovers between Year 0 and Year 1 checkpoints:
    * High drift (-30%/yr): 80 + 15t = 100 - 30t -> t = 4/9 yr (~0.44 yr),
      utility index = 260/3 (~86.7)
    * Low drift (-5%/yr):   80 + 15t = 100 - 5t  -> t = 1.00 yr (Year 1),
      utility index = 95.0
- Zero-drift / zero-improvement downside check (noted in footer and spec):
    * Under 0% drift and 0% improvement, -15.0/yr upkeep leaves the generator at
      85.0/yr versus 100.0 for the frozen snapshot.
- Redundant monochrome-safe visual encodings (color + stroke weight + dash style
  + marker geometry + direct right-end labels + 10% tonal fill on the initial
  setup-lag triangle + pure-vector diagonal hatching on the post-Year-1 net lead
  wedge above low drift) ensure full clarity in KDP black-ink paperback print.

    python3 tools/figures/ch20_snapshot_vs_gen.py
"""

from __future__ import annotations

import math
import sys
from decimal import Decimal, ROUND_HALF_UP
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

# Plan-approved >= 10% tonal gray fill for KDP black-ink print legibility
SHADE = "#E6E6E2"

FIG_ID = "fig-20-1"
TITLE = "Illustrative three-year utility projection: snapshot versus maintained generator"
DISPLAY_TITLE = "Three-year utility projection: snapshot vs. generator"
SUBTITLE = "Illustrative index arithmetic, not empirical measurement or valuation"
CAPTION = (
    "Figure 20-1. Illustrative three-year utility projection comparing frozen snapshots "
    "under high and low drift against a maintained generator net of setup and upkeep."
)
ALT = (
    "Multi-series line chart with a zero-based vertical axis labeled utility index "
    "in illustrative units from 0 to 150 in steps of 25 and a horizontal axis from "
    "Year 0 to Year 3, labeled illustrative projection rather than empirical "
    "measurement or market valuation. Three visually distinct piecewise-linear series "
    "connect annual checkpoints. A solid teal line with filled circle markers for the "
    "maintained generator net of upkeep begins lower at 80.0 in Year 0 because of a "
    "minus 20 setup penalty, then rises to 95.0 at Year 1, 106.0 at Year 2, and 118.1 "
    "at Year 3 with a Year 1 to 3 sum of 319.1. A dotted dark-gray line with open "
    "upward triangle markers for a frozen snapshot under minus 5 percent annual drift "
    "starts at 100.0 and declines to 95.0 at Year 1, 90.3 at Year 2, and 85.7 at Year "
    "3 with a Year 1 to 3 sum of 271.0. A dashed black line with open square markers "
    "for a frozen snapshot under minus 30 percent annual drift starts at 100.0 and "
    "drops to 70.0 at Year 1, 49.0 at Year 2, and 34.3 at Year 3 with a Year 1 to 3 "
    "sum of 153.3. A shaded triangle at the left highlights the initial setup lag at "
    "Year 0 with an arrowed note stating the setup penalty of minus 20 starts the "
    "generator lower. Two framed top callouts with vertical drop-lines mark the "
    "linear crossovers: high drift at 0.44 year and index 86.7, and low drift at Year "
    "1 and index 95.0. From Year 1 to Year 3, diagonal hatching between the generator "
    "and the low-drift snapshot marks the growing net lead, reaching plus 32.4 at "
    "Year 3 against low drift and plus 83.8 against high drift. Direct right-end "
    "labels identify each line beside Year 3. Below the horizontal axis, a compact "
    "table records exact annual index values for Year 0 through Year 3, Year 1 to 3 "
    "sums, and linear crossover times. A two-line footer states the projection "
    "assumptions of plus 10 percent annual gross gain from 100, minus 20 Year 0 setup, "
    "and minus 15 annual upkeep, clarifies that the figure is not a measurement or "
    "market valuation, gives unrounded low-drift values of 90.25 at Year 2 and 85.74 "
    "at Year 3, and notes that at 0 percent drift and 0 percent gain upkeep traps the "
    "generator at 85.0 versus 100.0."
)

SPEC = """# Figure 20-1: {title}

- **Figure ID:** {fig_id} (Figure 20-1)
- **Title:** {title}
- **Kind:** Pure-vector multi-series line chart (piecewise-linear annual checkpoints) with direct right-end labels, shaded setup-lag triangle, hatched post-crossover net-lead wedge, crossover callouts, and annual readout table (illustrative projection)
- **Section:** 20.1 Static IP in a Dynamic World (end of 20.1.2; cross-referenced in 20.12.1 and paired with Run the Numbers)
- **Purpose:** Contrast how requirement drift erodes a frozen code snapshot against a maintained generator net of setup and upkeep costs across two annual drift rates.
- **Data:** `illustrative` (deterministic projection arithmetic matching Run the Numbers in Section 20.12; zero empirical measurement, repository records, or market valuation). Baseline Year 0 capability = `100.0` illustrative index units. Maintained generator (net: `-20.0` Year 0 setup penalty, `+10%/yr` gross gain compounded from `100.0`, `-15.0/yr` upkeep in Years 1 to 3): `(0, 80.0), (1, 95.0), (2, 106.0), (3, 118.1)`, Y1 to Y3 sum `319.1`. Frozen snapshot, low drift (`-5%/yr`, retaining `0.95/yr`): `(0, 100.0), (1, 95.0), (2, 90.25), (3, 85.7375)` (displayed rounded half-up to one decimal as `90.3` and `85.7`; `85.74` to two decimals), Y1 to Y3 sum `270.9875` (displayed `271.0`). Frozen snapshot, high drift (`-30%/yr`, retaining `0.70/yr`): `(0, 100.0), (1, 70.0), (2, 49.0), (3, 34.3)`, Y1 to Y3 sum `153.3`. Linear crossovers on `[0, 1]`: high drift at `t = 4/9` yr (`0.44 yr`), index `260/3` (`86.7`); low drift at `t = 1.00 yr` (`Year 1`), index `95.0`. Year 3 generator advantage: `+32.4` over low drift (`118.1 - 85.7375 = 32.3625`) and `+83.8` over high drift (`118.1 - 34.3 = 83.8`). Downside check: with `0%` drift and `0%` improvement, upkeep holds the generator at `85.0/yr` versus `100.0` for the frozen snapshot.
- **Elements:** Opaque white `367.2 x 390.0 pt` backdrop; header with bold display title, subtitle identifying illustrative index arithmetic (not empirical measurement or valuation), inverted black `ILLUSTRATIVE` pill badge at top right, and `0.90 pt` solid ink divider rule; single-row horizontal legend pairing line style, stroke weight, color, and marker geometry for `Maintained generator (net)`, `Snapshot (-5%/yr drift)`, and `Snapshot (-30%/yr drift)`; horizontal bold y-axis title `Utility index (illustrative units, year 0 = 100)` with right-aligned italic note `Annual checkpoints; linear crossovers`; zero-based Cartesian plot spanning `Year 0` to `Year 3` horizontally and `0` to `150` vertically (`25`-unit increments, uniform `0.82 pt` light-gray horizontal gridlines); `10%` gray tinted triangle (`#E6E6E2`) on `[0, 0.44 yr]` between `100.0` and `80.0` showing the initial setup lag, referenced by a white-haloed two-line note `Setup penalty (-20) / starts generator lower` with a clean angled arrow pointing to `(Year 0, 80.0)`; light tinted pure-vector diagonally hatched wedge (`step = 6.0 pt`, `sw = 0.82 pt`, light-gray strokes clipped analytically to polygon bounds) spanning `Year 1` to `Year 3` between the generator and the low-drift snapshot with a white-haloed `+32.4 lead` label; three piecewise-linear series with white gridline knockouts and distinct markers: solid accent `1.90 pt` line with filled accent ink-rimmed circles for the maintained generator (net), dotted dark-gray `1.35 pt` line (`dash 1.6,2.4`) with open white dark-gray-rimmed upward triangles for the `-5%/yr` frozen snapshot, and dashed black `1.40 pt` line (`dash 5.4,2.8`) with open white ink-rimmed squares for the `-30%/yr` frozen snapshot (at the shared `(Year 0, 100.0)` origin, a slightly wider open triangle sits beneath the open square so all three triangle points stay visible); double-ring crossover markers at `(0.44 yr, 86.7)` and `(Year 1, 95.0)` joined downward by `0.82 pt` vertical dashed drop-lines to the horizontal axis (highlighting `0.44 yr` and `Year 1`) and upward by clear arrows (`> 30 pt` bare shafts, stopping clear of borders and rings) to two framed upper-bay callout cards (`Crossover (high drift) / 0.44 yr (index 86.7)` with ink accent bar and `Crossover (low drift) / Year 1 (index 95.0)` with accent bar); white-haloed interior checkpoint readouts (`106.0`, `90.3`, `70.0`, `49.0`) and direct two-line right-end series labels beside `Year 3` reporting `118.1`, `85.7`, and `34.3`; compact seven-column readout table beneath the horizontal axis listing swatches, series names, `Y0`, `Y1` (with the `95.0` low-drift tie shaded and bolded), `Y2`, `Y3`, a subtly tinted `Y1-3 sum` column (`319.1`, `271.0`, `153.3`), and linear `Crossover` column (`ref.`, `1.00 yr`, `0.44 yr`); two-line footer repeating the illustrative projection disclaimer, growth/setup/upkeep assumptions, two-decimal unrounded low-drift figures (`90.25` and `85.74`), and the `0%` drift / `0%` gain downside check (`85.0` vs. `100.0`).
- **The one thing to see:** A maintained generator starts behind a snapshot because of setup and upkeep, then pulls ahead faster where requirements drift quickly.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch20_snapshot_vs_gen.py`. Do not redraw or relabel; change the generator.
"""

# Illustrative projection arithmetic (exact Decimals and floats)
YEARS = (0, 1, 2, 3)
BASE_INDEX = 100.0
SETUP_PENALTY = 20.0
GROSS_GROWTH = 0.10
ANNUAL_UPKEEP = 15.0
LOW_DRIFT = 0.05
HIGH_DRIFT = 0.30

GEN_VALS = tuple(
    BASE_INDEX - SETUP_PENALTY if t == 0 else BASE_INDEX * ((1.0 + GROSS_GROWTH) ** t) - ANNUAL_UPKEEP
    for t in YEARS
)
LOW_VALS = tuple(BASE_INDEX * ((1.0 - LOW_DRIFT) ** t) for t in YEARS)
HIGH_VALS = tuple(BASE_INDEX * ((1.0 - HIGH_DRIFT) ** t) for t in YEARS)

# Exact piecewise-linear crossover parameters on t in [0, 1]
CROSS_HIGH_T = SETUP_PENALTY / ((GEN_VALS[1] - GEN_VALS[0]) + (HIGH_VALS[0] - HIGH_VALS[1]))  # 4/9 yr
CROSS_HIGH_Y = GEN_VALS[0] + (GEN_VALS[1] - GEN_VALS[0]) * CROSS_HIGH_T                       # 260/3
CROSS_LOW_T = SETUP_PENALTY / ((GEN_VALS[1] - GEN_VALS[0]) + (LOW_VALS[0] - LOW_VALS[1]))     # 1.0 yr
CROSS_LOW_Y = GEN_VALS[0] + (GEN_VALS[1] - GEN_VALS[0]) * CROSS_LOW_T                         # 95.0

Y_MIN = 0.0
Y_MAX = 150.0
Y_TICKS = (0, 25, 50, 75, 100, 125, 150)

# Import-time guardrails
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


def fmt1(val: float) -> str:
    """Round half-up to one decimal place (matches Run the Numbers: 90.25 -> 90.3)."""
    return str(Decimal(f"{val:.10f}").quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def polyline_d(pts: list[tuple[float, float]], close: bool = False) -> str:
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    tail = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    end = " Z" if close else ""
    return f"{head} {tail}{end}" if tail else f"{head}{end}"


def polygon_diag_hatch(
    poly: list[tuple[float, float]],
    step: float = 6.0,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.82,
) -> str:
    """Clip 45-degree upward-right hatch segments (x + y = c) analytically to a polygon."""
    assert step >= 5.0 and sw >= 0.80, "KDP hatch density/stroke floor violated"
    cs = [x + y for x, y in poly]
    c_min, c_max = min(cs), max(cs)
    dc = step * math.sqrt(2.0)
    c = c_min + dc * 0.5
    n = len(poly)
    segs: list[str] = []
    while c < c_max:
        hits: list[tuple[float, float]] = []
        for i in range(n):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % n]
            f1 = x1 + y1 - c
            f2 = x2 + y2 - c
            if abs(f1) < 1e-9 and abs(f2) < 1e-9:
                continue
            if (f1 <= 0.0 and f2 > 0.0) or (f2 <= 0.0 and f1 > 0.0):
                u = -f1 / (f2 - f1)
                hits.append((x1 + u * (x2 - x1), y1 + u * (y2 - y1)))
        hits.sort()
        for k in range(0, len(hits) - 1, 2):
            (ax, ay), (bx, by) = hits[k], hits[k + 1]
            if math.hypot(bx - ax, by - ay) >= 1.5:
                segs.append(f"M{ax:.2f},{ay:.2f} L{bx:.2f},{by:.2f}")
        c += dc
    return path(" ".join(segs), stroke=stroke, sw=sw) if segs else ""


def circle_marker(
    cx: float,
    cy: float,
    r: float = 2.8,
    rim_sw: float = 0.88,
    fill: str = ACCENT,
    stroke: str = INK,
    halo: bool = False,
) -> str:
    out = ""
    if halo:
        out += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r + 1.5:.2f}" fill="{PAPER}" stroke="none" stroke-width="0"/>'
    out += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{rim_sw:.2f}"/>'
    return out


def square_marker(
    cx: float,
    cy: float,
    side: float = 5.2,
    rim_sw: float = 0.95,
    halo: bool = False,
) -> str:
    out = ""
    half = side / 2.0
    if halo:
        hs = half + 1.5
        out += rect(cx - hs, cy - hs, hs * 2.0, hs * 2.0, fill=PAPER, stroke="none", sw=0)
    out += rect(cx - half, cy - half, side, side, fill=PAPER, stroke=INK, sw=rim_sw)
    return out


def triangle_marker(
    cx: float,
    cy: float,
    r: float = 3.5,
    rim_sw: float = 1.00,
    stroke: str = GRAY_DARK,
    halo: bool = False,
) -> str:
    """Centered upward-pointing equilateral triangle marker."""
    def verts(rad: float) -> list[tuple[float, float]]:
        return [
            (cx, cy - rad),
            (cx + rad * math.sqrt(3.0) / 2.0, cy + rad * 0.62),
            (cx - rad * math.sqrt(3.0) / 2.0, cy + rad * 0.62),
        ]

    out = ""
    if halo:
        out += f'<path d="{polyline_d(verts(r + 1.7), close=True)}" fill="{PAPER}" stroke="none" stroke-width="0"/>'
    out += (
        f'<path d="{polyline_d(verts(r), close=True)}" fill="{PAPER}" '
        f'stroke="{stroke}" stroke-width="{rim_sw:.2f}" stroke-linejoin="miter"/>'
    )
    return out


def halo_text(
    x: float,
    y: float,
    s: str,
    size: float = 8.0,
    weight: str = "normal",
    fill: str = INK,
    anchor: str = "middle",
    pad_x: float = 2.4,
    pad_y_top: float = 6.2,
    pad_y_bot: float = 2.1,
    box_w: float | None = None,
) -> str:
    """Render opaque PAPER knockout strip behind text crossing gridlines or hatch."""
    est_w = box_w if box_w is not None else len(s) * size * (0.53 if weight == "bold" else 0.47)
    if anchor == "middle":
        rx = x - est_w / 2.0 - pad_x
    elif anchor == "end":
        rx = x - est_w - pad_x
    else:
        rx = x - pad_x
    bg = rect(rx, y - pad_y_top, est_w + 2.0 * pad_x, pad_y_top + pad_y_bot, fill=PAPER, stroke="none", sw=0, rx=1.0)
    return bg + text(x, y, s, size=size, weight=weight, fill=fill, anchor=anchor)


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 390.0                      # 5.42 in (<= 545.0 pt; fits 7 x 10 in page with caption)
    mx = 6.0
    right = W - mx                 # 361.2 pt
    body: list[str] = []

    # 1. Opaque PAPER backdrop for KDP print compliance
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # 2. Header block with inverted monochrome ILLUSTRATIVE badge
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

    # 3. Single-row horizontal legend pairing color, stroke weight, dash, and marker shape
    leg_y = 47.6
    lx1 = mx
    body.append(line(lx1, leg_y, lx1 + 21.0, leg_y, stroke=ACCENT, sw=1.90))
    body.append(circle_marker(lx1 + 10.5, leg_y, r=2.6, rim_sw=0.85))
    body.append(text(lx1 + 25.0, leg_y + 2.7, "Maintained generator (net)", size=8.0, fill=INK, anchor="start"))

    lx2 = 133.5
    body.append(line(lx2, leg_y, lx2 + 21.0, leg_y, stroke=GRAY_DARK, sw=1.35, dash="1.6,2.4"))
    body.append(triangle_marker(lx2 + 10.5, leg_y, r=3.2, rim_sw=0.95, stroke=GRAY_DARK))
    body.append(text(lx2 + 25.0, leg_y + 2.7, "Snapshot (-5%/yr drift)", size=8.0, fill=INK, anchor="start"))

    lx3 = 251.5
    d_leg3 = (
        f"M{lx3:.2f},{leg_y:.2f} L{lx3 + 4.8:.2f},{leg_y:.2f} "
        f"M{lx3 + 7.4:.2f},{leg_y:.2f} L{lx3 + 13.6:.2f},{leg_y:.2f} "
        f"M{lx3 + 16.2:.2f},{leg_y:.2f} L{lx3 + 21.0:.2f},{leg_y:.2f}"
    )
    body.append(path(d_leg3, stroke=INK, sw=1.40))
    body.append(square_marker(lx3 + 10.5, leg_y, side=4.8, rim_sw=0.92))
    body.append(text(lx3 + 25.0, leg_y + 2.7, "Snapshot (-30%/yr drift)", size=8.0, fill=INK, anchor="start"))

    # 4. Horizontal y-axis title and subtle right-aligned interpolation cue
    body.append(
        text(
            mx,
            66.8,
            "Utility index (illustrative units, year 0 = 100)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            right,
            66.8,
            "Annual checkpoints; linear crossovers",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # 5. Plot geometry (zero-based on both axes; exact 80.0 pt per year, 1.20 pt per unit)
    px0, px1 = 30.0, 270.0
    py_top, py_bot = 78.0, 258.0
    plot_w = px1 - px0             # 240.0 pt (80.0 pt / yr)
    plot_h = py_bot - py_top       # 180.0 pt (1.20 pt / index unit)

    def x_at(yr: float) -> float:
        return px0 + (yr / 3.0) * plot_w

    def y_at(val: float) -> float:
        return py_bot - ((val - Y_MIN) / (Y_MAX - Y_MIN)) * plot_h

    gen_pts = [(x_at(t), y_at(v)) for t, v in zip(YEARS, GEN_VALS)]
    low_pts = [(x_at(t), y_at(v)) for t, v in zip(YEARS, LOW_VALS)]
    high_pts = [(x_at(t), y_at(v)) for t, v in zip(YEARS, HIGH_VALS)]
    cx_hi, cy_hi = x_at(CROSS_HIGH_T), y_at(CROSS_HIGH_Y)  # (65.56, 154.00)
    cx_lo, cy_lo = x_at(CROSS_LOW_T), y_at(CROSS_LOW_Y)    # (110.00, 144.00)

    # 6. Background B&W-safe region encodings (drawn before gridlines and curves)
    # 6a. Initial setup-lag triangle where generator lies below both frozen snapshots
    lag_poly = [
        (x_at(0.0), y_at(BASE_INDEX)),
        (cx_hi, cy_hi),
        (x_at(0.0), y_at(GEN_VALS[0])),
    ]
    body.append(f'<path d="{polyline_d(lag_poly, close=True)}" fill="{SHADE}" stroke="none" stroke-width="0"/>')

    # 6b. Post-Year-1 net-lead wedge between generator and low-drift snapshot (tint + 45-deg hatch)
    lead_poly = [
        gen_pts[1],
        gen_pts[2],
        gen_pts[3],
        low_pts[3],
        low_pts[2],
    ]
    body.append(f'<path d="{polyline_d(lead_poly, close=True)}" fill="{TINT}" stroke="none" stroke-width="0"/>')
    body.append(polygon_diag_hatch(lead_poly, step=6.0, stroke=GRAY_LIGHT, sw=0.82))

    # 7. Horizontal light-gray gridlines (>= 0.82 pt for KDP print floor) and y-axis labels
    for tick in Y_TICKS:
        yy = y_at(tick)
        if tick > 0:
            body.append(line(px0, yy, px1, yy, stroke=GRAY_LIGHT, sw=0.82))
        body.append(line(px0 - 3.6, yy, px0, yy, stroke=INK, sw=0.88))
        body.append(text(px0 - 6.0, yy + 2.7, str(tick), size=8.0, fill=INK, anchor="end"))

    # 8. Vertical dashed drop-lines descending from the two linear crossovers
    body.append(line(cx_hi, cy_hi + 4.8, cx_hi, py_bot, stroke=INK, sw=0.82, dash="2.8,2.4"))
    body.append(line(cx_lo, cy_lo + 5.2, cx_lo, py_bot, stroke=GRAY_DARK, sw=0.82, dash="2.8,2.4"))

    # 9. Framed upper-bay crossover callout cards and downward leader arrows
    # (Leaders stop 0.7 pt clear of box edge and 1.4 pt before ring so markerWidth=7 tips clear by 0.7 pt.)
    card_y, card_h = 81.6, 22.8

    # High-drift crossover card (straddles x = 65.56)
    c1_x, c1_w = 34.0, 91.0
    body.append(rect(c1_x, card_y, c1_w, card_h, fill=PAPER, stroke=INK, sw=0.84, rx=0))
    body.append(rect(c1_x, card_y, 2.8, card_h, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            c1_x + 2.8 + (c1_w - 2.8) / 2.0,
            card_y + 9.4,
            "Crossover (high drift)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            c1_x + 2.8 + (c1_w - 2.8) / 2.0,
            card_y + 19.0,
            "0.44 yr (index 86.7)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    # Straight vertical leader at cx_hi = 65.56 (length 41.3 pt; bare shaft ~34.3 pt >= 12 pt)
    body.append(line(cx_hi, card_y + card_h + 0.7, cx_hi, cy_hi - 5.7, stroke=INK, sw=0.85, marker="arrow"))

    # Low-drift crossover card
    c2_x, c2_w = 133.5, 88.5
    body.append(rect(c2_x, card_y, c2_w, card_h, fill=PAPER, stroke=ACCENT, sw=0.88, rx=0))
    body.append(rect(c2_x, card_y, 2.8, card_h, fill=ACCENT, stroke="none", sw=0))
    body.append(
        text(
            c2_x + 2.8 + (c2_w - 2.8) / 2.0,
            card_y + 9.4,
            "Crossover (low drift)",
            size=8.0,
            weight="bold",
            fill=ACCENT,
            anchor="middle",
        )
    )
    body.append(
        text(
            c2_x + 2.8 + (c2_w - 2.8) / 2.0,
            card_y + 19.0,
            "Year 1 (index 95.0)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    # Angled leader from bottom-left of low-drift card toward (110.0, 144.0) (length 42.1 pt; bare shaft ~35.1 pt)
    ax0, ay0 = 142.0, card_y + card_h + 0.7
    dx, dy = cx_lo - ax0, cy_lo - ay0
    dist = math.hypot(dx, dy)
    stop_r = 6.3  # ring outer radius 5.15 pt + 0.45 pt gap + 0.70 pt arrowhead refX overshoot
    ax1, ay1 = cx_lo - dx * (stop_r / dist), cy_lo - dy * (stop_r / dist)
    body.append(line(ax0, ay0, ax1, ay1, stroke=ACCENT, sw=0.85, marker="arrow-accent"))

    # 10. Cartesian axes (left and bottom spines) and x-axis ticks
    body.append(line(px0, py_top, px0, py_bot, stroke=INK, sw=0.95))
    body.append(line(px0, py_bot, px1, py_bot, stroke=INK, sw=0.95))
    for yr in YEARS:
        xx = x_at(yr)
        is_cross = yr == 1
        body.append(line(xx, py_bot, xx, py_bot + 3.8, stroke=INK, sw=0.95 if is_cross else 0.88))
        body.append(
            text(
                xx,
                py_bot + 13.8,
                f"Year {yr}",
                size=8.0,
                weight="bold" if is_cross else "normal",
                fill=INK,
                anchor="middle",
            )
        )
    # Extra x-axis crossover tick at 0.44 yr
    body.append(line(cx_hi, py_bot, cx_hi, py_bot + 4.4, stroke=INK, sw=0.95))
    body.append(text(cx_hi, py_bot + 13.8, "0.44 yr", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text((px0 + px1) / 2.0, py_bot + 26.2, "Elapsed time (years)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # 11. Three B&W-distinct piecewise-linear series (with subtle PAPER knockout halos)
    # High-drift frozen snapshot (-30%/yr): dashed black
    body.append(path(polyline_d(high_pts), stroke=PAPER, sw=3.20))
    body.append(path(polyline_d(high_pts), stroke=INK, sw=1.40, dash="5.4,2.8"))

    # Low-drift frozen snapshot (-5%/yr): dotted dark gray
    body.append(path(polyline_d(low_pts), stroke=PAPER, sw=3.10))
    body.append(path(polyline_d(low_pts), stroke=GRAY_DARK, sw=1.35, dash="1.6,2.4"))

    # Maintained generator (net): solid accent (heaviest weight)
    body.append(path(polyline_d(gen_pts), stroke=PAPER, sw=3.70))
    body.append(path(polyline_d(gen_pts), stroke=ACCENT, sw=1.90))

    # 12. Checkpoint markers and double-ring crossover highlights
    # Year 0 shared snapshot origin (100.0): slightly wider open triangle beneath open square
    body.append(triangle_marker(low_pts[0][0], low_pts[0][1] - 0.3, r=5.1, rim_sw=0.98, stroke=GRAY_DARK, halo=True))
    body.append(square_marker(high_pts[0][0], high_pts[0][1], side=4.9, rim_sw=0.95))

    # Year 0 maintained generator origin (80.0)
    body.append(circle_marker(gen_pts[0][0], gen_pts[0][1], r=2.9, rim_sw=0.88, halo=True))

    # Years 1 to 3 markers for high-drift snapshot
    for pt in high_pts[1:]:
        body.append(square_marker(pt[0], pt[1], side=5.2, rim_sw=0.95, halo=True))

    # Years 2 and 3 markers for low-drift snapshot (Year 1 carries the low-drift crossover ring)
    for pt in low_pts[2:]:
        body.append(triangle_marker(pt[0], pt[1], r=3.6, rim_sw=1.00, stroke=GRAY_DARK, halo=True))

    # Years 2 and 3 markers for maintained generator
    for pt in gen_pts[2:]:
        body.append(circle_marker(pt[0], pt[1], r=2.9, rim_sw=0.88, halo=True))

    # Interpolated high-drift crossover marker at (0.44 yr, 86.7): open bullseye ring + ink core
    body.append(f'<circle cx="{cx_hi:.2f}" cy="{cy_hi:.2f}" r="5.30" fill="{PAPER}" stroke="none" stroke-width="0"/>')
    body.append(f'<circle cx="{cx_hi:.2f}" cy="{cy_hi:.2f}" r="3.95" fill="{PAPER}" stroke="{INK}" stroke-width="1.15"/>')
    body.append(f'<circle cx="{cx_hi:.2f}" cy="{cy_hi:.2f}" r="1.45" fill="{INK}" stroke="none" stroke-width="0"/>')

    # Low-drift crossover marker at (Year 1, 95.0): outer accent ring around generator filled circle
    body.append(f'<circle cx="{cx_lo:.2f}" cy="{cy_lo:.2f}" r="5.90" fill="{PAPER}" stroke="none" stroke-width="0"/>')
    body.append(f'<circle cx="{cx_lo:.2f}" cy="{cy_lo:.2f}" r="4.65" fill="{PAPER}" stroke="{ACCENT}" stroke-width="1.05"/>')
    body.append(circle_marker(cx_lo, cy_lo, r=2.75, rim_sw=0.85, fill=ACCENT, stroke=INK))

    # 13. Setup-penalty left note arrow at Year 0 (sits cleanly below y=50 grid and left of Year 1 drop-line)
    note_x = 34.2
    note_y1 = 207.2
    note_y2 = 216.9
    body.append(rect(note_x - 1.8, note_y1 - 6.9, 74.6, 19.3, fill=PAPER, stroke="none", sw=0, rx=1.0))
    body.append(text(note_x, note_y1, "Setup penalty (-20)", size=8.0, fill=INK, anchor="start"))
    body.append(text(note_x, note_y2, "starts generator lower", size=8.0, fill=GRAY_DARK, anchor="start"))
    # Straight arrow up-left from note top to (30.0, 162.0) (length 31.8 pt; bare shaft ~24.8 pt >= 12 pt)
    sx0, sy0 = 40.0, note_y1 - 7.8
    sdx, sdy = gen_pts[0][0] - sx0, gen_pts[0][1] - sy0
    sdist = math.hypot(sdx, sdy)
    sstop = 5.9  # marker radius 2.9 + rim 0.44 + gap 1.86 + 0.70 refX overshoot
    sx1, sy1 = gen_pts[0][0] - sdx * (sstop / sdist), gen_pts[0][1] - sdy * (sstop / sdist)
    body.append(line(sx0, sy0, sx1, sy1, stroke=INK, sw=0.85, marker="arrow"))

    # 14. Concise white-haloed interior checkpoint values and Year 3 wedge lead tag
    body.append(halo_text(gen_pts[2][0], gen_pts[2][1] - 7.6, fmt1(GEN_VALS[2]), size=8.0, weight="bold", fill=ACCENT, box_w=19.5))
    body.append(halo_text(low_pts[2][0], low_pts[2][1] + 11.4, fmt1(LOW_VALS[2]), size=8.0, fill=GRAY_DARK, box_w=15.5))
    body.append(halo_text(high_pts[1][0], high_pts[1][1] + 12.2, fmt1(HIGH_VALS[1]), size=8.0, fill=INK, box_w=15.5))
    body.append(halo_text(high_pts[2][0], high_pts[2][1] + 12.0, fmt1(HIGH_VALS[2]), size=8.0, fill=INK, box_w=15.5))
    body.append(
        halo_text(
            x_at(2.60),
            (y_at(GEN_VALS[2] + 0.60 * (GEN_VALS[3] - GEN_VALS[2])) + y_at(LOW_VALS[2] + 0.60 * (LOW_VALS[3] - LOW_VALS[2]))) / 2.0 + 2.6,
            f"+{fmt1(GEN_VALS[3] - LOW_VALS[3])} lead",
            size=8.0,
            weight="bold",
            fill=INK,
            pad_x=2.2,
            pad_y_top=5.9,
            pad_y_bot=1.9,
            box_w=34.0,
        )
    )

    # 15. Direct right-end labels aligned beside each Year 3 marker
    lbl_x = px1 + 7.2
    end_specs = [
        (gen_pts[3][1], "Maintained generator", f"(net): {fmt1(GEN_VALS[3])}", ACCENT),
        (low_pts[3][1], "Frozen snapshot", f"(-5%/yr drift): {fmt1(LOW_VALS[3])}", GRAY_DARK),
        (high_pts[3][1], "Frozen snapshot", f"(-30%/yr drift): {fmt1(HIGH_VALS[3])}", INK),
    ]
    for cy_end, line1, line2, title_col in end_specs:
        body.append(text(lbl_x, cy_end - 1.6, line1, size=8.0, weight="bold", fill=title_col, anchor="start"))
        body.append(text(lbl_x, cy_end + 8.0, line2, size=8.0, fill=INK if title_col == INK else GRAY_DARK, anchor="start"))

    # 16. Compact annual readout table matching Run the Numbers in Section 20.12
    tbl_top = 294.5
    hdr_h = 16.0
    row_h = 15.2
    tbl_h = hdr_h + 3.0 * row_h    # 61.6 pt (ends at 356.1 pt)
    tbl_w = right - mx             # 355.2 pt
    col_widths = (150.2, 29.0, 29.0, 29.0, 30.0, 44.0, 44.0)
    col_xs = [mx]
    for cw in col_widths:
        col_xs.append(col_xs[-1] + cw)

    # Shaded Y1-3 sum column backdrop (rows 1..3), header band, and Year 1 tie highlight
    body.append(rect(mx, tbl_top, tbl_w, hdr_h, fill=SHADE, stroke="none", sw=0))
    body.append(rect(col_xs[5], tbl_top + hdr_h, col_widths[5], 3.0 * row_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(col_xs[2], tbl_top + hdr_h, col_widths[2], 2.0 * row_h, fill=SHADE, stroke="none", sw=0))

    # Outer table border and horizontal/vertical separators (all >= 0.82 pt)
    body.append(rect(mx, tbl_top, tbl_w, tbl_h, fill="none", stroke=INK, sw=0.88))
    body.append(line(mx, tbl_top + hdr_h, right, tbl_top + hdr_h, stroke=INK, sw=0.85))
    for r_i in (1, 2):
        ry = tbl_top + hdr_h + r_i * row_h
        body.append(line(mx, ry, right, ry, stroke=GRAY_LIGHT, sw=0.82))
    # Subtle structural vertical dividers framing the summary columns
    body.append(line(col_xs[1], tbl_top, col_xs[1], tbl_top + tbl_h, stroke=GRAY_LIGHT, sw=0.82))
    body.append(line(col_xs[5], tbl_top, col_xs[5], tbl_top + tbl_h, stroke=INK, sw=0.82))
    # Framed highlight snapped to grid around the Year 1 low-drift crossover tie (95.0 vs. 95.0)
    body.append(rect(col_xs[2], tbl_top + hdr_h, col_widths[2], 2.0 * row_h, fill="none", stroke=INK, sw=0.95))

    headers = ("Series", "Y0", "Y1", "Y2", "Y3", "Y1-3 sum", "Crossover")
    hy = tbl_top + 10.8
    body.append(text(col_xs[0] + 4.5, hy, headers[0], size=8.0, weight="bold", fill=INK, anchor="start"))
    for i in range(1, len(headers)):
        cx_col = col_xs[i] + col_widths[i] / 2.0
        body.append(text(cx_col, hy, headers[i], size=8.0, weight="bold", fill=INK, anchor="middle"))

    rows = (
        ("gen", "Maintained generator (net)", GEN_VALS, sum(GEN_VALS[1:]), "ref."),
        ("low", "Snapshot (-5%/yr drift)", LOW_VALS, sum(LOW_VALS[1:]), "1.00 yr"),
        ("high", "Snapshot (-30%/yr drift)", HIGH_VALS, sum(HIGH_VALS[1:]), "0.44 yr"),
    )
    for r_idx, (kind, name, vals, sum13, cross_lbl) in enumerate(rows):
        ry_top = tbl_top + hdr_h + r_idx * row_h
        ry_mid = ry_top + row_h / 2.0
        ry_txt = ry_top + 10.4
        sx = col_xs[0] + 4.5
        if kind == "gen":
            body.append(line(sx, ry_mid, sx + 16.4, ry_mid, stroke=ACCENT, sw=1.75))
            body.append(circle_marker(sx + 8.2, ry_mid, r=2.2, rim_sw=0.82))
        elif kind == "low":
            d_dot = (
                f"M{sx:.2f},{ry_mid:.2f} L{sx + 1.5:.2f},{ry_mid:.2f} "
                f"M{sx + 3.4:.2f},{ry_mid:.2f} L{sx + 4.9:.2f},{ry_mid:.2f} "
                f"M{sx + 11.5:.2f},{ry_mid:.2f} L{sx + 13.0:.2f},{ry_mid:.2f} "
                f"M{sx + 14.9:.2f},{ry_mid:.2f} L{sx + 16.4:.2f},{ry_mid:.2f}"
            )
            body.append(path(d_dot, stroke=GRAY_DARK, sw=1.35))
            body.append(triangle_marker(sx + 8.2, ry_mid, r=2.7, rim_sw=0.88, stroke=GRAY_DARK))
        else:
            d_sw = f"M{sx:.2f},{ry_mid:.2f} L{sx + 5.0:.2f},{ry_mid:.2f} M{sx + 11.4:.2f},{ry_mid:.2f} L{sx + 16.4:.2f},{ry_mid:.2f}"
            body.append(path(d_sw, stroke=INK, sw=1.35))
            body.append(square_marker(sx + 8.2, ry_mid, side=4.3, rim_sw=0.88))

        body.append(text(sx + 20.6, ry_txt, name, size=8.0, fill=INK, anchor="start"))
        for y_idx, val in enumerate(vals):
            cx_col = col_xs[1 + y_idx] + col_widths[1 + y_idx] / 2.0
            is_tie = y_idx == 1 and kind in ("gen", "low")
            is_y3_gen = y_idx == 3 and kind == "gen"
            weight = "bold" if (is_tie or is_y3_gen) else "normal"
            col = ACCENT if (kind == "gen" and (is_tie or is_y3_gen)) else INK
            body.append(text(cx_col, ry_txt, fmt1(val), size=8.0, weight=weight, fill=col, anchor="middle"))

        sum_cx = col_xs[5] + col_widths[5] / 2.0
        body.append(
            text(
                sum_cx,
                ry_txt,
                fmt1(sum13),
                size=8.0,
                weight="bold" if kind == "gen" else "normal",
                fill=ACCENT if kind == "gen" else INK,
                anchor="middle",
            )
        )
        cr_cx = col_xs[6] + col_widths[6] / 2.0
        body.append(
            text(
                cr_cx,
                ry_txt,
                cross_lbl,
                size=8.0,
                weight="bold" if kind in ("low", "high") else "normal",
                fill=GRAY_DARK if kind == "gen" else INK,
                anchor="middle",
            )
        )

    # 17. Two-line plain-text footer (zero ledger IDs, zero em dashes)
    foot_y = tbl_top + tbl_h + 12.2  # 368.3 pt
    body.append(
        text(
            mx,
            foot_y,
            "Illustrative projection (+10%/yr gross, -15/yr upkeep, -20 setup); not a measurement or market valuation.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            foot_y + 10.6,
            "Exact low drift: 90.25 (Y2), 85.74 (Y3). At 0% drift and 0% gain: 85.0 vs. 100.0. Boxed Y1 cells tie.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    # Verify exact illustrative projection arithmetic before emitting artifacts
    assert [fmt1(v) for v in GEN_VALS] == ["80.0", "95.0", "106.0", "118.1"]
    assert [fmt1(v) for v in LOW_VALS] == ["100.0", "95.0", "90.3", "85.7"]
    assert [fmt1(v) for v in HIGH_VALS] == ["100.0", "70.0", "49.0", "34.3"]
    assert math.isclose(LOW_VALS[2], 90.25, abs_tol=1e-12)
    assert math.isclose(LOW_VALS[3], 85.7375, abs_tol=1e-12)
    assert fmt1(sum(GEN_VALS[1:])) == "319.1"
    assert fmt1(sum(LOW_VALS[1:])) == "271.0"
    assert fmt1(sum(HIGH_VALS[1:])) == "153.3"
    assert math.isclose(CROSS_HIGH_T, 4.0 / 9.0, abs_tol=1e-12)
    assert math.isclose(CROSS_HIGH_Y, 260.0 / 3.0, abs_tol=1e-12)
    assert math.isclose(CROSS_LOW_T, 1.0, abs_tol=1e-12)
    assert math.isclose(CROSS_LOW_Y, 95.0, abs_tol=1e-12)
    assert fmt1(GEN_VALS[3] - LOW_VALS[3]) == "32.4"
    assert fmt1(GEN_VALS[3] - HIGH_VALS[3]) == "83.8"

    dest = FIGURES / "ch20" / "fig-20-1-snapshot-vs-generator"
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
    print(f"ch20_snapshot_vs_gen: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
