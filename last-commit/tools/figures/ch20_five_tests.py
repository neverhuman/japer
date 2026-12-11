#!/usr/bin/env python3
"""Draw Figure 20-4: Five tests for a dynamic asset and failure signatures.

Pure-vector, Amazon KDP-compliant five-row qualification gate diagram for
Chapter 20, Section 20.7 (Five Tests for a Dynamic Asset) of The Last Commit.
Turns the five qualities from Section 20.7 into required pass evidence paired
with the exact collapse mode and failure signature exposed when any single
test is missing:

  1. Regenerable   (loop arrow)     -> Rebuilt from sealed dossier under change
                                       vs. Fragility: works today; stalls when vendor changes
  2. Provable      (check square)   -> Digest-linked lineage and eval receipts
                                       vs. Opacity: unverified artifact; origin undocumented
  3. Lawful        (document glyph) -> Per-action grants cleared per jurisdiction
                                       vs. Legal hold: blocked reuse, training, or transfer
  4. Improving     (stepped bars)   -> Eval gains and captured failure traces
                                       vs. Stagnation: reproducible snapshot; defects recur
  5. Transferable  (split arrow)    -> Second team rebuilds with logged inputs
                                       vs. Key-person lock-in: tacit knowledge trapped in origin team

Conceptual qualification frame (Data: none; zero empirical measurements, zero
legal rulings, zero ledger IDs or bracket tokens inside SVG text or caption).

Geometry: 367.2 pt (5.10 in) wide by 478.0 pt tall (<= 545.0 pt KDP single-page
budget including caption), opaque PAPER backdrop rect (stroke="none"), zero
transparency, zero raster images.
Typography: Linux Biolinum O only; every text element >= 8.0 pt.
Strokes: every non-zero stroke-width >= 0.85 pt (clearing KDP's 0.75 pt floor).
Arrows: every visible bare shaft >= 12.4 pt, stopping 0.80 pt clear of edges.
Monochrome safety: redundant encoding across fills (>= 10% black-ink gray tint
#E5E5E2), inverted headers, rounded vs. sharp corners, solid vs. dashed vs.
double borders, filled vs. open triangular arrowheads, distinct vector icons,
and analytically clipped 45-degree diagonal hatching (step = 5.0 pt, sw = 0.85 pt).

    python3 tools/figures/ch20_five_tests.py
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass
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
    finish,
    line,
    rect,
    svg,
    text,
)

FIG_ID = "fig-20-4"
SLUG = "fig-20-4-five-tests-gate"
W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
CLEAR = 0.80  # outer-ink clearance between diagram arrow ends and box borders

# Warm tint of GRAY_LIGHT (#C9C9C6) at ~10.3% Rec.601 black-ink density so shaded
# fills hold cleanly on black-and-white Amazon KDP print-on-demand presses.
PRINT_TINT = "#E5E5E2"

TITLE = "Five tests for a dynamic asset and failure signatures"
SUBTITLE = "All five gates must hold together; missing any one yields a fragile artifact."
BADGE_TEXT = "Qualification frame"
FOOTER = (
    "Conceptual qualification frame; apply full gating to core capabilities, "
    "with counsel review for Test 3."
)
CAPTION = (
    "Figure 20-4. Five qualification tests separating a dynamic asset from a "
    "static snapshot, pairing required evidence with each failure signature."
)

# Zero double quotes, curly quotes, braces, or Unicode em dashes in ALT or SVG <desc>.
ALT = (
    "Five-row structured qualification gate diagram with three columns labeled Test, "
    "Evidence required to pass, and If missing failure signature. On the left, five "
    "rounded white-and-tinted gate cards with solid borders, a vertical teal accent "
    "left rail, and distinct geometric icons link downward in sequence through solid "
    "black filled-head arrows labeled Pass at the first transition and All 5 pass "
    "entering the outcome box. From the right edge of every gate card, a dashed black "
    "arrow with an open white triangular head, labeled Fail on row 1, exits rightward "
    "into a sharp-cornered tinted failure card bordered by a dashed outline and a "
    "diagonally hatched left stripe. Row 1, 1. Regenerable with a loop arrow icon, "
    "pairs Rebuilt from sealed dossier under change with Fragility, Works today; stalls "
    "when vendor changes. Row 2, 2. Provable with a check square icon, pairs "
    "Digest-linked lineage and eval receipts with Opacity, Unverified artifact; origin "
    "undocumented. Row 3, 3. Lawful with a document glyph icon, pairs Per-action grants "
    "cleared per jurisdiction with Legal hold, Blocked reuse, training, or transfer. "
    "Row 4, 4. Improving with zero-based stepped bars, pairs Eval gains and captured "
    "failure traces with Stagnation, Reproducible snapshot; defects recur. Row 5, "
    "5. Transferable with a split arrow icon, pairs Second team rebuilds with logged "
    "inputs with Key-person lock-in, Tacit knowledge trapped in origin team. Below row "
    "5, a double-bordered focal box with a checkmark circle reads All 5 passed: dynamic "
    "asset, Ready for a regeneration drill, aligned beside a dashed hatched-stripe "
    "summary box with a circle-X mark reading Any 1 missing, Fragile artifact; close "
    "gap. A full-width Key splits strip underneath contrasts Working today is not equal "
    "to regenerable in Tests 1 and 5 against Reproducible is not equal to improvable in "
    "Tests 2 and 4. A single-row legend explains the pass arrow, missing fail exit "
    "arrow, double-bordered outcome box, and hatched dashed failure card, above a "
    "footer noting this is a conceptual qualification frame for core capabilities with "
    "counsel review for Test 3."
)


@dataclass(frozen=True)
class GateRow:
    num: int
    name: str
    icon: str
    evidence: tuple[str, str]
    collapse: str
    failure: tuple[str, str]


ROWS: tuple[GateRow, ...] = (
    GateRow(
        num=1,
        name="1. Regenerable",
        icon="loop",
        evidence=("Rebuilt from sealed dossier", "under change"),
        collapse="Fragility",
        failure=("Works today; stalls when", "vendor changes"),
    ),
    GateRow(
        num=2,
        name="2. Provable",
        icon="check_square",
        evidence=("Digest-linked lineage and", "eval receipts"),
        collapse="Opacity",
        failure=("Unverified artifact; origin", "undocumented"),
    ),
    GateRow(
        num=3,
        name="3. Lawful",
        icon="document",
        evidence=("Per-action grants cleared", "per jurisdiction"),
        collapse="Legal hold",
        failure=("Blocked reuse, training,", "or transfer"),
    ),
    GateRow(
        num=4,
        name="4. Improving",
        icon="stepped_bars",
        evidence=("Eval gains and captured", "failure traces"),
        collapse="Stagnation",
        failure=("Reproducible snapshot;", "defects recur"),
    ),
    GateRow(
        num=5,
        name="5. Transferable",
        icon="split_arrow",
        evidence=("Second team rebuilds with", "logged inputs"),
        collapse="Key-person lock-in",
        failure=("Tacit knowledge trapped", "in origin team"),
    ),
)

SPEC = """# Figure 20-4: {title}

- **Figure ID:** fig-20-4 (`figures/ch20/fig-20-4-five-tests-gate.svg`)
- **Title:** {title}
- **Kind:** five-row qualification gate diagram (three-column monochrome-safe gate and failure matrix; horizontal sentence-case labels throughout)
- **Section:** 20.7 (Five Tests for a Dynamic Asset, end of 20.7, summarizing subsections 20.7.1 to 20.7.5 before the Questions to Ask box)
- **Purpose:** Turn the five qualities required of a dynamic asset in Section 20.7 into concrete pass evidence paired directly with the distinct collapse mode and failure signature exposed when any single test is missing.
- **Data:** none (conceptual qualification framework drawn from the Section 20.7 brief and aligned with ledger principle `B-07`; contains zero empirical measurements, zero legal rulings, and zero drill outcomes)
- **Elements:** Opaque white backdrop sized at {w:.1f} pt wide by {h:.1f} pt tall (5.10 in by {h_in:.2f} in, leaving ample height margin beneath the 545.0 pt single-page Amazon KDP paperback budget with caption). Header block displays the bold sentence-case title, a right-aligned dashed tint pill labeled `Qualification frame`, a one-line subtitle stating that all five gates must hold together, and a full-width 1.15 pt solid ink divider rule. Three aligned column headers separated by crisp seams use redundant grayscale-safe framing: inverted solid accent bar with bold white label `Test`; warm 10.3-percent gray tint (`#E5E5E2`) bar with solid 0.95 pt ink outline, accent checkmark disc, and bold ink label `Evidence required to pass`; and, across a 19.5 pt open gutter aligned over the exit arrows, a white bar with dashed 0.95 pt ink outline, circle-X mark, and label `If missing (failure signature)`. Below sit five horizontal rows (`42.0 pt` tall, separated vertically by `19.0 pt` gaps). On the left and center (`220.0 pt` wide), each rounded gate card (`rx = 3.0 pt`, solid `1.05 pt` ink border) joins a flush-rounded `4.5 pt` solid accent rail, a tinted `Test` compartment carrying a bordered white `18.0 x 18.0 pt` emblem tile with a distinct geometric black-ink mark (`loop arrow`, `check square`, `document glyph`, zero-based `stepped bars`, `split arrow`) beside the numbered bold title (`1. Regenerable`, `2. Provable`, `3. Lawful`, `4. Improving`, `5. Transferable`), and a white `Evidence required to pass` compartment listing the two-line required proof. Along the `Test` column axis (`x = 54.0 pt`), five solid `1.10 pt` ink downward arrows with filled triangular heads (every bare shaft `12.40 pt`, stopping `0.80 pt` clear of box edges, labeled `Pass` between rows 1 and 2 and `All 5 pass` beneath row 5) enforce conjunctive gating down into a double-bordered focal outcome card (`1.25 pt` solid ink outer frame, crisp white channel, `1.05 pt` solid accent inner frame, `#E5E5E2` fill, inverted accent checkmark disc aligned with the emblem axis) reading `All 5 passed: dynamic asset` and `Ready for a regeneration drill`. From the right edge of every gate card, a dashed `0.90 pt` ink horizontal arrow with an open white-filled triangular head (bare shaft `12.80 pt`, outer ink stopping `0.80 pt` clear of box borders, labeled `Fail` above row 1) leads rightward into a sharp-cornered failure signature card (`rx = 0`, `#E5E5E2` fill, dashed `0.95 pt` ink outline, `7.0 pt` white left stripe carrying analytically clipped 45-degree diagonal hatching at `5.0 pt` perpendicular spacing and `0.85 pt` dark-gray stroke) naming both the bold collapse mode and two-line signature (`Fragility: Works today; stalls when vendor changes`; `Opacity: Unverified artifact; origin undocumented`; `Legal hold: Blocked reuse, training, or transfer`; `Stagnation: Reproducible snapshot; defects recur`; `Key-person lock-in: Tacit knowledge trapped in origin team`). Beneath the failure column sits an aligned standalone reminder card (sharp dashed border, matching diagonal-hatched stripe, circle-X icon) reading `Any 1 missing` and `Fragile artifact; close gap`. Below the outcome row spans a full-width `#E5E5E2` strip (`0.95 pt` solid ink border) anchored by an inverted black `Key splits` tab separating `Working today ≠ regenerable (Tests 1, 5)` and `Reproducible ≠ improvable (Tests 2, 4)`. A single-row four-item monochrome-safe legend (`Pass (next gate)`, `Missing (fail exit)`, `All 5 met`, `Failure signature`) sits above a one-line footer noting that this is a conceptual qualification frame for core capabilities with counsel review for Test 3. All text uses horizontal `Linux Biolinum O` at 8.0 to 10.4 pt, every non-zero stroke measures 0.85 to 1.35 pt, and the artwork contains zero em dashes, zero opacity attributes, zero raster images, and zero ledger IDs in visible labels.
- **The one thing to see:** Passing only a subset produces a fragile artifact: reproducibility without an evaluator stops improving, and a working service without transferability dies with its team.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch20_five_tests.py`. Do not redraw or relabel; change the generator.
"""


def left_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled rectangle rounded strictly on top-left and bottom-left corners."""
    r = min(r, w, h / 2.0)
    d = (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x:.2f},{y + h - r:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def right_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled rectangle rounded strictly on top-right and bottom-right corners."""
    r = min(r, w, h / 2.0)
    d = (
        f"M{x:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w - r:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def circle(cx: float, cy: float, r: float, fill: str, stroke: str, sw: float) -> str:
    """Emit a pure-vector circle."""
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    )


def hatch_rect_45(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.45,
) -> list[str]:
    """Emit analytically clipped 45-degree '/' hatch lines inside [x, x+w] x [y, y+h].

    Uses exact perpendicular spacing >= 5.0 pt and stroke width >= 0.80 pt for clean
    monochrome toner reproduction on Amazon KDP paperbacks.
    """
    assert perp_step >= 5.0, f"hatch spacing below 5.0 pt: {perp_step}"
    assert sw >= 0.80, f"hatch stroke below 0.80 pt: {sw}"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    stride = perp_step * math.sqrt(2.0)
    out: list[str] = []
    c = x0 + y0 + stride * 0.48
    c_max = x1 + y1 - stride * 0.28
    while c <= c_max:
        px_a = max(x0, c - y1)
        px_b = min(x1, c - y0)
        if (px_b - px_a) * math.sqrt(2.0) >= 1.2:
            out.append(line(px_a, c - px_a, px_b, c - px_b, stroke=stroke, sw=sw))
        c += stride
    return out


def arrow_down_filled(
    x: float,
    y_top_edge: float,
    y_bot_edge: float,
    stroke: str = INK,
    sw: float = 1.10,
    head_len: float = 5.0,
    head_half_w: float = 3.0,
    clear: float = CLEAR,
) -> list[str]:
    """Emit a downward solid arrow stopping `clear` pt from both adjacent box borders."""
    y_start = y_top_edge + clear
    y_tip = y_bot_edge - clear
    y_base = y_tip - head_len
    bare = y_base - y_start
    assert clear >= 0.70, f"clearance below 0.70 pt: {clear}"
    assert bare >= 12.0, f"vertical arrow bare shaft below 12.0 pt: {bare:.2f}"
    # Shaft ends slightly tucked inside the filled head so anti-aliasing leaves no hairline seam.
    shaft_end = y_base + 0.55
    head = (
        f'<path d="M{x - head_half_w:.2f},{y_base:.2f} '
        f'L{x:.2f},{y_tip:.2f} L{x + head_half_w:.2f},{y_base:.2f} Z" '
        f'fill="{stroke}" stroke="none"/>'
    )
    return [line(x, y_start, x, shaft_end, stroke=stroke, sw=sw), head]


def arrow_right(
    x_left_edge: float,
    x_right_edge: float,
    y: float,
    stroke: str = INK,
    sw: float = 0.90,
    dash: str = "",
    head_len: float = 4.65,
    head_half_h: float = 2.85,
    open_head: bool = False,
    clear: float = CLEAR,
) -> list[str]:
    """Emit a rightward arrow stopping `clear` pt (outermost ink) from adjacent edges."""
    x_start = x_left_edge + clear
    tip_offset = (sw * 0.5) if open_head else 0.0
    x_tip = x_right_edge - clear - tip_offset
    x_base = x_tip - head_len
    bare = x_base - x_start
    assert clear >= 0.70, f"clearance below 0.70 pt: {clear}"
    assert bare >= 12.0, f"horizontal arrow bare shaft below 12.0 pt: {bare:.2f}"
    shaft_end = x_base if open_head else (x_base + 0.55)
    shaft = line(x_start, y, shaft_end, y, stroke=stroke, sw=sw, dash=dash)
    if open_head:
        head = (
            f'<path d="M{x_base:.2f},{y - head_half_h:.2f} '
            f'L{x_tip:.2f},{y:.2f} L{x_base:.2f},{y + head_half_h:.2f} Z" '
            f'fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
        )
    else:
        head = (
            f'<path d="M{x_base:.2f},{y - head_half_h:.2f} '
            f'L{x_tip:.2f},{y:.2f} L{x_base:.2f},{y + head_half_h:.2f} Z" '
            f'fill="{stroke}" stroke="none"/>'
        )
    return [shaft, head]


def check_disc(cx: float, cy: float, r: float, fill: str = ACCENT, ring: str = INK, ring_sw: float = 0.85, check_sw: float = 1.10) -> list[str]:
    """Emit a circular inverted badge containing a crisp white vector checkmark."""
    d = (
        f"M{cx - r * 0.45:.2f},{cy + r * 0.02:.2f} "
        f"L{cx - r * 0.12:.2f},{cy + r * 0.36:.2f} "
        f"L{cx + r * 0.48:.2f},{cy - r * 0.34:.2f}"
    )
    chk = (
        f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="{check_sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return [circle(cx, cy, r, fill=fill, stroke=ring, sw=ring_sw), chk]


def cross_disc(cx: float, cy: float, r: float, ring: str = INK, ring_sw: float = 0.88, x_sw: float = 0.92) -> list[str]:
    """Emit a white monochrome circle containing a crisp diagonal X stop glyph."""
    arm = r * 0.46
    cap = ' stroke-linecap="round"'
    p1 = f'<path d="M{cx - arm:.2f},{cy - arm:.2f} L{cx + arm:.2f},{cy + arm:.2f}" fill="none" stroke="{ring}" stroke-width="{x_sw}"{cap}/>'
    p2 = f'<path d="M{cx + arm:.2f},{cy - arm:.2f} L{cx - arm:.2f},{cy + arm:.2f}" fill="none" stroke="{ring}" stroke-width="{x_sw}"{cap}/>'
    return [circle(cx, cy, r, fill=PAPER, stroke=ring, sw=ring_sw), p1, p2]


def emblem_icon(kind: str, cx: float, cy: float, tile: float = 18.0) -> list[str]:
    """Emit a bordered white square tile holding one of five monochrome geometric marks."""
    half = tile / 2.0
    elems: list[str] = [
        f'<g id="icon-{kind}">',
        rect(cx - half, cy - half, tile, tile, fill=PAPER, stroke=INK, sw=0.90, rx=2.2),
    ]
    if kind == "loop":
        # Two opposing clockwise circular arcs forming a clean regeneration cycle glyph.
        r = 4.65
        for a_deg, b_deg in ((210.0, 342.0), (30.0, 162.0)):
            a, b = math.radians(a_deg), math.radians(b_deg)
            x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
            x2, y2 = cx + r * math.cos(b), cy + r * math.sin(b)
            elems.append(
                f'<path d="M{x1:.2f},{y1:.2f} A{r:.2f},{r:.2f} 0 0 1 {x2:.2f},{y2:.2f}" '
                f'fill="none" stroke="{INK}" stroke-width="1.05" stroke-linecap="round"/>'
            )
            # Tangent vector in clockwise direction (screen y-down): (-sin b, cos b).
            tx, ty = -math.sin(b), math.cos(b)
            nx, ny = math.cos(b), math.sin(b)
            tip_x, tip_y = x2 + tx * 1.95, y2 + ty * 1.95
            base_x, base_y = x2 - tx * 0.95, y2 - ty * 0.95
            w_wing = 1.75
            elems.append(
                f'<path d="M{tip_x:.2f},{tip_y:.2f} '
                f'L{base_x + nx * w_wing:.2f},{base_y + ny * w_wing:.2f} '
                f'L{base_x - nx * w_wing:.2f},{base_y - ny * w_wing:.2f} Z" '
                f'fill="{INK}" stroke="none"/>'
            )
    elif kind == "check_square":
        s = 10.2
        elems.append(rect(cx - s / 2.0, cy - s / 2.0, s, s, fill=PAPER, stroke=INK, sw=0.95, rx=1.4))
        d = f"M{cx - 2.9:.2f},{cy + 0.15:.2f} L{cx - 0.75:.2f},{cy + 2.45:.2f} L{cx + 3.15:.2f},{cy - 2.25:.2f}"
        elems.append(
            f'<path d="{d}" fill="none" stroke="{ACCENT}" stroke-width="1.30" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
        )
    elif kind == "document":
        dw, dh, fold = 8.8, 11.2, 2.8
        x0, y0 = cx - dw / 2.0, cy - dh / 2.0
        outline = (
            f"M{x0:.2f},{y0:.2f} L{x0 + dw - fold:.2f},{y0:.2f} "
            f"L{x0 + dw:.2f},{y0 + fold:.2f} L{x0 + dw:.2f},{y0 + dh:.2f} "
            f"L{x0:.2f},{y0 + dh:.2f} Z"
        )
        crease = (
            f"M{x0 + dw - fold:.2f},{y0:.2f} L{x0 + dw - fold:.2f},{y0 + fold:.2f} "
            f"L{x0 + dw:.2f},{y0 + fold:.2f}"
        )
        elems.append(f'<path d="{outline}" fill="{PAPER}" stroke="{INK}" stroke-width="0.92" stroke-linejoin="round"/>')
        elems.append(f'<path d="{crease}" fill="{PRINT_TINT}" stroke="{INK}" stroke-width="0.85" stroke-linejoin="round"/>')
        elems.append(line(x0 + 1.9, y0 + 5.7, x0 + dw - 1.9, y0 + 5.7, stroke=INK, sw=0.88))
        elems.append(line(x0 + 1.9, y0 + 8.5, x0 + dw - 3.1, y0 + 8.5, stroke=INK, sw=0.88))
    elif kind == "stepped_bars":
        y_base = cy + 4.9
        bw, gap = 2.75, 0.95
        x_start = cx - (3.0 * bw + 2.0 * gap) / 2.0
        specs = ((3.4, PAPER), (6.3, GRAY_LIGHT), (9.4, ACCENT))
        for i, (bh, fill) in enumerate(specs):
            bx = x_start + i * (bw + gap)
            elems.append(rect(bx, y_base - bh, bw, bh, fill=fill, stroke=INK, sw=0.85))
        elems.append(line(cx - 5.8, y_base, cx + 5.8, y_base, stroke=INK, sw=0.92))
    elif kind == "split_arrow":
        x_in = cx - 5.4
        x_mid = cx - 1.2
        x_tip = cx + 5.5
        hl, hh = 2.55, 1.85
        x_base = x_tip - hl
        dy = 3.25
        elems.append(line(x_in, cy, x_mid, cy, stroke=INK, sw=0.98))
        elems.append(line(x_mid, cy - dy, x_mid, cy + dy, stroke=INK, sw=0.98))
        for sy in (cy - dy, cy + dy):
            elems.append(line(x_mid, sy, x_base + 0.35, sy, stroke=INK, sw=0.98))
            elems.append(
                f'<path d="M{x_base:.2f},{sy - hh:.2f} L{x_tip:.2f},{sy:.2f} '
                f'L{x_base:.2f},{sy + hh:.2f} Z" fill="{INK}" stroke="none"/>'
            )
    else:
        raise ValueError(f"Unknown icon kind: {kind!r}")
    elems.append("</g>")
    return elems


def multiline_centered(
    x: float,
    yc: float,
    lines_txt: tuple[str, ...],
    size: float,
    leading: float,
    weight: str = "normal",
    fill: str = INK,
    anchor: str = "start",
    cap_ratio: float = 0.65,
) -> list[str]:
    """Emit stacked text lines optically centered around vertical midline `yc`."""
    n = len(lines_txt)
    y0 = yc - ((n - 1) * leading) / 2.0 + (cap_ratio * size) * 0.5
    return [
        text(x, y0 + i * leading, line_str, size=size, weight=weight, fill=fill, anchor=anchor)
        for i, line_str in enumerate(lines_txt)
    ]


def verify_copy(src_xml: str, spec_md: str) -> None:
    """Assert editorial, privacy-free copy, and typography invariants before export."""
    assert "\u2014" not in src_xml, "SVG source contains a Unicode em dash"
    assert "\u2014" not in spec_md, "Spec Markdown contains a Unicode em dash"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains double quotes or braces"
    assert len(ROWS) == 5, "Expected exactly five qualification tests"


def build_svg() -> tuple[str, float, float]:
    """Construct the pure-vector SVG XML for Figure 20-4 and return (xml, width, height)."""
    mx = 4.0
    right = W - mx  # 363.2 pt
    full_w = right - mx  # 359.2 pt

    # Horizontal grid shared across column headers, five gate rows, and bottom outcome row.
    rail_w = 4.5
    gate_x = mx
    gate_w = 220.0
    gate_r = gate_x + gate_w  # 224.0 pt
    div_x = 104.5  # Test compartment | Evidence compartment inside gate card
    hdr_seam = 1.0
    spine_x = 54.0  # Vertical pass-gate axis centered beneath the Test header

    gutter_w = 19.5  # Open exit channel yielding 12.80 pt bare dashed horizontal arrows
    fail_x = gate_r + gutter_w  # 243.5 pt
    fail_w = right - fail_x  # 119.7 pt
    hatch_w = 7.0

    emblem_cx = 23.0  # Shared center axis for the five geometric tiles and outcome checkmark disc
    test_txt_x = 37.0  # Shared left text edge for test names and outcome box lines
    evid_txt_x = div_x + 8.0  # 112.5 pt
    fail_txt_x = fail_x + hatch_w + 8.0  # 258.5 pt
    gate_rx = 3.0

    # Vertical rhythm (total H = 478.0 pt, 67.0 pt below the 545.0 pt single-page KDP limit).
    title_y = 14.8
    sub_y = 26.2
    top_rule_y = 32.0

    hdr_y = 38.0
    hdr_h = 18.8
    hdr_yc = hdr_y + hdr_h / 2.0

    rows_y0 = 64.5
    rh = 42.0
    row_gap = 19.0  # Yielding 12.40 pt bare solid downward pass arrows (19.0 - 2*0.80 - 5.0)
    rows_bot = rows_y0 + len(ROWS) * rh + (len(ROWS) - 1) * row_gap  # 350.5 pt

    out_y = rows_bot + row_gap  # 369.5 pt
    out_h = 31.0
    out_yc = out_y + out_h / 2.0
    out_bot = out_y + out_h  # 400.5 pt

    splits_y = out_bot + 10.5  # 411.0 pt
    splits_h = 26.0
    splits_yc = splits_y + splits_h / 2.0
    splits_bot = splits_y + splits_h  # 437.0 pt

    leg_rule_y = splits_bot + 8.5  # 445.5 pt
    leg_cy = leg_rule_y + 11.5  # 457.0 pt
    foot_y = leg_cy + 14.0  # 471.0 pt
    h = round(foot_y + 7.0, 1)  # 478.0 pt

    # Opaque PAPER backdrop covering the full canvas with zero stroke.
    body: list[str] = [rect(0.0, 0.0, W, h, fill=PAPER, stroke="none", sw=0)]

    # ── Header block ─────────────────────────────────────────────────────────
    body.append(text(mx, title_y, TITLE, size=10.4, weight="bold", fill=INK, anchor="start"))
    pill_w, pill_h = 77.0, 14.2
    pill_x = right - pill_w
    pill_y = 4.9
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PRINT_TINT, stroke=GRAY_DARK, sw=0.85, rx=2.0, dash="2.8,1.8"))
    body.append(text(pill_x + pill_w / 2.0, pill_y + pill_h / 2.0 + 2.55, BADGE_TEXT, size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(mx, sub_y, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, top_rule_y, right, top_rule_y, stroke=INK, sw=1.15))

    # ── Three column headers with grayscale-distinct framing ─────────────────
    h1_w = (div_x - hdr_seam) - gate_x  # 99.5 pt
    body.append(rect(gate_x, hdr_y, h1_w, hdr_h, fill=ACCENT, stroke=INK, sw=0.95))
    body.append(text(gate_x + h1_w / 2.0, hdr_yc + 2.65, "Test", size=8.2, weight="bold", fill=PAPER, anchor="middle"))

    h2_x = div_x + hdr_seam  # 105.5 pt
    h2_w = gate_r - h2_x  # 118.5 pt
    body.append(rect(h2_x, hdr_y, h2_w, hdr_h, fill=PRINT_TINT, stroke=INK, sw=0.95))
    ev_hdr_r = 3.9
    ev_group_w = ev_hdr_r * 2.0 + 3.0 + 95.9  # icon + gap + measured bold "Evidence required to pass"
    ev_group_x = h2_x + (h2_w - ev_group_w) / 2.0
    body.extend(check_disc(ev_group_x + ev_hdr_r, hdr_yc, r=ev_hdr_r, fill=ACCENT, ring=INK, ring_sw=0.85, check_sw=1.05))
    body.append(
        text(
            ev_group_x + ev_hdr_r * 2.0 + 3.0,
            hdr_yc + 2.65,
            "Evidence required to pass",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    body.append(rect(fail_x, hdr_y, fail_w, hdr_h, fill=PAPER, stroke=INK, sw=0.95, dash="3.6,2.0"))
    fl_hdr_r = 3.7
    fl_group_w = fl_hdr_r * 2.0 + 2.8 + 36.6 + 2.2 + 57.0  # icon + "If missing" + "(failure signature)"
    fl_group_x = fail_x + (fail_w - fl_group_w) / 2.0
    body.extend(cross_disc(fl_group_x + fl_hdr_r, hdr_yc, r=fl_hdr_r, ring=INK, ring_sw=0.85, x_sw=0.90))
    fl_label_x = fl_group_x + fl_hdr_r * 2.0 + 2.8
    body.append(text(fl_label_x, hdr_yc + 2.65, "If missing", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            fl_label_x + 36.6 + 2.2,
            hdr_yc + 2.60,
            "(failure signature)",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Five sequential qualification gate rows and rightward fail exits ─────
    for idx, row in enumerate(ROWS):
        y = rows_y0 + idx * (rh + row_gap)
        yc = y + rh / 2.0

        # Unified rounded gate card: accent rail | tinted Test cell | white Evidence cell.
        body.append(left_rounded_bar(gate_x, y, div_x - gate_x, rh, gate_rx, fill=PRINT_TINT))
        body.append(left_rounded_bar(gate_x, y, rail_w, rh, gate_rx, fill=ACCENT))
        body.append(right_rounded_bar(div_x, y, gate_r - div_x, rh, gate_rx, fill=PAPER))
        body.append(line(gate_x + rail_w, y, gate_x + rail_w, y + rh, stroke=INK, sw=0.85))
        body.append(line(div_x, y, div_x, y + rh, stroke=INK, sw=0.85))
        body.append(rect(gate_x, y, gate_w, rh, fill="none", stroke=INK, sw=1.05, rx=gate_rx))

        # Geometric mark + numbered bold test title.
        body.extend(emblem_icon(row.icon, emblem_cx, yc, tile=18.0))
        body.append(text(test_txt_x, yc + 2.75, row.name, size=8.4, weight="bold", fill=INK, anchor="start"))

        # Required pass evidence (two comfortably wrapped lines).
        body.extend(multiline_centered(evid_txt_x, yc, row.evidence, size=8.1, leading=10.6, fill=INK, anchor="start"))

        # Rightward dashed exit arrow (open white triangle head, bare shaft = 12.80 pt).
        body.extend(
            arrow_right(
                gate_r,
                fail_x,
                yc,
                stroke=INK,
                sw=0.90,
                dash="3.1,1.9",
                head_len=4.65,
                head_half_h=2.85,
                open_head=True,
                clear=CLEAR,
            )
        )
        if idx == 0:
            body.append(
                text(
                    gate_r + gutter_w / 2.0,
                    yc - 5.2,
                    "Fail",
                    size=8.0,
                    style="italic",
                    fill=GRAY_DARK,
                    anchor="middle",
                )
            )

        # Sharp-cornered failure signature stop card with diagonal-hatched left rail and dashed outline.
        body.append(rect(fail_x, y, fail_w, rh, fill=PRINT_TINT, stroke="none", sw=0))
        body.append(rect(fail_x, y, hatch_w, rh, fill=PAPER, stroke="none", sw=0))
        body.extend(hatch_rect_45(fail_x, y, hatch_w, rh, perp_step=5.0, stroke=GRAY_DARK, sw=0.85))
        body.append(line(fail_x + hatch_w, y, fail_x + hatch_w, y + rh, stroke=INK, sw=0.85))
        body.append(rect(fail_x, y, fail_w, rh, fill="none", stroke=INK, sw=0.95, dash="3.8,2.2"))

        # Bold collapse-mode heading above the two-line concrete failure signature.
        body.append(text(fail_txt_x, y + 13.0, row.collapse, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(fail_txt_x, y + 23.6, row.failure[0], size=8.0, fill=INK, anchor="start"))
        body.append(text(fail_txt_x, y + 33.4, row.failure[1], size=8.0, fill=INK, anchor="start"))

        # Vertical solid downward pass arrow to next gate (or final qualification outcome).
        next_y = out_y if idx == len(ROWS) - 1 else (y + rh + row_gap)
        gap_mid_y = y + rh + row_gap / 2.0
        body.extend(
            arrow_down_filled(
                spine_x,
                y + rh,
                next_y,
                stroke=INK,
                sw=1.10,
                head_len=5.0,
                head_half_w=3.0,
                clear=CLEAR,
            )
        )
        if idx == 0:
            body.append(
                text(
                    spine_x + 6.5,
                    gap_mid_y + 2.45,
                    "Pass",
                    size=8.0,
                    style="italic",
                    fill=GRAY_DARK,
                    anchor="start",
                )
            )
        elif idx == len(ROWS) - 1:
            body.append(
                text(
                    spine_x + 6.5,
                    gap_mid_y + 2.55,
                    "All 5 pass",
                    size=8.0,
                    weight="bold",
                    fill=INK,
                    anchor="start",
                )
            )

    # ── Bottom outcome row: double-bordered pass card beside standalone stop summary ─
    body.append(rect(gate_x, out_y, gate_w, out_h, fill=PAPER, stroke=INK, sw=1.25, rx=2.8))
    inset = 2.95  # Produces a clean ~1.8 pt white channel between outer ink and inner accent strokes.
    body.append(
        rect(
            gate_x + inset,
            out_y + inset,
            gate_w - 2.0 * inset,
            out_h - 2.0 * inset,
            fill=PRINT_TINT,
            stroke=ACCENT,
            sw=1.05,
            rx=1.4,
        )
    )
    body.extend(check_disc(emblem_cx, out_yc, r=6.7, fill=ACCENT, ring=INK, ring_sw=0.90, check_sw=1.35))
    body.append(text(test_txt_x, out_yc - 2.6, "All 5 passed: dynamic asset", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(test_txt_x, out_yc + 7.2, "Ready for a regeneration drill", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(rect(fail_x, out_y, fail_w, out_h, fill=PAPER, stroke="none", sw=0))
    body.extend(hatch_rect_45(fail_x, out_y, hatch_w, out_h, perp_step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(line(fail_x + hatch_w, out_y, fail_x + hatch_w, out_y + out_h, stroke=INK, sw=0.85))
    body.append(rect(fail_x, out_y, fail_w, out_h, fill="none", stroke=INK, sw=0.95, dash="3.8,2.2"))
    body.extend(cross_disc(fail_x + hatch_w + 9.2, out_yc, r=4.3, ring=INK, ring_sw=0.90, x_sw=0.95))
    stop_txt_x = fail_x + hatch_w + 17.6  # 268.1 pt (leaving 95.1 pt to right edge for 82.5 pt line)
    body.append(text(stop_txt_x, out_yc - 2.6, "Any 1 missing", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(text(stop_txt_x, out_yc + 7.2, "Fragile artifact; close gap", size=8.0, fill=GRAY_DARK, anchor="start"))

    # ── Key splits diagnostic callout strip ──────────────────────────────────
    tab_w = 52.0
    body.append(rect(mx, splits_y, full_w, splits_h, fill=PRINT_TINT, stroke="none", sw=0))
    body.append(rect(mx, splits_y, tab_w, splits_h, fill=INK, stroke="none", sw=0))
    body.append(text(mx + tab_w / 2.0, splits_yc + 2.65, "Key splits", size=8.1, weight="bold", fill=PAPER, anchor="middle"))

    split_mid_x = mx + tab_w + (full_w - tab_w) * 0.507  # Slightly weighted left for the longer clause.
    body.append(line(split_mid_x, splits_y + 4.5, split_mid_x, splits_bot - 4.5, stroke=GRAY_DARK, sw=0.85))
    left_cx = (mx + tab_w + split_mid_x) / 2.0
    right_cx = (split_mid_x + right) / 2.0
    body.append(
        text(
            left_cx,
            splits_yc + 2.6,
            "Working today \u2260 regenerable (Tests 1, 5)",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            right_cx,
            splits_yc + 2.6,
            "Reproducible \u2260 improvable (Tests 2, 4)",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(rect(mx, splits_y, full_w, splits_h, fill="none", stroke=INK, sw=0.95))

    # ── Single-row monochrome-safe legend and reading footer ─────────────────
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.85))

    # Swatch 1: solid pass arrow (bare shaft = 14.0 pt).
    l1_x = mx
    body.extend(arrow_right(l1_x - CLEAR, l1_x + 18.6 + CLEAR, leg_cy, stroke=INK, sw=1.10, head_len=4.6, head_half_h=2.7, open_head=False, clear=CLEAR))
    body.append(text(l1_x + 22.8, leg_cy + 2.6, "Pass (next gate)", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: dashed fail-exit arrow with open triangular head (bare shaft = 13.75 pt).
    l2_x = 104.5
    body.extend(arrow_right(l2_x - CLEAR, l2_x + 18.6 + CLEAR, leg_cy, stroke=INK, sw=0.90, dash="3.1,1.9", head_len=4.4, head_half_h=2.65, open_head=True, clear=CLEAR))
    body.append(text(l2_x + 22.8, leg_cy + 2.6, "Missing (fail exit)", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: mini double-bordered focal outcome card.
    l3_x = 212.5
    sw_w, sw_h = 16.0, 9.8
    sw_y = leg_cy - sw_h / 2.0
    body.append(rect(l3_x, sw_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=0.90, rx=1.4))
    body.append(rect(l3_x + 2.3, sw_y + 2.3, sw_w - 4.6, sw_h - 4.6, fill=PRINT_TINT, stroke=ACCENT, sw=0.85, rx=0.6))
    body.append(text(l3_x + sw_w + 4.4, leg_cy + 2.6, "All 5 met", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: mini dashed failure card with diagonal-hatched left stripe.
    l4_x = 287.2
    body.append(rect(l4_x, sw_y, sw_w, sw_h, fill=PRINT_TINT, stroke="none", sw=0))
    body.append(rect(l4_x, sw_y, 5.4, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(hatch_rect_45(l4_x, sw_y, 5.4, sw_h, perp_step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.4))
    body.append(line(l4_x + 5.4, sw_y, l4_x + 5.4, sw_y + sw_h, stroke=INK, sw=0.85))
    body.append(rect(l4_x, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.88, dash="2.8,1.6"))
    body.append(text(l4_x + sw_w + 4.4, leg_cy + 2.6, "Failure signature", size=8.0, fill=INK, anchor="start"))

    body.append(text(mx, foot_y, FOOTER, size=8.0, fill=GRAY_DARK, anchor="start"))

    xml = svg(W, h, body, TITLE, ALT)
    return xml, W, h


def main() -> int:
    """Generate .src.svg, outlined .svg, .pdf, and .spec.md for Figure 20-4."""
    dest = FIGURES / "ch20" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(f"{SLUG}.src.svg")
    xml, w, h = build_svg()
    spec_text = SPEC.format(title=TITLE, caption=CAPTION, alt=ALT, w=w, h=h, h_in=h / PT_PER_IN)
    verify_copy(xml, spec_text)
    src.write_text(xml, encoding="utf-8")
    finish(src)
    dest.with_name(f"{SLUG}.spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch20_five_tests: wrote {src.name}, {SLUG}.svg, {SLUG}.pdf, {SLUG}.spec.md ({w:.1f} x {h:.1f} pt)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
