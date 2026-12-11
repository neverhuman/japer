#!/usr/bin/env python3
"""Draw Figure 3-1: A completion claim as a fraction with its five companions.

Chapter 3 diagram (section 3.2.5) built strictly with tools/figures/theme.py:
- Holds no data and makes no performance claim.
- Left column: declared scope label (class and window, from intake to operation),
  arriving-orders line, and the completion-claim fraction (validated outcomes over
  hours of human attention) framed with an accent solid double border and inverted
  header banner so color is never the sole carrier of meaning in grayscale print.
- Right column: five companion boxes in gray with hatched indicator tabs, dashed
  borders, dashed right-to-left attachment arrows to the exact part of the claim
  each corrects, and an empty write-in slot reading "a count, or unknown with its
  reason".
- Bottom full-width gray band: the four authorities kept by people (what to build,
  the limits, release activation, and the stop control).

    python3 tools/figures/ch03_companions.py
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

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
H = 474.0  # <= 555.0 pt; leaves generous room for caption on printed page

TITLE = "A completion claim as a fraction"
CAPTION = (
    "Figure 3-1. A completion claim as a fraction, with each companion "
    "attached to the part it corrects."
)
ALT = (
    "A label reads one declared class of work over one declared window, "
    "from intake to operation. Beneath it a line reads orders that arrived, "
    "and beneath that a fraction framed in a solid double accent border with "
    "a dark inverted heading reads validated outcomes over hours of human "
    "attention. Five dashed gray companion boxes with diagonally hatched left "
    "tabs attach with dashed arrows from the right to the parts they correct: "
    "excluded risk classes to the class label, coverage and declined orders to "
    "the orders that arrived, later failures to the numerator, and operating "
    "labor to the hours. Each box has an empty dashed slot that reads a count, "
    "or unknown with its reason. A gray band beneath all of it reads kept by "
    "people: what to build, the limits, release activation, and the stop control."
)

SPEC = """# Figure 3-1: {title}

- **Figure ID:** 3-1
- **Title:** {title}
- **Kind:** conceptual diagram (docs/04-format.md, Figures)
- **Section:** 3.2.5 (Five Companions: Coverage, Declined Orders, Excluded Risk Classes, Operating Labor, and Later Failures)
- **Purpose:** show how each of the five companions required beside a completion claim attaches to and corrects a distinct part of the claim, above the four authorities kept by people
- **Data:** none; a conceptual diagram makes no claim and holds no data (docs/02-spine.md)
- **Elements:** header and subtitle above a thin horizontal rule; column headings for the claim (solid accent underline), attachment direction label (corrects, pointing left), and five companions (dashed gray underline); on the left column, three vertically linked blocks connected by downward solid ink arrows: (1) a solid-outlined scope box reading One declared class of work over one declared window, from intake to operation, (2) a tinted horizontal stratum with thickened top and bottom solid ink rules reading Orders that arrived (Total intake in class and window), and (3) the completion-claim fraction enclosed in an accent solid double border with an inverted white-on-accent header banner, containing the numerator Validated outcomes (Met contract; survived window; pending kept apart), a heavy horizontal accent fraction bar, and the denominator Hours of human attention (Every required minute, intake through observation window), noted beneath as Against a stated baseline; named judge; on the right column, five equal gray companion boxes, each styled with a narrow diagonally hatched left tab, tinted interior, dashed outer border on top, right, and bottom, a short corrective gloss, and an empty dashed white slot reading a count, or unknown with its reason, attached by dashed gray arrows pointing left to the part each corrects: 1. Excluded risk classes straight to the class-and-window box, 2. Coverage and 3. Declined orders via symmetric orthogonal branches to Orders that arrived, 4. Later failures straight to the numerator, and 5. Operating labor straight to the denominator, noted beneath as Drop one: its part stays uncorrected; beneath both columns, a full-width shaded gray band outlined in solid ink titled Kept by people: holding four equal framed white cells for What to build, The limits, Release activation, and The stop control; at the foot, a compact two-swatch visual encoding key pairing accent/gray with solid double border vs dashed border and diagonal hatching for grayscale print legibility, plus a line stating Conceptual diagram; holds no data and makes no performance claim.
- **The one thing to see:** Each companion corrects a different part of the claim, so dropping one leaves a part uncorrected.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch03_companions.py`. Do not redraw or relabel; change the generator.
"""

COMPANIONS: list[tuple[str, str, float]] = [
    ("1. Excluded risk classes", "What was kept outside the class", 64.0),
    ("2. Coverage", "Share of arrived orders counted", 128.0),
    ("3. Declined orders", "Turned away before work began", 184.0),
    ("4. Later failures", "Reverts, rework, traced incidents", 252.0),
    ("5. Operating labor", "Hours keeping the system running", 310.0),
]

AUTHORITIES: list[str] = [
    "What to build",
    "The limits",
    "Release activation",
    "The stop control",
]


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.4,
    stroke: str = GRAY_DARK,
    sw: float = 0.80,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal vector lines inside (x, y, w, h)."""
    out: list[str] = []
    if w <= 0.6 or h <= 0.6:
        return out
    c = step * 0.5
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if math.hypot(x2 - x1, y2 - y1) > 1.2:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def companion_card(x: float, y: float, w: float, h: float, heading: str, gloss: str) -> list[str]:
    """Draw one dashed gray companion attachment box with hatched tab and empty slot."""
    tab_w = 6.5
    elems: list[str] = []
    # Filled tinted card body (no stroke; perimeter stroked cleanly below without double-seaming)
    elems.append(rect(x + tab_w, y, w - tab_w, h, fill=TINT, stroke="none", sw=0))
    # Narrow left indicator strip with diagonal vector hatch for monochrome distinction
    elems.append(rect(x, y, tab_w, h, fill=PAPER, stroke="none", sw=0))
    elems.extend(clip_diag_hatch(x, y, tab_w, h, step=5.4, stroke=GRAY_DARK, sw=0.80))
    elems.append(rect(x, y, tab_w, h, fill="none", stroke=GRAY_DARK, sw=0.80))
    # Dashed outer boundary around top, right, and bottom of card body
    elems.append(
        path(
            f"M{x + tab_w:.2f},{y:.2f} H{x + w:.2f} V{y + h:.2f} H{x + tab_w:.2f}",
            stroke=GRAY_DARK,
            sw=0.95,
            dash="4.2,2.3",
        )
    )
    # Text labels
    tx = x + tab_w + 6.5
    elems.append(text(tx, y + 12.6, heading, size=8.5, weight="bold", fill=INK, anchor="start"))
    elems.append(text(tx, y + 23.2, gloss, size=8.0, fill=GRAY_DARK, anchor="start"))
    # Empty fill-in slot
    slot_x = x + tab_w + 5.5
    slot_w = w - tab_w - 11.5
    slot_y = y + 29.0
    slot_h = 13.6
    elems.append(
        rect(slot_x, slot_y, slot_w, slot_h, fill=PAPER, stroke=GRAY_DARK, sw=0.80, rx=1.5, dash="2.6,1.9")
    )
    elems.append(
        text(
            slot_x + slot_w / 2.0,
            slot_y + 9.3,
            "a count, or unknown with its reason",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    return elems


def anchor_dot(cx: float, cy: float, color: str = GRAY_DARK, r: float = 2.1) -> str:
    """Emit a crisp filled attachment dot with no stroke."""
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{color}"/>'


def draw() -> str:
    mx = 6.0
    right = W - mx  # 361.2 pt
    usable_w = right - mx  # 355.2 pt

    claim_x = mx
    claim_w = 152.0
    claim_right = claim_x + claim_w  # 158.0 pt
    claim_cx = claim_x + claim_w / 2.0  # 82.0 pt

    comp_x = 202.0
    comp_w = right - comp_x  # 159.2 pt
    comp_cx = comp_x + comp_w / 2.0  # 281.6 pt
    comp_h = 48.0

    gutter_cx = (claim_right + comp_x) / 2.0  # 180.0 pt
    # theme.markers() arrow uses markerWidth=7, refX=9 over viewBox 0..10 (projects 0.7 pt past endpoint).
    arrow_tip_x = claim_right + 2.8  # tip lands at 160.1 pt (>= 1.3 pt outside outer stroke face)

    body: list[str] = []
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 16.0, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            28.0,
            "Each of the five companions attaches to the part of the claim it corrects",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 35.0, right, 35.0, stroke=INK, sw=0.90))

    # ── Column headings ──────────────────────────────────────────────────────
    body.append(text(claim_cx, 49.5, "The claim", size=8.6, weight="bold", fill=INK, anchor="middle"))
    body.append(text(gutter_cx, 49.5, "← corrects", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(comp_cx, 49.5, "Five companions", size=8.6, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(line(claim_x, 54.5, claim_right, 54.5, stroke=ACCENT, sw=1.15))
    body.append(line(comp_x, 54.5, right, 54.5, stroke=GRAY_DARK, sw=0.85, dash="3.8,2.2"))

    # ── Left column: 1. Declared class and window label ──────────────────────
    scope_y = 64.0
    scope_h = 48.0
    body.append(rect(claim_x, scope_y, claim_w, scope_h, fill=PAPER, stroke=INK, sw=1.10))
    body.append(rect(claim_x, scope_y, claim_w, 2.8, fill=INK, stroke="none", sw=0))
    body.append(text(claim_cx, scope_y + 18.0, "One declared class of work", size=8.5, weight="bold", fill=INK))
    body.append(text(claim_cx, scope_y + 29.4, "over one declared window,", size=8.5, weight="bold", fill=INK))
    body.append(text(claim_cx, scope_y + 40.6, "from intake to operation", size=8.1, style="italic", fill=GRAY_DARK))

    # ── Left column: 2. Orders that arrived ──────────────────────────────────
    arr_y = 158.0
    arr_h = 44.0
    body.append(rect(claim_x, arr_y, claim_w, arr_h, fill=TINT, stroke=INK, sw=0.95))
    body.append(line(claim_x, arr_y, claim_right, arr_y, stroke=INK, sw=1.50))
    body.append(line(claim_x, arr_y + arr_h, claim_right, arr_y + arr_h, stroke=INK, sw=1.50))
    body.append(text(claim_cx, arr_y + 19.6, "Orders that arrived", size=9.0, weight="bold", fill=INK))
    body.append(text(claim_cx, arr_y + 32.0, "Total intake in class and window", size=8.0, fill=GRAY_DARK))

    # Downward solid link: class & window -> orders that arrived (visible shaft > 35 pt)
    body.append(line(claim_cx, scope_y + scope_h + 0.6, claim_cx, arr_y - 2.6, stroke=INK, sw=1.20, marker="arrow"))

    # ── Left column: 3. Completion-claim fraction (accent double border) ─────
    frac_y = 228.0
    frac_h = 138.0
    inset = 3.0
    banner_h = 16.0
    inner_x = claim_x + inset
    inner_y = frac_y + inset
    inner_w = claim_w - 2.0 * inset
    inner_h = frac_h - 2.0 * inset
    vinculum_y = inner_y + banner_h + (inner_h - banner_h) / 2.0  # 305.0 pt

    # Downward solid link: orders that arrived -> fraction card (visible shaft > 16 pt)
    body.append(line(claim_cx, arr_y + arr_h + 0.8, claim_cx, frac_y - 2.7, stroke=INK, sw=1.20, marker="arrow"))

    # Outer accent frame, white mat, inner accent frame, inverted title strip
    body.append(rect(claim_x, frac_y, claim_w, frac_h, fill=PAPER, stroke=ACCENT, sw=1.60))
    body.append(rect(inner_x, inner_y, inner_w, inner_h, fill=PAPER, stroke=ACCENT, sw=0.85))
    body.append(rect(inner_x, inner_y, inner_w, banner_h, fill=ACCENT, stroke="none", sw=0))
    body.append(text(claim_cx, inner_y + 10.9, "Completion claim", size=8.3, weight="bold", fill=PAPER))

    # Numerator (centered vertically at 276.0 pt, matching Companion 4)
    body.append(text(claim_cx, 259.2, "Numerator", size=8.0, style="italic", fill=ACCENT))
    body.append(text(claim_cx, 273.2, "Validated outcomes", size=9.8, weight="bold", fill=INK))
    body.append(text(claim_cx, 285.0, "Met contract; survived window", size=8.0, fill=GRAY_DARK))
    body.append(text(claim_cx, 295.0, "(pending kept apart)", size=8.0, fill=GRAY_DARK))

    # Heavy fraction bar (vinculum)
    body.append(line(claim_x + 13.0, vinculum_y, claim_right - 13.0, vinculum_y, stroke=ACCENT, sw=2.40))

    # Denominator (centered vertically at 334.0 pt, matching Companion 5)
    body.append(text(claim_cx, 318.2, "Denominator", size=8.0, style="italic", fill=ACCENT))
    body.append(text(claim_cx, 332.2, "Hours of human attention", size=9.8, weight="bold", fill=INK))
    body.append(text(claim_cx, 344.0, "Every required minute, intake", size=8.0, fill=GRAY_DARK))
    body.append(text(claim_cx, 354.0, "through observation window", size=8.0, fill=GRAY_DARK))

    # ── Right column: Five companion boxes ───────────────────────────────────
    for heading, gloss, cy_top in COMPANIONS:
        body.extend(companion_card(comp_x, cy_top, comp_w, comp_h, heading, gloss))

    # ── Dashed gray attachment arrows (companion -> claim part it corrects) ──
    # dash="4.2,2.2" (period 6.4 pt) places both stepped elbows (19.5, 39.5 pt)
    # and every arrowhead base (34.9 pt straight, 54.9 pt stepped) inside a dash.
    conn_kw = {"stroke": GRAY_DARK, "sw": 1.00, "dash": "4.2,2.2", "marker": "arrow-gray"}

    # 1. Excluded risk classes -> declared class & window label (straight horizontal)
    y1_c = 64.0 + comp_h / 2.0  # 88.0 pt
    body.append(line(comp_x, y1_c, arrow_tip_x, y1_c, **conn_kw))
    body.append(anchor_dot(comp_x, y1_c))

    # 2. Coverage -> upper landing on Orders that arrived (symmetric orthogonal elbow)
    y2_c = 128.0 + comp_h / 2.0  # 152.0 pt
    jx = 182.5  # final straight leg 21.7 pt -> 15.4 pt visible shaft before marker
    y_arr_hi = arr_y + 14.0  # 172.0 pt
    body.append(path(f"M{comp_x:.2f},{y2_c:.2f} H{jx:.2f} V{y_arr_hi:.2f} H{arrow_tip_x:.2f}", **conn_kw))
    body.append(anchor_dot(comp_x, y2_c))

    # 3. Declined orders -> lower landing on Orders that arrived (symmetric orthogonal elbow)
    y3_c = 184.0 + comp_h / 2.0  # 208.0 pt
    y_arr_lo = arr_y + arr_h - 14.0  # 188.0 pt
    body.append(path(f"M{comp_x:.2f},{y3_c:.2f} H{jx:.2f} V{y_arr_lo:.2f} H{arrow_tip_x:.2f}", **conn_kw))
    body.append(anchor_dot(comp_x, y3_c))

    # 4. Later failures -> numerator (straight horizontal)
    y4_c = 252.0 + comp_h / 2.0  # 276.0 pt
    body.append(line(comp_x, y4_c, arrow_tip_x, y4_c, **conn_kw))
    body.append(anchor_dot(comp_x, y4_c))

    # 5. Operating labor -> denominator (straight horizontal)
    y5_c = 310.0 + comp_h / 2.0  # 334.0 pt
    body.append(line(comp_x, y5_c, arrow_tip_x, y5_c, **conn_kw))
    body.append(anchor_dot(comp_x, y5_c))

    # Paired micro-notes beneath the two columns
    body.append(
        text(claim_cx, 378.5, "Against a stated baseline; named judge", size=8.0, style="italic", fill=GRAY_DARK)
    )
    body.append(
        text(comp_cx, 378.5, "Drop one: its part stays uncorrected", size=8.0, style="italic", fill=GRAY_DARK)
    )

    # ── Bottom gray accountability band: Kept by people ──────────────────────
    band_y = 390.0
    band_h = 46.0
    body.append(rect(mx, band_y, usable_w, band_h, fill=GRAY_LIGHT, stroke=INK, sw=1.05))
    body.append(text(W / 2.0, band_y + 13.8, "Kept by people:", size=8.6, weight="bold", fill=INK))

    cell_pad = 7.0
    cell_gap = 5.0
    cell_w = (usable_w - 2.0 * cell_pad - 3.0 * cell_gap) / 4.0  # 81.55 pt
    cell_y = band_y + 20.0
    cell_h = 19.0
    for idx, label in enumerate(AUTHORITIES):
        cx = mx + cell_pad + idx * (cell_w + cell_gap)
        body.append(rect(cx, cell_y, cell_w, cell_h, fill=PAPER, stroke=INK, sw=0.80, rx=1.5))
        body.append(text(cx + cell_w / 2.0, cell_y + 12.2, label, size=8.1, weight="bold", fill=INK))

    # ── Compact B&W-safe visual encoding key & diagram-only footer ───────────
    key_y = 444.5
    sw_w = 15.0
    sw_h = 9.6
    # Swatch 1: accent double-bordered fraction
    body.append(rect(mx, key_y, sw_w, sw_h, fill=PAPER, stroke=ACCENT, sw=1.15))
    body.append(rect(mx + 2.4, key_y + 2.4, sw_w - 4.8, sw_h - 4.8, fill=PAPER, stroke=ACCENT, sw=0.80))
    body.append(
        text(mx + sw_w + 5.0, key_y + 7.6, "Fraction: accent, solid double border", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    # Swatch 2: dashed gray companion box with hatched left tab (matches companion_card)
    s2_x = 179.0
    s2_tab = 5.0
    body.append(rect(s2_x + s2_tab, key_y, sw_w - s2_tab, sw_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(s2_x, key_y, s2_tab, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(s2_x, key_y, s2_tab, sw_h, step=5.0, stroke=GRAY_DARK, sw=0.80))
    body.append(rect(s2_x, key_y, s2_tab, sw_h, fill="none", stroke=GRAY_DARK, sw=0.80))
    body.append(
        path(
            f"M{s2_x + s2_tab:.2f},{key_y:.2f} H{s2_x + sw_w:.2f} V{key_y + sw_h:.2f} H{s2_x + s2_tab:.2f}",
            stroke=GRAY_DARK,
            sw=0.85,
            dash="3.0,1.8",
        )
    )
    body.append(
        text(
            s2_x + sw_w + 5.0,
            key_y + 7.6,
            "Companion: gray, dashed border + hatched tab",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    body.append(
        text(
            mx,
            466.5,
            "Conceptual diagram; holds no data and makes no performance claim.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must omit double quotes and braces"
    dest = FIGURES / "ch03" / "fig-03-1-five-companions"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch03_companions: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
