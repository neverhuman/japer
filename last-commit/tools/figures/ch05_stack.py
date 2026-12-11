#!/usr/bin/env python3
"""Draw Figure 5-4: The reference stack, with its gaps.

Chapter 5 data diagram built from the five-part spine reference stack
(docs/02-spine.md:185-189), ledger snapshot of December 10, 2026
(R-AD-01, R-JY-01, R-JY-02; docs/06-systems.md:3), closing experiment IDs
from docs/07-experiments.md, and Chapter 5 plan section 5 & section 12 rulings:
- Two equal-width columns (50% / 50%, 177.6 pt each) headed
  "What the sources support" and "Largest open item", giving each open item
  the exact horizontal and vertical space of its support (D-06).
- Section 12 item 10 & Wave 2 plan review #2 fix: the speech band omits the
  unlinked R-VX-07 README cloud-setting clause and drops R-VX-07 from the
  caption pending citation-key confirmation, staying strictly on the spine
  status (docs/02-spine.md:189) and ledger section 9 voice-loop wording.
- Section 12 item 12 fix: DOPE prints no version number (resolving 3.0.0 vs v4
  by stating status on hold only).
- Section 12 item 13 & Wave 2 plan review #2 fix: caption places the exact date
  and confirmed ledger IDs in parentheses at the end.
- Monochrome-safe encoding using theme.py constants only: solid accent fill and
  left rail, inverted header typography, filled vs half-filled vs hollow status
  markers matching tools/figures/ladder.py, pure-vector diagonal hatching
  (step >= 5.0 pt, stroke-width >= 0.8 pt) on the open-item right rail, and
  solid vs dashed pill borders distinguishing blocker IDs from unrun closing
  experiments.
- Every non-zero stroke-width is >= 0.8 pt (above KDP's 0.75 pt floor) and
  every text element is >= 8.0 pt in Linux Biolinum O.

    python3 tools/figures/ch05_stack.py
"""

from __future__ import annotations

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
    MIN_PT,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    TINT,
    FONT,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

FIG_ID = "fig-05-4"
TITLE = "The reference stack, with its gaps"
CAPTION = (
    "Figure 5-4. The reference stack, with each part's largest open item given "
    "the same space as its support (December 10, 2026; R-AD-01, R-JY-01, R-JY-02)."
)

# Alt text deliberately omits double quotes and braces per publication spec.
# It lists every band, claim, open item, ID, visual encoding cue, and footer note drawn.
ALT = (
    "Horizontal balance diagram titled The reference stack, with its gaps, covering five "
    "worked-example parts as of December 10, 2026. "
    "Top brackets and a centered equals badge show two columns of strictly equal width, "
    "50 percent of width each: What the sources support on the left, set with a dark solid "
    "header, white bold text, a solid left rail, a white panel, and filled square markers "
    "for present items or half-filled square markers for qualified, on-hold, or unrun "
    "proposal items; and Largest open item on the right, set with a white header, black bold "
    "text, a tinted panel, a diagonal-hatched right rail, and hollow circle markers. "
    "Five numbered horizontal bands appear in stack order, each headed with role, system name, "
    "solid-bordered blocker IDs, and dashed-bordered unrun experiment IDs aligned at the right. "
    "Band 1, Canon, Jankurai, IDs B-05 and E-3: supported, Standard 0.9.0, before version 1.0, "
    "and 48 rule IDs with a static audit; open, no study relating conformance to agent outcomes. "
    "Band 2, Harness and fleet controller, Admiralty, IDs B-03, B-01, B-02, and E-1: supported, "
    "0.1.0 source preview, and plan lint with a routing playbook; open, general native execution "
    "unqualified, and pass labels are the fleet's own, not judged outside the fleet. "
    "Band 3, Forge, Jeryu, IDs B-06 and E-5, E-10: supported, incumbent's REST dialect for a "
    "tested client, and gate at the exact head; open, no compatibility matrix by surface and "
    "client version. "
    "Band 4, Data compiler for tables that cannot leave, DOPE, marked with a horizontally barred "
    "left rail and half-filled square markers, IDs B-08 and E-8: supported, development-panel "
    "transfer result whose interval includes zero, results labeled selection-exposed, and a "
    "boxed label reading Status: on hold with no version number; open, no sealed downstream "
    "confirmation, not yet run. "
    "Band 5, Speech recognition, synthesis, and runtime, JSR, XSR, and ISR, IDs B-11, B-12, "
    "and E-6: supported, hash-chained record in six lanes with a filled square marker, and "
    "next-version proposals not yet run with a half-filled square marker; open, no whole-device "
    "power measurement, no acoustic end-to-end measurement, and no listening panel. "
    "A legend beneath the five bands defines the filled square for items in sources or spine, "
    "the half-filled square for qualified, on-hold, or proposal items, the hollow circle for "
    "open items, the solid pill for blocker IDs, and the dashed pill for closing experiments, "
    "noting that none has been run as of December 10, 2026. "
    "A footer cites the reference stack summary from the December 10, 2026 ledger for R-AD-01, "
    "R-JY-01, and R-JY-02, and states that the stack is a worked example only and every principle "
    "applies without adopting any of these systems."
)

SPEC = """# Figure 5-4: {title}

- **Figure ID:** `fig-05-4`
- **Title:** {title}
- **Kind:** Two-column equal-width status and gap diagram (data diagram; `docs/04-format.md`, Figures)
- **Section:** 5.7 (*A Reference Stack, with Its Gaps*), placed after 5.7's opening paragraph
- **Purpose:** Present the five spine reference stack roles beside their largest open items in one compact visual ledger so section 5.7's prose can stay brief and avoid restating each part cell by cell, while visually enforcing equal treatment of evidence and gaps (D-06).
- **Data:** Five-part reference stack in `docs/02-spine.md:185-189`, ledger snapshot dated December 10, 2026 (`docs/06-systems.md:3`), confirmed repository rows `R-AD-01`, `R-JY-01`, and `R-JY-02`, ledger section 9 voice-loop wording (`docs/05-evidence-ledger.md:415`), and closing experiment IDs from the Unlocks column of `docs/07-experiments.md` (all listed experiments are not yet run). Applies Chapter 5 plan section 12 rulings and Wave 2 review #2: (1) per section 12 item 10, drops the speech-runtime README cloud-setting clause and omits `R-VX-07` from the figure and caption until its repository citation key is confirmed in the ledger; (2) per section 12 item 12, omits DOPE's conflicting version label (prints `Status: on hold` only); (3) per section 12 item 13, places the full date and confirmed ledger IDs in parentheses at the end of the caption; (4) omits a sixth system per plan section 5.7. If drafted before evidence-pack regeneration (`records/ch05.plan.md:158`), remove `B-*`, `E-6`, and `E-10` pills and render the speech closing ID as `E-6a, E-6b`.
- **Elements:** Title, one-line subtitle giving the five-part scope and December 10, 2026 date; paired top span brackets (`50% of width` each) above flush equal-width column headers (`177.6 pt` each) joined by a centered `=` badge: left header `What the sources support` (solid accent fill, white bold type, filled square cue) and right header `Largest open item` (white fill, black bold type, hollow circle cue, diagonal-hatched right cap); dashed vertical centerline running between bands; five numbered horizontal bands in spine order (`1` Canon · Jankurai, `2` Harness and fleet controller · Admiralty, `3` Forge · Jeryu, `4` Data compiler (tables that cannot leave) · DOPE, `5` Speech (recognition, synthesis, runtime) · JSR, XSR, and ISR), each with a neutral gray header strip (`#C9C9C6`), solid dark index box, and vertically aligned right-hand pill columns for blocker IDs (solid border, bold) and closing experiment IDs (dashed border, regular); each band body split exactly down the midline (`172.1 pt` inner text width per side) with a `5.5 pt` mirror-symmetric edge rail (solid accent on left for bands 1, 2, 3, and 5; horizontally barred tint on left for on-hold band 4; pure-vector 45-degree diagonal hatching with `step = 5.2 pt`, `sw = 0.8 pt` on right for all five bands), white support panel with filled-square (`In sources / spine`) or half-filled-square (`Qualified, on hold, or proposal`) markers (plus a bordered `Status: on hold` pill in band 4), and tinted open-item panel with hollow-circle (`Open item`) markers; two-row monochrome-safe legend defining all three markers and both pill borders (noting none of the closing experiments has been run as of December 10, 2026); two-line footer giving the December 10, 2026 ledger source (`R-AD-01`, `R-JY-01`, `R-JY-02`) and the worked-example non-adoption statement. All shapes are pure vector using only `theme.py` colors, `Linux Biolinum O` at `>= 8.0 pt`, and non-zero strokes at `>= 0.8 pt`.
- **The one thing to see:** Each open item gets the exact same space as its support (D-06), so the reader weighs every reference stack part alongside what remains unqualified, unmeasured, or on hold.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch05_stack.py`. Do not redraw or relabel; change the generator.
"""

# (num, role_bold, role_detail_and_system, b_label, b_width, e_label, e_width,
#  left_rail_kind, support_bullets, open_bullets)
# Each bullet is (marker_kind, [lines...], is_boxed_pill).
BANDS: list[tuple] = [
    (
        "1",
        "Canon",
        " · Jankurai",
        "B-05",
        33.0,
        "E-3",
        24.0,
        "solid",
        [
            ("solid", ["Standard 0.9.0, before version 1.0"], False),
            ("solid", ["48 rule IDs; static audit"], False),
        ],
        [
            ("open", ["No study relating conformance", "to agent outcomes"], False),
        ],
    ),
    (
        "2",
        "Harness and fleet controller",
        " · Admiralty",
        "B-03, B-01, B-02",
        74.0,
        "E-1",
        24.0,
        "solid",
        [
            ("solid", ["0.1.0 source preview"], False),
            ("solid", ["Plan lint; routing playbook"], False),
        ],
        [
            ("open", ["General native execution unqualified"], False),
            ("open", ["Pass labels are the fleet's own", "(not judged outside the fleet)"], False),
        ],
    ),
    (
        "3",
        "Forge",
        " · Jeryu",
        "B-06",
        33.0,
        "E-5, E-10",
        42.0,
        "solid",
        [
            ("solid", ["Incumbent's REST dialect", "for a tested client"], False),
            ("solid", ["Gate at the exact head"], False),
        ],
        [
            ("open", ["No compatibility matrix by surface", "and client version"], False),
        ],
    ),
    (
        "4",
        "Data compiler",
        " (tables that cannot leave) · DOPE",
        "B-08",
        33.0,
        "E-8",
        24.0,
        "hold",
        [
            ("partial", ["Development-panel transfer result;", "interval includes zero"], False),
            ("partial", ["Results labeled selection-exposed"], False),
            ("partial", ["Status: on hold"], True),
        ],
        [
            ("open", ["No sealed downstream confirmation", "(not yet run)"], False),
        ],
    ),
    (
        "5",
        "Speech",
        " (recognition, synthesis, runtime) · JSR, XSR, and ISR",
        "B-11, B-12",
        54.0,
        "E-6",
        24.0,
        "solid",
        [
            ("solid", ["Hash-chained record in six lanes"], False),
            ("partial", ["Next-version proposals not yet run"], False),
        ],
        [
            ("open", ["No whole-device power measurement"], False),
            ("open", ["No acoustic end-to-end measurement"], False),
            ("open", ["No listening panel"], False),
        ],
    ),
]


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.2,
    stroke: str = GRAY_DARK,
    sw: float = 0.8,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal vector hatch lines inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.75
    out: list[str] = []
    if w <= 0.4 or h <= 0.4:
        return out
    c = step * 0.55
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if (x2 - x1) ** 2 + (y2 - y1) ** 2 > 0.36:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def horiz_bars(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.4,
    stroke: str = INK,
    sw: float = 0.8,
) -> list[str]:
    """Emit horizontal bar ticks across the narrow left rail for the on-hold row."""
    assert step >= 5.0 and sw >= 0.75
    out: list[str] = []
    py = y + step * 0.65
    while py < y + h - 1.2:
        out.append(line(x, py, x + w, py, stroke=stroke, sw=sw))
        py += step
    return out


def bracket_above(x1: float, x2: float, y: float, tip: float = 3.5, stroke: str = INK, sw: float = 0.8) -> str:
    d = f"M{x1:.2f},{y + tip:.2f} L{x1:.2f},{y:.2f} L{x2:.2f},{y:.2f} L{x2:.2f},{y + tip:.2f}"
    return path(d, stroke=stroke, sw=sw)


def bullet_glyph(cx: float, cy: float, kind: str, size: float = 5.0, inverted: bool = False) -> list[str]:
    """Monochrome-safe status marker aligned with tools/figures/ladder.py conventions."""
    half = size / 2.0
    if kind == "solid":
        if inverted:
            return [rect(cx - half, cy - half, size, size, fill=PAPER, stroke=PAPER, sw=0.8)]
        return [rect(cx - half, cy - half, size, size, fill=ACCENT, stroke=INK, sw=0.85)]
    if kind == "partial":
        # Left half filled accent, right half paper, full dark frame (matches ladder.py partial glyph).
        return [
            rect(cx - half, cy - half, size, size, fill=PAPER, stroke="none", sw=0),
            rect(cx - half, cy - half, half, size, fill=ACCENT, stroke="none", sw=0),
            rect(cx - half, cy - half, size, size, fill="none", stroke=INK, sw=0.85),
        ]
    # kind == "open"
    r = half + 0.15
    return [f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>']


def id_pill(x_right: float, y_mid: float, w: float, h: float, label: str, kind: str) -> list[str]:
    """Right-aligned pill badge: solid bold for blockers (B-*), dashed regular for unrun experiments (E-*)."""
    x = x_right - w
    y = y_mid - h / 2.0
    if kind == "blocker":
        box = rect(x, y, w, h, fill=PAPER, stroke=INK, sw=0.8, rx=1.8)
        lbl = text(x + w / 2.0, y_mid + 2.7, label, size=8.0, weight="bold", fill=INK, anchor="middle")
    else:
        box = rect(x, y, w, h, fill=PAPER, stroke=INK, sw=0.8, rx=1.8, dash="2.8,1.7")
        lbl = text(x + w / 2.0, y_mid + 2.7, label, size=8.0, weight="normal", fill=INK, anchor="middle")
    return [box, lbl]


def mixed_header_text(x: float, y: float, bold_part: str, regular_part: str, size: float = 8.1) -> str:
    """Emit bold role followed seamlessly by regular qualifier/system name in a single <text> element."""
    assert size >= MIN_PT
    # Preserve explicit leading word space across librsvg <tspan> boundary using non-breaking space.
    reg_safe = "\u00a0" + regular_part[1:] if regular_part.startswith(" ") else regular_part
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" '
        f'fill="{INK}" text-anchor="start" xml:space="preserve">'
        f'<tspan font-weight="bold">{escape(bold_part)}</tspan>'
        f'<tspan font-weight="normal">{escape(reg_safe)}</tspan>'
        f"</text>"
    )


def column_content_height(bullets: list[tuple[str, list[str], bool]], line_step: float, bullet_gap: float) -> float:
    """Distance from the first line baseline to the bottom of the last bullet baseline."""
    if not bullets:
        return 0.0
    offset = 0.0
    for i, (_kind, lines, _boxed) in enumerate(bullets):
        if i > 0:
            offset += line_step + bullet_gap
        offset += (len(lines) - 1) * line_step
    return offset


def draw_bullets(
    body: list[str],
    x_marker: float,
    x_text: float,
    y_first_base: float,
    bullets: list[tuple[str, list[str], bool]],
    line_step: float,
    bullet_gap: float,
    font_size: float = 8.15,
) -> None:
    y = y_first_base
    for i, (kind, lines, boxed) in enumerate(bullets):
        if i > 0:
            y += line_step + bullet_gap
        if boxed:
            # Slightly offset downward by 1.2 pt so the pill frame has generous clearance above.
            y += 1.2
            pill_w = 66.0
            pill_h = 13.0
            body.extend(bullet_glyph(x_marker, y - 2.6, kind, size=5.0))
            body.append(rect(x_text - 1.0, y - 9.2, pill_w, pill_h, fill=TINT, stroke=INK, sw=0.8, rx=1.8))
            body.append(text(x_text - 1.0 + pill_w / 2.0, y, lines[0], size=8.0, weight="bold", fill=INK, anchor="middle"))
        else:
            body.extend(bullet_glyph(x_marker, y - 2.6, kind, size=5.0))
            for j, ln in enumerate(lines):
                body.append(text(x_text, y + j * line_step, ln, size=font_size, fill=INK, anchor="start"))
            y += (len(lines) - 1) * line_step


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    mx = 6.0
    right = W - mx  # 361.2 pt
    bw = right - mx  # 355.2 pt
    half_w = bw / 2.0  # 177.6 pt — strictly equal left and right columns
    cx = mx + half_w  # 183.6 pt — exact horizontal center
    rail_w = 5.5  # mirror-symmetric outer edge rail on both halves

    # Typography cadence inside each band body
    hdr_h = 19.0
    line_step = 10.2
    bullet_gap = 3.4
    top_to_base = 13.8
    base_to_bot = 9.0
    band_gap = 7.0

    # Pre-compute each band's body height so H is exact with zero slack
    band_body_heights: list[float] = []
    for band in BANDS:
        sup_b, opn_b = band[8], band[9]
        sup_h = column_content_height(sup_b, line_step, bullet_gap)
        if any(boxed for _, _, boxed in sup_b):
            sup_h += 3.6
        opn_h = column_content_height(opn_b, line_step, bullet_gap)
        body_h = top_to_base + max(sup_h, opn_h) + base_to_bot
        band_body_heights.append(round(body_h, 1))

    bands_top = 77.0
    bands_total = sum(hdr_h + bh for bh in band_body_heights) + band_gap * (len(BANDS) - 1)
    bands_bot = bands_top + bands_total

    foot_rule_y = bands_bot + 8.5
    leg_row1_y = foot_rule_y + 11.5
    leg_row2_y = leg_row1_y + 15.0
    src_rule_y = leg_row2_y + 8.0
    src_y1 = src_rule_y + 10.8
    src_y2 = src_y1 + 10.2
    H = round(src_y2 + 6.5, 1)
    assert H <= 555.0, f"figure height {H} pt exceeds 555.0 pt ceiling"

    body: list[str] = []

    # Clean opaque paper backdrop
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 15.0, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            26.6,
            "Five worked-example parts, December 10, 2026  ·  Equal width given to support and open item",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 33.2, right, 33.2, stroke=INK, sw=0.85))

    # ── Equal-width span brackets and column headers ─────────────────────────
    brk_y = 45.8
    body.append(bracket_above(mx, cx - 1.2, brk_y, tip=3.4, stroke=ACCENT, sw=0.8))
    body.append(text(mx + half_w / 2.0, brk_y - 2.6, "50% of width", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))

    body.append(bracket_above(cx + 1.2, right, brk_y, tip=3.4, stroke=INK, sw=0.8))
    body.append(text(cx + half_w / 2.0, brk_y - 2.6, "50% of width", size=8.0, weight="bold", fill=INK, anchor="middle"))

    col_y = 50.5
    col_h = 20.0
    col_mid = col_y + col_h / 2.0

    # Left column header: solid accent, bold white label + inverted filled square cue
    body.append(rect(mx, col_y, half_w, col_h, fill=ACCENT, stroke=INK, sw=0.9))
    left_hdr_cx = mx + (half_w - 7.0) / 2.0  # slight shift left to keep clear of centered '=' badge
    body.extend(bullet_glyph(left_hdr_cx - 54.0, col_mid - 0.1, "solid", size=5.0, inverted=True))
    body.append(text(left_hdr_cx + 4.5, col_mid + 2.8, "What the sources support", size=8.6, weight="bold", fill=PAPER, anchor="middle"))

    # Right column header: white fill, diagonal-hatched right cap, bold ink label + hollow circle cue
    body.append(rect(cx, col_y, half_w, col_h, fill=PAPER, stroke=INK, sw=0.9))
    body.append(rect(right - rail_w, col_y, rail_w, col_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(right - rail_w, col_y, rail_w, col_h, step=5.2, stroke=GRAY_DARK, sw=0.8))
    body.append(line(right - rail_w, col_y, right - rail_w, col_y + col_h, stroke=INK, sw=0.8))
    body.append(rect(cx, col_y, half_w, col_h, fill="none", stroke=INK, sw=0.9))
    right_hdr_cx = cx + 7.0 + (half_w - 7.0 - rail_w) / 2.0
    body.extend(bullet_glyph(right_hdr_cx - 38.0, col_mid - 0.1, "open", size=5.0))
    body.append(text(right_hdr_cx + 3.5, col_mid + 2.8, "Largest open item", size=8.6, weight="bold", fill=INK, anchor="middle"))

    # Centered vertical balance divider through column headers and between bands
    body.append(line(cx, col_y + col_h, cx, bands_bot, stroke=GRAY_LIGHT, sw=0.8, dash="2.6,2.2"))
    eq_s = 13.2
    body.append(rect(cx - eq_s / 2.0, col_mid - eq_s / 2.0, eq_s, eq_s, fill=PAPER, stroke=INK, sw=0.9, rx=2.0))
    body.append(text(cx, col_mid + 2.2, "=", size=8.8, weight="bold", fill=INK, anchor="middle"))

    # ── Five horizontal stack bands ──────────────────────────────────────────
    idx_w = 16.0
    pill_h = 12.6
    e_right = right - 4.0  # right edge for closing experiment pills
    e_lane_w = 42.0  # fixed lane accommodates the widest pill ("E-5, E-10")
    b_right = e_right - e_lane_w - 3.5  # aligned right edge for blocker pills

    x_left_marker = mx + rail_w + 8.0
    x_left_text = x_left_marker + 7.0
    x_right_marker = cx + 8.0
    x_right_text = x_right_marker + 7.0

    y_cur = bands_top
    for (num, role, rest, b_lbl, b_w, e_lbl, e_w, rail_kind, sup_b, opn_b), bh in zip(BANDS, band_body_heights):
        by = y_cur + hdr_h
        h_mid = y_cur + hdr_h / 2.0

        # Band header strip (neutral gray two, high contrast with pure ink text)
        body.append(rect(mx, y_cur, bw, hdr_h, fill=GRAY_LIGHT, stroke=INK, sw=0.85))
        body.append(rect(mx, y_cur, idx_w, hdr_h, fill=INK, stroke=INK, sw=0.85))
        body.append(text(mx + idx_w / 2.0, h_mid + 2.8, num, size=8.2, weight="bold", fill=PAPER, anchor="middle"))
        body.append(mixed_header_text(mx + idx_w + 5.5, h_mid + 2.7, role, rest, size=8.05))

        # Vertically aligned blocker and experiment ID pills at the right edge
        body.extend(id_pill(b_right, h_mid, b_w, pill_h, b_lbl, "blocker"))
        body.extend(id_pill(e_right, h_mid, e_w, pill_h, e_lbl, "experiment"))

        # Left half body: white background + 5.5 pt solid (or barred on-hold) outer left rail
        body.append(rect(mx, by, half_w, bh, fill=PAPER, stroke="none", sw=0))
        if rail_kind == "solid":
            body.append(rect(mx, by, rail_w, bh, fill=ACCENT, stroke="none", sw=0))
        else:
            body.append(rect(mx, by, rail_w, bh, fill=TINT, stroke="none", sw=0))
            body.extend(horiz_bars(mx, by, rail_w, bh, step=5.4, stroke=INK, sw=0.8))
        body.append(line(mx + rail_w, by, mx + rail_w, by + bh, stroke=INK, sw=0.8))

        # Right half body: tinted background + 5.5 pt 45-degree diagonal-hatched outer right rail
        body.append(rect(cx, by, half_w, bh, fill=TINT, stroke="none", sw=0))
        body.append(rect(right - rail_w, by, rail_w, bh, fill=TINT, stroke="none", sw=0))
        body.extend(clip_diag_hatch(right - rail_w, by, rail_w, bh, step=5.2, stroke=GRAY_DARK, sw=0.8))
        body.append(line(right - rail_w, by, right - rail_w, by + bh, stroke=INK, sw=0.8))

        # Subtle dashed bottom rule on right half reinforcing open-item distinction in B&W print
        body.append(line(cx + 0.8, by + bh - 2.0, right - rail_w - 0.8, by + bh - 2.0, stroke=GRAY_DARK, sw=0.8, dash="3.2,2.2"))

        # Outer band body frame and crisp central 50/50 dividing spine
        body.append(rect(mx, by, bw, bh, fill="none", stroke=INK, sw=0.85))
        body.append(line(cx, by, cx, by + bh, stroke=INK, sw=1.05))

        # Text content (top-aligned baselines across both halves for clean row scanning)
        y_base = by + top_to_base
        draw_bullets(body, x_left_marker, x_left_text, y_base, sup_b, line_step, bullet_gap)
        draw_bullets(body, x_right_marker, x_right_text, y_base, opn_b, line_step, bullet_gap)

        y_cur = by + bh + band_gap

    # ── Legend and source footer ─────────────────────────────────────────────
    body.append(line(mx, foot_rule_y, right, foot_rule_y, stroke=GRAY_LIGHT, sw=0.8))

    # Row 1: marker symbols (aligned with ladder.py convention)
    lx1 = mx + 4.0
    body.extend(bullet_glyph(lx1, leg_row1_y - 2.6, "solid", size=5.0))
    body.append(text(lx1 + 6.5, leg_row1_y, "In sources or spine", size=8.0, fill=INK, anchor="start"))

    lx2 = mx + 92.0
    body.extend(bullet_glyph(lx2, leg_row1_y - 2.6, "partial", size=5.0))
    body.append(text(lx2 + 6.5, leg_row1_y, "Qualified, on hold, or proposal", size=8.0, fill=INK, anchor="start"))

    lx3 = mx + 224.0
    body.extend(bullet_glyph(lx3, leg_row1_y - 2.6, "open", size=5.0))
    body.append(text(lx3 + 6.5, leg_row1_y, "Open item (also hatched right rail)", size=8.0, fill=INK, anchor="start"))

    # Row 2: pill tags (left edges locked to Row 1 marker left edges)
    px_b = mx + 1.5
    body.extend(id_pill(px_b + 26.0, leg_row2_y - 2.5, 26.0, 11.6, "B-xx", "blocker"))
    body.append(text(px_b + 30.5, leg_row2_y, "Blocker ID", size=8.0, fill=INK, anchor="start"))

    px_e = mx + 89.5
    body.extend(id_pill(px_e + 25.0, leg_row2_y - 2.5, 25.0, 11.6, "E-xx", "experiment"))
    body.append(
        text(
            px_e + 29.5,
            leg_row2_y,
            "Closing experiment (none run as of December 10, 2026)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    body.append(line(mx, src_rule_y, right, src_rule_y, stroke=GRAY_LIGHT, sw=0.8))
    body.append(
        text(
            mx,
            src_y1,
            "Source: Reference stack summary, December 10, 2026 ledger (R-AD-01, R-JY-01, R-JY-02).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            src_y2,
            "Worked example only; every principle applies without adopting any of these systems.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch05" / "fig-05-4-reference-stack"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch05_stack: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
