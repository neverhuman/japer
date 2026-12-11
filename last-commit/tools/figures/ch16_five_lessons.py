#!/usr/bin/env python3
"""Draw Figure 16-5: Five non-pooled lessons anchored to the campaign card.

Five-track parallel guardrail matrix for Chapter 16, Section 16.7 of
The Last Commit. Maps each operational lesson onto its anchored campaign-card
fields (Table 16-1, F1 to F9), the reporting failure it blocks, and the
corresponding generic candidate example, using five physically separated
horizontal rounded bands with closed right endcaps and zero merging arrow or
pooled total.

Pure-vector, opaque white backdrop, Linux Biolinum O only (>= 8.0 pt), all
non-zero strokes >= 0.85 pt, zero em dashes in visible text, and redundant
monochrome-safe encodings for black-and-white Amazon KDP print.

    python3 tools/figures/ch16_five_lessons.py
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
    rect,
    svg,
    text,
)

TITLE = "Five non-pooled lessons anchored to the campaign card"
SUBTITLE = "Parallel reporting guardrails across the candidate records: zero shared total"
CAPTION = (
    "Figure 16-5. Five operational lessons across the candidate records, "
    "each anchored to its campaign-card fields and the reporting failure it blocks."
)
ALT = (
    "Five separated horizontal bands stacked vertically with no merging arrow or total box. "
    "Band 1 reads Control decides, fields F5 and F6, prevents story without baseline, "
    "two-lane fluid screen. "
    "Band 2 reads Tier bounds the noun, fields F2 and F8, prevents calling screen or "
    "override a pass, hand tool, compiler, and recognizer. "
    "Band 3 reads Warm start is a baseline, fields F3 and F5, prevents crediting prior "
    "design to search, warm-started hand-tool islands. "
    "Band 4 reads Null is an asset, fields F6 and F7, prevents file-drawer bias by "
    "omission, held feature-search baseline. "
    "Band 5 reads Rights travel with artifact, field F9, prevents unshippable or uncleared "
    "output, open clearance fields for counsel. "
    "Each band shows a circled numeral, a nine-slot card-field strip marking anchored slots "
    "from F1 to F9, a circle-slash blocked-failure mark, and a closed right endcap. "
    "A full-width dashed and diagonally hatched bottom bar states that the tracks are "
    "independent and rows must never be summed into a pooled campaign success rate."
)

# (track_num, lesson_lines, field_badge, anchored_slots_1based, field_gloss, prevents_lines, example_lines)
TRACKS: list[
    tuple[int, tuple[str, ...], str, tuple[int, ...], str, tuple[str, ...], tuple[str, ...]]
] = [
    (
        1,
        ("Control decides",),
        "F5, F6",
        (5, 6),
        "control, result",
        ("Story without", "baseline"),
        ("Two-lane fluid", "screen"),
    ),
    (
        2,
        ("Tier bounds", "the noun"),
        "F2, F8",
        (2, 8),
        "tier, boundary",
        ("Calling screen or", "override a pass"),
        ("Hand tool, compiler,", "and recognizer"),
    ),
    (
        3,
        ("Warm start is", "a baseline"),
        "F3, F5",
        (3, 5),
        "structure, control",
        ("Crediting prior", "design to search"),
        ("Warm-started", "hand-tool islands"),
    ),
    (
        4,
        ("Null is an asset",),
        "F6, F7",
        (6, 7),
        "result, discards",
        ("File-drawer bias", "by omission"),
        ("Held feature-search", "baseline"),
    ),
    (
        5,
        ("Rights travel", "with artifact"),
        "F9",
        (9,),
        "rights, provenance",
        ("Unshippable or", "uncleared output"),
        ("Open clearance", "fields (counsel)"),
    ),
]

SPEC = """# Figure 16-5: {title}

- **Figure ID:** fig-16-5
- **Title:** {title}
- **Kind:** five-track parallel guardrail matrix diagram
- **Section:** 16.7 (Five Lessons Across the Campaigns, after 16.7.5)
- **Purpose:** fulfill the five-lessons exhibit by binding each operational lesson to its campaign-card fields, blocked reporting failure, and generic candidate example while visually enforcing the non-pooling prohibition across campaigns
- **Data:** none; structural synthesis diagram pointing to candidate campaign-card fields (`Table 16-1`, `F1` to `F9`) and generic candidate records (`Table 16-3`, spanning `R-OT-04`, `R-OT-05`, `R-OT-06`, `R-DP-09`, and `R-VX-11`) without adding numbers or pooling a combined rate
- **Elements:** opaque white backdrop sized at {w:.1f} pt wide by {h:.1f} pt tall (5.10 in by {h_in:.2f} in, well under the 545.0 pt single-page Amazon KDP ceiling with caption). Header block with bold sentence-case title, subtitle stating parallel reporting guardrails with zero shared total, and a full-width 1.10 pt solid ink rule. Four separated column header cells with redundant grayscale-safe framing: solid accent with inverted white text for `#` and `Lesson`; light tint with solid ink outline for `Card fields`; open white with dashed ink outline and a circle-slash mark for `Prevents (failure)`; and light tint with solid ink outline for `Candidate example`. Below the headers sit five physically separated horizontal rounded bands (`rx = 3.0 pt`, `40.0 pt` tall, separated by `6.8 pt` empty white gaps) with no merging arrow, summing bracket, or total column on the right. Each band carries alternating white and light-tint interior fills framed by a 1.00 pt solid ink outline, a 4.0 pt flush-rounded solid accent left rail bordered inside by a 0.85 pt ink rule, a 3.4 pt flush-rounded light-gray closed right endcap bordered inside by a 0.90 pt ink double-barline stop rule, inset 0.85 pt light-gray internal vertical separators, a circled numeral `1` to `5` (solid accent fill, 0.90 pt ink border, inverted bold white numeral) beside the bold lesson headline, a framed white field badge (`F5, F6`; `F2, F8`; `F3, F5`; `F6, F7`; `F9`) above a nine-slot horizontal campaign-card fingerprint strip (`F1` to `F9`, anchored slots filled solid accent with 0.95 pt ink border, unanchored slots open white with 0.85 pt gray borders) and plain-language field gloss (`control, result`; `tier, boundary`; `structure, control`; `result, discards`; `rights, provenance`), a monochrome circle-slash icon beside the reporting failure blocked, and the generic candidate example using zero project code names or vendor labels. Beneath a wider 9.5 pt gap sits a sharp-cornered full-width non-pooling rule bar filled with light tint, framed with a 0.95 pt dashed ink border, anchored at both ends by pure-vector 45-degree diagonally hatched stop rails (5.2 pt perpendicular spacing, 0.85 pt ink stroke), reading `Independent tracks: never sum rows or compute a pooled campaign success rate.` Below a light separator rule sit a four-item grayscale-safe legend (closed lesson track swatch, anchored card slot, other slot F1 to F9, and circle-slash blocked-failure mark) and a one-line footer noting that Table 16-1 fields F1 (objective) and F4 (budget) frame every run with zero values pooled across tracks. All typography is horizontal `Linux Biolinum O` at 8.0 to 10.4 pt, every non-zero stroke is 0.85 to 1.10 pt, and zero em dashes, transparency attributes, or raster images are used.
- **The one thing to see:** Each lesson binds one reporting failure to specific campaign-card fields, and the five tracks deliberately stop on closed right ends instead of converging into an aggregate success rate.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch16_five_lessons.py`. Do not redraw or relabel; change the generator.
"""


def left_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a pure-vector filled strip rounded on top-left and bottom-left corners only."""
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
    """Emit a pure-vector filled strip rounded on top-right and bottom-right corners only."""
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
    """Emit a crisp vector circle."""
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def blocked_icon(cx: float, cy: float, r: float = 3.45, stroke: str = INK, sw: float = 0.88) -> list[str]:
    """Emit a monochrome-safe circle-slash icon signifying a blocked reporting failure."""
    delta = r * math.sqrt(0.5)
    return [
        circle(cx, cy, r, fill=PAPER, stroke=stroke, sw=sw),
        line(cx - delta, cy - delta, cx + delta, cy + delta, stroke=stroke, sw=sw),
    ]


def hatch_rect_45(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float = 5.2,
    stroke: str = INK,
    sw: float = 0.85,
) -> list[str]:
    """Emit pure-vector 45-degree diagonal hatch lines clipped strictly to [x, x+w] x [y, y+h].

    Lines follow (px - x) + (py - y) = c so they rise from bottom-left to top-right
    with exact perpendicular spacing `perp_step` (>= 5.0 pt for KDP print legibility).
    """
    stride = perp_step * math.sqrt(2.0)
    out: list[str] = []
    c = stride * 0.55
    c_max = w + h - 0.5
    while c < c_max:
        # Endpoints along parameter px = x + t, py = y + c - t, keeping 0 <= t <= w and 0 <= c - t <= h.
        t_lo = max(0.0, c - h)
        t_hi = min(w, c)
        if (t_hi - t_lo) * math.sqrt(2.0) >= 1.6:
            out.append(line(x + t_lo, y + c - t_lo, x + t_hi, y + c - t_hi, stroke=stroke, sw=sw))
        c += stride
    return out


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
    """Emit horizontally anchored text lines optically centered on vertical midline `yc`."""
    n = len(lines_txt)
    y0 = yc - ((n - 1) * leading) / 2.0 + (cap_ratio * size) * 0.5
    return [
        text(x, y0 + i * leading, s, size=size, weight=weight, fill=fill, anchor=anchor)
        for i, s in enumerate(lines_txt)
    ]


def field_slot_strip(cx: float, y: float, anchored: tuple[int, ...], cell: float = 6.4) -> list[str]:
    """Emit a compact nine-slot campaign-card fingerprint (F1 to F9 left to right)."""
    total_w = 9.0 * cell
    x0 = cx - total_w / 2.0
    elems: list[str] = []
    # Base open cells for all nine slots (F1..F9).
    for idx in range(1, 10):
        sx = x0 + (idx - 1) * cell
        elems.append(rect(sx, y, cell, cell, fill=PAPER, stroke=GRAY_LIGHT, sw=0.85))
    # Crisp enclosing frame so edge empty slots (F1, F9) stay distinct on white bands.
    elems.append(rect(x0, y, total_w, cell, fill="none", stroke=GRAY_DARK, sw=0.85))
    # Overlay anchored slots last so their heavier solid ink perimeter reads clearly on top.
    for idx in anchored:
        sx = x0 + (idx - 1) * cell
        elems.append(rect(sx, y, cell, cell, fill=ACCENT, stroke=INK, sw=0.95))
    return elems


def verify_copy(src_text: str) -> None:
    """Assert basic editorial and typographic invariants on generated source text."""
    assert "\u2014" not in src_text, "Visible SVG source must not contain Unicode em dashes"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden quotes or braces"
    assert len(TRACKS) == 5, "Expected exactly five non-pooled lesson tracks"
    for num, _, _, slots, _, _, _ in TRACKS:
        assert 1 <= num <= 5
        assert all(1 <= s <= 9 for s in slots)


def build_svg() -> tuple[str, float, float]:
    """Construct the complete pure-vector SVG document and return (svg_xml, width_pt, height_pt)."""
    w = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    mx = 4.0
    right = w - mx  # 363.2 pt
    band_w = right - mx  # 359.2 pt
    band_rx = 3.0

    # Horizontal grid shared by headers and all five independent horizontal bands.
    rail_l_w = 4.0
    cap_r_w = 3.4
    div1 = 105.0  # Lesson | Card fields
    div2 = 183.0  # Card fields | Prevents
    div3 = 274.0  # Prevents | Candidate example
    cap_r_x = right - cap_r_w  # 359.8 pt

    num_cx = 20.0
    num_r = 6.8
    lesson_x = 32.0
    field_cx = (div1 + div2) / 2.0  # 144.0 pt
    badge_w = 42.0
    badge_h = 12.0
    blk_cx = 194.0
    prev_x = 202.0
    ex_x = 281.0

    # Vertical rhythm (fits comfortably on one 7 x 10 in page with caption; H = 360.0 pt <= 545.0 pt).
    title_y = 14.8
    sub_y = 25.8
    top_rule_y = 31.6

    hdr_y = 37.2
    hdr_h = 17.6
    hdr_yc = hdr_y + hdr_h / 2.0

    rows_y0 = 61.6
    rh = 40.0
    row_gap = 6.8
    rows_bot = rows_y0 + len(TRACKS) * rh + (len(TRACKS) - 1) * row_gap  # 288.8 pt

    strip_y = rows_bot + 9.4  # 298.2 pt
    strip_h = 22.8
    strip_yc = strip_y + strip_h / 2.0
    strip_rail_w = 8.5

    leg_rule_y = strip_y + strip_h + 7.8  # 328.8 pt
    leg_cy = leg_rule_y + 10.6  # 339.4 pt
    foot_y = leg_cy + 13.4  # 352.8 pt
    h = round(foot_y + 7.2, 1)  # 360.0 pt

    body: list[str] = [rect(0.0, 0.0, w, h, fill=PAPER, stroke="none", sw=0)]

    # ── Header block ─────────────────────────────────────────────────────────
    body.append(text(mx, title_y, TITLE, size=10.4, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, sub_y, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, top_rule_y, right, top_rule_y, stroke=INK, sw=1.10))

    # ── Column header cells (tiny 2.0 pt seams keep solid and dashed frames clean) ─
    seam = 1.0
    # 1. Lesson: inverted solid accent bar with white type
    body.append(rect(mx, hdr_y, (div1 - seam) - mx, hdr_h, fill=ACCENT, stroke=INK, sw=0.90))
    body.append(text(num_cx, hdr_yc + 2.65, "#", size=8.1, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(lesson_x, hdr_yc + 2.65, "Lesson", size=8.1, weight="bold", fill=PAPER, anchor="start"))

    # 2. Card fields: tinted bar with solid ink outline
    body.append(rect(div1 + seam, hdr_y, (div2 - seam) - (div1 + seam), hdr_h, fill=TINT, stroke=INK, sw=0.90))
    body.append(text(field_cx, hdr_yc + 2.65, "Card fields", size=8.1, weight="bold", fill=INK, anchor="middle"))

    # 3. Prevents: open white bar with dashed ink outline and circle-slash mark
    body.append(
        rect(
            div2 + seam,
            hdr_y,
            (div3 - seam) - (div2 + seam),
            hdr_h,
            fill=PAPER,
            stroke=INK,
            sw=0.90,
            dash="3.6,2.0",
        )
    )
    body.extend(blocked_icon(blk_cx, hdr_yc, r=3.15, stroke=INK, sw=0.85))
    body.append(text(prev_x, hdr_yc + 2.65, "Prevents", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(text(prev_x + 34.8, hdr_yc + 2.6, "(failure)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # 4. Candidate example: tinted bar with solid ink outline
    body.append(rect(div3 + seam, hdr_y, right - (div3 + seam), hdr_h, fill=TINT, stroke=INK, sw=0.90))
    body.append(text(ex_x, hdr_yc + 2.65, "Candidate example", size=8.1, weight="bold", fill=INK, anchor="start"))

    # ── Five physically separated horizontal lesson bands ────────────────────
    y = rows_y0
    for idx, (num, lesson_lines, badge, slots, gloss, prev_lines, ex_lines) in enumerate(TRACKS):
        yc = y + rh / 2.0
        band_fill = PAPER if idx % 2 == 0 else TINT

        # Base rounded interior fill, flush accent left bar, flush light-gray closed right endcap.
        body.append(rect(mx, y, band_w, rh, fill=band_fill, stroke="none", sw=0, rx=band_rx))
        body.append(left_rounded_bar(mx, y, rail_l_w, rh, band_rx, fill=ACCENT))
        body.append(right_rounded_bar(cap_r_x, y, cap_r_w, rh, band_rx, fill=GRAY_LIGHT))

        # Interior crisp dividers for left rail and closed right double-barline stop cap.
        body.append(line(mx + rail_l_w, y, mx + rail_l_w, y + rh, stroke=INK, sw=0.85))
        body.append(line(cap_r_x, y, cap_r_x, y + rh, stroke=INK, sw=0.90))

        # Inset column dividers emphasize horizontal within-track grouping without vertical pooling cues.
        for dx in (div1, div2, div3):
            body.append(line(dx, y + 4.8, dx, y + rh - 4.8, stroke=GRAY_LIGHT, sw=0.85))

        # Outer closed rounded ink frame drawn cleanly over rails and endcap.
        body.append(rect(mx, y, band_w, rh, fill="none", stroke=INK, sw=1.00, rx=band_rx))

        # Col 1: inverted bold numeral inside solid accent disc framed in ink + bold lesson headline.
        body.append(circle(num_cx, yc, num_r, fill=ACCENT, stroke=INK, sw=0.90))
        body.append(text(num_cx, yc + 2.75, str(num), size=8.3, weight="bold", fill=PAPER, anchor="middle"))
        body.extend(
            multiline_centered(lesson_x, yc, lesson_lines, size=8.3, leading=10.1, weight="bold", fill=INK)
        )

        # Col 2: framed field badge, nine-slot card map (F1..F9), and compact Table 16-1 field gloss.
        badge_y = y + 4.1
        body.append(rect(field_cx - badge_w / 2.0, badge_y, badge_w, badge_h, fill=PAPER, stroke=INK, sw=0.90, rx=1.6))
        body.append(text(field_cx, badge_y + 8.6, badge, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.extend(field_slot_strip(field_cx, y + 20.1, slots, cell=6.4))
        body.append(text(field_cx, y + 34.7, gloss, size=8.0, fill=GRAY_DARK, anchor="middle"))

        # Col 3: monochrome blocked-failure icon + failure prevented.
        body.extend(blocked_icon(blk_cx, yc, r=3.45, stroke=INK, sw=0.88))
        body.extend(
            multiline_centered(prev_x, yc, prev_lines, size=8.1, leading=9.9, weight="normal", fill=INK)
        )

        # Col 4: generic candidate record example (no project code names, no pooling arrow).
        body.extend(
            multiline_centered(ex_x, yc, ex_lines, size=8.0, leading=9.9, weight="normal", fill=INK)
        )

        y += rh + row_gap

    # ── Bottom full-width non-pooling rule bar (sharp corners, dashed border, hatched end rails) ─
    body.append(rect(mx, strip_y, band_w, strip_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(mx, strip_y, strip_rail_w, strip_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(right - strip_rail_w, strip_y, strip_rail_w, strip_h, fill=PAPER, stroke="none", sw=0))
    body.extend(hatch_rect_45(mx, strip_y, strip_rail_w, strip_h, perp_step=5.2, stroke=INK, sw=0.85))
    body.extend(hatch_rect_45(right - strip_rail_w, strip_y, strip_rail_w, strip_h, perp_step=5.2, stroke=INK, sw=0.85))
    body.append(line(mx + strip_rail_w, strip_y, mx + strip_rail_w, strip_y + strip_h, stroke=INK, sw=0.90))
    body.append(line(right - strip_rail_w, strip_y, right - strip_rail_w, strip_y + strip_h, stroke=INK, sw=0.90))
    body.append(rect(mx, strip_y, band_w, strip_h, fill="none", stroke=INK, sw=0.95, dash="4.4,2.4"))

    # Lead bold phrase + regular continuation centered optically inside [mx + strip_rail_w, right - strip_rail_w].
    lead_txt = "Independent tracks:"
    rest_txt = "never sum rows or compute a pooled campaign success rate."
    lead_w = 73.2  # measured Linux Biolinum O Bold at 8.1 pt
    gap_w = 2.4
    total_strip_txt_w = lead_w + gap_w + 200.8  # measured Linux Biolinum O Regular at 8.1 pt
    strip_tx = w / 2.0 - total_strip_txt_w / 2.0
    body.append(text(strip_tx, strip_yc + 2.65, lead_txt, size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(text(strip_tx + lead_w + gap_w, strip_yc + 2.65, rest_txt, size=8.1, fill=INK, anchor="start"))

    # ── Monochrome-safe legend and reading footer ────────────────────────────
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.85))

    # Swatch 1: closed lesson track
    l1_x = mx
    sw_w, sw_h = 16.0, 8.8
    sw_y = leg_cy - sw_h / 2.0
    body.append(rect(l1_x, sw_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0, rx=1.6))
    body.append(left_rounded_bar(l1_x, sw_y, 3.4, sw_h, 1.6, fill=ACCENT))
    body.append(right_rounded_bar(l1_x + sw_w - 2.6, sw_y, 2.6, sw_h, 1.6, fill=GRAY_LIGHT))
    body.append(line(l1_x + 3.4, sw_y, l1_x + 3.4, sw_y + sw_h, stroke=INK, sw=0.85))
    body.append(line(l1_x + sw_w - 2.6, sw_y, l1_x + sw_w - 2.6, sw_y + sw_h, stroke=INK, sw=0.85))
    body.append(rect(l1_x, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.85, rx=1.6))
    body.append(text(l1_x + 20.5, leg_cy + 2.6, "Closed lesson track", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: anchored card slot
    l2_x = 109.9
    sq = 6.4
    sq_y = leg_cy - sq / 2.0
    body.append(rect(l2_x, sq_y, sq, sq, fill=ACCENT, stroke=INK, sw=0.95))
    body.append(text(l2_x + 10.6, leg_cy + 2.6, "Anchored card slot", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: unanchored card slot
    l3_x = 204.4
    body.append(rect(l3_x, sq_y, sq, sq, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(text(l3_x + 10.6, leg_cy + 2.6, "Other slot (F1 to F9)", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: blocked failure icon
    l4_x = 303.1
    body.extend(blocked_icon(l4_x + 3.2, leg_cy, r=3.2, stroke=INK, sw=0.85))
    body.append(text(l4_x + 10.6, leg_cy + 2.6, "Blocked failure", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            mx,
            foot_y,
            "Table 16-1 fields: F1 objective and F4 budget frame every run; no values are pooled across tracks.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    xml = svg(w, h, body, TITLE, ALT)
    verify_copy(xml)
    return xml, w, h


def main() -> int:
    dest = FIGURES / "ch16" / "fig-16-5-five-lessons-guardrails"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    xml, w, h = build_svg()
    src.write_text(xml, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT, w=w, h=h, h_in=h / PT_PER_IN),
        encoding="utf-8",
    )
    print(f"ch16_five_lessons: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
