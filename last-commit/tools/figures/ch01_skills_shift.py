#!/usr/bin/env python3
"""Draw Figure 1-5: Skills shift and the operator-to-toolmaker continuum.

Two-tier directional shift diagram with a horizontal role-continuum bar for
Chapter 1, Section 1.6 (Agentic Engineering Skills and Activities) of
The Last Commit. Pairs each of the five appreciating engineering skills with
the inspectable artifact it produces, shows validation moving upward from the
depreciating bottleneck of hand-typing speed, and maps operators and toolmakers
onto a single qualitative continuum under one accountable owner.

Pure-vector, opaque white backdrop, Linux Biolinum O only (>= 8.0 pt), all
non-zero strokes >= 0.85 pt, bare arrow shafts >= 13.0 pt stopping >= 0.95 pt
clear of adjacent edges, zero em dashes in visible text, zero fabricated survey
percentages, and monochrome-safe redundant encodings for Amazon KDP print.

    python3 tools/figures/ch01_skills_shift.py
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

TITLE = "Skills shift and the operator-to-toolmaker continuum"
SUBTITLE = "Appreciating skills produce inspectable artifacts; hand-typing leaves the critical path"
CAPTION = (
    "Figure 1-5. Five appreciating engineering skills paired with their inspectable "
    "artifacts above the depreciating hand-typing bottleneck, with the "
    "operator-to-toolmaker role continuum beneath."
)
ALT = (
    "Qualitative three-tier vertical shift diagram with no percentages or numeric scales. "
    "The header is titled Skills shift and the operator-to-toolmaker continuum, badged "
    "Qualitative, with the subtitle Appreciating skills produce inspectable artifacts; "
    "hand-typing leaves the critical path. "
    "The top tier, headed Skills that appreciate, and the artifact each produces with an "
    "upward-triangle badge reading Up the stack, holds five equal solid-bordered white "
    "rounded cards topped by solid accent bars and numbered circles 1 through 5. "
    "Inside each card, a downward solid arrow connects the bold skill name to a shaded "
    "solid-bordered artifact box: 1 Specification to Contract, 2 Decomposition to Workplan, "
    "3 Verification to Oracle and witness, 4 Systems thinking to Blast radius and recovery, "
    "and 5 Taste to Unscored constraint. "
    "Across the middle transition zone, five upward solid black arrows aligned to the five "
    "cards rise from the tier below; a white-backed rounded pill crossing the center arrow "
    "reads Validation moves up the stack. "
    "The lower-middle tier is a shaded horizontal band framed with a dashed dark-gray border "
    "and 45-degree diagonally hatched side rails, headed with a hollow circle and the title "
    "Skills that depreciate as the bottleneck. It contains three equal white dashed chips "
    "separated by dots reading Hand-typing speed, Boilerplate recall, and Manual syntax entry, "
    "above an italic note reading The person remains; typing stops being the fastest path. "
    "Below a light horizontal rule, the bottom tier is headed Role continuum: operators and "
    "toolmakers, tagged Not two separate silos. Inside a solid-bordered white panel, a heavy "
    "double-headed horizontal black arrow spans from a filled black circle on the left labeled "
    "Operators and Run the machine to a filled accent dark-bordered square on the right labeled "
    "Toolmakers and Build harness, canon, and forge. A white-backed rounded pill centered on "
    "the bar reads Same accountable owner, above an italic note stating that one engineer often "
    "spans both ends and a role with no inspectable object is just a title. "
    "A single-row monochrome-safe legend identifies the skill and artifact card, depreciating "
    "band, operators circle, and toolmakers square, above a footer noting that this is a "
    "qualitative teaching diagram for Section 1.6 with no measured rates, percentages, or "
    "retired job titles."
)

# (ordinal, skill_lines, artifact_lines)
SKILLS: tuple[tuple[int, tuple[str, ...], tuple[str, ...]], ...] = (
    (1, ("Specification",), ("Contract",)),
    (2, ("Decomposition",), ("Workplan",)),
    (3, ("Verification",), ("Oracle and", "witness")),
    (4, ("Systems", "thinking"), ("Blast radius", "and recovery")),
    (5, ("Taste",), ("Unscored", "constraint")),
)

DEPRECIATING: tuple[str, ...] = (
    "Hand-typing speed",
    "Boilerplate recall",
    "Manual syntax entry",
)

SPEC_TEMPLATE = """# Figure 1-5: {title}

- **Figure ID:** fig-01-5 (`figures/ch01/fig-01-5-skills-shift.svg`)
- **Title:** {title}
- **Kind:** Two-tier directional shift diagram with horizontal qualitative role-continuum bar
- **Section:** 1.6 (Agentic Engineering Skills and Activities, `s06-agentic-engineering-skills-and-activities.md`; placed after 1.6.3, bridging to 1.6.5)
- **Purpose:** Connect each of Section 1.6.2's five appreciating engineering skills to the inspectable artifact it produces, contrast them with the depreciating bottleneck of hand-typing speed without implying retired job titles, and map operators and toolmakers onto one qualitative continuum under a single accountable owner.
- **Data:** none (qualitative teaching diagram with zero empirical claims, zero fabricated survey percentages, zero rung multipliers, and no ledger IDs; grounded in Chapter 1 spine definitions and Section 1.6)
- **Elements:** Opaque white backdrop (`stroke="none"`) sized at {w:.1f} pt wide by {h:.1f} pt tall (5.10 in by {h_in:.2f} in, well beneath the 545.0 pt single-page Amazon KDP height limit with caption). Header block with bold 10.6 pt sentence-case title, right-aligned dashed tint pill labeled `Qualitative`, 8.1 pt subtitle (`Appreciating skills produce inspectable artifacts; hand-typing leaves the critical path`), and a full-width 1.20 pt solid ink underline rule. Tier 1 header pairs bold `Skills that appreciate, and the artifact each produces` with a right-aligned solid-bordered tint badge carrying a filled upward triangle and `Up the stack`. Below sit five equal rounded white cards (`67.2 pt` wide, `110.0 pt` tall, `5.8 pt` horizontal gutters, `rx = 3.0 pt`, `1.25 pt` solid ink outer border), each crowned by a `5.5 pt` flush-rounded solid accent top bar underscored by a `0.85 pt` solid ink rule, an accent-filled ink-bordered numeral badge (`1` to `5`, bold white 8.0 pt digit), bold 8.1 pt horizontal skill name, a downward solid ink arrow (`1.05 pt` shaft, `13.0 pt` bare shaft stopping `1.0 pt` clear of the artifact chip border), and a shaded solid-bordered rounded artifact sub-box (`59.6 x 30.0 pt`, `TINT` fill, `0.95 pt` solid ink border, bold 8.0 pt label): `1 Specification` to `Contract`, `2 Decomposition` to `Workplan`, `3 Verification` to `Oracle and witness`, `4 Systems thinking` to `Blast radius and recovery`, and `5 Taste` to `Unscored constraint`. Transition band (`58.0 pt` tall) contains five upward solid ink arrows (`1.20 pt`, filled triangular heads, stopping `>= 1.0 pt` clear of both tier outer border edges) aligned beneath card centerlines; outer arrows carry `48.2 pt` uninterrupted bare shafts, while the center arrow crosses behind an opaque white knockout halo and bordered stadium pill (`132.0 x 18.0 pt`, `1.00 pt` solid ink border) labeled `Validation moves up the stack`, leaving `13.0 pt` visible bare shaft above the halo and `14.5 pt` below. Tier 2 is a full-width depreciating-bottleneck band (`359.2 x 68.0 pt`, `TINT` fill, `1.00 pt` dashed dark-gray border) anchored on both ends by `11.5 pt` pure-vector 45-degree diagonally hatched rails (`5.2 pt` perpendicular spacing, `0.85 pt` dark-gray stroke, bounded inward by `0.90 pt` dashed vertical rules) for monochrome-safe contrast with Tier 1; inside sit a hollow-circle-prefixed bold heading `Skills that depreciate as the bottleneck`, three equal rounded white dashed chips (`96.0 x 21.0 pt`, `0.85 pt` dashed dark-gray border) separated by solid dark-gray dots reading `Hand-typing speed`, `Boilerplate recall`, and `Manual syntax entry`, and an italic 8.0 pt note `The person remains; typing stops being the fastest path.` Below a `0.85 pt` light-gray divider rule, Tier 3 pairs heading `Role continuum: operators and toolmakers` with a bordered right tag `Not two separate silos` over a rounded white panel (`359.2 x 76.0 pt`, `1.10 pt` solid ink border). Inside, a bold double-headed horizontal solid ink arrow (`1.65 pt`, filled outward heads, stopping `1.4 pt` clear of endpoint markers) spans from a filled black circle on the left (`Operators` above, `Run the machine` below) to a filled accent dark-bordered square on the right (`Toolmakers` above, `Build harness, canon, and forge` below), interrupted at center by an opaque white knockout halo beneath a `110.0 x 18.4 pt` stadium pill (`1.15 pt` solid ink border) reading `Same accountable owner` (`88.0 pt` bare shaft on each side), above a dashed light-gray inner rule and italic 8.0 pt note `One engineer often spans both ends; a role with no inspectable object is just a title.` A single-row monochrome-safe legend decodes the four visual encodings (`Skill and artifact card`, `Depreciating band`, `Operators`, `Toolmakers`), above a one-line 8.0 pt footer stating `Qualitative teaching diagram (Section 1.6); no measured rates, percentages, or retired job titles.` All text is horizontal `Linux Biolinum O` at 8.0 to 10.6 pt, every non-zero stroke is 0.85 to 1.65 pt, and zero em dashes, transparency attributes, or raster images are present.
- **The one thing to see:** Each appreciating skill earns its place by producing a concrete artifact a reader can inspect, while operators and toolmakers form a single qualitative continuum under one accountable owner rather than two silos.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch01_skills_shift.py`. Do not redraw or relabel; change the generator.
"""


def top_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled strip rounded strictly on its top-left and top-right corners."""
    r = min(r, w / 2.0, h)
    d = (
        f"M{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def circle(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    """Emit a crisp pure-vector circle."""
    if stroke == "none" or sw == 0.0:
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def solid_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a stroke-free filled rectangle (for opaque backdrops and knockout halos)."""
    rx_attr = f' rx="{rx:.2f}"' if rx > 0.0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def polygon(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a stroke-free filled polygon for crisp vector arrowheads and markers."""
    coords = " ".join(f"{px:.2f},{py:.2f}" for px, py in pts)
    return f'<polygon points="{coords}" fill="{fill}" stroke="none"/>'


def arrow_v(
    x: float,
    y_tail: float,
    y_tip: float,
    stroke: str = INK,
    sw: float = 1.15,
    head_len: float = 6.2,
    head_half_w: float = 2.8,
) -> list[str]:
    """Emit a vertical arrow from y_tail to y_tip with an explicit filled triangular head."""
    direction = 1.0 if y_tip > y_tail else -1.0
    y_base = y_tip - direction * head_len
    bare = abs(y_base - y_tail)
    assert bare >= 12.0, f"vertical bare shaft below 12 pt: {bare:.2f} pt"
    # Overlap the shaft 0.4 pt inside the triangle base so rasterizers never show a seam.
    y_shaft_end = y_base + direction * 0.4
    head = polygon(
        [
            (x, y_tip),
            (x - head_half_w, y_base),
            (x + head_half_w, y_base),
        ],
        fill=stroke,
    )
    return [line(x, y_tail, x, y_shaft_end, stroke=stroke, sw=sw), head]


def arrow_h_double(
    y: float,
    x_left_tip: float,
    x_right_tip: float,
    stroke: str = INK,
    sw: float = 1.65,
    head_len: float = 7.2,
    head_half_w: float = 3.5,
) -> list[str]:
    """Emit a horizontal double-headed arrow spanning strictly from x_left_tip to x_right_tip."""
    x_left_base = x_left_tip + head_len
    x_right_base = x_right_tip - head_len
    assert x_right_base - x_left_base >= 24.0, "horizontal double arrow shaft too short"
    left_head = polygon(
        [
            (x_left_tip, y),
            (x_left_base, y - head_half_w),
            (x_left_base, y + head_half_w),
        ],
        fill=stroke,
    )
    right_head = polygon(
        [
            (x_right_tip, y),
            (x_right_base, y - head_half_w),
            (x_right_base, y + head_half_w),
        ],
        fill=stroke,
    )
    shaft = line(x_left_base - 0.4, y, x_right_base + 0.4, y, stroke=stroke, sw=sw)
    return [shaft, left_head, right_head]


def hatch_rect_45(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float = 5.2,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit pure-vector 45-degree diagonal hatch strokes strictly inside [x, x+w] x [y, y+h].

    Uses exact perpendicular line spacing `perp_step` (>= 5.0 pt) for crisp B&W print survival.
    """
    assert perp_step >= 5.0, f"hatch spacing too tight: {perp_step}"
    assert sw >= 0.80, f"hatch stroke below floor: {sw}"
    stride = perp_step * math.sqrt(2.0)
    out: list[str] = []
    c = stride * 0.50
    c_max = w + h - 0.6
    while c < c_max:
        t_lo = max(0.0, c - h)
        t_hi = min(w, c)
        seg_len = (t_hi - t_lo) * math.sqrt(2.0)
        if seg_len >= 1.8:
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
    anchor: str = "middle",
    style: str = "normal",
    cap_ratio: float = 0.66,
) -> list[str]:
    """Emit horizontally anchored text lines optically centered around vertical midline yc."""
    n = len(lines_txt)
    y0 = yc - ((n - 1) * leading) / 2.0 + (cap_ratio * size) * 0.5
    return [
        text(x, y0 + i * leading, s, size=size, weight=weight, fill=fill, anchor=anchor, style=style)
        for i, s in enumerate(lines_txt)
    ]


def verify_copy(src_xml: str, spec_md: str) -> None:
    """Assert editorial, privacy-free alt text, and structural constraints."""
    assert "\u2014" not in src_xml, "Visible SVG source must not contain Unicode em dashes"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text forbids quotes and braces"
    assert "<image" not in src_xml.lower(), "SVG must remain pure vector with zero raster images"
    required_fields = (
        "- **Figure ID:**",
        "- **Title:**",
        "- **Kind:**",
        "- **Section:**",
        "- **Purpose:**",
        "- **Data:**",
        "- **Elements:**",
        "- **The one thing to see:**",
        "- **Caption:**",
        "- **Alt text:**",
    )
    for field in required_fields:
        assert field in spec_md, f"Missing required spec field: {field}"


def build_svg() -> tuple[str, float, float]:
    """Construct Figure 1-5 and return (svg_xml, width_pt, height_pt)."""
    w = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in printed text width)
    mx = 4.0
    right = w - mx  # 363.2 pt
    inner_w = right - mx  # 359.2 pt
    cx_mid = w / 2.0  # 183.6 pt

    # Vertical coordinate plan (compact, airy, strictly <= 545.0 pt).
    y_title = 19.5
    y_subtitle = 31.8
    y_hdr_rule = 38.2

    y_t1_hdr_yc = 54.0
    y_card_top = 67.5
    card_h = 110.0
    y_card_bot = y_card_top + card_h  # 177.5

    # Transition band: outer bottom of Tier 1 card is 177.5 + 0.625 = 178.125;
    # outer top of Tier 2 band is 235.5 - 0.50 = 235.00 (56.875 pt clear).
    y_t2_top = 235.5
    t2_h = 68.0
    y_t2_bot = y_t2_top + t2_h  # 303.5

    y_mid_sep = 315.0
    y_t3_hdr_yc = 330.0
    y_t3_top = 342.0
    t3_h = 76.0
    y_t3_bot = y_t3_top + t3_h  # 418.0

    y_leg_rule = 428.5
    y_leg_yc = 440.0
    y_footer_yc = 454.0
    h = 466.0  # 6.47 in (79.0 pt under the 545.0 pt KDP single-page ceiling)

    body: list[str] = []

    # 0. Opaque white page backdrop (zero transparency).
    body.append(solid_rect(0.0, 0.0, w, h, fill=PAPER))

    # 1. Header block.
    body.append(text(mx, y_title, TITLE, size=10.6, weight="bold", fill=INK, anchor="start"))
    qual_w, qual_h = 52.0, 14.5
    qual_x = right - qual_w
    qual_y = y_title - 10.6
    body.append(rect(qual_x, qual_y, qual_w, qual_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.2, dash="3.2,2.0"))
    body.extend(multiline_centered(qual_x + qual_w / 2.0, qual_y + qual_h / 2.0, ("Qualitative",), 8.0, 9.0, fill=GRAY_DARK))
    body.append(text(mx, y_subtitle, SUBTITLE, size=8.1, weight="normal", fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, y_hdr_rule, right, y_hdr_rule, stroke=INK, sw=1.20))

    # 2. Tier 1 header row.
    body.append(
        text(
            mx,
            y_t1_hdr_yc + 2.8,
            "Skills that appreciate, and the artifact each produces",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    badge_w, badge_h = 68.0, 14.5
    badge_x = right - badge_w
    badge_y = y_t1_hdr_yc - badge_h / 2.0
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=TINT, stroke=INK, sw=0.85, rx=2.2))
    tri_cx = badge_x + 9.2
    tri_yc = y_t1_hdr_yc
    body.append(polygon([(tri_cx, tri_yc - 3.3), (tri_cx - 3.4, tri_yc + 2.7), (tri_cx + 3.4, tri_yc + 2.7)], fill=ACCENT))
    body.extend(
        multiline_centered(
            badge_x + 16.0,
            y_t1_hdr_yc,
            ("Up the stack",),
            8.0,
            9.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # 3. Tier 1: five equal rounded appreciating-skill cards.
    card_gap = 5.8
    card_w = (inner_w - 4.0 * card_gap) / 5.0  # 67.20 pt
    card_rx = 3.0
    card_sw = 1.25
    stripe_h = 5.5
    chip_pad_x = 3.8
    chip_w = card_w - 2.0 * chip_pad_x  # 59.60 pt
    chip_h = 30.0
    chip_y = y_card_bot - 7.0 - chip_h  # 137.0
    chip_sw = 0.95
    card_centers: list[float] = []

    for idx, (num, skill_lines, artifact_lines) in enumerate(SKILLS):
        cx0 = mx + idx * (card_w + card_gap)
        ccx = cx0 + card_w / 2.0
        card_centers.append(ccx)

        # Card white interior and flush-rounded accent top stripe.
        body.append(solid_rect(cx0, y_card_top, card_w, card_h, fill=PAPER, rx=card_rx))
        body.append(top_rounded_bar(cx0, y_card_top, card_w, stripe_h, card_rx, fill=ACCENT))
        body.append(line(cx0, y_card_top + stripe_h, cx0 + card_w, y_card_top + stripe_h, stroke=INK, sw=0.85))

        # Numbered badge (monochrome-distinct accent fill with solid black ring and white digit).
        badge_r = 6.8
        badge_cy = y_card_top + 18.8
        body.append(circle(ccx, badge_cy, badge_r, fill=ACCENT, stroke=INK, sw=0.95))
        body.extend(multiline_centered(ccx, badge_cy, (str(num),), 8.0, 9.0, weight="bold", fill=PAPER, cap_ratio=0.68))

        # Skill heading optically centered in its dedicated 2-line slot.
        body.extend(multiline_centered(ccx, y_card_top + 37.8, skill_lines, 8.1, 9.8, weight="bold", fill=INK))

        # Downward solid vector arrow linking skill to its inspectable artifact (>= 13.0 pt bare shaft).
        arr_tip = chip_y - chip_sw / 2.0 - 1.025  # 139.00 pt (1.025 pt clear of chip outer top stroke)
        arr_head = 5.6
        arr_tail = arr_tip - arr_head - 13.0  # 120.40 pt (clear of two-line skill descenders)
        body.extend(arrow_v(ccx, arr_tail, arr_tip, stroke=INK, sw=1.05, head_len=arr_head, head_half_w=2.5))

        # Framed inspectable-artifact chip.
        body.append(rect(cx0 + chip_pad_x, chip_y, chip_w, chip_h, fill=TINT, stroke=INK, sw=chip_sw, rx=2.2))
        body.extend(
            multiline_centered(ccx, chip_y + chip_h / 2.0, artifact_lines, 8.0, 9.6, weight="bold", fill=INK)
        )

        # Crisp card perimeter drawn last so rounded corners cleanly clip the top stripe.
        body.append(rect(cx0, y_card_top, card_w, card_h, fill="none", stroke=INK, sw=card_sw, rx=card_rx))

    # 4. Middle transition zone: five upward arrows rising behind a centered knockout pill.
    t2_sw = 1.00
    up_tip = y_card_bot + card_sw / 2.0 + 1.075  # 175.70 pt (1.075 pt clear of card outer bottom)
    up_tail = y_t2_top - t2_sw / 2.0 - 1.10  # 230.40 pt (1.10 pt clear of Tier 2 outer top)
    up_head = 6.2
    for ccx in card_centers:
        body.extend(arrow_v(ccx, up_tail, up_tip, stroke=INK, sw=1.20, head_len=up_head, head_half_w=2.8))

    # Centered pill positioned so arrow 3 keeps 13.0 pt bare shaft above halo and 14.5 pt below halo.
    # Head base of upward arrows sits at 179.20 + 6.20 = 185.40 pt.
    pill_w, pill_h = 132.0, 18.0
    pill_x = cx_mid - pill_w / 2.0  # 117.60 pt
    pill_yc = 208.9  # halo spans 198.40..219.40 -> above bare = 13.00 pt, below bare = 14.50 pt
    pill_y = pill_yc - pill_h / 2.0  # 196.40 pt
    halo_pad_x, halo_pad_y = 2.0, 1.5
    halo_top = pill_y - halo_pad_y
    halo_bot = pill_y + pill_h + halo_pad_y
    assert halo_top - (up_tip + up_head) >= 12.9, "center arrow upper bare shaft below target"
    assert up_tail - halo_bot >= 14.0, "center arrow lower bare shaft below target"

    body.append(
        solid_rect(
            pill_x - halo_pad_x,
            halo_top,
            pill_w + 2.0 * halo_pad_x,
            pill_h + 2.0 * halo_pad_y,
            fill=PAPER,
            rx=(pill_h + 2.0 * halo_pad_y) / 2.0,
        )
    )
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=INK, sw=1.00, rx=pill_h / 2.0))
    body.extend(multiline_centered(cx_mid, pill_yc, ("Validation moves up the stack",), 8.2, 9.4, weight="bold", fill=INK))

    # 5. Tier 2: depreciating bottleneck band with dashed border and hatched side rails.
    rail_w = 11.5
    body.append(solid_rect(mx, y_t2_top, inner_w, t2_h, fill=TINT))
    body.extend(hatch_rect_45(mx, y_t2_top, rail_w, t2_h, perp_step=5.2, stroke=GRAY_DARK, sw=0.85))
    body.extend(hatch_rect_45(right - rail_w, y_t2_top, rail_w, t2_h, perp_step=5.2, stroke=GRAY_DARK, sw=0.85))
    body.append(line(mx + rail_w, y_t2_top, mx + rail_w, y_t2_bot, stroke=GRAY_DARK, sw=0.90, dash="3.2,2.2"))
    body.append(line(right - rail_w, y_t2_top, right - rail_w, y_t2_bot, stroke=GRAY_DARK, sw=0.90, dash="3.2,2.2"))
    body.append(rect(mx, y_t2_top, inner_w, t2_h, fill="none", stroke=GRAY_DARK, sw=t2_sw, dash="4.8,2.8"))

    # Heading paired with a hollow circle icon, centered as a unit (text ~151.0 pt at 8.6 pt bold).
    t2_hdr_yc = y_t2_top + 15.0
    t2_icon_r = 3.4
    t2_hdr_text_w = 151.0
    t2_group_w = 2.0 * t2_icon_r + 5.5 + t2_hdr_text_w
    t2_group_x = cx_mid - t2_group_w / 2.0
    body.append(circle(t2_group_x + t2_icon_r, t2_hdr_yc, t2_icon_r, fill=PAPER, stroke=GRAY_DARK, sw=1.00))
    body.extend(
        multiline_centered(
            t2_group_x + 2.0 * t2_icon_r + 5.5,
            t2_hdr_yc,
            ("Skills that depreciate as the bottleneck",),
            8.6,
            9.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Three subdued dashed inline chips separated by dots.
    dchip_w, dchip_h, dchip_gap = 96.0, 21.0, 13.0
    dchips_total = 3.0 * dchip_w + 2.0 * dchip_gap  # 314.0 pt inside 336.2 pt inner width
    dchip_x0 = cx_mid - dchips_total / 2.0
    dchip_y = y_t2_top + 26.2
    for i, label in enumerate(DEPRECIATING):
        dx = dchip_x0 + i * (dchip_w + dchip_gap)
        body.append(rect(dx, dchip_y, dchip_w, dchip_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=2.5, dash="3.2,2.2"))
        body.extend(multiline_centered(dx + dchip_w / 2.0, dchip_y + dchip_h / 2.0, (label,), 8.1, 9.2, fill=INK))
        if i < len(DEPRECIATING) - 1:
            body.append(circle(dx + dchip_w + dchip_gap / 2.0, dchip_y + dchip_h / 2.0, 1.7, fill=GRAY_DARK))

    body.extend(
        multiline_centered(
            cx_mid,
            y_t2_top + 57.5,
            ("The person remains; typing stops being the fastest path.",),
            8.0,
            9.2,
            fill=GRAY_DARK,
            style="italic",
        )
    )

    # Subtle separator dividing the vertical shift tiers from the role continuum.
    body.append(line(mx, y_mid_sep, right, y_mid_sep, stroke=GRAY_LIGHT, sw=0.85))

    # 6. Tier 3 header row.
    body.append(
        text(
            mx,
            y_t3_hdr_yc + 2.8,
            "Role continuum: operators and toolmakers",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    silo_w, silo_h = 90.0, 14.5
    silo_x = right - silo_w
    silo_y = y_t3_hdr_yc - silo_h / 2.0
    body.append(rect(silo_x, silo_y, silo_w, silo_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=2.2))
    body.extend(
        multiline_centered(silo_x + silo_w / 2.0, y_t3_hdr_yc, ("Not two separate silos",), 8.0, 9.0, fill=GRAY_DARK)
    )

    # 7. Tier 3: horizontal double-headed role continuum panel.
    body.append(rect(mx, y_t3_top, inner_w, t3_h, fill=PAPER, stroke=INK, sw=1.10, rx=3.0))

    pad_in = 14.0
    x_left_edge = mx + pad_in  # 18.0 pt
    x_right_edge = right - pad_in  # 349.2 pt
    y_ep_top_yc = y_t3_top + 14.5
    y_axis = y_t3_top + 32.2
    y_ep_sub_yc = y_t3_top + 49.0

    # Endpoint headings aligned vertically with outer marker edges.
    body.extend(multiline_centered(x_left_edge, y_ep_top_yc, ("Operators",), 8.6, 9.6, weight="bold", fill=INK, anchor="start"))
    body.extend(multiline_centered(x_right_edge, y_ep_top_yc, ("Toolmakers",), 8.6, 9.6, weight="bold", fill=INK, anchor="end"))

    # Left anchor: filled black circle. Right anchor: filled accent square with thick ink frame.
    ep_r = 5.4
    ep_c_sw = 0.95
    ep_l_cx = x_left_edge + ep_r + ep_c_sw / 2.0  # 23.875 pt
    ep_l_outer_r = ep_l_cx + ep_r + ep_c_sw / 2.0  # 29.75 pt

    sq_side = 10.6
    sq_sw = 1.15
    sq_x = x_right_edge - sq_side - sq_sw / 2.0  # 338.025 pt
    sq_y = y_axis - sq_side / 2.0
    ep_r_outer_l = sq_x - sq_sw / 2.0  # 337.45 pt

    body.append(circle(ep_l_cx, y_axis, ep_r, fill=INK, stroke=INK, sw=ep_c_sw))
    body.append(rect(sq_x, sq_y, sq_side, sq_side, fill=ACCENT, stroke=INK, sw=sq_sw, rx=0.6))

    # Double-headed horizontal continuum bar stopping 1.4 pt clear of both anchor markers.
    c_left_tip = ep_l_outer_r + 1.40  # 31.15 pt
    c_right_tip = ep_r_outer_l - 1.40  # 336.05 pt
    c_head = 7.2
    body.extend(arrow_h_double(y_axis, c_left_tip, c_right_tip, stroke=INK, sw=1.65, head_len=c_head, head_half_w=3.4))

    # Centered knockout halo and stadium pill on the continuum shaft.
    own_w, own_h = 110.0, 18.4
    own_x = cx_mid - own_w / 2.0  # 128.60 pt
    own_y = y_axis - own_h / 2.0
    own_halo_pad = 2.2
    assert (own_x - own_halo_pad) - (c_left_tip + c_head) >= 85.0
    assert (c_right_tip - c_head) - (own_x + own_w + own_halo_pad) >= 85.0
    body.append(
        solid_rect(
            own_x - own_halo_pad,
            own_y - own_halo_pad,
            own_w + 2.0 * own_halo_pad,
            own_h + 2.0 * own_halo_pad,
            fill=PAPER,
            rx=(own_h + 2.0 * own_halo_pad) / 2.0,
        )
    )
    body.append(rect(own_x, own_y, own_w, own_h, fill=PAPER, stroke=INK, sw=1.15, rx=own_h / 2.0))
    body.extend(multiline_centered(cx_mid, y_axis, ("Same accountable owner",), 8.0, 9.2, weight="bold", fill=INK))

    # Endpoint role descriptions beneath the axis.
    body.extend(multiline_centered(x_left_edge, y_ep_sub_yc, ("Run the machine",), 8.1, 9.2, fill=INK, anchor="start"))
    body.extend(
        multiline_centered(
            x_right_edge,
            y_ep_sub_yc,
            ("Build harness, canon, and forge",),
            8.1,
            9.2,
            fill=INK,
            anchor="end",
        )
    )

    # Bottom panel takeaway note.
    y_t3_inner_rule = y_t3_top + 57.6
    body.append(line(x_left_edge, y_t3_inner_rule, x_right_edge, y_t3_inner_rule, stroke=GRAY_LIGHT, sw=0.85, dash="3.0,2.2"))
    body.extend(
        multiline_centered(
            cx_mid,
            y_t3_top + 66.8,
            ("One engineer often spans both ends; a role with no inspectable object is just a title.",),
            8.0,
            9.2,
            fill=GRAY_DARK,
            style="italic",
        )
    )

    # 8. Monochrome-safe single-row legend and concise footer.
    body.append(line(mx, y_leg_rule, right, y_leg_rule, stroke=GRAY_LIGHT, sw=0.85))

    leg_items: list[tuple[str, str, float]] = [
        ("card", "Skill and artifact card", 70.5),
        ("band", "Depreciating band", 60.9),
        ("op", "Operators", 33.2),
        ("tm", "Toolmakers", 38.3),
    ]
    sw_w = 12.0
    sw_gap = 4.5
    item_gap = 21.0
    total_leg_w = sum(sw_w + sw_gap + tw for _, _, tw in leg_items) + item_gap * (len(leg_items) - 1)
    lx = cx_mid - total_leg_w / 2.0
    for kind, lbl, tw in leg_items:
        sy = y_leg_yc - 4.5
        if kind == "card":
            body.append(solid_rect(lx, sy, sw_w, 9.0, fill=PAPER, rx=1.2))
            body.append(top_rounded_bar(lx, sy, sw_w, 3.1, 1.2, fill=ACCENT))
            body.append(rect(lx, sy, sw_w, 9.0, fill="none", stroke=INK, sw=0.85, rx=1.2))
        elif kind == "band":
            body.append(solid_rect(lx, sy, sw_w, 9.0, fill=TINT))
            body.extend(hatch_rect_45(lx, sy, sw_w, 9.0, perp_step=5.2, stroke=GRAY_DARK, sw=0.85))
            body.append(rect(lx, sy, sw_w, 9.0, fill="none", stroke=GRAY_DARK, sw=0.85, dash="2.8,1.8"))
        elif kind == "op":
            body.append(circle(lx + sw_w / 2.0, y_leg_yc, 3.8, fill=INK, stroke=INK, sw=0.85))
        else:
            body.append(rect(lx + sw_w / 2.0 - 3.7, y_leg_yc - 3.7, 7.4, 7.4, fill=ACCENT, stroke=INK, sw=0.95, rx=0.4))
        body.extend(multiline_centered(lx + sw_w + sw_gap, y_leg_yc, (lbl,), 8.0, 9.0, fill=GRAY_DARK, anchor="start"))
        lx += sw_w + sw_gap + tw + item_gap

    body.extend(
        multiline_centered(
            cx_mid,
            y_footer_yc,
            ("Qualitative teaching diagram (Section 1.6); no measured rates, percentages, or retired job titles.",),
            8.0,
            9.0,
            fill=GRAY_DARK,
        )
    )

    xml = svg(w, h, body, TITLE, ALT)
    return xml, w, h


def main() -> int:
    """Write fig-01-5 source SVG, outlined SVG, PDF, and sidecar specification."""
    out_dir = FIGURES / "ch01"
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = "fig-01-5-skills-shift"
    src_svg = out_dir / f"{stem}.src.svg"
    spec_md_path = out_dir / f"{stem}.spec.md"

    xml, w, h = build_svg()
    spec_md = SPEC_TEMPLATE.format(title=TITLE, caption=CAPTION, alt=ALT, w=w, h=h, h_in=h / PT_PER_IN)
    verify_copy(xml, spec_md)

    src_svg.write_text(xml, encoding="utf-8")
    spec_md_path.write_text(spec_md, encoding="utf-8")
    finish(src_svg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
