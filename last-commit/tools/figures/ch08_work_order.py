#!/usr/bin/env python3
"""Draw Figure 8-3: Anatomy of a blank work order (Chapter 8, Section 8.4.1).

Framed blank form excerpted from the Appendix B work-order template, built
strictly data-free (zero filled values, digits, dates, or chapter numbers inside
the vector graphic) using tools/figures/theme.py:

  Header: Work order  |  Excerpt of Appendix B template
  1. Identity (open square):
       - Order ID | Parent contract line (acceptance)
       - Single outcome sentence | Owner role
  2. Single-writer scope (solid circle):
       - Read paths
       - Owned write paths (exclusive while parallel)  [solid accent rail, double border]
       - Forbidden paths (do not edit)                 [diagonally hatched left rail]
       - Upstream dependency IDs
  3. Verification and tier (solid diamond):
       - Executable check command | Base-failing check flag [yes / no]
       - Starting tier [frontier / mid / small / your own]
       - Written tier rationale (required above small)
  4. Execution bounds (open triangle):
       - Inputs | Outputs
       - Context capsule token cap | Stop conditions
  Footer rule: Static lint checks structure before execution begins.

Twelve structural rows (header plus eleven field rows) sit inside a crisp
double-ruled outer frame at the exact 5.10 in (367.2 pt) text width for Amazon
KDP monochrome paperback print: Linux Biolinum O only at >= 8.0 pt, every
non-zero stroke >= 0.80 pt, zero Unicode em dashes, zero raster tags, opaque
white backdrop, and grayscale-safe redundant encodings throughout.
"""

from __future__ import annotations

import math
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

FIG_ID = "fig-08-3"
TITLE = "Anatomy of a blank work order"
CAPTION = (
    "Figure 8-3. Anatomy of a blank work order: identity, single-writer scope, "
    "verification and tier, and execution bounds."
)
ALT = (
    "Framed blank work order form inside a double-ruled border, with an inverted "
    "accent header bar titled Work order and a bordered white tag labeled Excerpt "
    "of Appendix B template, containing no filled values. Vertical left brackets "
    "with distinct monochrome shape markers organize eleven field rows into four "
    "groups. The identity group, marked with an open square, holds Order ID, "
    "Parent contract line labeled acceptance, Single outcome sentence, and Owner "
    "role. The single-writer scope group, marked with a solid circle, holds Read "
    "paths, an emphasized double-bordered Owned write paths row with a solid accent "
    "left rail labeled exclusive while parallel, a Forbidden paths row with a "
    "diagonally hatched left rail labeled do not edit, and Upstream dependency IDs. "
    "The verification and tier group, marked with a solid diamond, holds Executable "
    "check command, Base-failing check flag with empty checkboxes for yes and no, "
    "Starting tier with empty checkboxes for frontier, mid, small, and your own, "
    "and Written tier rationale labeled required above small. The execution bounds "
    "group, marked with an open triangle, holds Inputs, Outputs, Context capsule "
    "token cap, and Stop conditions. A shaded footer row inside the frame reads "
    "Static lint checks structure before execution begins. Below the frame, a "
    "single-row legend keys the solid swatch for exclusive write paths, the "
    "diagonally hatched swatch for forbidden paths, and the empty square for a "
    "blank choice."
)

SPEC = """# Figure 8-3: {title}

- **Figure ID:** {fig_id} (Figure 8-3)
- **Title:** {title}
- **Kind:** framed blank form diagram (pure-vector twelve-row excerpt aligned with the Appendix B work-order template)
- **Section:** 8.4.1 (`s04-the-work-order.md`, One outcome, one owner, one writer per path, one check)
- **Purpose:** give engineers a concrete, reusable structure for a single leaf so every field static plan lint checks (identity and acceptance link, exclusive write set and forbidden paths, executable check and starting tier, and execution budget cap and stop conditions) is visible at a glance
- **Data:** none (data-free blank teaching template aligned with `records/ch08.plan-agy.md` lines 69-78 and spine; zero filled values, digits, dates, chapter numbers, or ledger IDs)
- **Elements:** opaque white backdrop sized at 367.2 pt wide by {height:.1f} pt tall (5.10 in by {height_in:.2f} in, well below the 545.0 pt single-page ceiling for 7.00 x 10.00 in Amazon KDP print with caption). An outer double-ruled ink frame (outer stroke 1.30 pt, 2.8 pt offset, inner stroke 0.85 pt) encloses twelve structured bands: an inverted accent header bar carrying bold white `Work order` text alongside a black-bordered white tag reading `Excerpt of Appendix B template`, plus eleven blank field rows on a shared mirrored vertical grid (`109.0 / 174.6 pt` and `141.8 / 141.8 pt`), closed by a tinted in-frame footer rule reading `Static lint checks structure before execution begins.` Four vertical left-margin grouping brackets break cleanly around paper-haloed monochrome shape markers paired with bold horizontal sentence-case labels: (1) open square `Identity` covering `Order ID`, `Parent contract line (acceptance)`, `Single outcome sentence`, and `Owner role`; (2) solid circle `Single-writer scope` covering `Read paths`, a focal double-bordered `Owned write paths (exclusive while parallel)` row accented with a 6.5 pt solid teal left rail and tinted label strip, a `Forbidden paths (do not edit)` row carrying a 6.5 pt pure-vector 45-degree diagonally hatched left rail (step 5.0 pt, stroke 0.80 pt), and `Upstream dependency IDs`; (3) solid diamond `Verification and tier` covering `Executable check command`, `Base-failing check flag` (unticked `yes` and `no` squares), `Starting tier` (unticked `frontier`, `mid`, `small`, and `your own` squares), and `Written tier rationale (required above small)`; and (4) open triangle `Execution bounds` covering `Inputs`, `Outputs`, `Context capsule token cap`, and `Stop conditions`. All fillable fields contain only blank writing space above crisp light-gray baselines (0.85 pt). Beneath the outer frame sits a single-row grayscale-safe legend keying the solid accent swatch (`Exclusive write paths`), the hatched swatch (`Forbidden paths`), and the empty square (`Blank choice, unfilled`). All text is horizontal `Linux Biolinum O` at >= 8.0 pt, every non-zero stroke is >= 0.80 pt, and zero em dashes or raster images are used.
- **The one thing to see:** Every work order locks ownership, check, tier, and stop conditions onto one bounded record before a worker starts.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch08_work_order.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)
assert "\u2014" not in ALT and "\u2014" not in CAPTION and "\u2014" not in TITLE, (
    "Title, caption, and alt text must not contain em dashes"
)

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt exact (5.10 in)


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = INK,
    sw: float = 0.80,
    margin: float = 0.35,
) -> list[str]:
    """Emit analytically clipped 45-degree vector hatch lines inside (x, y, w, h)."""
    ix = x + margin
    iy = y + margin
    iw = w - 2.0 * margin
    ih = h - 2.0 * margin
    out: list[str] = []
    if iw <= 0.8 or ih <= 0.8:
        return out
    c = step * 0.6
    while c < iw + ih:
        x1 = max(0.0, c - ih)
        y1 = c - x1
        x2 = min(iw, c)
        y2 = c - x2
        if math.hypot(x2 - x1, y2 - y1) >= 1.2:
            out.append(line(ix + x1, iy + y1, ix + x2, iy + y2, stroke=stroke, sw=sw))
        c += step
    return out


def left_bracket(
    x_spine: float,
    y1: float,
    y2: float,
    tip: float = 4.5,
    stroke: str = INK,
    sw: float = 0.85,
) -> str:
    """Draw a square left-margin grouping bracket spanning y1..y2, opening right."""
    d = (
        f"M{x_spine + tip:.2f},{y1:.2f} "
        f"L{x_spine:.2f},{y1:.2f} "
        f"L{x_spine:.2f},{y2:.2f} "
        f"L{x_spine + tip:.2f},{y2:.2f}"
    )
    return path(d, stroke=stroke, sw=sw)


def marker_square(cx: float, cy: float, size: float = 6.6) -> list[str]:
    """Open white square for the Identity group."""
    half = size / 2.0
    return [rect(cx - half, cy - half, size, size, fill=PAPER, stroke=INK, sw=1.00)]


def marker_circle(cx: float, cy: float, r: float = 3.5) -> list[str]:
    """Solid black circle for the Single-writer scope group."""
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{INK}" stroke="{INK}" stroke-width="0.90"/>'
    ]


def marker_diamond(cx: float, cy: float, r: float = 4.1) -> list[str]:
    """Solid accent diamond bordered in black for the Verification and tier group."""
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return [f'<path d="{d}" fill="{ACCENT}" stroke="{INK}" stroke-width="0.95"/>']


def marker_triangle(cx: float, cy: float) -> list[str]:
    """Open upward white triangle for the Execution bounds group."""
    d = (
        f"M{cx:.2f},{cy - 3.6:.2f} "
        f"L{cx + 3.9:.2f},{cy + 3.0:.2f} "
        f"L{cx - 3.9:.2f},{cy + 3.0:.2f} Z"
    )
    return [
        f'<path d="{d}" fill="{PAPER}" stroke="{INK}" stroke-width="1.00" '
        f'stroke-linejoin="round"/>'
    ]


def checkbox(x: float, y: float, label: str, box_s: float = 6.4, font_sz: float = 8.1) -> list[str]:
    """Draw one unticked square checkbox with its horizontal label."""
    return [
        rect(x, y, box_s, box_s, fill=PAPER, stroke=INK, sw=0.85),
        text(x + box_s + 3.4, y + box_s - 0.75, label, size=font_sz, fill=INK, anchor="start"),
    ]


def field_label(
    x: float,
    y: float,
    primary: str,
    note: str = "",
    note_dx: float = 0.0,
    size: float = 8.3,
) -> list[str]:
    """Render a bold field heading with an optional regular muted structural qualifier."""
    out = [text(x, y, primary, size=size, weight="bold", fill=INK, anchor="start")]
    if note:
        out.append(text(x + note_dx, y, note, size=8.0, fill=GRAY_DARK, anchor="start"))
    return out


def draw() -> tuple[str, float]:
    # Horizontal grid (all measurements in typographic points; 72 pt = 1 in)
    x_lbl = 56.0         # right edge for left-margin bold group labels
    x_brk = 65.0         # vertical grouping bracket spine and icon centerline
    brk_tip = 4.5        # bracket tips stop at 69.5 pt (3.5 pt clear of outer frame)

    fx_out = 73.0        # outer double-rule frame left edge
    fr_out = W - 5.0     # 362.2 pt, outer double-rule frame right edge
    fw_out = fr_out - fx_out  # 289.2 pt

    dbl = 2.8            # double-rule offset (>= 1.7 pt white daylight after strokes)
    fx = fx_out + dbl    # 75.8 pt, inner frame left edge
    fr = fr_out - dbl    # 359.4 pt, inner frame right edge
    fw = fr - fx         # 283.6 pt, inner frame width

    rail_w = 6.5         # left semantic rail width (exclusive write / forbidden rows)
    tx = fx + rail_w + 7.5  # 89.8 pt uniform inner left text and baseline spine
    pad_r = 9.6
    rx = fr - pad_r      # 349.8 pt uniform inner right baseline edge
    col_pad = 9.0        # left text padding inside split columns

    # Shared mirrored modular grid across split rows
    x_col_a = fx + 109.0         # 184.8 pt (109.0 | 174.6 split on Row 2)
    x_col_b = fx + fw - 109.0    # 250.4 pt (174.6 | 109.0 split on Rows 3 and 8)
    x_half = fx + fw * 0.50      # 217.6 pt (141.8 | 141.8 split on Rows 11 and 12)

    # Vertical row heights: 12 structured bands (header + 11 blank field rows)
    heights = [
        26.5,  # 0: Header bar (Work order | Excerpt of Appendix B template)
        28.5,  # 1: Order ID | Parent contract line (acceptance)
        29.5,  # 2: Single outcome sentence | Owner role
        27.5,  # 3: Read paths
        35.0,  # 4: Owned write paths (exclusive while parallel) [focal double-ruled row]
        29.0,  # 5: Forbidden paths (do not edit) [diagonally hatched left rail]
        27.5,  # 6: Upstream dependency IDs
        31.0,  # 7: Executable check command | Base-failing check flag
        31.0,  # 8: Starting tier (four unticked options)
        28.5,  # 9: Written tier rationale (required above small)
        28.0,  # 10: Inputs | Outputs
        30.5,  # 11: Context capsule token cap | Stop conditions
    ]
    assert len(heights) == 12
    footer_h = 20.5

    y_out_top = 6.0
    y_top = y_out_top + dbl  # 8.8 pt
    ys = [y_top]
    for h in heights:
        ys.append(ys[-1] + h)
    y_fields_bot = ys[-1]              # 361.3 pt
    y_bot = y_fields_bot + footer_h    # 381.8 pt
    y_out_bot = y_bot + dbl            # 384.6 pt

    form_in_h = y_bot - y_top
    form_out_h = y_out_bot - y_out_top

    leg_cy = y_out_bot + 14.0          # 398.6 pt
    H = 412.0                          # 5.72 in (well inside 545.0 pt KDP ceiling)

    lbl_dy = 10.8  # standard label baseline offset below row top
    rule_dy = 6.0  # standard blank writing baseline offset above row bottom

    body: list[str] = []

    # ── Opaque white paper backdrop and frame backing ──────────────────────────
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))
    body.append(rect(fx_out, y_out_top, fw_out, form_out_h, fill=PAPER, stroke="none", sw=0))

    # ── Row 1: Inverted solid accent header bar ────────────────────────────────
    y0, y1 = ys[0], ys[1]
    body.append(rect(fx, y0, fw, heights[0], fill=ACCENT, stroke="none", sw=0))
    body.append(
        text(tx, y0 + 17.0, "Work order", size=11.0, weight="bold", fill=PAPER, anchor="start")
    )
    pill_w = 119.0
    pill_h = 14.4
    pill_x = fr - 8.2 - pill_w
    pill_y = y0 + (heights[0] - pill_h) / 2.0
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=INK, sw=0.80, rx=1.8))
    body.append(
        text(
            pill_x + pill_w / 2.0,
            pill_y + 9.65,
            "Excerpt of Appendix B template",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(line(fx, y1, fr, y1, stroke=INK, sw=1.15))

    # ── Group 1: Identity (open square) ────────────────────────────────────────
    # Row 2: Order ID | Parent contract line (acceptance)
    r_top, r_bot = ys[1], ys[2]
    body.extend(field_label(tx, r_top + lbl_dy, "Order ID"))
    body.append(line(tx, r_bot - rule_dy, x_col_a - pad_r, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(x_col_a, r_top, x_col_a, r_bot, stroke=GRAY_DARK, sw=0.80))
    body.extend(
        field_label(
            x_col_a + col_pad,
            r_top + lbl_dy,
            "Parent contract line",
            note="(acceptance)",
            note_dx=78.0,
        )
    )
    body.append(line(x_col_a + col_pad, r_bot - rule_dy, rx, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fx, r_bot, fr, r_bot, stroke=GRAY_DARK, sw=0.80))

    # Row 3: Single outcome sentence | Owner role
    r_top, r_bot = ys[2], ys[3]
    body.extend(field_label(tx, r_top + lbl_dy, "Single outcome sentence"))
    body.append(line(tx, r_bot - rule_dy, x_col_b - pad_r, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(x_col_b, r_top, x_col_b, r_bot, stroke=GRAY_DARK, sw=0.80))
    body.extend(field_label(x_col_b + col_pad, r_top + lbl_dy, "Owner role"))
    body.append(line(x_col_b + col_pad, r_bot - rule_dy, rx, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    # Group boundary: Identity -> Single-writer scope
    body.append(line(fx, r_bot, fr, r_bot, stroke=INK, sw=1.20))

    # ── Group 2: Single-writer scope (solid circle) ────────────────────────────
    # Row 4: Read paths
    r_top, r_bot = ys[3], ys[4]
    body.extend(field_label(tx, r_top + lbl_dy, "Read paths"))
    body.append(line(tx, r_bot - rule_dy, rx, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))

    # Row 5: Owned write paths (focal double-ruled row with solid accent left rail)
    r_top, r_bot = ys[4], ys[5]
    row_dbl = 2.6
    in_top = r_top + row_dbl
    in_bot = r_bot - row_dbl
    in_h = in_bot - in_top
    body.append(rect(fx + rail_w, in_top, fw - rail_w, 14.4, fill=TINT, stroke="none", sw=0))
    body.append(rect(fx, in_top, rail_w, in_h, fill=ACCENT, stroke="none", sw=0))
    body.append(line(fx + rail_w, in_top, fx + rail_w, in_bot, stroke=INK, sw=0.85))
    body.append(line(fx, r_top, fr, r_top, stroke=INK, sw=1.15))
    body.append(line(fx, in_top, fr, in_top, stroke=INK, sw=0.80))
    body.append(line(fx, in_bot, fr, in_bot, stroke=INK, sw=0.80))
    body.append(line(fx, r_bot, fr, r_bot, stroke=INK, sw=1.15))
    body.extend(
        field_label(
            tx,
            in_top + 10.1,
            "Owned write paths",
            note="(exclusive while parallel)",
            note_dx=76.0,
        )
    )
    body.append(line(tx, in_bot - 5.8, rx, in_bot - 5.8, stroke=GRAY_LIGHT, sw=0.85))

    # Row 6: Forbidden paths (diagonally hatched left rail marks prohibition)
    r_top, r_bot = ys[5], ys[6]
    body.append(rect(fx, r_top, rail_w, heights[5], fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(fx, r_top, rail_w, heights[5], step=5.0, stroke=INK, sw=0.80))
    body.append(line(fx + rail_w, r_top, fx + rail_w, r_bot, stroke=INK, sw=0.85))
    body.extend(
        field_label(
            tx,
            r_top + lbl_dy,
            "Forbidden paths",
            note="(do not edit)",
            note_dx=65.8,
        )
    )
    body.append(line(tx, r_bot - rule_dy, rx, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fx, r_bot, fr, r_bot, stroke=GRAY_DARK, sw=0.80))

    # Row 7: Upstream dependency IDs
    r_top, r_bot = ys[6], ys[7]
    body.extend(field_label(tx, r_top + lbl_dy, "Upstream dependency IDs"))
    body.append(line(tx, r_bot - rule_dy, rx, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    # Group boundary: Single-writer scope -> Verification and tier
    body.append(line(fx, r_bot, fr, r_bot, stroke=INK, sw=1.20))

    # ── Group 3: Verification and tier (solid diamond) ─────────────────────────
    # Row 8: Executable check command | Base-failing check flag (blank yes / no)
    r_top, r_bot = ys[7], ys[8]
    body.extend(field_label(tx, r_top + lbl_dy, "Executable check command"))
    body.append(line(tx, r_bot - rule_dy, x_col_b - pad_r, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(x_col_b, r_top, x_col_b, r_bot, stroke=GRAY_DARK, sw=0.80))
    body.extend(field_label(x_col_b + col_pad, r_top + lbl_dy, "Base-failing check flag"))
    flag_y = r_top + 17.6
    body.extend(checkbox(x_col_b + col_pad, flag_y, "yes"))
    body.extend(checkbox(x_col_b + col_pad + 39.0, flag_y, "no"))
    body.append(line(fx, r_bot, fr, r_bot, stroke=GRAY_DARK, sw=0.80))

    # Row 9: Starting tier (four unticked spine-tier options)
    r_top, r_bot = ys[8], ys[9]
    body.extend(field_label(tx, r_top + lbl_dy, "Starting tier"))
    tier_y = r_top + 17.6
    for bx, tlabel in (
        (tx, "frontier"),
        (tx + 64.5, "mid"),
        (tx + 116.0, "small"),
        (tx + 172.5, "your own"),
    ):
        body.extend(checkbox(bx, tier_y, tlabel))
    body.append(line(fx, r_bot, fr, r_bot, stroke=GRAY_DARK, sw=0.80))

    # Row 10: Written tier rationale (required above small)
    r_top, r_bot = ys[9], ys[10]
    body.extend(
        field_label(
            tx,
            r_top + lbl_dy,
            "Written tier rationale",
            note="(required above small)",
            note_dx=85.0,
        )
    )
    body.append(line(tx, r_bot - rule_dy, rx, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    # Group boundary: Verification and tier -> Execution bounds
    body.append(line(fx, r_bot, fr, r_bot, stroke=INK, sw=1.20))

    # ── Group 4: Execution bounds (open triangle) ──────────────────────────────
    # Row 11: Inputs | Outputs
    r_top, r_bot = ys[10], ys[11]
    body.extend(field_label(tx, r_top + lbl_dy, "Inputs"))
    body.append(line(tx, r_bot - rule_dy, x_half - pad_r, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(x_half, r_top, x_half, r_bot, stroke=GRAY_DARK, sw=0.80))
    body.extend(field_label(x_half + col_pad, r_top + lbl_dy, "Outputs"))
    body.append(line(x_half + col_pad, r_bot - rule_dy, rx, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fx, r_bot, fr, r_bot, stroke=GRAY_DARK, sw=0.80))

    # Row 12: Context capsule token cap | Stop conditions
    r_top, r_bot = ys[11], ys[12]
    body.extend(field_label(tx, r_top + lbl_dy, "Context capsule token cap"))
    body.append(line(tx, r_bot - rule_dy, x_half - pad_r, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(x_half, r_top, x_half, r_bot, stroke=GRAY_DARK, sw=0.80))
    body.extend(field_label(x_half + col_pad, r_top + lbl_dy, "Stop conditions"))
    body.append(line(x_half + col_pad, r_bot - rule_dy, rx, r_bot - rule_dy, stroke=GRAY_LIGHT, sw=0.85))

    # ── Bottom footer rule inside frame ────────────────────────────────────────
    body.append(rect(fx, y_fields_bot, fw, footer_h, fill=TINT, stroke="none", sw=0))
    body.append(line(fx, y_fields_bot, fr, y_fields_bot, stroke=INK, sw=1.20))
    body.append(
        text(
            tx,
            y_fields_bot + 13.0,
            "Static lint checks structure before execution begins.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # ── Outer double-ruled frame (drawn last so corners join cleanly) ──────────
    body.append(rect(fx, y_top, fw, form_in_h, fill="none", stroke=INK, sw=0.85))
    body.append(rect(fx_out, y_out_top, fw_out, form_out_h, fill="none", stroke=INK, sw=1.30))

    # ── Left-margin vertical grouping brackets with monochrome shape icons ─────
    groups = [
        (ys[1], ys[3], ("Identity",), marker_square),
        (ys[3], ys[7], ("Single-writer", "scope"), marker_circle),
        (ys[7], ys[10], ("Verification", "and tier"), marker_diamond),
        (ys[10], ys[12], ("Execution", "bounds"), marker_triangle),
    ]
    brk_inset = 3.8
    halo_w = 10.4
    halo_h = 13.2
    for gy1, gy2, glines, marker_fn in groups:
        gmid = (gy1 + gy2) / 2.0
        body.append(left_bracket(x_brk, gy1 + brk_inset, gy2 - brk_inset, tip=brk_tip, stroke=GRAY_DARK, sw=0.85))
        # Opaque paper knockout so each marker sits with crisp daylight on the bracket spine
        body.append(
            rect(x_brk - halo_w / 2.0, gmid - halo_h / 2.0, halo_w, halo_h, fill=PAPER, stroke="none", sw=0)
        )
        body.extend(marker_fn(x_brk, gmid))
        if len(glines) == 1:
            body.append(text(x_lbl, gmid + 2.6, glines[0], size=8.0, weight="bold", fill=INK, anchor="end"))
        else:
            lead = 9.4
            start_y = gmid - lead / 2.0 + 2.6
            for idx, gl in enumerate(glines):
                body.append(
                    text(x_lbl, start_y + idx * lead, gl, size=8.0, weight="bold", fill=INK, anchor="end")
                )

    # ── Compact single-row monochrome-safe legend beneath the outer frame ──────
    leg_bl = leg_cy + 2.65
    sw_s = 8.0
    sw_y = leg_cy - sw_s / 2.0

    lx1 = fx_out
    body.append(rect(lx1, sw_y, sw_s, sw_s, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(lx1 + sw_s + 4.2, leg_bl, "Exclusive write paths", size=8.0, fill=INK, anchor="start"))

    lx2 = fx_out + 99.0
    body.append(rect(lx2, sw_y, sw_s, sw_s, fill=PAPER, stroke=INK, sw=0.85))
    body.extend(clip_diag_hatch(lx2, sw_y, sw_s, sw_s, step=5.0, stroke=INK, sw=0.80, margin=0.25))
    body.append(text(lx2 + sw_s + 4.2, leg_bl, "Forbidden paths", size=8.0, fill=INK, anchor="start"))

    lx3 = fx_out + 182.0
    cb_s = 6.4
    body.append(rect(lx3, leg_cy - cb_s / 2.0, cb_s, cb_s, fill=PAPER, stroke=INK, sw=0.85))
    body.append(text(lx3 + cb_s + 4.2, leg_bl, "Blank choice (unfilled)", size=8.0, fill=INK, anchor="start"))

    doc = svg(W, H, body, TITLE, ALT)

    # Self-checks for strict blank-template & typography hygiene
    assert "\u2014" not in doc, "SVG must not contain Unicode em dashes"
    visible = " ".join(re.findall(r"<text\b[^>]*>(.*?)</text>", doc))
    assert not re.search(r"\d", visible), f"Blank template SVG contains digits: {visible!r}"

    return doc, H


def main() -> int:
    dest = FIGURES / "ch08" / "fig-08-3-work-order-anatomy"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    svg_text, height = draw()
    src.write_text(svg_text, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(
            fig_id=FIG_ID,
            title=TITLE,
            height=height,
            height_in=height / PT_PER_IN,
            caption=CAPTION,
            alt=ALT,
        ),
        encoding="utf-8",
    )
    print(f"ch08_work_order: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
