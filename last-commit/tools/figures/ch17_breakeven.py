#!/usr/bin/env python3
"""Draw Figure 17-5: Illustrative cumulative cost of amortized training versus run-time search.

Chapter 17 deterministic illustrative chart (Section 17.8.2 High volume, narrow
families, placed ahead of Run the Numbers), authored strictly via
tools/figures/theme.py in pure vector SVG coordinates (no matplotlib, no raster
images, zero em dashes, every non-zero stroke >= 0.82 pt, every text element
>= 8.0 pt in Linux Biolinum O):

- Illustrative arithmetic model (n = none; not measured pricing or fleet data):
    * Fixed upfront training cost (incl. failed runs, eval): C_train = 1,000 units
    * Run-time search loop marginal cost: c_loop = 1.2 units per task
    * Single-shot inference marginal cost: c_shot = 0.2 units per task
    * Equal gate quality assumed; per-task savings = c_loop - c_shot = 1.0 unit
    * Break-even volume: N* = C_train / (c_loop - c_shot) = 1,000 / 1.0 = 1,000
      tasks at cumulative cost 1,200 units
- Plotted series across N = 0 to 2,000 tasks solved in one family (ticks every 500):
    * Run-time loop: C_loop(N) = 1.2 * N -> (0, 600, 1,200, 1,800, 2,400)
    * Single shot: C_shot(N) = 1,000 + 0.2 * N -> (1,000, 1,100, 1,200, 1,300, 1,400)
    * Retrain branch after distribution shift (+400 units at N = 1,500): steps
      vertically from 1,300 to 1,700 at N = 1,500, then follows slope c_shot = 0.2
      to 1,800 at N = 2,000 (an earlier +400 retrain, 1,400 fixed total, shifts
      break-even N* from 1,000 to 1,400 tasks at cost 1,680)
- Both axes start strictly at zero (x: 0 to 2,000; y: 0 to 2,500 by 500).
- Redundant monochrome-safe encodings ensure full legibility in KDP black-ink
  print as well as digital editions: dashed black line with hollow white circles
  (run-time loop), solid accent line with filled dark-rimmed squares (single
  shot), dotted dark-gray step branch with filled dark-rimmed upward triangles
  (retrain after shift), enlarged filled black diamond at break-even (1,000, 1,200),
  diagonally hatched shaded header plus tinted body left of N* versus crisp white
  right of N*, direct end labels, and a framed break-even column in the table.

    python3 tools/figures/ch17_breakeven.py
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

# 10% tonal fill for reliable monochrome visibility on KDP paperback stock
SHADE = "#E6E6E2"

FIG_ID = "fig-17-5"
TITLE = "Illustrative cumulative cost of amortized training versus run-time search"
DISPLAY_TITLE = "Cumulative cost: amortized training vs. run-time search"
SUBTITLE = "Single stable task family  \u00b7  Illustrative units; n = none (model)"
CAPTION = (
    "Figure 17-5. Illustrative cumulative cost curves comparing per-task run-time "
    "search against upfront training amortized across one stable task family, "
    "including a step for retraining after distribution shift."
)
ALT = (
    "An illustrative cumulative-cost line chart with both axes starting at zero "
    "and an inverted header badge reading ILLUSTRATIVE alongside a note stating "
    "illustrative units and n equals none, model only. The horizontal axis shows "
    "tasks solved in one family N from 0 to 2,000 in steps of 500, with 1,000 "
    "bolded. The vertical axis shows cumulative cost in illustrative units from "
    "0 to 2,500 in steps of 500 over dotted light-gray horizontal gridlines. "
    "A vertical dotted divider at N equals 1,000 splits the plot into two "
    "regimes: a shaded left zone beneath a diagonally hatched header labeled "
    "Loop cheaper for N below 1,000, and a white right zone beneath a white "
    "header labeled Single shot cheaper at equal quality. An inset box in the "
    "upper left shows the break-even equation N star equals C_train divided by "
    "c_loop minus c_shot, with parameters C_train equals 1,000 units, c_loop "
    "equals 1.2 per task, and c_shot equals 0.2 per task. A dashed black line "
    "with hollow white circle markers representing the run-time loop starts at "
    "the origin and rises linearly through 600 at 500, 1,200 at 1,000, and "
    "1,800 at 1,500 to end at 2,400 at N equals 2,000, labeled Run-time loop "
    "with slope c_loop. A solid teal accent line with filled dark-rimmed square "
    "markers representing the single shot starts at 1,000, annotated along the "
    "vertical axis with a bracket labeled Fixed C_train 1,000 units, and rises "
    "gently through 1,100 at 500, 1,200 at 1,000, and 1,300 at 1,500 to end at "
    "1,400 at N equals 2,000, labeled Single shot with slope c_shot. The two "
    "lines intersect at a large filled black diamond at N equals 1,000 and cost "
    "1,200, tied by an arrow to a framed callout reading Break-even N star "
    "equals 1,000 and Cost 1,200 units, with a dashed vertical drop-line to "
    "1,000 on the horizontal axis. At N equals 1,500, a dotted dark-gray branch "
    "with filled upward triangle markers steps vertically upward by 400 units "
    "from 1,300 to 1,700, labeled plus 400 step at shift, then climbs parallel "
    "to the single-shot line to end at 1,800 at N equals 2,000, labeled If "
    "retrained after shift. Below the chart, a compact readout table lists fixed "
    "cost and exact illustrative cumulative units at 0, 500, 1,000, 1,500, and "
    "2,000 tasks for all three series, shading and framing the matching 1,200 "
    "entries at N equals 1,000. Footer notes state that values are illustrative "
    "units matching Run the Numbers, advise including failed training runs and "
    "evaluator compute in C_train under equal gate quality, and note that an "
    "earlier 400-unit retrain totaling 1,400 fixed raises N star to 1,400."
)

SPEC = """# Figure 17-5: {title}

- **Figure ID:** {fig_id} (Figure 17-5)
- **Title:** {title}
- **Kind:** Pure-vector two-series cumulative-cost line chart with retraining-shift step branch, regime split header, break-even callout, model-equation inset, and plotted-value readout table (deterministic illustrative arithmetic)
- **Section:** 17.8 When the Single Shot Wins (after 17.8.2 High volume, narrow families, before Run the Numbers)
- **Purpose:** Visualize `N* = C_train / (c_loop - c_shot)` under amortized upfront training versus per-task run-time search, and show how a distribution shift requiring retraining adds fixed cost and raises cumulative outlay (or shifts break-even upward if incurred before payback).
- **Data:** `illustrative` (deterministic arithmetic only, `n = none`, model paired with Run the Numbers in Section 17.8; no repository records, measured vendor pricing, training runs, or fleet data). Parameters: `C_train = 1,000` illustrative units (fixed upfront training cost, including failed runs and evaluator compute); `c_loop = 1.2` units/task (run-time search loop slope); `c_shot = 0.2` units/task (single-shot inference slope); per-task margin `c_loop - c_shot = 1.0` unit/task under equal gate quality. Formulas for `N` tasks solved in one family: run-time loop `C_loop(N) = 1.2 * N` yielding `(0, 600, 1,200, 1,800, 2,400)` at `N = (0, 500, 1,000, 1,500, 2,000)`; single shot `C_shot(N) = 1,000 + 0.2 * N` yielding `(1,000, 1,100, 1,200, 1,300, 1,400)`; break-even `N* = 1,000 / (1.2 - 0.2) = 1,000` tasks at cumulative cost `1,200` units; retraining-shift branch adds `+400` illustrative units at `N = 1,500` (jumping from `1,300` to `1,700`, then `1,400 + 0.2 * N` reaching `1,800` at `N = 2,000`). If the `+400` retraining outlay occurs prior to payback (total fixed `1,400`), break-even shifts to `N* = 1,400` tasks at cumulative cost `1,680` units.
- **Elements:** Opaque white `367.2 x 473.0 pt` backdrop; header with bold display title, subtitle stating single stable task family and `Illustrative units; n = none (model)`, inverted black `ILLUSTRATIVE` rounded badge at top right, and `0.90 pt` solid ink divider rule; single-row horizontal legend pairing color, stroke width, dash rhythm, and marker shape for `Run-time loop (1.2 N)` (dashed black `1.45 pt`, hollow white circle), `Single shot (1,000 + 0.2 N)` (solid accent `1.85 pt`, filled dark-rimmed accent square), and `If retrained (+400)` (dotted dark gray `1.25 pt`, filled dark-rimmed dark-gray upward triangle); bold horizontal y-axis label `Cumulative cost (illustrative units)`; two-part regime header bar sitting directly above the plot split at `N = 1,000` with `#E6E6E2` fill plus pure-vector 45-degree diagonal hatching (`step = 6.0 pt`, `sw = 0.82 pt`) and white knockout badge `Loop cheaper / N < 1,000` on the left versus plain white `Single shot cheaper / (equal quality)` on the right, and italic `At N = 2,000` column cue above direct end labels; Cartesian plot frame starting strictly at `(0, 0)` spanning `N = 0` to `2,000` (ticks every `500`, bold emphasized tick at `1,000`) and cumulative cost `0` to `2,500` (ticks every `500`, horizontal dotted `#C9C9C6` gridlines at `0.82 pt`); tinted `#F1F1EE` left zone body (`0 <= N < 1,000`) versus white right zone body (`N > 1,000`); vertical dotted regime line (`0.85 pt`) above the crossing and dashed ink break-even drop-line (`1.05 pt`) below it to `N = 1,000`, plus subtle dotted vertical guide (`0.82 pt`) linking the shift step to `N = 1,500`; framed upper-left `Break-even model` inset box (`0.85 pt` ink border, `#E6E6E2` shaded header) containing stacked fraction `N* = C_train / (c_loop - c_shot)`, parameter rows (`C_train = 1,000 units`, `c_loop = 1.2 / task`, `c_shot = 0.2 / task`), and italic `n = none (model only)`; accent vertical bracket beside `N = 0` spanning `0` to `1,000` with horizontal tint-knockout label `Fixed C_train / 1,000 units`; three vector data paths rendered over zone-matched knockout halos with distinct markers at every plotted multiple of `500`; enlarged white-haloed filled ink diamond at break-even `(1,000, 1,200)` joined by a crisp arrow (visible bare shaft `> 20 pt`, stopping clear of both box and diamond rim) to framed callout `Break-even N* = 1,000 / Cost: 1,200 units`; white-haloed `+400 step / at shift` note between the retrained and baseline single-shot branches past `N = 1,500`; right-margin direct end labels showing series name, terminal value at `N = 2,000`, and slope symbol; bold x-axis title `Tasks solved in one family (N)`; compact readout table listing fixed cost and exact illustrative cumulative cost at `0, 500, 1,000, 1,500, 2,000` for all three series with shaded (`#E6E6E2`) and ink-framed (`1.05 pt`) highlight enclosure around the matching `1,200` cells at `N = 1,000`; three-line footer disclosing illustrative status, instructing readers to include failed runs and evaluator compute in `C_train` under equal gate quality, and clarifying the `+400` post-step value plus the `N* = 1,400` break-even shift if incurred earlier.
- **The one thing to see:** Amortized training beats run-time search only after task volume passes `N*` inside a stable family where single-shot quality meets the gate.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch17_breakeven.py`. Do not redraw or relabel; change the generator.
"""

# Illustrative arithmetic parameters (arbitrary cumulative cost units)
C_TRAIN = 1000.0
C_LOOP = 1.2
C_SHOT = 0.2
RETRAIN_STEP = 400.0
SHIFT_N = 1500
BREAKEVEN_N = C_TRAIN / (C_LOOP - C_SHOT)                   # 1,000 tasks
BREAKEVEN_COST = C_LOOP * BREAKEVEN_N                       # 1,200 units
BREAKEVEN_EARLY_RETRAIN = (C_TRAIN + RETRAIN_STEP) / (C_LOOP - C_SHOT)  # 1,400 tasks

X_MAX = 2000.0
Y_MAX = 2500.0
X_TICKS = (0, 500, 1000, 1500, 2000)
Y_TICKS = (0, 500, 1000, 1500, 2000, 2500)

# Import-time text hygiene guardrails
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


def cost_loop(n: float) -> float:
    return C_LOOP * n


def cost_shot(n: float) -> float:
    return C_TRAIN + C_SHOT * n


def cost_retrain(n: float) -> float:
    return C_TRAIN + RETRAIN_STEP + C_SHOT * n


def diag_hatch(
    x0: float,
    y0: float,
    w: float,
    h: float,
    step: float = 6.0,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.82,
) -> str:
    """Clip 45-degree upward-right hatch segments (x + y = c) strictly inside [x0, x0+w] x [y0, y0+h]."""
    assert step >= 5.0 and sw >= 0.80, "KDP hatch density/stroke floor"
    x1, y1 = x0 + w, y0 + h
    dc = step * math.sqrt(2.0)
    c = x0 + y0 + dc * 0.5
    segs: list[str] = []
    while c < x1 + y1:
        pts: list[tuple[float, float]] = []
        for x_side in (x0, x1):
            y_val = c - x_side
            if y0 <= y_val <= y1:
                pts.append((x_side, y_val))
        for y_side in (y0, y1):
            x_val = c - y_side
            if x0 <= x_val <= x1:
                pts.append((x_val, y_side))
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


def hollow_circle(cx: float, cy: float, r: float = 2.55, rim_sw: float = 0.95) -> str:
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="{rim_sw:.2f}"/>'


def filled_square(cx: float, cy: float, side: float = 4.8, rim_sw: float = 0.85) -> str:
    half = side / 2.0
    return rect(cx - half, cy - half, side, side, fill=ACCENT, stroke=INK, sw=rim_sw)


def filled_triangle_up(cx: float, cy: float, top: float = 3.1, bot: float = 2.2, half_w: float = 3.0,
                       rim_sw: float = 0.82) -> str:
    d = f"M{cx:.2f},{cy - top:.2f} L{cx + half_w:.2f},{cy + bot:.2f} L{cx - half_w:.2f},{cy + bot:.2f} Z"
    return f'<path d="{d}" fill="{GRAY_DARK}" stroke="{INK}" stroke-width="{rim_sw:.2f}" stroke-linejoin="round"/>'


def filled_diamond(cx: float, cy: float, rad: float = 5.0, halo_rad: float = 6.9) -> str:
    hd = (
        f"M{cx:.2f},{cy - halo_rad:.2f} L{cx + halo_rad:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + halo_rad:.2f} L{cx - halo_rad:.2f},{cy:.2f} Z"
    )
    dd = (
        f"M{cx:.2f},{cy - rad:.2f} L{cx + rad:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + rad:.2f} L{cx - rad:.2f},{cy:.2f} Z"
    )
    return (
        f'<path d="{hd}" fill="{PAPER}" stroke="none" stroke-width="0"/>'
        f'<path d="{dd}" fill="{INK}" stroke="none" stroke-width="0"/>'
    )


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 473.0                      # 6.57 in (<= 545.0 pt; leaves ample room for caption)
    mx = 6.0
    right = W - mx                 # 361.2 pt
    inner_w = right - mx           # 355.2 pt
    body: list[str] = []

    # Opaque paper backdrop for KDP print compliance
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # Header block with inverted monochrome ILLUSTRATIVE badge
    body.append(text(mx, 15.8, DISPLAY_TITLE, size=9.5, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 70.0, 14.0
    badge_x, badge_y = right - badge_w, 5.8
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke="none", sw=0, rx=1.8))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 9.8,
            "ILLUSTRATIVE",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(text(mx, 27.6, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 34.4, right, 34.4, stroke=INK, sw=0.90))

    # Single-row horizontal legend pairing color, stroke width, dash rhythm, and marker shape
    leg_y = 47.4

    lx1 = mx
    d_leg1 = (
        f"M{lx1:.2f},{leg_y:.2f} L{lx1 + 5.2:.2f},{leg_y:.2f} "
        f"M{lx1 + 14.8:.2f},{leg_y:.2f} L{lx1 + 20.0:.2f},{leg_y:.2f}"
    )
    body.append(path(d_leg1, stroke=INK, sw=1.45))
    body.append(hollow_circle(lx1 + 10.0, leg_y, r=2.55, rim_sw=0.95))
    body.append(text(lx1 + 23.8, leg_y + 2.7, "Run-time loop (1.2 N)", size=8.0, fill=INK, anchor="start"))

    lx2 = 123.0
    body.append(line(lx2, leg_y, lx2 + 20.0, leg_y, stroke=ACCENT, sw=1.85))
    body.append(filled_square(lx2 + 10.0, leg_y, side=4.7, rim_sw=0.85))
    body.append(text(lx2 + 23.8, leg_y + 2.7, "Single shot (1,000 + 0.2 N)", size=8.0, fill=INK, anchor="start"))

    lx3 = 260.0
    d_leg3 = (
        f"M{lx3:.2f},{leg_y:.2f} L{lx3 + 1.5:.2f},{leg_y:.2f} "
        f"M{lx3 + 3.6:.2f},{leg_y:.2f} L{lx3 + 5.1:.2f},{leg_y:.2f} "
        f"M{lx3 + 14.9:.2f},{leg_y:.2f} L{lx3 + 16.4:.2f},{leg_y:.2f} "
        f"M{lx3 + 18.5:.2f},{leg_y:.2f} L{lx3 + 20.0:.2f},{leg_y:.2f}"
    )
    body.append(path(d_leg3, stroke=GRAY_DARK, sw=1.25))
    body.append(filled_triangle_up(lx3 + 10.0, leg_y, top=3.0, bot=2.1, half_w=2.9, rim_sw=0.82))
    body.append(text(lx3 + 23.8, leg_y + 2.7, "If retrained (+400)", size=8.0, fill=INK, anchor="start"))

    # Horizontal y-axis title
    body.append(
        text(
            mx,
            64.6,
            "Cumulative cost (illustrative units)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Main Cartesian frame (both axes start strictly at zero)
    px0, px1 = 36.0, 268.0    # width = 232.0 pt (58.0 pt per 500 tasks; 0.116 pt per task)
    hdr_y, hdr_h = 70.5, 23.0
    py0 = hdr_y + hdr_h       # 93.5 pt (cost = 2,500)
    py1 = 318.5               # height = 225.0 pt (45.0 pt per 500 units; 0.090 pt per unit)
    plot_h = py1 - py0
    plot_w = px1 - px0

    def sx(n: float) -> float:
        return px0 + (n / X_MAX) * plot_w

    def sy(cost: float) -> float:
        return py1 - (cost / Y_MAX) * plot_h

    x_be = sx(BREAKEVEN_N)        # 152.0 pt
    y_be = sy(BREAKEVEN_COST)     # 210.5 pt
    x_shift = sx(SHIFT_N)         # 210.0 pt
    rx_lbl = px1 + 7.0            # 275.0 pt (86.2 pt right margin to 361.2)

    # Regime zone header strip atop the plot (hatched shaded left vs. crisp white right for B&W clarity)
    left_w = x_be - px0           # 116.0 pt
    right_w = px1 - x_be          # 116.0 pt
    body.append(rect(px0, hdr_y, left_w, hdr_h, fill=SHADE, stroke="none", sw=0))
    body.append(diag_hatch(px0, hdr_y, left_w, hdr_h, step=6.0, stroke=GRAY_LIGHT, sw=0.82))
    body.append(rect(px0, hdr_y, left_w, hdr_h, fill="none", stroke=INK, sw=0.85))
    ko_w, ko_h = 62.0, 18.6
    ko_x = px0 + (left_w - ko_w) / 2.0
    ko_y = hdr_y + (hdr_h - ko_h) / 2.0
    body.append(rect(ko_x, ko_y, ko_w, ko_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(px0 + left_w / 2.0, hdr_y + 10.0, "Loop cheaper", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(px0 + left_w / 2.0, hdr_y + 19.2, "N < 1,000", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(rect(x_be, hdr_y, right_w, hdr_h, fill=PAPER, stroke=INK, sw=0.85))
    body.append(text(x_be + right_w / 2.0, hdr_y + 10.0, "Single shot cheaper", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(x_be + right_w / 2.0, hdr_y + 19.2, "(equal quality)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Mini-header aligned above right-margin terminal series labels
    body.append(text(rx_lbl, hdr_y + 19.2, "At N = 2,000", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Plot body regime fills
    body.append(rect(px0, py0, left_w, plot_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(x_be, py0, right_w, plot_h, fill=PAPER, stroke="none", sw=0))

    # Horizontal dotted gridlines (500 through 2,000; 2,500 coincides with regime header bottom rule)
    for yv in Y_TICKS[1:-1]:
        gy = sy(yv)
        body.append(line(px0, gy, px1, gy, stroke=GRAY_LIGHT, sw=0.82, dash="1.4,2.4"))

    # Subtle vertical dotted guide tying the +400 retrain jump down to x = 1,500
    body.append(line(x_shift, sy(cost_shot(SHIFT_N)) + 4.0, x_shift, py1, stroke=GRAY_LIGHT, sw=0.82, dash="1.4,2.6"))

    # Vertical regime split at N* = 1,000 (light dotted above diamond, bold dashed drop-line below)
    body.append(line(x_be, py0 + 0.8, x_be, y_be - 7.0, stroke=GRAY_DARK, sw=0.85, dash="1.6,2.8"))
    body.append(line(x_be, y_be + 7.0, x_be, py1, stroke=INK, sw=1.05, dash="2.2,2.2"))

    # Primary axes (strictly anchored at zero)
    body.append(line(px0, py0, px0, py1, stroke=INK, sw=1.0))
    body.append(line(px0, py1, px1 + 0.8, py1, stroke=INK, sw=1.0))

    # Y-axis ticks and horizontal labels
    for yv in Y_TICKS:
        ty = sy(yv)
        body.append(line(px0 - 3.6, ty, px0, ty, stroke=INK, sw=0.85))
        body.append(text(px0 - 5.6, ty + 2.7, f"{yv:,}", size=8.0, fill=INK, anchor="end"))

    # X-axis ticks and horizontal labels (bold emphasized break-even 1,000)
    for xv in X_TICKS:
        tx = sx(xv)
        is_be = xv == int(BREAKEVEN_N)
        tlen = 5.2 if is_be else 3.8
        tsw = 1.05 if is_be else 0.85
        body.append(line(tx, py1, tx, py1 + tlen, stroke=INK, sw=tsw))
        body.append(
            text(
                tx,
                py1 + 14.6,
                f"{xv:,}",
                size=8.0,
                weight="bold" if is_be else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    # Vertical y-intercept bracket spanning 0 to C_train = 1,000 (drawn beneath C_loop halo)
    y_zero = sy(0.0)
    y_ctrain = sy(C_TRAIN)
    brk_x = px0 + 6.5  # 42.5 pt
    d_brk = (
        f"M{px0 + 3.0:.2f},{y_ctrain:.2f} L{brk_x:.2f},{y_ctrain:.2f} "
        f"L{brk_x:.2f},{y_zero:.2f} L{px0 + 3.0:.2f},{y_zero:.2f}"
    )
    body.append(path(d_brk, stroke=ACCENT, sw=1.0))
    body.append(line(brk_x, 244.0, brk_x + 4.8, 244.0, stroke=ACCENT, sw=0.90))
    body.append(rect(brk_x + 5.3, 234.0, 52.0, 10.6, fill=TINT, stroke="none", sw=0))
    body.append(rect(brk_x + 5.3, 244.6, 40.5, 9.8, fill=TINT, stroke="none", sw=0))
    body.append(text(brk_x + 6.6, 242.5, "Fixed C_train", size=8.0, weight="bold", fill=ACCENT, anchor="start"))
    body.append(text(brk_x + 6.6, 252.0, "1,000 units", size=8.0, fill=INK, anchor="start"))

    # Series 1: Run-time loop (C = 1.2 N), zone-matched halo + dashed black line
    body.append(line(sx(0), sy(cost_loop(0)), x_be, y_be, stroke=TINT, sw=2.9))
    body.append(line(x_be, y_be, sx(X_MAX), sy(cost_loop(X_MAX)), stroke=PAPER, sw=2.9))
    body.append(line(sx(0), sy(cost_loop(0)), sx(X_MAX), sy(cost_loop(X_MAX)), stroke=INK, sw=1.45, dash="4.5,2.6"))

    # Series 2: Single shot (C = 1,000 + 0.2 N), zone-matched halo + solid accent line
    body.append(line(sx(0), sy(cost_shot(0)), x_be, y_be, stroke=TINT, sw=3.3))
    body.append(line(x_be, y_be, sx(X_MAX), sy(cost_shot(X_MAX)), stroke=PAPER, sw=3.3))
    body.append(line(sx(0), sy(cost_shot(0)), sx(X_MAX), sy(cost_shot(X_MAX)), stroke=ACCENT, sw=1.85))

    # Series 3: Retrain branch (+400 jump at N = 1,500, then slope c_shot = 0.2 to N = 2,000)
    y_shift_lo = sy(cost_shot(SHIFT_N))       # 201.5 pt (cost 1,300)
    y_shift_hi = sy(cost_retrain(SHIFT_N))    # 165.5 pt (cost 1,700)
    y_retrain_end = sy(cost_retrain(X_MAX))   # 156.5 pt (cost 1,800)
    d_retrain = (
        f"M{x_shift:.2f},{y_shift_lo:.2f} "
        f"L{x_shift:.2f},{y_shift_hi:.2f} "
        f"L{sx(X_MAX):.2f},{y_retrain_end:.2f}"
    )
    body.append(path(d_retrain, stroke=PAPER, sw=2.7))
    body.append(path(d_retrain, stroke=GRAY_DARK, sw=1.25, dash="1.4,2.1"))

    # Plotted data markers (break-even crossing at 1,000 uses enlarged diamond below)
    for xv in (0, 500, 1500, 2000):
        body.append(hollow_circle(sx(xv), sy(cost_loop(xv)), r=2.55, rim_sw=0.95))
        body.append(filled_square(sx(xv), sy(cost_shot(xv)), side=4.7, rim_sw=0.85))
    body.append(filled_triangle_up(x_shift, y_shift_hi, top=3.0, bot=2.1, half_w=2.9, rim_sw=0.82))
    body.append(filled_triangle_up(sx(X_MAX), y_retrain_end, top=3.0, bot=2.1, half_w=2.9, rim_sw=0.82))

    # Focal break-even diamond at (1,000, 1,200)
    body.append(filled_diamond(x_be, y_be, rad=5.0, halo_rad=6.9))

    # Upper-left framed inset box: break-even equation and illustrative parameters
    bx, by, bw, bh = 43.0, 101.0, 102.0, 89.5
    bhdr = 14.2
    body.append(rect(bx, by, bw, bh, fill=PAPER, stroke=INK, sw=0.85))
    body.append(rect(bx, by, bw, bhdr, fill=SHADE, stroke=INK, sw=0.85))
    body.append(text(bx + 5.5, by + 10.0, "Break-even model", size=8.0, weight="bold", fill=INK, anchor="start"))
    # Stacked fraction: N* = C_train / (c_loop - c_shot)
    frac_x0, frac_x1 = bx + 27.5, bx + 93.5
    frac_cx = (frac_x0 + frac_x1) / 2.0
    frac_y = by + 29.0
    body.append(text(frac_x0 - 3.5, frac_y + 2.8, "N* =", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.append(text(frac_cx, frac_y - 3.3, "C_train", size=8.0, fill=INK, anchor="middle"))
    body.append(line(frac_x0, frac_y, frac_x1, frac_y, stroke=INK, sw=0.82))
    body.append(text(frac_cx, frac_y + 9.1, "c_loop - c_shot", size=8.0, fill=INK, anchor="middle"))
    body.append(line(bx + 5.5, by + 42.8, bx + bw - 5.5, by + 42.8, stroke=GRAY_LIGHT, sw=0.82))
    params = (
        ("C_train = 1,000 units", INK, "normal"),
        ("c_loop = 1.2 / task", INK, "normal"),
        ("c_shot = 0.2 / task", INK, "normal"),
        ("n = none (model only)", GRAY_DARK, "italic"),
    )
    for idx, (pline, pcol, pstyle) in enumerate(params):
        body.append(
            text(
                bx + 5.5,
                by + 53.0 + idx * 10.6,
                pline,
                size=8.0,
                style=pstyle,
                fill=pcol,
                anchor="start",
            )
        )

    # White-haloed callout for the +400 retraining step inside the open corridor past N = 1,500
    scx = (x_shift + px1) / 2.0  # 239.0 pt
    body.append(rect(scx - 23.0, 170.2, 46.0, 19.6, fill=PAPER, stroke="none", sw=0))
    body.append(text(scx, 178.4, "+400 step", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(scx, 187.5, "at shift", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Framed break-even callout box in open lower-right area with arrow to (1,000, 1,200)
    cbx, cby, cbw, cbh = 165.0, 241.0, 97.0, 25.8
    body.append(rect(cbx, cby, cbw, cbh, fill=PAPER, stroke=INK, sw=0.85))
    body.append(text(cbx + cbw / 2.0, cby + 10.6, "Break-even N* = 1,000", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(cbx + cbw / 2.0, cby + 20.8, "Cost: 1,200 units", size=8.0, fill=GRAY_DARK, anchor="middle"))
    # Arrow length = 29.9 pt (visible bare shaft ~23.6 pt >> 12 pt); clears both box top and diamond halo
    ax1, ay1 = 176.5, cby - 0.9
    ax2, ay2 = x_be + 6.4, y_be + 6.5
    assert math.hypot(ax2 - ax1, ay2 - ay1) - 6.3 >= 12.0, "Arrow bare shaft below 12 pt"
    body.append(line(ax1, ay1, ax2, ay2, stroke=INK, sw=0.95, marker="arrow"))

    # Direct right-margin terminal labels at N = 2,000
    y_loop_end = sy(cost_loop(X_MAX))   # 102.5 pt
    y_shot_end = sy(cost_shot(X_MAX))   # 192.5 pt
    body.append(text(rx_lbl, y_loop_end - 0.4, "Run-time loop", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(rx_lbl, y_loop_end + 9.2, "2,400 (slope c_loop)", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(text(rx_lbl, y_retrain_end - 0.8, "If retrained", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(rx_lbl, y_retrain_end + 8.8, "after shift: 1,800", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(text(rx_lbl, y_shot_end - 0.6, "Single shot", size=8.0, weight="bold", fill=ACCENT, anchor="start"))
    body.append(text(rx_lbl, y_shot_end + 9.0, "1,400 (slope c_shot)", size=8.0, fill=GRAY_DARK, anchor="start"))

    # X-axis title
    body.append(
        text(
            (px0 + px1) / 2.0,
            py1 + 29.0,
            "Tasks solved in one family (N)",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Compact exact-value cumulative-cost table pairing with Run the Numbers
    tbl_top = 369.0
    row_h = 15.6
    lbl_w = 141.2
    fix_w = 39.0
    num_w = 35.0  # 141.2 + 39.0 + 5 * 35.0 = 355.2 pt == inner_w
    assert math.isclose(lbl_w + fix_w + len(X_TICKS) * num_w, inner_w, abs_tol=1e-6)
    fix_x = mx + lbl_w
    nums_x = fix_x + fix_w

    def col_x(idx: int) -> float:
        return nums_x + idx * num_w

    def col_cx(idx: int) -> float:
        return nums_x + (idx + 0.5) * num_w

    body.append(
        text(
            mx,
            tbl_top - 4.8,
            "Illustrative cumulative cost (units) at plotted task counts (N)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Header bar and shaded matching break-even cells at N = 1,000
    be_col = X_TICKS.index(int(BREAKEVEN_N))
    body.append(rect(mx, tbl_top, inner_w, row_h, fill=SHADE, stroke="none", sw=0))
    body.append(rect(col_x(be_col), tbl_top + row_h, num_w, row_h * 2.0, fill=SHADE, stroke="none", sw=0))

    # Horizontal table rules and vertical column dividers
    body.append(line(mx, tbl_top, right, tbl_top, stroke=INK, sw=1.0))
    body.append(line(mx, tbl_top + row_h, right, tbl_top + row_h, stroke=INK, sw=0.85))
    body.append(line(mx, tbl_top + row_h * 2.0, right, tbl_top + row_h * 2.0, stroke=GRAY_LIGHT, sw=0.82))
    body.append(line(mx, tbl_top + row_h * 3.0, right, tbl_top + row_h * 3.0, stroke=GRAY_LIGHT, sw=0.82))
    body.append(line(mx, tbl_top + row_h * 4.0, right, tbl_top + row_h * 4.0, stroke=INK, sw=1.0))
    body.append(line(fix_x, tbl_top, fix_x, tbl_top + row_h * 4.0, stroke=GRAY_DARK, sw=0.82))
    body.append(line(nums_x, tbl_top, nums_x, tbl_top + row_h * 4.0, stroke=GRAY_DARK, sw=0.85))

    # Bold monochrome frame enclosing the two matching break-even cells (1,200 = 1,200)
    body.append(
        rect(
            col_x(be_col) + 0.5,
            tbl_top + row_h + 0.5,
            num_w - 1.0,
            row_h * 2.0 - 1.0,
            fill="none",
            stroke=INK,
            sw=1.05,
        )
    )

    hy = tbl_top + 10.6
    body.append(text(mx + 4.0, hy, "Series", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(fix_x + fix_w / 2.0, hy, "Fixed", size=8.0, weight="bold", fill=INK, anchor="middle"))
    for i, xv in enumerate(X_TICKS):
        body.append(
            text(
                col_cx(i),
                hy,
                f"{xv:,}",
                size=8.0,
                weight="bold" if i == be_col else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    table_rows = (
        ("loop", "Run-time loop (1.2 N)", "0", [f"{int(round(cost_loop(n))):,}" for n in X_TICKS]),
        ("shot", "Single shot (1,000 + 0.2 N)", "1,000", [f"{int(round(cost_shot(n))):,}" for n in X_TICKS]),
        ("retrain", "If retrained at 1,500", "+400", ["\u2013", "\u2013", "\u2013", "1,700*", "1,800"]),
    )
    for r_idx, (kind, label, fixed_str, vals) in enumerate(table_rows, start=1):
        ry_mid = tbl_top + r_idx * row_h + row_h / 2.0
        ry_txt = tbl_top + r_idx * row_h + 10.6
        swx = mx + 4.0
        if kind == "loop":
            d_sw = (
                f"M{swx:.2f},{ry_mid:.2f} L{swx + 4.2:.2f},{ry_mid:.2f} "
                f"M{swx + 11.8:.2f},{ry_mid:.2f} L{swx + 16.0:.2f},{ry_mid:.2f}"
            )
            body.append(path(d_sw, stroke=INK, sw=1.35))
            body.append(hollow_circle(swx + 8.0, ry_mid, r=2.15, rim_sw=0.88))
        elif kind == "shot":
            body.append(line(swx, ry_mid, swx + 16.0, ry_mid, stroke=ACCENT, sw=1.65))
            body.append(filled_square(swx + 8.0, ry_mid, side=4.2, rim_sw=0.82))
        else:
            d_sw = (
                f"M{swx:.2f},{ry_mid:.2f} L{swx + 1.4:.2f},{ry_mid:.2f} "
                f"M{swx + 3.0:.2f},{ry_mid:.2f} L{swx + 4.4:.2f},{ry_mid:.2f} "
                f"M{swx + 11.6:.2f},{ry_mid:.2f} L{swx + 13.0:.2f},{ry_mid:.2f} "
                f"M{swx + 14.6:.2f},{ry_mid:.2f} L{swx + 16.0:.2f},{ry_mid:.2f}"
            )
            body.append(path(d_sw, stroke=GRAY_DARK, sw=1.15))
            body.append(filled_triangle_up(swx + 8.0, ry_mid, top=2.6, bot=1.8, half_w=2.5, rim_sw=0.82))
        body.append(text(mx + 23.5, ry_txt, label, size=8.0, fill=INK, anchor="start"))
        body.append(text(fix_x + fix_w / 2.0, ry_txt, fixed_str, size=8.0, fill=INK, anchor="middle"))
        for i, val in enumerate(vals):
            is_hit = i == be_col and kind in ("loop", "shot")
            col = ACCENT if (is_hit and kind == "shot") else (GRAY_DARK if val == "\u2013" else INK)
            body.append(
                text(
                    col_cx(i),
                    ry_txt,
                    val,
                    size=8.0,
                    weight="bold" if is_hit else "normal",
                    fill=col,
                    anchor="middle",
                )
            )

    # Three-line footer (plain language, zero ledger IDs, zero em dashes)
    foot_y = tbl_top + row_h * 4.0 + 12.2  # 443.6 pt
    footer_lines = (
        "Note: Illustrative units only; n = none (model, paired with Run the Numbers).",
        "Include failed training runs and eval compute in C_train; assumes equal gate quality.",
        "*Post-step at N = 1,500 (1,300 + 400); if earlier, 1,400 fixed raises N* to 1,400.",
    )
    for idx, fline in enumerate(footer_lines):
        body.append(text(mx, foot_y + idx * 10.6, fline, size=8.0, fill=GRAY_DARK, anchor="start"))

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    # Sanity-check exact illustrative arithmetic before emitting outputs
    assert math.isclose(BREAKEVEN_N, 1000.0, abs_tol=1e-12)
    assert math.isclose(BREAKEVEN_COST, 1200.0, abs_tol=1e-12)
    assert math.isclose(BREAKEVEN_EARLY_RETRAIN, 1400.0, abs_tol=1e-12)
    assert [int(round(cost_loop(n))) for n in X_TICKS] == [0, 600, 1200, 1800, 2400]
    assert [int(round(cost_shot(n))) for n in X_TICKS] == [1000, 1100, 1200, 1300, 1400]
    assert math.isclose(cost_retrain(1500), 1700.0, abs_tol=1e-12)
    assert math.isclose(cost_retrain(2000), 1800.0, abs_tol=1e-12)

    dest = FIGURES / "ch17" / "fig-17-5-breakeven-curve"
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
    print(f"ch17_breakeven: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
