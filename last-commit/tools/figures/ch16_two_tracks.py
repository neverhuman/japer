#!/usr/bin/env python3
"""Draw Figure 16-4: Separated pilot tracks versus the unrun joint first-artifact test.

Chapter 16 three-row evidence-boundary alignment diagram (Section 16.6.3) built
on tools/figures/theme.py:
- Four aligned column headings across the full 367.2 pt (5.10 in) printed text width:
  1. Input pool | 2. Emission or selection | 3. Held-out evaluation | 4. Status or gap.
- A single vertically aligned evidence-boundary seam runs between columns 2 and 3
  across all three rows:
  - Row 1 (Source-emission pilot, carried track, solid INK frame):
    10 synthetic regression tasks (warm pilot) -> solid INK arrow (bare shaft >= 12 pt)
    -> 13.26 ms median pre-compile return, 10 of 10 built, 0.394 s compile -> vertical
    dashed discontinuity seam stamped with bold double-slash break (//, zero connecting
    arrow; labeled "Break: different pilot designs, no shared link") -> dashed-gray
    separate box "Utility pilot (separate design, separate task track)" -> unlinked
    status tag "No single artifact; code link unavailable".
  - Row 2 (Learned first moves, carried track, solid INK frame):
    Proportional horizontal stacked bar starting strictly at 0 across 1,649 matched
    tasks versus a 473-recipe ensemble (spanning columns 1 and 2): solid ACCENT slice
    for 353 wins (about 21%), pure-vector 45-degree diagonally hatched TINT slice for
    247 closest losses (step = 5.0 pt, sw = 0.85 pt, zero <pattern> rasterization),
    and opaque PAPER slice for 1,049 other tasks (not shown in atlas). A crisp square
    bracket strictly spans the first 600 tasks (353 + 247), labeled "600-task atlas
    (selected by outcome)". Direct axis ticks mark 0, 600, 1,200, and 1,649, paired
    with an inline swatch readout. The vertical evidence-boundary seam breaks again
    with bold double slashes (//, zero connecting arrow) before two physically separated
    dashed sub-boxes keeping ranks out of 98 distinct: "Bounded probe: rank 7 of 98"
    and "Sealed first-move: rank 14 of 98", beside the status tag "Not a joint test;
    atlas selected by outcome; separate ranks; manuscript unseen".
  - Contrast rule separating carried split pilots above from the proposed unrun
    protocol below.
  - Row 3 (Experiment E-7: first-artifact test, dashed INK frame, inverted ACCENT/INK
    header badge "Unrun: pending [A-08]/[A-09]"):
    Four white-filled dashed boxes linked left-to-right by dashed ACCENT protocol arrows
    (every bare shaft >= 12 pt): "Unseen task families (frozen cohort)" -> "1 artifact
    hashed before judging (no retries)" -> crossing a thick solid black vertical wall
    capped by "Forbidden-feedback boundary" via a one-way portal opening -> "Novelty +
    utility and delivery on the same bytes" (accent dashed frame with bold doubled top
    bar for monochrome distinction) -> "Independent replay: Not run, [A-08] / [A-09]".
- Single-row monochrome-safe legend decoding the four structural symbols and a bordered
  two-line scope note directing readers to the sources in the caption.

All ledger IDs (R-*, X-*, L-*) stay in the caption and spec Data line; no em dashes
(U+2014) appear anywhere in the SVG source; all text uses Linux Biolinum O >= 8.0 pt;
every non-zero stroke-width is >= 0.85 pt (> 0.80 pt > KDP 0.75 pt floor).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    MIN_PT,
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

WIDTH_PT = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
HEIGHT_PT = 489.0  # fits one 7 x 10 in KDP page with caption (<= 545.0 pt)

EDGE_GAP = 0.70  # arrows start and terminate 0.70 pt clear of box edges
HEAD_LEN = 5.00  # filled triangular arrowhead length
HEAD_HALF_W = 2.75  # filled triangular arrowhead half-width
SHAFT_TUCK = 0.80  # tuck shaft into arrowhead base to prevent anti-alias seam
MIN_STROKE_PT = 0.80

TITLE = "Separated pilot tracks versus the joint E-7 test"
SUBTITLE = (
    "Two carried manuscripts split speed, selection, and utility; "
    "only E-7 tests all three on identical bytes"
)

CAPTION = (
    "Figure 16-4. Evidence boundaries of two carried author manuscripts contrasted "
    "with the unrun single-artifact protocol E-7, December 11, 2026 "
    "(R-EZ-01, R-EZ-02, R-EZ-03, R-OT-08, E-7)."
)

# Zero double quotes, curly braces, or em dashes in ALT (also reused as SVG <desc>).
ALT = (
    "A three-row evidence-boundary alignment diagram arranged beneath four numbered "
    "column headings: 1. Input pool, 2. Emission or selection, 3. Held-out evaluation, "
    "and 4. Status or gap. A vertical boundary seam runs between columns 2 and 3 across "
    "every row. Row 1, framed in solid black and tagged Carried track, shows a "
    "source-emission pilot from a first author manuscript: a box reading 10 synthetic "
    "regression tasks, warm pilot, connects by a solid black arrow to a shaded box "
    "reading 13.26 ms median pre-compile return, 10 of 10 built, 0.394 s compile. No "
    "arrow crosses the boundary seam; instead, a dashed vertical seam carries bold "
    "double diagonal slashes labeled Break: different pilot designs, no shared link. "
    "To the right sits a dashed gray box labeled Utility pilot, separate design, "
    "separate task track, beside an unlinked status tag reading No single artifact, "
    "code link unavailable. Row 2, framed in solid black and tagged Carried track, "
    "shows a learned first moves pilot from a second author manuscript spanning columns "
    "1 and 2 with a proportional horizontal stacked bar starting strictly at zero for "
    "1,649 matched tasks versus a 473-recipe ensemble, ticked at 0, 600, 1,200, and "
    "1,649. The bar divides into solid teal-accent 353 wins at about 21 percent, "
    "diagonally hatched light gray 247 closest losses, and white 1,049 other tasks not "
    "shown in the atlas. A square bracket spans strictly the first 600 tasks and reads "
    "600-task atlas, selected by outcome. An inline legend beneath the axis repeats the "
    "three slice counts. Another bold double-slash break with no arrow separates the "
    "bar from two physically disconnected dashed boxes holding separate evaluations: "
    "Bounded probe, rank 7 of 98, above Sealed first-move, rank 14 of 98, beside a "
    "status tag reading Not a joint test, atlas selected by outcome, separate ranks, "
    "manuscript unseen. A horizontal dashed divider notes that carried split pilots sit "
    "above and the proposed joint protocol, not yet run, sits below. Row 3, framed in "
    "dashed black with a prominent dark-bordered badge reading Unrun: pending A-08 and "
    "A-09, lays out the Experiment E-7 first-artifact test in four white dashed boxes "
    "joined left to right by dashed teal arrows: Unseen task families, frozen cohort, "
    "to 1 artifact hashed before judging, no retries, passing through a one-way portal "
    "in a thick solid black vertical wall capped Forbidden-feedback boundary, into a "
    "highlighted dashed box reading Novelty plus utility and delivery on the same bytes, "
    "and onward to Independent replay, marked Not run, pending A-08 and A-09. A bottom "
    "legend decodes linked pilot step, unlinked break, feedback boundary, and unrun "
    "protocol, above a bordered note stating that carried rows summarize prior author "
    "manuscripts not independently replayed, that E-7 is an unrun protocol pending "
    "clearance A-08 and A-09, and directing readers to the sources in the caption."
)

SPEC = """# Figure 16-4: {title}

- **Figure ID:** fig-16-4 (`figures/ch16/fig-16-4-two-tracks-single-shot.svg`)
- **Title:** {title}
- **Kind:** three-row evidence-boundary alignment diagram with embedded proportional stacked bar starting at zero (all horizontal sentence-case labels in Linux Biolinum O at least 8.0 pt, pure-vector diagonal hatching, monochrome-safe redundant encodings; `docs/04-format.md`, Figures)
- **Section:** 16.6.3 (What neither has shown yet, `s06-search-in-the-weights.md`)
- **Purpose:** show why neither carried author manuscript in Section 16.6 establishes the joint claim of first commitment, novelty, delivery, and held-out utility on a single artifact, contrasted directly against the unrun single-artifact protocol E-7 (`GAP-19`, `B-10`)
- **Data:** `R-EZ-01`, `R-EZ-02`, `R-EZ-03`, `R-OT-08` (dagger carried author manuscripts; not independently replayed), `E-7` (not run; pending clearance `[A-08]`/`[A-09]`, companion `[A-07]`); proportional bar counts in Row 2: `353` wins (`353 / 1,649`, about 21%), `247` closest losses (`353 + 247 = 600` outcome-selected atlas), `1,049` other tasks, total `1,649` matched tasks versus `473`-recipe ensemble; separate ranks out of `98`: bounded probe `7/98` (`R-OT-08`) and sealed first-move `14/98` (`R-EZ-03`); Row 1 warm pilot: `10` synthetic regression tasks, median `13.26 ms` pre-compile return, `10/10` built, median optimized compile `0.394 s`; December 11, 2026
- **Elements:** opaque white backdrop (`367.2 pt` wide by `489.0 pt` tall); title (`10.0 pt` bold), single-line subtitle (`8.0 pt`), and `1.00 pt` black header rule; four aligned numbered column header tiles (`1. Input pool`, `2. Emission or selection`, `3. Held-out evaluation`, `4. Status or gap`) above three vertically stacked rounded row frames aligned along a single column 2-to-3 evidence-boundary seam (`x = 178.0 pt`). Row 1 (`Source-emission pilot`, solid `1.05 pt` black frame, `Carried track` pill): `10 synthetic regression tasks (warm pilot)` connected by a solid `1.25 pt` black arrow (`13.2 pt` bare shaft) to `13.26 ms median pre-compile return / 10 of 10 built / 0.394 s compile`; dashed vertical seam stamped with bold double diagonal slashes (`//`, zero connecting arrow) and centered knockout pill `Break: different pilot designs, no shared link`; dashed dark-gray box `Utility pilot (separate design, separate task track)`; unlinked tinted status card with `3.2 pt` black left bar reading `No single artifact / Code link unavailable`. Row 2 (`Learned first moves`, solid `1.05 pt` black frame, `Carried track` pill): proportional horizontal stacked bar across columns 1 and 2 (`158.2 pt` full width = `1,649` matched tasks vs. `473`-recipe ensemble, axis starting strictly at `0` with ticks at `0`, `600`, `1,200`, `1,649`): solid accent (`#16697A`) `353` wins (about 21%, `33.87 pt`), pure-vector 45-degree diagonally hatched light-tint (`step = 5.0 pt`, `sw = 0.85 pt`) `247` closest losses (`23.70 pt`), and opaque white `1,049 other / not in atlas` (`100.64 pt`); exact square bracket over `0` to `600` labeled `600-task atlas (selected by outcome)` plus inline three-swatch readout; bold double-slash break (`//`, zero connecting arrow) with centered pill `Break: separate tracks`; two physically separated dashed dark-gray sub-boxes reading `Bounded probe / rank 7 of 98` and `Sealed first-move / rank 14 of 98` divided by `separate eval`; unlinked tinted status card reading `Not a joint test / Atlas selected by outcome; separate ranks; manuscript unseen`. Horizontal dashed separator with knockout banner `Above: carried split pilots | Below: proposed protocol (not run)`. Row 3 (`Experiment E-7: first-artifact test`, dashed `1.20 pt` black frame, inverted accent-filled black-bordered pill `Unrun: pending [A-08]/[A-09]`): four white-filled dashed boxes (`Unseen task families (frozen cohort)`, `1 artifact hashed before judging (no retries)`, highlighted dashed accent box with doubled top bar `Novelty + utility and delivery on the same bytes`, and `Independent replay / Not run / [A-08] / [A-09]`) linked by dashed accent arrows (`13.2 pt`, `17.2 pt`, and `13.2 pt` bare shafts); middle arrow passes through a framed one-way portal crossing a thick `3.2 pt` solid black vertical wall capped flush by bordered pill `Forbidden-feedback boundary`, above note `One-way hash crossing only; single emission vs. declared-budget baselines`. Single-row legend (`Linked pilot step`, `Unlinked break`, `Feedback boundary`, `Unrun protocol`) and bordered two-line scope note summarizing carried status, unrun clearance `[A-08]/[A-09]`, and `See the sources in the caption.`
- **The one thing to see:** Rows 1 and 2 carry structural breaks separating speed, unbiased selection, and held-out utility; only the dashed, unrun Row 3 tests delivery, novelty, and held-out utility on the same committed bytes.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch16_two_tracks.py`. Do not redraw or relabel; change the generator.
"""

# Track every horizontal arrow drawn so _self_check enforces bare shaft >= 12.0 pt.
_ARROW_SHAFTS: list[tuple[str, float]] = []


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector triangle with zero stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def h_arrow(
    x_box_left: float,
    x_box_right: float,
    y: float,
    label: str,
    color: str = INK,
    sw: float = 1.25,
    dash: str = "",
    head_len: float = HEAD_LEN,
    head_half_w: float = HEAD_HALF_W,
) -> list[str]:
    """Draw a left-to-right arrow clearing both facing box edges by EDGE_GAP."""
    x_start = x_box_left + EDGE_GAP
    x_tip = x_box_right - EDGE_GAP
    x_base = x_tip - head_len
    bare_shaft = x_base - x_start
    assert bare_shaft >= 12.0, f"arrow {label!r} bare shaft {bare_shaft:.2f} pt < 12.0 pt"
    _ARROW_SHAFTS.append((label, bare_shaft))
    x_shaft_end = x_base + SHAFT_TUCK
    return [
        line(x_start, y, x_shaft_end, y, stroke=color, sw=sw, dash=dash),
        filled_triangle(
            [(x_base, y - head_half_w), (x_base, y + head_half_w), (x_tip, y)],
            fill=color,
        ),
    ]


def rect_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.65,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal hatching lines inside a rectangle."""
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    if x1 <= x0 or y1 <= y0:
        return []
    out: list[str] = []
    # Lines of constant c = px + py (up-right 45-degree diagonals).
    c_min = x0 + y0
    c_max = x1 + y1
    c = c_min + step * 0.65
    while c < c_max - 0.2:
        pts: list[tuple[float, float]] = []
        # Intersect with left edge px = x0
        py = c - x0
        if y0 <= py <= y1:
            pts.append((x0, py))
        # Intersect with right edge px = x1
        py = c - x1
        if y0 <= py <= y1:
            pts.append((x1, py))
        # Intersect with top edge py = y0
        px = c - y0
        if x0 < px < x1:
            pts.append((px, y0))
        # Intersect with bottom edge py = y1
        px = c - y1
        if x0 < px < x1:
            pts.append((px, y1))
        if len(pts) >= 2:
            pts.sort()
            p0, p1 = pts[0], pts[-1]
            if ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** 0.5 >= 1.2:
                out.append(line(p0[0], p0[1], p1[0], p1[1], stroke=stroke, sw=sw))
        c += step
    return out


def top_rounded_strip(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Path filling a rectangle with only the top-left and top-right corners rounded."""
    d = (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def left_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Path filling a narrow left accent strip with rounded outer left corners."""
    rc = min(r, w)
    d = (
        f"M{x + rc:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x + rc:.2f},{y + h:.2f} "
        f"A{rc:.2f},{rc:.2f} 0 0 1 {x:.2f},{y + h - rc:.2f} "
        f"L{x:.2f},{y + rc:.2f} "
        f"A{rc:.2f},{rc:.2f} 0 0 1 {x + rc:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def row_badge_num(cx: float, cy: float, num: str, fill: str = INK, fg: str = PAPER, stroke: str = "none", sw: float = 0.0) -> list[str]:
    """Draw a compact circled row numeral with >= 8.0 pt bold typography."""
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="6.10" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>',
        text(cx, cy + 2.75, num, size=8.0, weight="bold", fill=fg, anchor="middle"),
    ]


def double_slash_break(cx: float, cy: float, y_top: float, y_bot: float) -> list[str]:
    """Draw a vertical dashed discontinuity seam stamped with bold // break slashes."""
    out: list[str] = [
        line(cx, y_top, cx, y_bot, stroke=GRAY_DARK, sw=0.95, dash="3.0,2.4"),
        rect(cx - 7.8, cy - 8.2, 15.6, 16.4, fill=PAPER, stroke="none", sw=0, rx=1.5),
    ]
    dx = 3.6
    dy = 6.4
    sep = 2.65
    for offset in (-sep, sep):
        out.append(line(cx + offset - dx, cy + dy, cx + offset + dx, cy - dy, stroke=INK, sw=1.80))
    return out


def centered_lines(
    cx: float,
    y_center: float,
    lines: list[tuple[str, float, str, str, str]],
    leading: float = 9.9,
) -> list[str]:
    """Center a vertical stack of (label, size, weight, fill, style) tuples on y_center."""
    n = len(lines)
    total_h = (n - 1) * leading
    first_mid = y_center - total_h / 2.0
    out: list[str] = []
    for i, (s, size, weight, fill, style) in enumerate(lines):
        # Baseline offset tuned for Linux Biolinum O cap/x-height optical centering.
        baseline = first_mid + i * leading + size * 0.34
        out.append(text(cx, baseline, s, size=size, weight=weight, fill=fill, anchor="middle", style=style))
    return out


def draw() -> str:
    _ARROW_SHAFTS.clear()
    W, H = WIDTH_PT, HEIGHT_PT
    mx = 3.0
    cw = W - 2 * mx  # 361.2 pt (3.0 .. 364.2)

    # Aligned four-column layout inside row frames (5.0 pt inner side margins).
    x1, w1 = 8.0, 62.0     # 8.0 .. 70.0   (Input pool)
    g12 = 19.6             # 70.0 .. 89.6  (bare arrow shaft = 13.2 pt)
    x2, w2 = 89.6, 76.6    # 89.6 .. 166.2 (Emission or selection)
    g23 = 23.6             # 166.2 .. 189.8 (aligned boundary seam at 178.0; bare shaft = 17.2 pt)
    x3, w3 = 189.8, 75.4   # 189.8 .. 265.2 (Held-out evaluation)
    g34 = 19.6             # 265.2 .. 284.8 (bare arrow shaft = 13.2 pt in Row 3)
    x4, w4 = 284.8, 74.4   # 284.8 .. 359.2 (Status or gap)

    assert abs((x1 + w1 + g12 + w2 + g23 + w3 + g34 + w4) - (W - mx - 5.0)) < 0.01
    seam_x = x2 + w2 + g23 / 2.0   # 178.00
    div34_x = x3 + w3 + g34 / 2.0  # 275.00
    c1 = x1 + w1 / 2.0
    c2 = x2 + w2 / 2.0
    c3 = x3 + w3 / 2.0
    c4 = x4 + w4 / 2.0
    bar_w = 3.2  # monochrome left accent bar on carried status cards
    c4_bar = x4 + bar_w + (w4 - bar_w) / 2.0

    body: list[str] = []

    # Opaque white backdrop covering the entire viewport (zero stroke).
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header block ─────────────────────────────────────────────────────────
    body.append(text(mx, 16.8, TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 28.4, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 34.8, W - mx, 34.8, stroke=INK, sw=1.00))

    # ── Aligned four-column header strip ─────────────────────────────────────
    ch_y, ch_h = 41.2, 23.4
    col_headers = [
        (x1, w1, c1, ["1. Input", "pool"]),
        (x2, w2, c2, ["2. Emission", "or selection"]),
        (x3, w3, c3, ["3. Held-out", "evaluation"]),
        (x4, w4, c4, ["4. Status", "or gap"]),
    ]
    for hx, hw, hcx, hlines in col_headers:
        body.append(rect(hx, ch_y, hw, ch_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.0))
        body.extend(
            centered_lines(
                hcx,
                ch_y + ch_h / 2.0,
                [(s, 8.0, "bold", INK, "normal") for s in hlines],
                leading=9.4,
            )
        )
    # Subtle pointer marking the aligned evidence-boundary column seam.
    body.append(
        filled_triangle(
            [(seam_x - 3.6, ch_y + ch_h + 1.4), (seam_x + 3.6, ch_y + ch_h + 1.4), (seam_x, ch_y + ch_h + 5.6)],
            fill=INK,
        )
    )
    # Subtle continuity line showing the aligned seam behind the three row gaps.
    body.append(line(seam_x, 168.5, seam_x, 176.5, stroke=GRAY_LIGHT, sw=0.90))

    # ── Row 1: Source-emission pilot (carried track) ─────────────────────────
    r1_y, r1_h = 72.0, 96.5
    r1_hh = 18.8
    body.append(rect(mx, r1_y, cw, r1_h, fill=PAPER, stroke="none", sw=0, rx=3.0))
    body.append(top_rounded_strip(mx, r1_y, cw, r1_hh, 3.0, TINT))
    body.append(line(mx, r1_y + r1_hh, mx + cw, r1_y + r1_hh, stroke=GRAY_DARK, sw=0.85))
    body.extend(row_badge_num(mx + 11.2, r1_y + r1_hh / 2.0, "1", fill=INK, fg=PAPER))
    body.append(
        f'<text x="{mx + 21.0:.2f}" y="{r1_y + 12.2:.2f}" font-family="Linux Biolinum O" '
        f'font-size="8.4" fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Source-emission pilot</tspan>&#160;&#160;'
        f'<tspan font-size="8.0" fill="{GRAY_DARK}">(first author manuscript)</tspan></text>'
    )
    # Right status pill
    p1_w, p1_h = 62.0, 12.6
    p1_x, p1_y = x4 + w4 - p1_w, r1_y + (r1_hh - p1_h) / 2.0
    body.append(rect(p1_x, p1_y, p1_w, p1_h, fill=PAPER, stroke=INK, sw=0.85, rx=2.0))
    body.append(text(p1_x + p1_w / 2.0, p1_y + 9.0, "Carried track", size=8.0, weight="bold", fill=INK))

    ym1 = r1_y + 49.0  # 121.0
    # Col 1: Input pool
    b11_y, b11_h = ym1 - 22.8, 45.6
    body.append(rect(x1, b11_y, w1, b11_h, fill=PAPER, stroke=INK, sw=0.95, rx=2.2))
    body.extend(
        centered_lines(
            c1,
            ym1,
            [
                ("10 synthetic", 8.0, "bold", INK, "normal"),
                ("regression", 8.0, "normal", INK, "normal"),
                ("tasks", 8.0, "normal", INK, "normal"),
                ("(warm pilot)", 8.0, "normal", GRAY_DARK, "italic"),
            ],
            leading=9.6,
        )
    )
    # Arrow Col 1 -> Col 2
    body.extend(h_arrow(x1 + w1, x2, ym1, "row1_c1_c2", color=INK, sw=1.25))

    # Col 2: Emission / selection
    b12_y, b12_h = ym1 - 24.4, 48.8
    body.append(rect(x2, b12_y, w2, b12_h, fill=TINT, stroke=INK, sw=1.05, rx=2.2))
    body.extend(
        centered_lines(
            c2,
            b12_y + 12.2,
            [
                ("13.26 ms median", 8.0, "bold", INK, "normal"),
                ("pre-compile", 8.0, "normal", GRAY_DARK, "normal"),
            ],
            leading=9.3,
        )
    )
    body.append(line(x2 + 6.5, b12_y + 24.4, x2 + w2 - 6.5, b12_y + 24.4, stroke=GRAY_LIGHT, sw=0.85))
    body.extend(
        centered_lines(
            c2,
            b12_y + 36.6,
            [
                ("10 of 10 built", 8.0, "normal", INK, "normal"),
                ("0.394 s compile", 8.0, "normal", GRAY_DARK, "normal"),
            ],
            leading=9.3,
        )
    )

    # Gap 2-3: Structural double-slash break (NO connecting arrow!)
    body.extend(double_slash_break(seam_x, ym1, r1_y + r1_hh + 4.5, r1_y + r1_h - 17.5))
    # Clear horizontal knockout pill seated centered beneath the seam in Row 1's bottom margin
    bp1_w, bp1_h = 178.0, 12.8
    bp1_x, bp1_y = seam_x - bp1_w / 2.0, r1_y + r1_h - 16.5
    body.append(rect(bp1_x, bp1_y, bp1_w, bp1_h, fill=PAPER, stroke=INK, sw=0.85, rx=2.0))
    body.append(
        text(
            seam_x,
            bp1_y + 9.0,
            "Break: different pilot designs, no shared link",
            size=8.0,
            weight="bold",
            fill=INK,
        )
    )

    # Col 3: Separate utility pilot
    b13_y, b13_h = ym1 - 22.8, 45.6
    body.append(rect(x3, b13_y, w3, b13_h, fill=PAPER, stroke=GRAY_DARK, sw=1.00, dash="3.8,2.4", rx=2.2))
    body.extend(
        centered_lines(
            c3,
            ym1,
            [
                ("Utility pilot", 8.0, "bold", INK, "normal"),
                ("(separate design,", 8.0, "normal", GRAY_DARK, "normal"),
                ("separate track)", 8.0, "normal", GRAY_DARK, "normal"),
            ],
            leading=10.2,
        )
    )

    # Gap 3-4: Unlinked vertical hairline divider
    body.append(line(div34_x, b11_y + 1.5, div34_x, b11_y + b11_h - 1.5, stroke=GRAY_LIGHT, sw=0.85))

    # Col 4: Audit gap tag (left solid bar)
    b14_y, b14_h = ym1 - 24.4, 48.8
    body.append(rect(x4, b14_y, w4, b14_h, fill=TINT, stroke="none", sw=0, rx=2.2))
    body.append(left_rounded_bar(x4, b14_y, bar_w, b14_h, 2.2, INK))
    body.append(rect(x4, b14_y, w4, b14_h, fill="none", stroke=INK, sw=0.95, rx=2.2))
    body.extend(
        centered_lines(
            c4_bar,
            ym1,
            [
                ("No single", 8.0, "bold", INK, "normal"),
                ("artifact", 8.0, "bold", INK, "normal"),
                ("Code link", 8.0, "normal", GRAY_DARK, "normal"),
                ("unavailable", 8.0, "normal", GRAY_DARK, "normal"),
            ],
            leading=9.6,
        )
    )
    # Outer crisp frame stroked last so strip fills stay flush inside corners.
    body.append(rect(mx, r1_y, cw, r1_h, fill="none", stroke=INK, sw=1.05, rx=3.0))

    # ── Row 2: Learned first moves (carried track, proportional bar) ─────────
    r2_y, r2_h = 176.5, 121.0
    r2_hh = 18.8
    body.append(rect(mx, r2_y, cw, r2_h, fill=PAPER, stroke="none", sw=0, rx=3.0))
    body.append(top_rounded_strip(mx, r2_y, cw, r2_hh, 3.0, TINT))
    body.append(line(mx, r2_y + r2_hh, mx + cw, r2_y + r2_hh, stroke=GRAY_DARK, sw=0.85))
    body.extend(row_badge_num(mx + 11.2, r2_y + r2_hh / 2.0, "2", fill=INK, fg=PAPER))
    body.append(
        f'<text x="{mx + 21.0:.2f}" y="{r2_y + 12.2:.2f}" font-family="Linux Biolinum O" '
        f'font-size="8.4" fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Learned first moves</tspan>&#160;&#160;'
        f'<tspan font-size="8.0" fill="{GRAY_DARK}">(second author manuscript)</tspan></text>'
    )
    p2_x, p2_y = x4 + w4 - p1_w, r2_y + (r2_hh - p1_h) / 2.0
    body.append(rect(p2_x, p2_y, p1_w, p1_h, fill=PAPER, stroke=INK, sw=0.85, rx=2.0))
    body.append(text(p2_x + p1_w / 2.0, p2_y + 9.0, "Carried track", size=8.0, weight="bold", fill=INK))

    # Proportional segmented bar spanning Col 1 + Gap 1-2 + Col 2 (total = 1,649 tasks, zero origin).
    total_n = 1649.0
    wins_n = 353.0
    loss_n = 247.0
    atlas_n = wins_n + loss_n  # 600.0
    other_n = total_n - atlas_n  # 1049.0

    bx = x1
    bw = (x2 + w2) - x1  # 158.2 pt
    by = r2_y + 52.0     # 228.5
    bh = 22.0            # 228.5 .. 250.5

    w_wins = bw * (wins_n / total_n)    # 33.87 pt
    w_loss = bw * (loss_n / total_n)    # 23.70 pt
    w_atlas = w_wins + w_loss           # 57.56 pt
    w_other = bw * (other_n / total_n)  # 100.64 pt

    body.append(
        text(
            bx,
            r2_y + 28.8,
            "1,649 matched tasks vs. 473-recipe ensemble",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Exact square bracket over strictly the first 600 outcome-selected tasks (x = bx .. bx + w_atlas).
    brk_top = by - 7.8
    brk_bot = by - 2.2
    brk_mid = bx + w_atlas / 2.0
    body.append(
        path(
            f"M{bx + 0.45:.2f},{brk_bot:.2f} L{bx + 0.45:.2f},{brk_top:.2f} "
            f"L{bx + w_atlas:.2f},{brk_top:.2f} L{bx + w_atlas:.2f},{brk_bot:.2f}",
            stroke=INK,
            sw=0.95,
        )
    )
    body.append(line(brk_mid, brk_top, brk_mid, brk_top - 3.0, stroke=INK, sw=0.95))
    body.append(
        text(
            bx,
            r2_y + 39.2,
            "600-task atlas (selected by outcome)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Slice 1: 353 wins (solid ACCENT, white bold numeral)
    body.append(rect(bx, by, w_wins, bh, fill=ACCENT, stroke=INK, sw=0.95))
    body.append(text(bx + w_wins / 2.0, by + 13.7, "353", size=8.0, weight="bold", fill=PAPER))

    # Slice 2: 247 closest losses (opaque TINT + diagonal vector hatch + crisp white knockout halo)
    x_loss = bx + w_wins
    body.append(rect(x_loss, by, w_loss, bh, fill=TINT, stroke="none", sw=0))
    body.extend(rect_diag_hatch(x_loss, by, w_loss, bh, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.6))
    body.append(rect(x_loss, by, w_loss, bh, fill="none", stroke=INK, sw=0.95))
    halo_w, halo_h = 16.4, 9.8
    body.append(
        rect(
            x_loss + (w_loss - halo_w) / 2.0,
            by + (bh - halo_h) / 2.0,
            halo_w,
            halo_h,
            fill=PAPER,
            stroke="none",
            sw=0,
            rx=1.0,
        )
    )
    body.append(text(x_loss + w_loss / 2.0, by + 13.7, "247", size=8.0, weight="bold", fill=INK))

    # Slice 3: 1,049 other tasks (pure white PAPER)
    x_other = bx + w_atlas
    body.append(rect(x_other, by, w_other, bh, fill=PAPER, stroke=INK, sw=0.95))
    body.extend(
        centered_lines(
            x_other + w_other / 2.0,
            by + bh / 2.0,
            [
                ("1,049 other", 8.0, "bold", INK, "normal"),
                ("not in atlas", 8.0, "normal", GRAY_DARK, "normal"),
            ],
            leading=9.0,
        )
    )

    # Emphasize the 600-task atlas boundary cut line.
    body.append(line(x_other, by - 1.2, x_other, by + bh + 1.2, stroke=INK, sw=1.35))

    # Axis ticks strictly starting at 0.
    tick_specs = [
        (0.0, "0", "start"),
        (600.0, "600", "middle"),
        (1200.0, "1,200", "middle"),
        (1649.0, "1,649", "end"),
    ]
    for val, lbl, anch in tick_specs:
        tx = bx + bw * (val / total_n)
        body.append(line(tx, by + bh, tx, by + bh + 3.2, stroke=INK, sw=0.85))
        body.append(text(tx, by + bh + 10.6, lbl, size=8.0, fill=GRAY_DARK, anchor=anch))

    # Compact two-line swatch key directly decoding the three proportional bar slices.
    sk_y1 = r2_y + 95.8
    sk_y2 = r2_y + 109.2
    sw_w, sw_h = 9.6, 7.6
    # Swatch A: 353 wins (about 21%)
    body.append(rect(bx, sk_y1 - 6.1, sw_w, sw_h, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(bx + sw_w + 2.8, sk_y1, "353 wins (about 21%)", size=8.0, fill=INK, anchor="start"))
    # Swatch B: 247 closest losses (wide enough for crisp dual diagonal hatch lines at step=5.0 pt)
    bx_l2 = bx + 86.2
    body.append(rect(bx_l2, sk_y1 - 6.1, sw_w, sw_h, fill=TINT, stroke="none", sw=0))
    body.extend(rect_diag_hatch(bx_l2, sk_y1 - 6.1, sw_w, sw_h, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.45))
    body.append(rect(bx_l2, sk_y1 - 6.1, sw_w, sw_h, fill="none", stroke=INK, sw=0.85))
    body.append(text(bx_l2 + sw_w + 2.8, sk_y1, "247 closest losses", size=8.0, fill=INK, anchor="start"))
    # Swatch C: 1,049 other tasks (kept compact so the Break pill centers strictly on seam_x)
    body.append(rect(bx, sk_y2 - 6.1, sw_w, sw_h, fill=PAPER, stroke=INK, sw=0.85))
    body.append(
        text(
            bx + sw_w + 2.8,
            sk_y2,
            "1,049 other (not in atlas)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Gap 2-3: Structural double-slash break (NO connecting arrow!)
    ym2 = r2_y + 62.0  # 238.5
    body.extend(double_slash_break(seam_x, ym2, r2_y + r2_hh + 6.0, r2_y + r2_h - 17.6))
    # Knockout tag centered strictly on the aligned boundary seam (seam_x = 178.0 pt)
    bp2_w, bp2_h = 96.0, 12.8
    bp2_x, bp2_y = seam_x - bp2_w / 2.0, r2_y + r2_h - 16.8
    body.append(rect(bp2_x, bp2_y, bp2_w, bp2_h, fill=PAPER, stroke=INK, sw=0.85, rx=2.0))
    body.append(text(seam_x, bp2_y + 9.0, "Break: separate tracks", size=8.0, weight="bold", fill=INK))

    # Col 3: Two physically separated dashed boxes for distinct ranks out of 98.
    b23a_y, b23_h = r2_y + 26.5, 29.0
    body.append(rect(x3, b23a_y, w3, b23_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, dash="3.8,2.4", rx=2.0))
    body.extend(
        centered_lines(
            c3,
            b23a_y + b23_h / 2.0,
            [
                ("Bounded probe", 8.0, "bold", INK, "normal"),
                ("rank 7 of 98", 8.0, "normal", INK, "normal"),
            ],
            leading=9.6,
        )
    )
    sep_y = b23a_y + b23_h + 6.5
    body.append(line(x3 + 3.0, sep_y, x3 + 12.0, sep_y, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c3, sep_y + 2.6, "separate eval", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(line(x3 + w3 - 12.0, sep_y, x3 + w3 - 3.0, sep_y, stroke=GRAY_LIGHT, sw=0.85))

    b23b_y = b23a_y + b23_h + 13.0
    body.append(rect(x3, b23b_y, w3, b23_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, dash="3.8,2.4", rx=2.0))
    body.extend(
        centered_lines(
            c3,
            b23b_y + b23_h / 2.0,
            [
                ("Sealed first-move", 8.0, "bold", INK, "normal"),
                ("rank 14 of 98", 8.0, "normal", INK, "normal"),
            ],
            leading=9.6,
        )
    )

    # Gap 3-4: Unlinked vertical hairline divider
    body.append(line(div34_x, b23a_y + 1.5, div34_x, b23b_y + b23_h - 1.5, stroke=GRAY_LIGHT, sw=0.85))

    # Col 4: Audit gap tag (left solid bar)
    b24_y = b23a_y
    b24_h = (b23b_y + b23_h) - b23a_y  # 71.0 pt
    body.append(rect(x4, b24_y, w4, b24_h, fill=TINT, stroke="none", sw=0, rx=2.2))
    body.append(left_rounded_bar(x4, b24_y, bar_w, b24_h, 2.2, INK))
    body.append(rect(x4, b24_y, w4, b24_h, fill="none", stroke=INK, sw=0.95, rx=2.2))
    body.extend(
        centered_lines(
            c4_bar,
            b24_y + b24_h / 2.0,
            [
                ("Not a joint test", 8.0, "bold", INK, "normal"),
                ("Atlas selected", 8.0, "normal", GRAY_DARK, "normal"),
                ("by outcome;", 8.0, "normal", GRAY_DARK, "normal"),
                ("separate ranks;", 8.0, "normal", GRAY_DARK, "normal"),
                ("manuscript", 8.0, "normal", GRAY_DARK, "normal"),
                ("unseen", 8.0, "normal", GRAY_DARK, "normal"),
            ],
            leading=9.7,
        )
    )
    body.append(rect(mx, r2_y, cw, r2_h, fill="none", stroke=INK, sw=1.05, rx=3.0))

    # ── Divider separating carried pilots above from unrun protocol below ────
    mid_div_y = 310.0
    body.append(line(mx, mid_div_y, W - mx, mid_div_y, stroke=GRAY_DARK, sw=0.90, dash="2.8,2.4"))
    ko_w, ko_h = 264.0, 12.6
    body.append(rect(W / 2.0 - ko_w / 2.0, mid_div_y - ko_h / 2.0, ko_w, ko_h, fill=PAPER, stroke="none", sw=0))
    body.append(
        text(
            W / 2.0,
            mid_div_y + 2.7,
            "Above: split pilots  |  Below: E-7 joint protocol (Ch. 17 pilot)",
            size=8.0,
            weight="bold",
            fill=GRAY_DARK,
        )
    )

    # ── Row 3: Experiment E-7 protocol (UNRUN / PENDING [A-08]/[A-09]) ───────
    r3_y, r3_h = 322.5, 106.0
    r3_hh = 19.2
    body.append(rect(mx, r3_y, cw, r3_h, fill=PAPER, stroke="none", sw=0, rx=3.0))
    body.append(line(mx + 1.0, r3_y + r3_hh, mx + cw - 1.0, r3_y + r3_hh, stroke=INK, sw=0.90, dash="4.4,2.6"))
    body.extend(row_badge_num(mx + 11.2, r3_y + r3_hh / 2.0, "3", fill=PAPER, fg=INK, stroke=INK, sw=1.05))
    body.append(
        f'<text x="{mx + 21.0:.2f}" y="{r3_y + 12.5:.2f}" font-family="Linux Biolinum O" '
        f'font-size="8.4" fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Experiment E-7: first-artifact test</tspan>&#160;&#160;'
        f'<tspan font-size="8.0" fill="{GRAY_DARK}">(protocol)</tspan></text>'
    )
    # High-contrast inverted pill clearly flagging UNRUN / PENDING [A-08]/[A-09]
    p3_w, p3_h = 122.0, 13.0
    p3_x, p3_y = x4 + w4 - p3_w, r3_y + (r3_hh - p3_h) / 2.0
    body.append(rect(p3_x, p3_y, p3_w, p3_h, fill=ACCENT, stroke=INK, sw=1.00, rx=2.0))
    body.append(
        text(
            p3_x + p3_w / 2.0,
            p3_y + 9.2,
            "4-arm pilot; human arm open",
            size=8.0,
            weight="bold",
            fill=PAPER,
        )
    )

    ym3 = r3_y + 63.5  # 386.0
    b3_y, b3_h = ym3 - 24.0, 48.0  # 362.0 .. 410.0

    # Bordered opaque white banner capping the Forbidden-feedback boundary wall flush.
    fb_w, fb_h = 128.0, 12.8
    fb_x, fb_y = seam_x - fb_w / 2.0, r3_y + 21.8

    # Thick solid black vertical Forbidden-feedback boundary wall aligned on seam_x.
    wall_top = fb_y + fb_h
    wall_bot = r3_y + 91.2
    wall_w = 3.2
    portal_half = 4.2
    body.append(rect(seam_x - wall_w / 2.0, wall_top, wall_w, (ym3 - portal_half) - wall_top, fill=INK, stroke="none", sw=0))
    body.append(rect(seam_x - wall_w / 2.0, ym3 + portal_half, wall_w, wall_bot - (ym3 + portal_half), fill=INK, stroke="none", sw=0))
    # Wall bottom endcap + one-way portal lintels
    body.append(line(seam_x - 4.8, wall_bot, seam_x + 4.8, wall_bot, stroke=INK, sw=1.25))
    body.append(line(seam_x - 4.2, ym3 - portal_half, seam_x + 4.2, ym3 - portal_half, stroke=INK, sw=1.15))
    body.append(line(seam_x - 4.2, ym3 + portal_half, seam_x + 4.2, ym3 + portal_half, stroke=INK, sw=1.15))

    body.append(rect(fb_x, fb_y, fb_w, fb_h, fill=PAPER, stroke=INK, sw=1.00, rx=1.8))
    body.append(text(seam_x, fb_y + 9.1, "Forbidden-feedback boundary", size=8.0, weight="bold", fill=INK))

    # Row 3 Col 1 (dashed white box)
    body.append(rect(x1, b3_y, w1, b3_h, fill=PAPER, stroke=INK, sw=0.95, dash="4.0,2.4", rx=2.2))
    body.extend(
        centered_lines(
            c1,
            ym3,
            [
                ("Unseen task", 8.0, "bold", INK, "normal"),
                ("families", 8.0, "bold", INK, "normal"),
                ("(frozen", 8.0, "normal", GRAY_DARK, "normal"),
                ("cohort)", 8.0, "normal", GRAY_DARK, "normal"),
            ],
            leading=9.6,
        )
    )

    # Dashed ACCENT arrow Col 1 -> Col 2
    body.extend(h_arrow(x1 + w1, x2, ym3, "row3_c1_c2", color=ACCENT, sw=1.40, dash="4.0,2.0"))

    # Row 3 Col 2 (dashed white box)
    body.append(rect(x2, b3_y, w2, b3_h, fill=PAPER, stroke=INK, sw=0.95, dash="4.0,2.4", rx=2.2))
    body.extend(
        centered_lines(
            c2,
            ym3,
            [
                ("1 artifact", 8.0, "bold", INK, "normal"),
                ("hashed before", 8.0, "normal", INK, "normal"),
                ("judging", 8.0, "normal", INK, "normal"),
                ("(no retries)", 8.0, "normal", GRAY_DARK, "italic"),
            ],
            leading=9.6,
        )
    )

    # Unbroken dashed ACCENT arrow crossing through the Forbidden-feedback portal
    body.extend(h_arrow(x2 + w2, x3, ym3, "row3_c2_c3_portal", color=ACCENT, sw=1.45, dash="4.2,2.0"))

    # Row 3 Col 3 (dashed white box with ACCENT outline + doubled inner top dashed bar for B&W)
    body.append(rect(x3, b3_y, w3, b3_h, fill=PAPER, stroke=ACCENT, sw=1.20, dash="4.0,2.2", rx=2.2))
    body.append(line(x3 + 3.0, b3_y + 3.2, x3 + w3 - 3.0, b3_y + 3.2, stroke=INK, sw=0.95, dash="4.0,2.2"))
    body.extend(
        centered_lines(
            c3,
            ym3 + 0.8,
            [
                ("Novelty + utility", 8.0, "bold", INK, "normal"),
                ("and delivery on", 8.0, "normal", INK, "normal"),
                ("the same bytes", 8.0, "bold", ACCENT, "normal"),
            ],
            leading=10.2,
        )
    )

    # Dashed ACCENT arrow Col 3 -> Col 4
    body.extend(h_arrow(x3 + w3, x4, ym3, "row3_c3_c4", color=ACCENT, sw=1.40, dash="4.0,2.0"))

    # Row 3 Col 4 (dashed white box)
    body.append(rect(x4, b3_y, w4, b3_h, fill=PAPER, stroke=INK, sw=0.95, dash="4.0,2.4", rx=2.2))
    body.extend(
        centered_lines(
            c4,
            ym3,
            [
                ("Independent", 8.0, "bold", INK, "normal"),
                ("replay", 8.0, "bold", INK, "normal"),
                ("Replay open", 8.0, "bold", ACCENT, "normal"),
                ("(Ch. 17 pilot)", 8.0, "normal", GRAY_DARK, "normal"),
            ],
            leading=9.6,
        )
    )

    # Quiet centered bottom annotation inside Row 3
    body.append(
        text(
            W / 2.0,
            r3_y + r3_h - 4.6,
            "One-way hash crossing only; single emission vs. declared-budget baselines",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
        )
    )

    # Outer dashed Row 3 frame (clearly distinct from Rows 1 and 2 solid frames in B&W).
    body.append(rect(mx, r3_y, cw, r3_h, fill="none", stroke=INK, sw=1.20, dash="5.4,2.8", rx=3.0))

    # ── Single-row monochrome-safe legend ────────────────────────────────────
    leg_yc = 443.2
    leg_ty = leg_yc + 2.7

    # 1. Linked pilot step
    lx1 = 6.0
    body.append(line(lx1, leg_yc, lx1 + 13.2, leg_yc, stroke=INK, sw=1.25))
    body.append(filled_triangle([(lx1 + 12.4, leg_yc - 2.6), (lx1 + 12.4, leg_yc + 2.6), (lx1 + 17.2, leg_yc)], INK))
    body.append(text(lx1 + 21.2, leg_ty, "Linked pilot step", size=8.0, fill=INK, anchor="start"))

    # 2. Unlinked track break
    lx2 = 104.0
    body.append(line(lx2 + 4.8, leg_yc - 5.2, lx2 + 4.8, leg_yc + 5.2, stroke=GRAY_DARK, sw=0.90, dash="2.2,1.8"))
    body.append(rect(lx2 + 0.6, leg_yc - 3.9, 8.4, 7.8, fill=PAPER, stroke="none", sw=0))
    body.append(line(lx2 + 1.4, leg_yc + 3.6, lx2 + 4.6, leg_yc - 3.6, stroke=INK, sw=1.55))
    body.append(line(lx2 + 4.8, leg_yc + 3.6, lx2 + 8.0, leg_yc - 3.6, stroke=INK, sw=1.55))
    body.append(text(lx2 + 13.0, leg_ty, "Unlinked break", size=8.0, fill=INK, anchor="start"))

    # 3. Forbidden-feedback boundary wall
    lx3 = 191.0
    body.append(rect(lx3 + 2.2, leg_yc - 5.0, 3.0, 10.0, fill=INK, stroke="none", sw=0))
    body.append(line(lx3, leg_yc - 5.0, lx3 + 7.4, leg_yc - 5.0, stroke=INK, sw=1.05))
    body.append(line(lx3, leg_yc + 5.0, lx3 + 7.4, leg_yc + 5.0, stroke=INK, sw=1.05))
    body.append(text(lx3 + 11.4, leg_ty, "Feedback boundary", size=8.0, fill=INK, anchor="start"))

    # 4. Unrun protocol flow
    lx4 = 287.0
    body.append(line(lx4, leg_yc, lx4 + 13.2, leg_yc, stroke=ACCENT, sw=1.40, dash="3.8,1.9"))
    body.append(filled_triangle([(lx4 + 12.4, leg_yc - 2.6), (lx4 + 12.4, leg_yc + 2.6), (lx4 + 17.2, leg_yc)], ACCENT))
    body.append(text(lx4 + 21.2, leg_ty, "E-7 protocol", size=8.0, fill=INK, anchor="start"))

    # ── Bordered two-line footnote / scope strip ─────────────────────────────
    fn_y, fn_h = 455.0, 29.0
    body.append(rect(mx, fn_y, cw, fn_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.5))
    body.append(
        f'<text x="{mx + 6.8:.2f}" y="{fn_y + 11.8:.2f}" font-family="Linux Biolinum O" font-size="8.0" '
        f'fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Note:</tspan> '
        f'Carried rows summarize prior author manuscripts (not independently replayed);</text>'
    )
    body.append(
        text(
            mx + 6.8,
            fn_y + 22.6,
            "Ch. 17 runs a 4-arm automated E-7 pilot; human arm and third-party replay stay open. See caption.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def _self_check(src_svg_text: str) -> None:
    """Assert dimensions, typography, stroke floor, arrow shafts, and text hygiene."""
    assert abs(WIDTH_PT - 367.2) < 0.2, f"unexpected width: {WIDTH_PT}"
    assert HEIGHT_PT <= 545.0, f"figure exceeds 545.0 pt ceiling: {HEIGHT_PT}"
    assert "\u2014" not in src_svg_text, "SVG source must not contain em dashes"
    assert "<image" not in src_svg_text, "SVG source must not contain raster <image> elements"
    assert "<pattern" not in src_svg_text, "SVG source must not use <pattern> fills"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain quotes or braces"
    assert "\u2014" not in ALT, "Alt text must not contain em dashes"
    assert "[A-" not in CAPTION and "[VERIFY" not in CAPTION, "Caption must not contain open action tokens"
    assert not re.search(r"\b(?:R-[A-Z]{2}-\d+|X-\d+|L-\d+)\b", src_svg_text), (
        "Ledger IDs belong in caption/spec, not SVG artwork"
    )
    assert _ARROW_SHAFTS and all(s >= 12.0 for _, s in _ARROW_SHAFTS), f"short arrow shaft: {_ARROW_SHAFTS}"

    fonts = [float(v) for v in re.findall(r'font-size="([0-9.]+)"', src_svg_text)]
    assert fonts and min(fonts) >= MIN_PT, f"font-size below {MIN_PT} pt: {min(fonts)}"

    strokes = [float(v) for v in re.findall(r'stroke-width="([0-9.]+)"', src_svg_text) if float(v) > 0.0]
    assert strokes and min(strokes) >= MIN_STROKE_PT, f"non-zero stroke below {MIN_STROKE_PT} pt: {min(strokes)}"


def main() -> int:
    dest = FIGURES / "ch16" / "fig-16-4-two-tracks-single-shot"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    content = draw()
    _self_check(content)
    src.write_text(content, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch16_two_tracks: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
