#!/usr/bin/env python3
"""Draw Figure 1-1: What ended and what did not beside the definition of the last commit.

Chapter 1 Signature Exhibit (Section 1.1, placed after 1.1.2 and bridging to 1.1.3).
Pure-vector contrastive book-opener diagram built strictly with tools/figures/theme.py:
zero raster images, zero SVG <pattern> tags, zero transparency, zero em dashes (U+2014),
opaque white PAPER backdrop, Linux Biolinum O >= 8.0 pt throughout, and every non-zero
stroke-width >= 0.85 pt (strictly clearing Amazon KDP's 0.75 pt floor).

Visual hierarchy (redundant monochrome-safe encodings for KDP black-ink print):
1. Editorial header with bold sentence-case title, Signature exhibit badge, subtitle,
   and full-width solid ink rule.
2. Full-width double-framed focal definition banner (ACCENT teal fill mapping to dark
   charcoal in grayscale, thick solid INK outer frame, crisp PAPER inner frame, PAPER
   kicker pill) stating the verbatim spine definition of "the last commit".
3. Orthogonal downward split connector mapping the definition's second sentence onto two
   equal side-by-side columns via knockout-haloed labels: dashed dark-gray branch
   ("Commits multiply") to the left column and solid ink branch ("Authorship moves") to
   the right column, with unobstructed bare vertical shafts >= 18 pt and clear gaps
   above both column borders.
4. Twin parallel comparison columns paired row-for-row across centered horizontal dotted
   alignment rules with midpoint pivot dots:
   - Left column ("What ended", Retired): tinted fill, dashed dark-gray outer border,
     analytically clipped 45-degree pure-vector diagonally hatched left tab, dashed
     header rule, hollow circle header emblem, and four dashed white row cards with
     numbered hollow circle markers (1 to 4).
   - Right column ("What did not end", Enduring): crisp white fill, thick solid ink
     outer border, full-height solid ACCENT left bar, inverted solid ink badge, solid
     ink header rule, solid filled square header emblem, and four solid white row cards
     with thin flush ACCENT left stripes and numbered filled square markers (1 to 4).
5. Bottom synthesis strip bridging to Section 1.1.3 ("Two meanings of the verb commit:
   engineering requires both"), pairing a solid-gray-bordered Repository commit plate
   with a heavy solid-ink ACCENT-striped Organizational commit plate joined by a plus
   medallion.
6. Compact three-item grayscale-safe visual key and italic footer clarifying that the
   exhibit marks the normal path crossing over, not a ban on keyboards, and holds no
   measured data.

    python3 tools/figures/ch01_what_ended.py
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

FIG_ID = "fig-01-1"
SLUG = "fig-01-1-what-ended-what-did-not"
TITLE = "What ended and what did not beside the definition of the last commit"
DISPLAY_TITLE = "The last commit: what ended and what did not"
DISPLAY_SUBTITLE = (
    "The spine definition paired with retired typing habits and enduring human duties"
)

MIN_FONT = 8.0
MIN_STROKE = 0.85
MIN_BARE_SHAFT = 12.0
MIN_CLEARANCE = 0.70

# Arrowhead length offsets from theme.py markers() (viewBox 0..10, refX=9, markerWidth=7)
ARROW_BACK_PT = 9.0 * 0.7   # 6.30 pt behind endpoint to base of triangle
ARROW_TIP_PT = 1.0 * 0.7    # 0.70 pt ahead of endpoint to vertex of triangle

CAPTION = (
    "Figure 1-1. The spine definition of the last commit paired with ended habits "
    "and enduring responsibilities."
)

ALT = (
    "A pure-vector contrastive signature exhibit titled The last commit: what ended "
    "and what did not, tagged Signature exhibit in a framed pill at top right. "
    "Below the header rule sits a full-width dark teal bold-bordered definition banner "
    "with a thin white inner frame and a white pill labeled Spine definition. White "
    "centered text reads The last commit: the last change an engineer types by hand "
    "because typing it was the fastest way to get it right, separated by a short rule "
    "from the italic second sentence After it, commits multiply and authorship moves. "
    "A downward split connector divides from the bottom of the banner into two equal "
    "side-by-side columns: a dashed dark gray left branch labeled Commits multiply "
    "points down to the left column, and a solid black right branch labeled Authorship "
    "moves points down to the right column. "
    "The two columns are aligned row by row across a center gutter linked by horizontal "
    "dotted light gray alignment rules with small dark gray midpoint dots. "
    "The left column, titled What ended and tagged Retired in a dashed pill, has a "
    "lightly tinted background, a dashed dark gray outer border, a diagonally hatched "
    "left tab, a hollow circle header icon, and the subtitle Habits displaced as the "
    "fastest path. Inside are four dashed white row cards marked with hollow numbered "
    "circles 1 through 4: 1, Typing every line as default speed, noting agents draft "
    "routine edits faster; 2, Syntax recall as primary bottleneck, noting keystrokes "
    "exit the critical path; 3, One reader matching every commit, noting edit volume "
    "outgrows reading; and 4, Assuming authorship equals keystrokes, noting typing no "
    "longer names the author. "
    "The right column, titled What did not end and tagged Enduring in a solid black "
    "pill with white text, has a white background, a thick solid black outer border, "
    "a full-height solid teal accent bar along the left edge, a filled black square "
    "header icon, and the subtitle Duties anchored in a named person. Inside are four "
    "solid black-bordered white row cards with thin teal left stripes and filled black "
    "numbered square markers 1 through 4: 1, Setting intent, checks, and limits, noting "
    "state outcome and bounds first; 2, Reviewing evidence before release, noting judge "
    "proof, not typing effort; 3, Naming who answers for what ships, noting one named "
    "owner per change; and 4, Committing the organization to outcomes, noting defend "
    "live behavior afterward. "
    "Beneath both columns sits a full-width tinted synthesis strip headed Two meanings "
    "of the verb commit: engineering requires both. It pairs two white plates joined by "
    "a circled plus sign: a solid gray-bordered left plate labeled Repository commit, "
    "writes a tree of bytes to version control, and a thick solid black-bordered right "
    "plate with a teal left bar labeled Organizational commit, binds a live promise a "
    "person defends. "
    "A compact legend row identifies the hatched dashed hollow-circle style for ended "
    "habits, the solid accent-bar filled-square style for enduring duties, and the "
    "dotted midpoint rule for paired shifts. An italic footer notes that this is a "
    "conceptual exhibit marking the normal path crossing over, not a ban on keyboards."
)

SPEC = """# Figure 1-1: {title}

- **Figure ID:** {fig_id} (Figure 1-1; `figures/ch01/{slug}.svg`)
- **Title:** {title}
- **Kind:** Signature Exhibit: double-framed spine definition banner feeding a two-column contrastive comparison diagram with horizontal dotted alignment rules and a bottom two-meanings synthesis strip (pure vector, horizontal sentence-case labels throughout)
- **Section:** 1.1 The Last Commit (placed after 1.1.2, bridging to 1.1.3)
- **Purpose:** Deliver Chapter 1's opening Signature Exhibit, pairing the verbatim spine definition of the last commit with the retired habit of routine hand-typing on the left, the enduring human responsibilities on the right, and the double meaning of the verb commit below.
- **Data:** `none` (conceptual teaching exhibit grounded strictly in the verbatim spine definition in `docs/02-spine.md` and Section 1.1 prose; zero measured claims, zero multipliers, zero ledger IDs, and zero private identifiers; chapter-plan trace `spine`).
- **Elements:** Opaque white `367.2 x 502.0 pt` backdrop (`5.10 x 6.97 in`, `stroke="none"`, `sw = 0`). **Header:** `11.1 pt` bold title `The last commit: what ended and what did not`, right-aligned tinted framed pill `Signature exhibit` (`sw = 0.95 pt`), `8.2 pt` subtitle `The spine definition paired with retired typing habits and enduring human duties`, and full-width `1.15 pt` solid ink rule. **Top definition banner (`357.2 x 78.0 pt`):** solid `#16697A` accent fill (dark charcoal in KDP grayscale print), heavy `1.65 pt` solid `#1A1A1A` outer border, inset `0.85 pt` white inner frame, centered opaque white `Spine definition` pill (`8.0 pt` bold ink), verbatim spine text in centered white type (`9.4 pt` bold: `The last commit: the last change an engineer types by hand` / `because typing it was the fastest way to get it right.`, short `0.85 pt` centered white divider, `8.8 pt` italic: `After it, commits multiply and authorship moves.`). **Downward split connector:** vertical `1.15 pt` solid ink stem (starting `0.98 pt` clear of banner outer bottom) to a filled junction dot (`r = 2.35 pt`), branching left via a `1.05 pt` dashed dark-gray orthogonal arrow (`Commits multiply` on a white knockout halo) to the left column and right via a `1.15 pt` solid ink orthogonal arrow (`Authorship moves` on a white knockout halo) to the right column; both vertical drops provide `18.1 pt` of unobstructed bare shaft (`>= 12.0 pt`) with rendered arrowhead vertices stopping `>= 1.15 pt` clear of column outer top borders. **Twin parallel columns (`168.0 x 234.0 pt` each, `21.2 pt` symmetric center gutter):** row cards (`42.0 pt` tall, `6.0 pt` vertical gap) share exact horizontal centers joined across the gutter by mirror-symmetric `1.25 pt` dotted `#C9C9C6` alignment rules (`dash 1.6,2.2`, stopping `>= 1.05 pt` clear of both column outer strokes) flanking `r = 1.75 pt` filled `#5E5E5E` midpoint dots. **Left column (`What ended`, dashed `Retired` pill):** `#F1F1EE` tint fill, `1.00 pt` dashed `#5E5E5E` border (`dash 4.8,2.8`), `6.2 pt` white-backed left strip filled with analytically clipped 45-degree pure-vector diagonal hatching (`step = 5.6 pt`, `sw = 0.85 pt`, `#5E5E5E`), hollow circle header icon, italic kicker `Habits displaced as the fastest path`, dashed `0.90 pt` header divider, and four dashed white row cards (`sw = 0.85 pt`, `dash 3.4,2.2`) with numbered hollow circle badges (`1` to `4`): (1) `Typing every line as default speed` (*Agents draft routine edits faster*), (2) `Syntax recall as primary bottleneck` (*Keystrokes exit the critical path*), (3) `One reader matching every commit` (*Edit volume outgrows reading*), (4) `Assuming authorship equals keystrokes` (*Typing no longer names the author*). **Right column (`What did not end`, inverted solid black `Enduring` pill with white bold text):** crisp `#FFFFFF` fill, heavy `1.50 pt` solid `#1A1A1A` outer border, full-height `4.4 pt` solid `#16697A` left accent bar, filled black square header icon, italic kicker `Duties anchored in a named person`, solid `1.15 pt` ink header divider, and four solid white row cards (`sw = 1.05 pt` ink) with flush `2.5 pt` `#16697A` left stripes and numbered filled black square badges (`1` to `4`, white bold numerals): (1) `Setting intent, checks, and limits` (State outcome and bounds first), (2) `Reviewing evidence before release` (Judge proof, not typing effort), (3) `Naming who answers for what ships` (One named owner per change), (4) `Committing the organization to outcomes` (Defend live behavior afterward). **Bottom synthesis strip (`357.2 x 50.0 pt`):** `#F1F1EE` tint fill, `1.15 pt` solid ink border, bold header `Two meanings of the verb commit: engineering requires both`, pairing two white plates (`160.0 x 26.0 pt`) across a circled vector plus sign (`r = 6.0 pt`): left `Repository commit` (`Writes a tree of bytes to version control`, solid `0.90 pt` `#5E5E5E` border, indicating repository commits continue) and right `Organizational commit` (`Binds a live promise a person defends`, solid `1.15 pt` `#1A1A1A` border with flush `3.6 pt` `#16697A` left accent bar). **Visual key and footer:** compact three-item monochrome-safe swatch row (`Ended habit (hatched, dashed)`, `Enduring duty (accent bar, solid)`, `Paired shift`) above the italic `8.0 pt` footer `Conceptual exhibit; marks the normal path crossing over, not a ban on keyboards.` All text uses `Linux Biolinum O` (`8.0` to `11.1 pt`), zero em dashes, zero SVG `<pattern>` tags, zero raster images, and every non-zero stroke width is `>= 0.85 pt`.
- **The one thing to see:** Hand-typing ends as the fastest path to being right, while authorship and organizational commitment remain with a person.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch01_what_ended.py`. Do not redraw or relabel; change the generator.
"""

LEFT_ROWS: list[tuple[str, str, str, str]] = [
    ("1", "Typing every line", "as default speed", "Agents draft routine edits faster"),
    ("2", "Syntax recall as", "primary bottleneck", "Keystrokes exit the critical path"),
    ("3", "One reader matching", "every commit", "Edit volume outgrows reading"),
    ("4", "Assuming authorship", "equals keystrokes", "Typing no longer names the author"),
]

RIGHT_ROWS: list[tuple[str, str, str, str]] = [
    ("1", "Setting intent, checks,", "and limits", "State outcome and bounds first"),
    ("2", "Reviewing evidence", "before release", "Judge proof, not typing effort"),
    ("3", "Naming who answers", "for what ships", "One named owner per change"),
    ("4", "Committing the", "organization to outcomes", "Defend live behavior afterward"),
]


def circle(cx: float, cy: float, r: float, fill: str = PAPER, stroke: str = "none", sw: float = 0.0) -> str:
    sw_attr = f' stroke-width="{sw}"' if stroke != "none" and sw > 0 else ' stroke-width="0"'
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}"{sw_attr}/>'


def hatch_rect_45(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.6,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit pure-vector 45-degree upward-right diagonal strokes clipped strictly to [x, x+w] x [y, y+h].

    Uses analytic segment clipping (no SVG <pattern> or <clipPath>) so every stroke exports
    deterministically through rsvg-convert and pdftocairo with uniform width >= sw.
    """
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= MIN_STROKE, f"hatch stroke below {MIN_STROKE} pt: {sw}"
    pad = sw * 0.55
    x0, y0 = x + pad, y + pad
    x1, y1 = x + w - pad, y + h - pad
    if x1 <= x0 or y1 <= y0:
        return []
    out: list[str] = []
    # Lines of the form (px - x0) + (py - y0) = c (slope -1 in SVG y-down coords => upward-right)
    c_max = (x1 - x0) + (y1 - y0)
    c = step * 0.55
    while c < c_max - 0.15:
        pts: list[tuple[float, float]] = []
        # Left edge px = x0
        py = y0 + c
        if y0 <= py <= y1:
            pts.append((x0, py))
        # Bottom edge py = y1
        px = x0 + c - (y1 - y0)
        if x0 < px <= x1:
            pts.append((px, y1))
        # Top edge py = y0
        px_t = x0 + c
        if x0 < px_t <= x1:
            pts.append((px_t, y0))
        # Right edge px = x1
        py_r = y0 + c - (x1 - x0)
        if y0 < py_r < y1:
            pts.append((x1, py_r))
        if len(pts) >= 2:
            ax, ay = pts[0]
            bx, by = pts[-1]
            if math.hypot(bx - ax, by - ay) >= 1.2:
                out.append(line(ax, ay, bx, by, stroke=stroke, sw=sw))
        c += step
    return out


def knockout_label(
    cx: float,
    cy: float,
    label: str,
    box_w: float,
    box_h: float = 12.2,
    size: float = 8.0,
    weight: str = "normal",
    style: str = "normal",
    fill: str = INK,
) -> list[str]:
    """Centered text backed by an opaque PAPER knockout rectangle (zero border stroke)."""
    return [
        rect(cx - box_w / 2.0, cy - box_h / 2.0, box_w, box_h, fill=PAPER, stroke="none", sw=0, rx=1.5),
        text(cx, cy + size * 0.34, label, size=size, weight=weight, style=style, fill=fill, anchor="middle"),
    ]


def draw() -> tuple[str, float, float]:
    w = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt
    h = 502.0
    mx = 5.0
    cw = w - 2.0 * mx  # 357.2 pt
    cx = w / 2.0       # 183.6 pt

    body: list[str] = []

    # Opaque PAPER canvas backdrop (no transparency, zero stroke)
    body.append(rect(0.0, 0.0, w, h, fill=PAPER, stroke="none", sw=0))

    # ------------------------------------------------------------------
    # 1. Editorial header (y = 6.0 .. 42.5)
    # ------------------------------------------------------------------
    body.append(
        text(mx, 20.6, DISPLAY_TITLE, size=11.1, weight="bold", fill=INK, anchor="start")
    )
    badge_w, badge_h = 73.0, 15.2
    badge_x, badge_y = mx + cw - badge_w, 9.2
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=TINT, stroke=INK, sw=0.95, rx=2.0))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 10.3,
            "Signature exhibit",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(mx, 34.4, DISPLAY_SUBTITLE, size=8.2, weight="normal", fill=GRAY_DARK, anchor="start")
    )
    body.append(line(mx, 42.5, mx + cw, 42.5, stroke=INK, sw=1.15))

    # ------------------------------------------------------------------
    # 2. Full-width double-framed spine definition banner (y = 52.0 .. 130.0)
    # ------------------------------------------------------------------
    ban_y, ban_h = 52.0, 78.0
    ban_sw = 1.65
    body.append(rect(mx, ban_y, cw, ban_h, fill=ACCENT, stroke=INK, sw=ban_sw))
    inset = 3.2
    body.append(
        rect(
            mx + inset,
            ban_y + inset,
            cw - 2.0 * inset,
            ban_h - 2.0 * inset,
            fill="none",
            stroke=PAPER,
            sw=0.85,
        )
    )

    # Kicker pill centered inside upper banner
    kick_w, kick_h = 74.0, 14.2
    kick_y = ban_y + 8.8
    body.append(rect(cx - kick_w / 2.0, kick_y, kick_w, kick_h, fill=PAPER, stroke="none", sw=0, rx=1.8))
    body.append(
        text(cx, kick_y + 9.8, "Spine definition", size=8.0, weight="bold", fill=INK, anchor="middle")
    )

    # Verbatim spine definition of "the last commit" (docs/02-spine.md)
    body.append(
        text(
            cx,
            ban_y + 37.0,
            "The last commit: the last change an engineer types by hand",
            size=9.4,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(
        text(
            cx,
            ban_y + 49.6,
            "because typing it was the fastest way to get it right.",
            size=9.4,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(line(cx - 52.0, ban_y + 57.6, cx + 52.0, ban_y + 57.6, stroke=PAPER, sw=0.85))
    body.append(
        text(
            cx,
            ban_y + 68.8,
            "After it, commits multiply and authorship moves.",
            size=8.8,
            weight="normal",
            style="italic",
            fill=PAPER,
            anchor="middle",
        )
    )

    # ------------------------------------------------------------------
    # 3. Column geometry & downward split connector (y = 131.8 .. 169.4)
    # ------------------------------------------------------------------
    gutter = 21.2
    col_w = (cw - gutter) / 2.0  # 168.0 pt
    lx = mx                      # 5.0 pt
    rx = mx + col_w + gutter     # 194.2 pt
    lcx = lx + col_w / 2.0       # 89.0 pt
    rcx = rx + col_w / 2.0       # 278.2 pt

    col_y, col_h = 172.0, 234.0
    l_sw = 1.00
    r_sw = 1.50

    stem_y0 = ban_y + ban_h + ban_sw / 2.0 + 0.98  # 131.805 pt (0.98 pt clear of banner stroke)
    rail_y = 145.0
    arrow_y_end = 169.4  # tip reaches 170.10 pt (>= 1.15 pt clear of both column top strokes)

    # Verify connector geometry strictly
    assert stem_y0 - (ban_y + ban_h + ban_sw / 2.0) >= MIN_CLEARANCE
    assert (col_y - l_sw / 2.0) - (arrow_y_end + ARROW_TIP_PT) >= MIN_CLEARANCE
    assert (col_y - r_sw / 2.0) - (arrow_y_end + ARROW_TIP_PT) >= MIN_CLEARANCE
    bare_vertical_shaft = (arrow_y_end - ARROW_BACK_PT) - rail_y
    assert bare_vertical_shaft >= MIN_BARE_SHAFT, f"bare shaft too short: {bare_vertical_shaft:.2f}"

    body.append(line(cx, stem_y0, cx, rail_y, stroke=INK, sw=1.15))
    body.append(
        path(
            f"M{cx:.2f},{rail_y:.2f} L{lcx:.2f},{rail_y:.2f} L{lcx:.2f},{arrow_y_end:.2f}",
            stroke=GRAY_DARK,
            sw=1.05,
            dash="4.2,2.6",
            marker="arrow-gray",
        )
    )
    body.append(
        path(
            f"M{cx:.2f},{rail_y:.2f} L{rcx:.2f},{rail_y:.2f} L{rcx:.2f},{arrow_y_end:.2f}",
            stroke=INK,
            sw=1.15,
            marker="arrow",
        )
    )
    body.append(circle(cx, rail_y, 2.35, fill=INK, stroke="none"))

    # Optically center knockout-haloed tags between center junction dot edge and vertical bend
    l_arm_cx = (lcx + (cx - 2.35)) / 2.0
    r_arm_cx = ((cx + 2.35) + rcx) / 2.0
    body.extend(
        knockout_label(
            l_arm_cx,
            rail_y,
            "Commits multiply",
            box_w=64.0,
            box_h=12.4,
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
        )
    )
    body.extend(
        knockout_label(
            r_arm_cx,
            rail_y,
            "Authorship moves",
            box_w=73.0,
            box_h=12.4,
            size=8.0,
            weight="bold",
            fill=INK,
        )
    )

    # ------------------------------------------------------------------
    # 4. Twin parallel contrastive columns (y = 171.0 .. 405.0)
    # ------------------------------------------------------------------
    hdr_h = 34.5
    hdr_y = col_y + hdr_h  # 205.5 pt
    row_y0 = hdr_y + 7.0   # 212.5 pt
    row_h = 42.0
    row_gap = 6.0

    # --- Left column: What ended (tinted, dashed border, hatched tab, hollow circles) ---
    body.append(rect(lx, col_y, col_w, col_h, fill=TINT, stroke=GRAY_DARK, sw=l_sw, dash="4.8,2.8"))
    tab_x = lx + l_sw / 2.0
    tab_y = col_y + l_sw / 2.0
    tab_w = 6.2
    tab_h = col_h - l_sw
    body.append(rect(tab_x, tab_y, tab_w, tab_h, fill=PAPER, stroke="none", sw=0))
    body.extend(hatch_rect_45(tab_x, tab_y, tab_w, tab_h, step=5.6, stroke=GRAY_DARK, sw=0.85))
    tab_r = tab_x + tab_w
    body.append(line(tab_r, tab_y, tab_r, tab_y + tab_h, stroke=GRAY_DARK, sw=0.85))

    # Left column header
    body.append(circle(tab_r + 11.4, col_y + 13.6, 4.3, fill=PAPER, stroke=GRAY_DARK, sw=1.25))
    body.append(
        text(tab_r + 20.2, col_y + 16.6, "What ended", size=9.3, weight="bold", fill=INK, anchor="start")
    )
    lp_w, lp_h = 35.0, 13.6
    lp_x, lp_y = lx + col_w - lp_w - 5.2, col_y + 6.8
    body.append(rect(lp_x, lp_y, lp_w, lp_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, dash="2.8,1.8", rx=1.8))
    body.append(text(lp_x + lp_w / 2.0, lp_y + 9.4, "Retired", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(
        text(
            tab_r + 6.6,
            col_y + 28.9,
            "Habits displaced as the fastest path",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(tab_r + 0.4, hdr_y, lx + col_w - 0.9, hdr_y, stroke=GRAY_DARK, sw=0.90, dash="3.8,2.4"))

    # --- Right column: What did not end (white, heavy solid border, teal bar, filled squares) ---
    body.append(rect(rx, col_y, col_w, col_h, fill=PAPER, stroke=INK, sw=r_sw))
    bar_x = rx + r_sw / 2.0
    bar_y = col_y + r_sw / 2.0
    bar_w = 4.4
    bar_h = col_h - r_sw
    body.append(rect(bar_x, bar_y, bar_w, bar_h, fill=ACCENT, stroke="none", sw=0))
    bar_r = bar_x + bar_w

    # Right column header
    sq_h = 8.4
    body.append(rect(bar_r + 6.4, col_y + 13.6 - sq_h / 2.0, sq_h, sq_h, fill=INK, stroke="none", sw=0))
    body.append(
        text(bar_r + 19.2, col_y + 16.6, "What did not end", size=9.3, weight="bold", fill=INK, anchor="start")
    )
    rp_w, rp_h = 44.5, 13.6
    rp_x, rp_y = rx + col_w - rp_w - 5.4, col_y + 6.8
    body.append(rect(rp_x, rp_y, rp_w, rp_h, fill=INK, stroke="none", sw=0, rx=1.8))
    body.append(
        text(rp_x + rp_w / 2.0, rp_y + 9.4, "Enduring", size=8.0, weight="bold", fill=PAPER, anchor="middle")
    )
    body.append(
        text(
            bar_r + 6.4,
            col_y + 28.9,
            "Duties anchored in a named person",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(bar_r, hdr_y, rx + col_w - r_sw / 2.0, hdr_y, stroke=INK, sw=1.15))

    # --- Paired rows and horizontal dotted alignment rules ---
    l_card_x = tab_r + 5.2
    l_card_w = (lx + col_w - 5.2) - l_card_x  # 151.1 pt
    r_card_x = bar_r + 5.2
    r_card_w = (rx + col_w - 5.4) - r_card_x  # 152.25 pt

    dot_x0 = lx + col_w + l_sw / 2.0 + 1.05
    dot_x1 = rx - r_sw / 2.0 - 1.05
    assert dot_x0 - (lx + col_w + l_sw / 2.0) >= MIN_CLEARANCE
    assert (rx - r_sw / 2.0) - dot_x1 >= MIN_CLEARANCE

    for idx, (l_item, r_item) in enumerate(zip(LEFT_ROWS, RIGHT_ROWS)):
        ry = row_y0 + idx * (row_h + row_gap)
        mid_y = ry + row_h / 2.0

        # Left dashed card with hollow numbered circle badge
        num_l, l1, l2, lsub = l_item
        body.append(rect(l_card_x, ry, l_card_w, row_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, dash="3.4,2.2"))
        circ_cx = l_card_x + 11.8
        body.append(circle(circ_cx, mid_y, 6.0, fill=PAPER, stroke=GRAY_DARK, sw=1.15))
        body.append(text(circ_cx, mid_y + 2.7, num_l, size=8.0, weight="normal", fill=GRAY_DARK, anchor="middle"))
        l_tx = l_card_x + 23.0
        body.append(text(l_tx, ry + 13.8, l1, size=8.4, weight="bold", fill=GRAY_DARK, anchor="start"))
        body.append(text(l_tx, ry + 23.8, l2, size=8.4, weight="bold", fill=GRAY_DARK, anchor="start"))
        body.append(text(l_tx, ry + 34.8, lsub, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

        # Mirror-symmetric dotted horizontal alignment rays + midpoint pivot dot across gutter
        body.append(line(cx - 3.6, mid_y, dot_x0, mid_y, stroke=GRAY_LIGHT, sw=1.25, dash="1.6,2.2"))
        body.append(line(cx + 3.6, mid_y, dot_x1, mid_y, stroke=GRAY_LIGHT, sw=1.25, dash="1.6,2.2"))
        body.append(circle(cx, mid_y, 1.75, fill=GRAY_DARK, stroke="none"))

        # Right solid card with thin flush ACCENT left stripe and filled numbered square badge
        num_r, r1, r2, rsub = r_item
        r_card_sw = 1.05
        body.append(rect(r_card_x, ry, r_card_w, row_h, fill=PAPER, stroke=INK, sw=r_card_sw))
        body.append(
            rect(
                r_card_x + r_card_sw / 2.0,
                ry + r_card_sw / 2.0,
                2.6,
                row_h - r_card_sw,
                fill=ACCENT,
                stroke="none",
                sw=0,
            )
        )
        sq_s = 11.8
        sq_x = r_card_x + 7.6
        sq_y = mid_y - sq_s / 2.0
        body.append(rect(sq_x, sq_y, sq_s, sq_s, fill=INK, stroke="none", sw=0))
        body.append(
            text(sq_x + sq_s / 2.0, mid_y + 2.7, num_r, size=8.0, weight="bold", fill=PAPER, anchor="middle")
        )
        r_tx = sq_x + sq_s + 5.2
        body.append(text(r_tx, ry + 13.8, r1, size=8.4, weight="bold", fill=INK, anchor="start"))
        body.append(text(r_tx, ry + 23.8, r2, size=8.4, weight="bold", fill=INK, anchor="start"))
        body.append(text(r_tx, ry + 34.8, rsub, size=8.0, weight="normal", fill=GRAY_DARK, anchor="start"))

    # ------------------------------------------------------------------
    # 5. Bottom synthesis strip: commit in both senses (y = 416.0 .. 466.0)
    # ------------------------------------------------------------------
    bot_y, bot_h = 416.0, 50.0
    body.append(rect(mx, bot_y, cw, bot_h, fill=TINT, stroke=INK, sw=1.15))
    body.append(
        text(
            cx,
            bot_y + 12.6,
            "Two meanings of the verb commit: engineering requires both",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    plate_w, plate_h = 160.0, 26.0
    plate_y = bot_y + 18.2
    lp_bx = mx + 6.5
    rp_bx = mx + cw - 6.5 - plate_w
    plate_mid_y = plate_y + plate_h / 2.0

    # Left plate: solid gray border (repository commits continue and multiply)
    body.append(rect(lp_bx, plate_y, plate_w, plate_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90))
    body.append(
        text(lp_bx + plate_w / 2.0, plate_y + 10.4, "Repository commit", size=8.1, weight="bold", fill=INK)
    )
    body.append(
        text(
            lp_bx + plate_w / 2.0,
            plate_y + 20.8,
            "Writes a tree of bytes to version control",
            size=8.0,
            weight="normal",
            fill=GRAY_DARK,
        )
    )

    # Centered vector plus medallion joining both meanings
    body.append(circle(cx, plate_mid_y, 5.9, fill=PAPER, stroke=INK, sw=0.90))
    body.append(line(cx - 2.9, plate_mid_y, cx + 2.9, plate_mid_y, stroke=INK, sw=1.10))
    body.append(line(cx, plate_mid_y - 2.9, cx, plate_mid_y + 2.9, stroke=INK, sw=1.10))

    # Right plate: thick solid ink border + ACCENT left bar (enduring human commitment)
    rp_sw = 1.15
    body.append(rect(rp_bx, plate_y, plate_w, plate_h, fill=PAPER, stroke=INK, sw=rp_sw))
    rp_bar_w = 3.6
    body.append(
        rect(
            rp_bx + rp_sw / 2.0,
            plate_y + rp_sw / 2.0,
            rp_bar_w,
            plate_h - rp_sw,
            fill=ACCENT,
            stroke="none",
            sw=0,
        )
    )
    rp_tcx = rp_bx + rp_sw / 2.0 + rp_bar_w + (plate_w - rp_sw - rp_bar_w) / 2.0
    body.append(text(rp_tcx, plate_y + 10.4, "Organizational commit", size=8.1, weight="bold", fill=INK))
    body.append(
        text(
            rp_tcx,
            plate_y + 20.8,
            "Binds a live promise a person defends",
            size=8.0,
            weight="normal",
            fill=INK,
        )
    )

    # ------------------------------------------------------------------
    # 6. Monochrome-safe visual key & footer note (y = 474.2 .. 495.5)
    # ------------------------------------------------------------------
    leg_y, leg_h = 474.2, 9.6
    leg_mid = leg_y + leg_h / 2.0
    leg_ty = leg_mid + 2.7

    # Key 1: Ended habit (miniature hatched tab + divider + tinted dashed box + hollow circle)
    k1_x = mx
    body.append(rect(k1_x, leg_y, 13.6, leg_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, dash="2.8,1.6"))
    body.append(rect(k1_x + 0.43, leg_y + 0.43, 5.8, leg_h - 0.86, fill=PAPER, stroke="none", sw=0))
    body.extend(hatch_rect_45(k1_x + 0.43, leg_y + 0.43, 5.8, leg_h - 0.86, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(line(k1_x + 6.23, leg_y + 0.43, k1_x + 6.23, leg_y + leg_h - 0.43, stroke=GRAY_DARK, sw=0.85))
    body.append(circle(k1_x + 20.6, leg_mid, 3.3, fill=PAPER, stroke=GRAY_DARK, sw=1.10))
    body.append(
        text(k1_x + 27.6, leg_ty, "Ended habit (hatched, dashed)", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    # Key 2: Enduring duty
    k2_x = 148.4
    body.append(rect(k2_x, leg_y, 13.0, leg_h, fill=PAPER, stroke=INK, sw=1.10))
    body.append(rect(k2_x + 0.55, leg_y + 0.55, 3.4, leg_h - 1.10, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(k2_x + 16.8, leg_mid - 3.2, 6.4, 6.4, fill=INK, stroke="none", sw=0))
    body.append(
        text(k2_x + 27.0, leg_ty, "Enduring duty (accent bar, solid)", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    # Key 3: Paired shift (mirror-symmetric dotted alignment rays + midpoint dot)
    k3_x = 299.2
    k3_mid = k3_x + 9.4
    body.append(line(k3_mid - 3.4, leg_mid, k3_x, leg_mid, stroke=GRAY_LIGHT, sw=1.25, dash="1.6,2.2"))
    body.append(line(k3_mid + 3.4, leg_mid, k3_x + 18.8, leg_mid, stroke=GRAY_LIGHT, sw=1.25, dash="1.6,2.2"))
    body.append(circle(k3_mid, leg_mid, 1.6, fill=GRAY_DARK, stroke="none"))
    body.append(text(k3_x + 22.8, leg_ty, "Paired shift", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Footer
    body.append(
        text(
            mx,
            495.2,
            "Conceptual exhibit; marks the normal path crossing over, not a ban on keyboards.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    doc = svg(w, h, body, TITLE, ALT)
    return doc, w, h


def self_check(src_text: str) -> None:
    """Validate typography, strokes, raster exclusion, alt text, and em-dash hygiene."""
    assert "\u2014" not in src_text, "Em dash detected in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> tag detected in source SVG"
    assert "<pattern" not in src_text.lower(), "SVG <pattern> tag detected in source SVG"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Disallowed quote or brace in ALT text"
    sizes = [float(m) for m in re.findall(r'font-size="([0-9.]+)"', src_text)]
    assert sizes and min(sizes) >= MIN_FONT, f"Font size below {MIN_FONT} pt: {min(sizes) if sizes else None}"
    strokes = [float(m) for m in re.findall(r'stroke-width="([0-9.]+)"', src_text) if float(m) > 0.0]
    assert strokes and min(strokes) >= 0.80, f"Stroke width below 0.80 pt: {min(strokes) if strokes else None}"
    # Verify escaped TITLE/ALT remain balanced in metadata
    assert f"<title>{escape(TITLE)}</title>" in src_text


def main() -> int:
    out_dir = FIGURES / "ch01"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    doc, _w, _h = draw()
    self_check(doc)
    src_svg.write_text(doc, encoding="utf-8")
    finish(src_svg)
    spec_md.write_text(
        SPEC.format(title=TITLE, fig_id=FIG_ID, slug=SLUG, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
