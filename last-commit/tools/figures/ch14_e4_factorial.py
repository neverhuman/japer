#!/usr/bin/env python3
r"""Draw Figure 14-4: The E-4 two-by-two experiment design testing canon by tuning.

Chapter 14 signature exhibit (Section 14.10.1, Canon by Tuning): pure-vector
two-by-two factorial matrix diagram built strictly with tools/figures/theme.py
(zero raster images, zero gradients or shadows, zero em dashes, every non-zero
stroke >= 0.85 pt, every label >= 8.0 pt horizontal in Linux Biolinum O).

Protocol-only exhibit (data-free; E-4 is not run; zero fabricated numbers or
D-24 vendor/model names):
- Columns (Model state, 30-100B open-weight coder, fixed planner):
  1. Base 30-100B model (no weight tuning)
  2. Canon-tuned 30-100B model (add canon tuning, +T)
- Rows (Code type):
  1. Legacy code (E-4 protocol arm; older layout)
  2. Canonical code (add canon, +C)
- Distinct B&W-safe cell fills, header tones, border weights, and analytically
  clipped 45-degree corner hatching (perpendicular pitch >= 5.0 pt,
  stroke-width >= 0.85 pt):
  - (A) Baseline: white fill, plain white header, hollow A badge, 0.95 pt solid
    dark-gray frame, no hatching.
  - (B) Tuning alone: white fill, 10% shaded header, solid dark-gray B badge,
    1.00 pt solid dark-gray frame, upward (/) diagonal corner hatch.
  - (C) Canon alone: 10% shaded fill, light-gray (21%) header, solid ink C
    badge, 1.10 pt solid ink frame, downward (\) diagonal corner hatch.
  - (D) Canon + tuning (target interaction): 10% shaded fill, double border
    (outer 1.65 pt accent frame, crisp white separation gap, inner 0.95 pt ink
    frame), inverted accent header bar carrying white D badge and star Target
    tag, and light-gray-backed heavy upward (/) accent diagonal corner hatch.
- Every cell carries an explicit dashed Not run status tag with zero numbers.
- Factorial contrast arrows link (A)->(B), (A)->(C), (B)->(D), and (C)->(D)
  with visible bare shafts >= 12.0 pt stopping >= 0.85 pt clear of box edges.
- Two full-width stacked protocol strips beneath the matrix:
  1. Shaded outcomes strip (held-out repository families, later time split;
     pass rate, fault checks, and amortized cost per validated outcome).
  2. Dashed white stop-rules and scope-note strip (eval leakage, unauditable
     terms, or retrieval-explained gain; omitted generic-trajectory tuning arm).

Run with:
    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch14_e4_factorial.py
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path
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
    TEXT_WIDTH_IN,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

# 10% neutral gray ramp step matching the theme's warm gray hue (midpoint of
# GRAY_LIGHT #C9C9C6 and PAPER #FFFFFF), clearing KDP's 10% black-ink floor.
SHADE = "#E6E6E2"
EN_DASH = "\u2013"
TIMES = "\u00d7"

FIG_ID = "fig-14-4"
TITLE = "The E-4 two-by-two experiment design testing canon by tuning"
DISPLAY_TITLE = "Experiment E-4: canon by tuning"
DISPLAY_SUBTITLE = "Two-by-two factorial protocol design; zero results recorded"

CAPTION = (
    "Figure 14-4. Two-by-two factorial experiment design comparing code type "
    "against model state, with cell interpretations."
)

ALT = (
    "A two-by-two factorial matrix diagram titled Experiment E-4: canon by "
    "tuning, stamped at the top right with a thick dashed badge reading "
    "Protocol only: not run, followed by a four-swatch legend for baseline, "
    "tuning only, canon only, and target interaction. Columns under a dark "
    "model-state banner are labeled base 30 to 100 billion model and "
    "canon-tuned 30 to 100 billion model. Rows under a dark code-type header "
    "are labeled legacy code, E-4 protocol arm, and canonical code. Every cell "
    "is marked not run with a dashed status tag and carries no numeric result. "
    "Top-left cell A, baseline, sits on a white background with no hatching "
    "and states reference pass rate and cost on older layout, control anchor "
    "for E-4. Top-right cell B, tuning alone, adds a shaded header and upward "
    "diagonal corner hatching, stating tests transfer and noting a gain here "
    "suggests general tuning, not canon fit. Bottom-left cell C, canon alone, "
    "uses a shaded fill, light-gray header, and downward diagonal corner "
    "hatching, stating isolates standard effect, pairs with E-3, and notes "
    "canon alone may win. Bottom-right cell D, canon plus tuning, carries a "
    "heavy double border, an inverted dark accent header with a star target "
    "tag, and shaded diagonal corner hatching, stating target interaction that "
    "must beat cells A, B, C, and a named baseline after amortizing training "
    "cost. Comparison arrows between cells show adding tuning from A to B, "
    "adding canon from A to C, beating B from B to D, and beating C from C to "
    "D. A shaded footer strip lists outcomes on held-out repository families "
    "and a later time split: pass rate, fault checks, and amortized cost per "
    "validated outcome. A dashed lower strip lists stop rules for eval "
    "leakage, unauditable training terms, or retrieval-explained gain, and "
    "notes that E-4 is not run and a generic-trajectory tuning arm is omitted."
)

SPEC = """# Figure 14-4: {title}

- **Figure ID:** {fig_id} (Figure 14-4; Chapter 14 signature exhibit)
- **Title:** {title}
- **Kind:** Annotated 2 x 2 factorial matrix diagram (protocol only, data-free)
- **Section:** 14.10 Proving It (14.10.1 Canon by Tuning; trace `<!-- E-4 B-09 -->`)
- **Purpose:** Present Chapter 14's signature exhibit: the four cells of protocol `E-4` testing canon by tuning for thesis `T-06`, what each cell isolates, the factorial hurdle cell `(D)` must clear, the held-out outcome measures, stop rules (`B-09`), and the explicit disclosure that `E-4` is not run (`A-05`) with the generic-trajectory tuning arm omitted.
- **Data:** None (protocol `E-4`, `docs/07-experiments.md`; status `Not run`; zero fabricated results, dates, bare percentages, dropped 35B size class, or `D-24` raw vendor/model names). Pairs row-effect cell `(C)` with `E-3`. Unlocks blocking input `A-05` and blocker `B-09` for theses `T-01` and `T-06`. The label `Legacy code` is explicitly marked as the `E-4` protocol arm label.
- **Elements:** Opaque white `367.2 x 390.0 pt` backdrop (`5.10 x 5.42 in`, fitting one `7 x 10 in` Amazon KDP paperback page with caption); zero raster `<image>` elements, zero gradients, zero shadows, single typeface `Linux Biolinum O` with all horizontal sentence-case labels `>= 8.0 pt`, every non-zero `stroke-width >= 0.85 pt`, and zero em dashes. Header displays bold `10.2 pt` title `Experiment E-4: canon by tuning`, muted subtitle `Two-by-two factorial protocol design; zero results recorded`, and a top-right corner ribbon (white fill, `1.35 pt` dashed ink border, slashed-circle icon, bold `Protocol only: not run`), above a `0.95 pt` horizontal ink rule. A four-swatch monochrome-safe legend directly beneath maps `Baseline` (unhatched white, `0.95 pt` gray frame), `Tuning only` (white fill, `10%` gray header bar, upward `/` diagonal hatch), `Canon only` (`10%` gray `#E6E6E2` fill, `21%` gray `#C9C9C6` header bar, downward `\\` diagonal hatch, `1.10 pt` ink frame), and `Target interaction` (`10%` gray fill, double `1.65 pt` accent `#16697A` and `0.95 pt` ink border, inverted accent header bar, shaded accent `/` hatch). Inverted ink axis banners (`Code type` above the `68.0 pt` row header column; `Model state (30-100B open-weight coder; fixed planner)` spanning the `288.0 pt` matrix width) frame two horizontal `132.0 pt` column headers (`Base 30-100B model` / `No weight tuning`, and `Canon-tuned 30-100B model` / `Add canon tuning (+T)`) and two horizontal `68.0 pt` row headers (`Legacy code` / `(E-4 protocol arm)` and `Canonical code` / `Add canon (+C)` with solid accent-and-ink left bar). Four cells across two rows (`78.0 pt` top row, `92.0 pt` bottom row) separated by `24.0 pt` horizontal and `23.0 pt` vertical gutters carry distinct fills, monotonic header tones (`0%`, `10%`, `21%`, `68%`), square letter badges (`A`, `B`, `C`, `D`), analytically clipped 45-degree lower-right corner hatch triangles (perpendicular pitch `>= 5.0 pt`, `sw >= 0.85 pt`), interpretation lines, and aligned dashed `Not run` pills with slashed-circle icons and zero numeric results: `(A) Baseline`, `(B) Tuning alone`, `(C) Canon alone`, and `(D) Canon + tuning` (heavy double border, inverted accent header bar with white five-point star `Target` badge, and `#C9C9C6`-backed accent `/` corner hatch). Four solid factorial contrast arrows with visible bare shafts `>= 12.9 pt` stopping `0.85 pt` clear of cell border ink connect `(A)` to `(B)` labeled `+T`, `(A)` to `(C)` labeled `+C`, `(B)` to `(D)` labeled `> (B)` (`must beat (B)`), and `(C)` to `(D)` labeled `> (C)` (heavier `1.20 pt` accent arrows entering `(D)`). Two full-width stacked `28.5 pt` protocol strips sit beneath the matrix on a shared aligned tab column: a `10%` gray `#E6E6E2` shaded strip (`0.95 pt` gray frame, solid `3.4 pt` ink left rail) stating `Outcomes` (`Held-out repository families and a later time split.`) and `Measures` (`Pass rate, fault checks, and amortized cost per validated outcome.`), and a white dashed strip (`1.00 pt` ink frame, `4.0,2.4` dash) stating `Stop rules` (`Eval leakage, unauditable training terms, or retrieval-explained gain.`) and `Scope note` (`E-4 is not run. Generic-trajectory tuning arm is omitted (see text).`). An italic bottom-left footer reads `See the sources in the caption.`, balanced on the right by `Null outcome also informs the choice.`
- **The one thing to see:** Only when the bottom-right canon-plus-tuned cell clears both the canon-alone and tuning-alone cells on held-out splits after amortizing training cost does the interaction hold.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch14_e4_factorial.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
assert "[" not in ALT and "]" not in ALT, "Alt text must not contain square brackets"
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, "No em dashes allowed"
assert "\u2014" not in DISPLAY_TITLE and "\u2014" not in DISPLAY_SUBTITLE, "No em dashes allowed"
assert "\u2014" not in SPEC, "No em dashes allowed in spec"


def mixed_text(
    x: float,
    y: float,
    runs: list[tuple[str, str, float]],
    size: float = 8.0,
    fill: str = INK,
    anchor: str = "start",
) -> str:
    """Emit one single-line <text> containing (content, weight, dx_pt) <tspan> runs."""
    assert size >= MIN_PT, f"text below {MIN_PT} pt"
    parts: list[str] = []
    for content, weight, dx in runs:
        dx_attr = f' dx="{dx:.2f}"' if dx else ""
        parts.append(f'<tspan font-weight="{weight}"{dx_attr}>{escape(content)}</tspan>')
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" '
        f'fill="{fill}" text-anchor="{anchor}">{"".join(parts)}</text>'
    )


def filled_poly(
    pts: list[tuple[float, float]],
    fill: str,
    stroke: str = "none",
    sw: float = 0.0,
) -> str:
    """Emit a closed pure-vector polygon path."""
    if stroke != "none" and sw > 0:
        assert sw >= 0.80, f"Stroke below 0.80 pt: {sw}"
    coords = " L".join(f"{px:.2f},{py:.2f}" for px, py in pts)
    return path(f"M{coords} Z", stroke=stroke, sw=sw, fill=fill)


def star5(
    cx: float,
    cy: float,
    r_out: float = 3.4,
    r_in: float = 1.45,
    fill: str = INK,
    stroke: str = "none",
    sw: float = 0.0,
) -> str:
    """Draw a crisp five-pointed upright geometric star centered at (cx, cy)."""
    pts: list[tuple[float, float]] = []
    for i in range(10):
        ang = math.radians(-90.0 + i * 36.0)
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return filled_poly(pts, fill=fill, stroke=stroke, sw=sw)


def empty_icon(
    cx: float,
    cy: float,
    r: float = 2.9,
    stroke: str = INK,
    sw: float = 0.85,
) -> list[str]:
    """Draw a crisp geometric slashed-circle marker denoting unrun protocol status."""
    assert sw >= 0.80, f"Stroke below 0.80 pt: {sw}"
    d = r * 0.72
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>',
        line(cx - d, cy + d, cx + d, cy - d, stroke=stroke, sw=sw),
    ]


def status_pill(
    x: float,
    y: float,
    stroke: str = GRAY_DARK,
    text_fill: str = GRAY_DARK,
    text_weight: str = "normal",
    sw: float = 0.85,
) -> list[str]:
    """Draw a dashed 'Not run' badge carrying a slashed-circle icon."""
    assert sw >= 0.80, f"Stroke below 0.80 pt: {sw}"
    w, h = 46.5, 13.0
    cy = y + h / 2.0
    return [
        rect(x, y, w, h, fill=PAPER, stroke=stroke, sw=sw, rx=1.6, dash="2.6,1.6"),
        *empty_icon(x + 7.8, cy, r=2.7, stroke=stroke, sw=0.85),
        text(x + 13.6, cy + 2.65, "Not run", size=8.0, weight=text_weight, fill=text_fill, anchor="start"),
    ]


def letter_badge(
    x: float,
    y: float,
    letter: str,
    fill: str,
    text_fill: str,
    stroke: str = "none",
    sw: float = 0.0,
    size: float = 11.4,
) -> list[str]:
    """Draw a square letter badge (A, B, C, or D) inside a cell header strip."""
    if stroke != "none" and sw > 0:
        assert sw >= 0.80, f"Stroke below 0.80 pt: {sw}"
    return [
        rect(x, y, size, size, fill=fill, stroke=stroke, sw=sw, rx=1.2),
        text(x + size / 2.0, y + size / 2.0 + 2.65, letter, size=8.0, weight="bold", fill=text_fill, anchor="middle"),
    ]


def clip_rect_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree hatch lines inside rect (x, y, w, h).

    step is the true perpendicular distance between neighboring lines (>= 5.0 pt).
    slope=1 yields upward lines (/); slope=-1 yields downward lines (\\).
    """
    assert step >= 5.0, "Perpendicular hatch step must be >= 5.0 pt"
    assert sw >= 0.80, "Hatch stroke width must be >= 0.80 pt"
    dc = step * math.sqrt(2.0)
    out: list[str] = []
    if w <= 1.0 or h <= 1.0:
        return out
    c = dc * 0.5
    while c < w + h:
        if slope == 1:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
        else:
            x1 = max(0.0, c - h)
            y1 = h - (c - x1)
            x2 = min(w, c)
            y2 = h - (c - x2)
        if math.hypot(x2 - x1, y2 - y1) >= 2.0:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += dc
    return out


def corner_hatch_triangle(
    xr: float,
    yb: float,
    tri: float,
    slope: int = 1,
    bg_fill: str | None = None,
    hatch_stroke: str = GRAY_DARK,
    rule_stroke: str = GRAY_DARK,
    step: float = 5.1,
    sw: float = 0.85,
    rule_sw: float = 0.85,
) -> list[str]:
    """Draw an analytically clipped 45-degree hatched lower-right corner triangle.

    Vertices sit at (xr - tri, yb), (xr, yb), and (xr, yb - tri).
    step specifies true perpendicular spacing (>= 5.0 pt) so diagonal stripes
    print cleanly without plugging on KDP monochrome presses.
    slope=1 draws upward lines (/) parallel to the hypotenuse;
    slope=-1 draws downward lines (\\) perpendicular to the hypotenuse.
    """
    assert step >= 5.0, "Perpendicular hatch step must be >= 5.0 pt"
    assert sw >= 0.80 and rule_sw >= 0.80, "Stroke width must be >= 0.80 pt"
    ox = xr - tri
    oy = yb - tri
    dc = step * math.sqrt(2.0)
    out: list[str] = []

    if bg_fill is not None:
        out.append(filled_poly([(ox, yb), (xr, yb), (xr, oy)], fill=bg_fill, stroke="none", sw=0.0))

    if slope == 1:
        c = tri + dc
        while c < 2.0 * tri - 0.5:
            u1, v1 = c - tri, tri
            u2, v2 = tri, c - tri
            if math.hypot(u2 - u1, v2 - v1) >= 3.2:
                out.append(line(ox + u1, oy + v1, ox + u2, oy + v2, stroke=hatch_stroke, sw=sw))
            c += dc
    else:
        max_k = int((tri - 0.5) / dc)
        for k in range(-max_k, max_k + 1):
            c = k * dc
            u1 = max(0.0, c, (tri + c) / 2.0)
            u2 = min(tri, tri + c)
            v1 = u1 - c
            v2 = u2 - c
            if math.hypot(u2 - u1, v2 - v1) >= 3.0:
                out.append(line(ox + u1, oy + v1, ox + u2, oy + v2, stroke=hatch_stroke, sw=sw))

    out.append(line(ox, yb, xr, oy, stroke=rule_stroke, sw=rule_sw))
    return out


def horiz_arrow(
    x_left_ink: float,
    x_right_ink: float,
    y: float,
    stroke: str = GRAY_DARK,
    marker: str = "arrow-gray",
    sw: float = 1.00,
    clear: float = 0.85,
) -> str:
    """Emit a horizontal arrow stopping clear of both box outer ink edges.

    theme.py defines #arrow* markers with markerWidth=7, refX=9 on viewBox 0..10,
    so the arrowhead extends 0.70 pt ahead of x2 and 6.30 pt behind x2.
    """
    assert sw >= 0.80 and clear >= 0.70
    tip_overhang = 0.70
    head_back = 6.30
    x1 = x_left_ink + clear
    x2 = x_right_ink - clear - tip_overhang
    bare_shaft = (x2 - head_back) - x1
    assert bare_shaft >= 12.0, f"Horizontal bare arrow shaft too short: {bare_shaft:.2f} pt"
    return line(x1, y, x2, y, stroke=stroke, sw=sw, marker=marker)


def vert_arrow(
    x: float,
    y_top_ink: float,
    y_bot_ink: float,
    stroke: str = GRAY_DARK,
    marker: str = "arrow-gray",
    sw: float = 1.00,
    clear: float = 0.85,
) -> str:
    """Emit a downward vertical arrow stopping clear of both box outer ink edges."""
    assert sw >= 0.80 and clear >= 0.70
    tip_overhang = 0.70
    head_back = 6.30
    y1 = y_top_ink + clear
    y2 = y_bot_ink - clear - tip_overhang
    bare_shaft = (y2 - head_back) - y1
    assert bare_shaft >= 12.0, f"Vertical bare arrow shaft too short: {bare_shaft:.2f} pt"
    return line(x, y1, x, y2, stroke=stroke, sw=sw, marker=marker)


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in text block)
    H = 390.0  # 5.42 in (<= 545.0 pt; fits one 7 x 10 in page with caption)
    mx = 3.0
    right = W - mx  # 364.2 pt
    cw = right - mx  # 361.2 pt

    body: list[str] = []

    # Opaque PAPER backdrop (zero stroke; required for KDP print safety)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header block and top-right Protocol-only status ribbon ───────────────
    body.append(text(mx, 14.4, DISPLAY_TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 25.9, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))

    rib_w, rib_h = 108.0, 18.6
    rib_x = right - rib_w  # 256.2 pt
    rib_y = 5.4
    body.append(rect(rib_x, rib_y, rib_w, rib_h, fill=PAPER, stroke=INK, sw=1.35, rx=1.8, dash="4.0,2.4"))
    body.extend(empty_icon(rib_x + 11.4, rib_y + rib_h / 2.0, r=3.0, stroke=INK, sw=0.90))
    body.append(
        text(
            rib_x + 18.6,
            rib_y + rib_h / 2.0 + 2.65,
            "Protocol only: not run",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    body.append(line(mx, 32.6, right, 32.6, stroke=INK, sw=0.95))

    # ── Single-row monochrome-safe legend (four distinct cell encodings) ─────
    leg_cy = 43.8
    leg_ty = leg_cy + 2.65
    sw_w, sw_h = 17.6, 11.4
    sw_y = leg_cy - sw_h / 2.0

    # Key 1: Baseline (unhatched white, gray border)
    lx1 = 3.0
    body.append(rect(lx1, sw_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95))
    body.append(text(lx1 + sw_w + 4.8, leg_ty, "Baseline", size=8.0, fill=INK, anchor="start"))

    # Key 2: Tuning only (white, shaded top edge, upward / hatch)
    lx2 = 82.0
    body.append(rect(lx2, sw_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(lx2, sw_y, sw_w, 3.0, fill=SHADE, stroke="none", sw=0))
    body.extend(clip_rect_hatch(lx2 + 0.5, sw_y + 3.0, sw_w - 1.0, sw_h - 3.5, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(lx2, sw_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=1.00))
    body.append(text(lx2 + sw_w + 4.8, leg_ty, "Tuning only", size=8.0, fill=INK, anchor="start"))

    # Key 3: Canon only (10% shaded fill, 21% gray top edge, downward \ hatch)
    lx3 = 172.0
    body.append(rect(lx3, sw_y, sw_w, sw_h, fill=SHADE, stroke="none", sw=0))
    body.append(rect(lx3, sw_y, sw_w, 3.0, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.extend(clip_rect_hatch(lx3 + 0.5, sw_y + 3.0, sw_w - 1.0, sw_h - 3.5, step=5.0, slope=-1, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(lx3, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=1.10))
    body.append(text(lx3 + sw_w + 4.8, leg_ty, "Canon only", size=8.0, fill=INK, anchor="start"))

    # Key 4: Target interaction (double accent/ink border, accent bar, shaded triangle)
    lx4 = 262.0
    body.append(rect(lx4, sw_y, sw_w, sw_h, fill=PAPER, stroke=ACCENT, sw=1.45))
    body.append(rect(lx4 + 2.3, sw_y + 2.3, sw_w - 4.6, sw_h - 4.6, fill=SHADE, stroke="none", sw=0))
    body.append(rect(lx4 + 2.3, sw_y + 2.3, sw_w - 4.6, 2.7, fill=ACCENT, stroke="none", sw=0))
    body.append(
        filled_poly(
            [(lx4 + sw_w - 7.3, sw_y + sw_h - 2.3), (lx4 + sw_w - 2.3, sw_y + sw_h - 2.3), (lx4 + sw_w - 2.3, sw_y + sw_h - 6.8)],
            fill=GRAY_LIGHT,
            stroke="none",
            sw=0,
        )
    )
    body.append(rect(lx4 + 2.3, sw_y + 2.3, sw_w - 4.6, sw_h - 4.6, fill="none", stroke=INK, sw=0.85))
    body.append(text(lx4 + sw_w + 4.8, leg_ty, "Target interaction", size=8.0, weight="bold", fill=INK, anchor="start"))

    # ── Grid coordinate system ───────────────────────────────────────────────
    row_hdr_x = mx  # 3.0
    row_hdr_w = 68.0  # 3.0 .. 71.0
    row_hdr_gap = 5.2

    col1_x = row_hdr_x + row_hdr_w + row_hdr_gap  # 76.2
    col_gap = 24.0
    cell_w = 132.0
    col1_r = col1_x + cell_w  # 208.2
    col2_x = col1_r + col_gap  # 232.2
    col2_r = col2_x + cell_w  # 364.2
    mat_w = col2_r - col1_x  # 288.0
    assert abs(col2_r - right) < 1e-6

    ban_y, ban_h = 57.0, 16.0
    chdr_y, chdr_h = 76.5, 25.5
    r1_y, r1_h = 108.0, 78.0  # 108.0 .. 186.0
    row_gap = 23.0
    r2_y, r2_h = r1_y + r1_h + row_gap, 92.0  # 209.0 .. 301.0

    # ── Axis spanning banners ────────────────────────────────────────────────
    body.append(rect(row_hdr_x, ban_y, row_hdr_w, ban_h, fill=INK, stroke=INK, sw=0.90))
    body.append(text(row_hdr_x + row_hdr_w / 2.0, ban_y + 10.7, "Code type", size=8.1, weight="bold", fill=PAPER, anchor="middle"))

    body.append(rect(col1_x, ban_y, mat_w, ban_h, fill=INK, stroke=INK, sw=0.90))
    body.append(
        text(
            col1_x + mat_w / 2.0,
            ban_y + 10.7,
            f"Model state (30{EN_DASH}100B open-weight coder; fixed planner)",
            size=8.1,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # ── Corner indicator and two column headers ──────────────────────────────
    body.append(rect(row_hdr_x, chdr_y, row_hdr_w, chdr_h, fill=SHADE, stroke=GRAY_DARK, sw=0.85))
    body.append(text(row_hdr_x + row_hdr_w / 2.0, chdr_y + 10.9, f"2 {TIMES} 2 crossing", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(row_hdr_x + row_hdr_w / 2.0, chdr_y + 20.7, "4 unrun cells", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Column 1 header: Base 30-100B model
    body.append(rect(col1_x, chdr_y, cell_w, chdr_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95))
    body.append(text(col1_x + cell_w / 2.0, chdr_y + 10.9, f"Base 30{EN_DASH}100B model", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(col1_x + cell_w / 2.0, chdr_y + 20.9, "No weight tuning", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Column 2 header: Canon-tuned 30-100B model
    body.append(rect(col2_x, chdr_y, cell_w, chdr_h, fill=SHADE, stroke=INK, sw=1.05))
    body.append(rect(col2_x + 0.5, chdr_y + 0.5, cell_w - 1.0, 2.7, fill=ACCENT, stroke="none", sw=0))
    body.append(line(col2_x, chdr_y + 3.2, col2_r, chdr_y + 3.2, stroke=INK, sw=0.85))
    body.append(text(col2_x + cell_w / 2.0, chdr_y + 12.1, f"Canon-tuned 30{EN_DASH}100B model", size=8.05, weight="bold", fill=INK, anchor="middle"))
    body.append(text(col2_x + cell_w / 2.0, chdr_y + 21.6, "Add canon tuning (+T)", size=8.0, fill=INK, anchor="middle"))

    # ── Row headers (horizontal sentence-case typography) ────────────────────
    # Row 1 header: Legacy code (E-4 protocol arm)
    body.append(rect(row_hdr_x, r1_y, row_hdr_w, r1_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95))
    rh_cx = row_hdr_x + row_hdr_w / 2.0
    body.append(text(rh_cx, r1_y + 30.8, "Legacy code", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rh_cx, r1_y + 42.0, "(E-4 protocol", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(rh_cx, r1_y + 52.0, "arm)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Row 2 header: Canonical code
    body.append(rect(row_hdr_x, r2_y, row_hdr_w, r2_h, fill=SHADE, stroke=INK, sw=1.05))
    rail_w = 3.2
    body.append(rect(row_hdr_x + 0.5, r2_y + 0.5, rail_w, r2_h - 1.0, fill=ACCENT, stroke="none", sw=0))
    body.append(line(row_hdr_x + 0.5 + rail_w, r2_y, row_hdr_x + 0.5 + rail_w, r2_y + r2_h, stroke=INK, sw=0.85))
    rh2_cx = row_hdr_x + (rail_w + 0.5) + (row_hdr_w - rail_w - 0.5) / 2.0
    body.append(text(rh2_cx, r2_y + 31.8, "Canonical", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rh2_cx, r2_y + 42.0, "code", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rh2_cx, r2_y + 54.4, "Add canon", size=8.0, fill=INK, anchor="middle"))
    body.append(text(rh2_cx, r2_y + 64.4, "(+C)", size=8.0, fill=INK, anchor="middle"))

    # ── Cell (A): Legacy code x Base model (Baseline) ────────────────────────
    sw_a = 0.95
    hdr_h = 19.0
    body.append(rect(col1_x, r1_y, cell_w, r1_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(col1_x, r1_y, cell_w, hdr_h, fill=PAPER, stroke="none", sw=0))
    body.append(line(col1_x, r1_y + hdr_h, col1_r, r1_y + hdr_h, stroke=GRAY_LIGHT, sw=0.85))
    body.extend(letter_badge(col1_x + 5.6, r1_y + 3.8, "A", fill=PAPER, text_fill=INK, stroke=GRAY_DARK, sw=0.90))
    body.append(text(col1_x + 21.0, r1_y + 12.2, "Baseline", size=8.2, weight="bold", fill=INK, anchor="start"))

    body.append(text(col1_x + 7.2, r1_y + 31.5, "Reference pass rate and", size=8.0, fill=INK, anchor="start"))
    body.append(text(col1_x + 7.2, r1_y + 41.9, "cost on older layout;", size=8.0, fill=INK, anchor="start"))
    body.append(text(col1_x + 7.2, r1_y + 52.3, "control anchor for E-4.", size=8.0, fill=INK, anchor="start"))
    body.extend(status_pill(col1_x + 7.2, r1_y + r1_h - 19.0, stroke=GRAY_DARK, text_fill=GRAY_DARK, sw=0.85))
    body.append(rect(col1_x, r1_y, cell_w, r1_h, fill="none", stroke=GRAY_DARK, sw=sw_a))

    # ── Cell (B): Legacy code x Canon-tuned model (Tuning alone) ─────────────
    sw_b = 1.00
    body.append(rect(col2_x, r1_y, cell_w, r1_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(col2_x, r1_y, cell_w, hdr_h, fill=SHADE, stroke="none", sw=0))
    body.append(line(col2_x, r1_y + hdr_h, col2_r, r1_y + hdr_h, stroke=GRAY_DARK, sw=0.85))
    body.extend(letter_badge(col2_x + 5.6, r1_y + 3.8, "B", fill=GRAY_DARK, text_fill=PAPER))
    body.append(text(col2_x + 21.0, r1_y + 12.2, "Tuning alone", size=8.2, weight="bold", fill=INK, anchor="start"))

    body.extend(
        corner_hatch_triangle(
            col2_r,
            r1_y + r1_h,
            tri=31.0,
            slope=1,
            bg_fill=None,
            hatch_stroke=GRAY_DARK,
            rule_stroke=GRAY_DARK,
            step=5.1,
            sw=0.85,
            rule_sw=0.85,
        )
    )
    body.append(text(col2_x + 7.2, r1_y + 31.5, "Tests transfer; a gain", size=8.0, fill=INK, anchor="start"))
    body.append(text(col2_x + 7.2, r1_y + 41.9, "here suggests general", size=8.0, fill=INK, anchor="start"))
    body.append(text(col2_x + 7.2, r1_y + 52.3, "tuning, not canon fit.", size=8.0, fill=INK, anchor="start"))
    body.extend(status_pill(col2_x + 7.2, r1_y + r1_h - 19.0, stroke=GRAY_DARK, text_fill=GRAY_DARK, sw=0.85))
    body.append(rect(col2_x, r1_y, cell_w, r1_h, fill="none", stroke=GRAY_DARK, sw=sw_b))

    # ── Cell (C): Canonical code x Base model (Canon alone) ──────────────────
    sw_c = 1.10
    body.append(rect(col1_x, r2_y, cell_w, r2_h, fill=SHADE, stroke="none", sw=0))
    body.append(rect(col1_x, r2_y, cell_w, hdr_h + 0.5, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(line(col1_x, r2_y + hdr_h + 0.5, col1_r, r2_y + hdr_h + 0.5, stroke=INK, sw=0.90))
    body.extend(letter_badge(col1_x + 5.6, r2_y + 4.05, "C", fill=INK, text_fill=PAPER))
    body.append(text(col1_x + 21.0, r2_y + 12.45, "Canon alone", size=8.2, weight="bold", fill=INK, anchor="start"))

    body.extend(
        corner_hatch_triangle(
            col1_r,
            r2_y + r2_h,
            tri=34.0,
            slope=-1,
            bg_fill=None,
            hatch_stroke=GRAY_DARK,
            rule_stroke=INK,
            step=5.1,
            sw=0.85,
            rule_sw=0.85,
        )
    )
    body.append(text(col1_x + 7.2, r2_y + 33.8, "Isolates standard effect", size=8.0, fill=INK, anchor="start"))
    body.append(text(col1_x + 7.2, r2_y + 44.6, "(pairs with E-3); canon", size=8.0, fill=INK, anchor="start"))
    body.append(text(col1_x + 7.2, r2_y + 55.4, "alone may win.", size=8.0, fill=INK, anchor="start"))
    body.extend(status_pill(col1_x + 7.2, r2_y + r2_h - 19.6, stroke=INK, text_fill=INK, sw=0.85))
    body.append(rect(col1_x, r2_y, cell_w, r2_h, fill="none", stroke=INK, sw=sw_c))

    # ── Cell (D): Canonical code x Canon-tuned model (TARGET INTERACTION) ────
    sw_d_out = 1.65
    sw_d_in = 0.95
    inset = 3.2
    ix = col2_x + inset
    iy = r2_y + inset
    iw = cell_w - 2.0 * inset  # 125.6 pt
    ih = r2_h - 2.0 * inset  # 85.6 pt
    ir = ix + iw
    ib = iy + ih
    d_hdr_h = 19.0

    # Double border: outer accent frame over crisp white separation gap
    body.append(rect(col2_x, r2_y, cell_w, r2_h, fill=PAPER, stroke=ACCENT, sw=sw_d_out))
    # Inner body backdrop
    body.append(rect(ix, iy, iw, ih, fill=SHADE, stroke="none", sw=0))
    # Shaded lower-right diagonal hatch corner triangle (distinct density + hue)
    body.extend(
        corner_hatch_triangle(
            ir,
            ib,
            tri=29.0,
            slope=1,
            bg_fill=GRAY_LIGHT,
            hatch_stroke=ACCENT,
            rule_stroke=INK,
            step=5.0,
            sw=0.95,
            rule_sw=0.90,
        )
    )
    # Inverted ACCENT header bar with white D badge and star Target tag
    body.append(rect(ix, iy, iw, d_hdr_h, fill=ACCENT, stroke="none", sw=0))
    body.append(line(ix, iy + d_hdr_h, ir, iy + d_hdr_h, stroke=INK, sw=0.95))
    body.extend(letter_badge(ix + 3.4, iy + 3.8, "D", fill=PAPER, text_fill=INK, size=11.2))
    body.append(text(ix + 17.6, iy + 12.2, "Canon + tuning", size=8.0, weight="bold", fill=PAPER, anchor="start"))

    # Crisp white star tag pill anchored at the right edge of header bar
    tag_w, tag_h = 39.2, 11.8
    tag_x = ir - 3.2 - tag_w
    tag_y = iy + (d_hdr_h - tag_h) / 2.0
    body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=PAPER, stroke="none", sw=0, rx=1.4))
    body.append(star5(tag_x + 6.4, tag_y + tag_h / 2.0, r_out=3.4, r_in=1.45, fill=INK))
    body.append(text(tag_x + 11.8, tag_y + tag_h / 2.0 + 2.6, "Target", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Four spacious interpretation lines kept strictly clear of corner triangle
    tx_d = ix + 5.6
    body.append(mixed_text(tx_d, iy + 29.8, [("Target interaction:", "bold", 0.0), ("must", "normal", 2.4)], size=8.0, fill=INK))
    body.append(text(tx_d, iy + 39.8, "beat (A), (B), (C), and a", size=8.0, fill=INK, anchor="start"))
    body.append(text(tx_d, iy + 49.8, "named baseline after", size=8.0, fill=INK, anchor="start"))
    body.append(text(tx_d, iy + 59.8, "amortizing training cost.", size=8.0, fill=INK, anchor="start"))

    body.extend(status_pill(tx_d, ib - 17.2, stroke=INK, text_fill=INK, text_weight="bold", sw=0.90))
    # Stroke inner frame last so triangle and header corners close flush
    body.append(rect(ix, iy, iw, ih, fill="none", stroke=INK, sw=sw_d_in))

    # ── Factorial contrast arrows (bare shafts >= 12.9 pt; >= 0.85 pt clear) ─
    gutter_cx = (col1_r + col2_x) / 2.0  # 220.2 pt
    r1_mid_y = r1_y + r1_h / 2.0  # 147.0 pt
    r2_mid_y = r2_y + r2_h / 2.0  # 255.0 pt
    col1_cx = col1_x + cell_w / 2.0  # 142.2 pt
    col2_cx = col2_x + cell_w / 2.0  # 298.2 pt
    vgap_cy = (r1_y + r1_h + r2_y) / 2.0  # 197.5 pt

    # (A) -> (B): tuning main effect on legacy arm
    body.append(horiz_arrow(col1_r + sw_a / 2.0, col2_x - sw_b / 2.0, r1_mid_y, stroke=GRAY_DARK, marker="arrow-gray", sw=1.00))
    body.append(text(gutter_cx, r1_mid_y - 5.6, "+T", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))

    # (A) -> (C): canon main effect on base model
    body.append(vert_arrow(col1_cx, r1_y + r1_h + sw_a / 2.0, r2_y - sw_c / 2.0, stroke=GRAY_DARK, marker="arrow-gray", sw=1.00))
    body.append(text(col1_cx + 6.0, vgap_cy + 2.6, "+C", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))

    # (C) -> (D): interaction hurdle over canon alone (heavier accent arrow)
    body.append(horiz_arrow(col1_r + sw_c / 2.0, col2_x - sw_d_out / 2.0, r2_mid_y, stroke=ACCENT, marker="arrow-accent", sw=1.20))
    body.append(text(gutter_cx, r2_mid_y - 5.8, "> (C)", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))

    # (B) -> (D): interaction hurdle over tuning alone (heavier accent arrow)
    body.append(vert_arrow(col2_cx, r1_y + r1_h + sw_b / 2.0, r2_y - sw_d_out / 2.0, stroke=ACCENT, marker="arrow-accent", sw=1.20))
    body.append(text(col2_cx + 6.0, vgap_cy + 2.6, "must beat (B)", size=8.0, weight="bold", fill=ACCENT, anchor="start"))

    # ── Stacked full-width protocol footer strips ────────────────────────────
    lbl_x = mx + 8.6
    val_x = mx + 61.0

    # Strip 1: Shaded outcomes strip (#E6E6E2, solid ink left rail)
    s1_y, s1_h = 311.5, 28.5
    body.append(rect(mx, s1_y, cw, s1_h, fill=SHADE, stroke=GRAY_DARK, sw=0.95))
    body.append(rect(mx, s1_y, 3.4, s1_h, fill=INK, stroke="none", sw=0))
    body.append(text(lbl_x, s1_y + 11.4, "Outcomes:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            val_x,
            s1_y + 11.4,
            "Held-out repository families and a later time split.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(text(lbl_x, s1_y + 22.4, "Measures:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            val_x,
            s1_y + 22.4,
            "Pass rate, fault checks, and amortized cost per validated outcome.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Strip 2: White dashed stop-rules and omitted-control strip
    s2_y, s2_h = 345.5, 28.5
    body.append(rect(mx, s2_y, cw, s2_h, fill=PAPER, stroke=INK, sw=1.00, dash="4.0,2.4"))
    body.append(text(lbl_x, s2_y + 11.4, "Stop rules:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            val_x,
            s2_y + 11.4,
            "Eval leakage, unauditable training terms, or retrieval-explained gain.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(text(lbl_x, s2_y + 22.4, "Scope note:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            val_x,
            s2_y + 22.4,
            "E-4 is not run. Generic-trajectory tuning arm is omitted (see text).",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # ── Bottom source pointer and null-result note ───────────────────────────
    foot_y = 384.6
    body.append(text(mx, foot_y, "See the sources in the caption.", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(right, foot_y, "Null outcome also informs the choice.", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch14" / "fig-14-4-e4-factorial-matrix"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert not re.search(r"\b[RXL]-[A-Z0-9-]+\b", src_text), "Ledger ID leaked into source SVG"
    assert "<image" not in src_text.lower(), "Raster image tag found in source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch14_e4_factorial: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
