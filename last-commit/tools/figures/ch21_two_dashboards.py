#!/usr/bin/env python3
"""Draw Figure 21-4: Two dashboards, one year apart (constructed Lab bookend).

Chapter 21 pure-vector side-by-side schematic comparison panel (Section 21.8.1,
closing the constructed Lab order W-17 bookend opened at Station 1), generated
exclusively via tools/figures/theme.py in deterministic vector SVG coordinates:

- Pure vector (zero matplotlib, zero raster <image> tags, zero <pattern> fills,
  zero transparency attributes, analytically clipped 45-degree diagonal hatch).
- Width W = 367.2 pt (5.10 in text block), height H = 491.0 pt (<= 545.0 pt KDP
  page cap with caption room).
- Typeface: Linux Biolinum O only, every <text> element >= 8.0 pt, horizontal
  sentence-case labels, zero Unicode em dashes (U+2014).
- Every non-zero stroke-width >= 0.85 pt (strictly above KDP's 0.75 pt floor).
- KDP black-ink-safe redundant encodings: inverted vs. light card headers,
  solid black inverted LATE pill with circle-X glyph vs. white double-bordered
  ON-TIME pill with circle-check glyph, solid vs. dashed provenance framing
  with accent bar, marker shape plus fill luminance, 10.3% neutral gray shading
  (#E5E5E2), and 45-degree diagonal hatching (step = 5.0 pt, sw = 0.85-0.90 pt).
- Strictly constructed/illustrative W-17 bookend: Station 1 preserves the fixed
  July 15, 2026 clocks (09:40 UTC warning, 09:58 UTC / 05:58 EDT green, 10:00
  UTC / 06:00 EDT deadline, 10:07 UTC / 06:07 EDT late arrival). Station 21
  prints no calendar year, anchors solely to the 06:00 America/New_York
  deadline with 05:52 on-time arrival (no invented job-green minute or UTC
  offset), notes second-team regeneration (not the unrun E-9 drill), and keeps
  the schematic autonomy scorecard strips uncounted with zero named cells.

    python3 tools/figures/ch21_two_dashboards.py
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
    finish,
    line,
    rect,
    svg,
    text,
)

# 10.3% neutral gray fill clearing KDP black-ink paperback shading guidance (>= 10%).
SHADE = "#E5E5E2"

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt
H = 491.0  # <= 545.0 pt
ML = 3.0
MR = 3.0
CW = W - ML - MR  # 361.2 pt
CX = W / 2.0  # 183.6 pt

SLUG = "fig-21-4-two-dashboards"
FIG_ID = "fig-21-4"
TITLE = "Two dashboards, one year apart (constructed Lab bookend)"
DISPLAY_TITLE = "Two dashboards, one year apart"
SUBTITLE = "Constructed Lab bookend (order W-17): illustrative comparison"

CAPTION = (
    "Figure 21-4. Illustrative constructed Lab export dashboard (order W-17) at "
    "Station 1 (July 15, 2026, 06:07 late arrival, due 06:00) and Station 21 "
    "(one year later, 05:52 on-time arrival, fewer unknown scorecard cells; not "
    "an E-9 drill)."
)

# Plain prose only: zero double quotes or braces inside Alt text.
ALT = (
    "Pure-vector side-by-side dashboard comparison titled Two dashboards, one "
    "year apart, labeled Constructed Lab bookend for order W-17 with a shaded "
    "Illustrative only badge at top right and a full-width solid black banner "
    "reading The Lab (constructed): illustrative, not a firm record and not an "
    "E-9 drill. Two equal vertical dashboard cards sit side by side. The left "
    "card, with a light gray shaded header labeled Station 1: July 15, 2026, "
    "opening bookend (constructed), displays a white dashboard bezel holding "
    "Export W-17 and a solid teal JOB: GREEN check badge, captioned Green at "
    "05:58 EDT (09:58 UTC). Below that sits a linear constructed UTC timeline "
    "from 09:40 to 10:10 UTC showing a hollow circle for Warn at 09:40, a "
    "filled teal circle for Green at 09:58, a tall vertical dashed rule for "
    "Due 10:00 (06:00 EDT), a solid black overshoot bar extending past the "
    "deadline, and a solid black diamond for File arrived 10:07 (06:07 EDT), "
    "above an inverted solid black LATE FILE: 06:07 EDT pill with a circle-X "
    "mark captioned Late; both clocks honest. Next, a white dashed box titled "
    "Team and artifact lists Original export team, Three operator sentences, "
    "and Artifact: annotated request. At the bottom of the left card, an "
    "uncounted schematic six-tile autonomy scorecard strip shows mostly "
    "diagonally hatched unknown tiles and is labeled Most cells unknown, "
    "schematic with no count or names. Between the top bezels, a circled "
    "equals sign reads Same view. Between the timelines, a horizontal dashed "
    "rightward arrow labeled One year later points to the right card. The "
    "right card carries an inverted solid teal header labeled Station 21: "
    "later station, No calendar year stated, with no calendar year printed "
    "anywhere. Its top dashboard bezel matches the left card identically with "
    "Export W-17 and a solid teal JOB: GREEN check badge, captioned Same "
    "badge; minute unstated. Below it sits an open-ended delivery clock "
    "anchored solely to the vertical dashed Due 06:00 New York rule at the "
    "same relative horizontal position, with a filled teal diamond ahead of "
    "the deadline for File arrived 05:52 linked to the rule by a teal lead "
    "bar, captioned Job-green minute: unstated, above a white double-bordered "
    "ON-TIME FILE: 05:52 pill with a teal circle-check mark captioned Before "
    "06:00 America/New_York. Its shaded solid-bordered Team and provenance "
    "box with a teal left stripe lists Second team: regenerated, Did not "
    "write code (not E-9), and Pilot agreement; read-only. At the bottom of "
    "the right card, the matching schematic autonomy scorecard strip displays "
    "fewer diagonally hatched unknown tiles and more solid gray tiles, "
    "labeled Fewer cells unknown, which cells filled: unstated. A downward "
    "arrow beneath Station 21 labeled Then, in the Lab leads into a full-width "
    "shaded strip titled Next step in the Lab (constructed closing move), "
    "showing a white box Empty repository pointing right to a teal-bordered "
    "box Initial commit: a contract (intent plus a check). Beneath the strip, "
    "a two-row monochrome-safe legend identifies the clock markers and "
    "schematic scorecard tiles, followed by a three-line footer repeating "
    "that all clocks, outcomes, and scorecard strips are constructed Lab "
    "illustrations for order W-17, not a firm record and not an E-9 drill, "
    "that Station 21 states no calendar year and leaves job-green minute and "
    "filled scorecard cells unstated, and directing readers to the caption."
)

SPEC = """# Figure 21-4: {title}

- **Figure ID:** {fig_id} (`figures/ch21/{slug}.svg`)
- **Title:** {title}
- **Kind:** Pure-vector side-by-side schematic dashboard comparison panel with deadline-aligned constructed delivery timelines, monochrome-safe outcome pills, provenance comparison boxes, uncounted schematic autonomy scorecard strips, and closing next-step flow strip (constructed Lab bookend)
- **Section:** 21.8 A Second Team (`21.8.1`, `s08-a-second-team.md`; paired with `The Lab (constructed).` Set piece #3)
- **Purpose:** Visually close the constructed Lab bookend opened at Station 1: identical green dashboard job surface on both nights, opposite external delivery outcome (`06:07` late versus `05:52` on time against the `06:00` deadline), regenerated by a second team rather than inherited, with fewer unknown scorecard cells, zero calendar year on Station 21, and zero invented counts or measurements.
- **Data:** `illustrative` (constructed Lab running case order `W-17`, Stations `LAB-01` and `LAB-21`, `docs/11-continuity.md` and `cards/lab-station-01.md` / `cards/lab-station-21.md`; NOT a record of any real firm, NOT an `E-9` regeneration drill, `GAP-20` remains open, zero empirical measurements, and zero cohort counts). Fixed Station 1 clocks (`July 15, 2026`): warning decision `09:40 UTC`, job green `09:58 UTC` (`05:58 EDT`), contractual deadline `10:00 UTC` (`06:00 EDT` / `America/New_York`), customer file arrival `10:07 UTC` (`06:07 EDT`, late; both clocks honest). Station 21 (one constructed year later; no calendar year stated): contractual deadline `06:00 America/New_York`, customer file arrival `05:52` (on-time file; earlier job-green minute and UTC offset intentionally unstated; which autonomy scorecard cells filled intentionally unstated).
- **Elements:** Opaque white `367.2 x 491.0 pt` (`5.10 x 6.82 in`) backdrop (`stroke="none"`, `stroke-width="0"`); header containing bold `10.4 pt` sentence-case title `Two dashboards, one year apart`, `8.0 pt` italic gray subtitle `Constructed Lab bookend (order W-17): illustrative comparison`, top-right `#E5E5E2`-shaded `0.95 pt` ink-bordered pill `Illustrative only`, and full-width `1.15 pt` solid ink divider rule; full-width inverted solid `#1A1A1A` framing banner reading `The Lab (constructed): illustrative, not a firm record and not an E-9 drill`. Two equal side-by-side rounded dashboard cards (`165.0 x 291.0 pt`, separated by a `31.2 pt` gutter, aligned across four horizontal zones): **Left card (`Station 1: July 15, 2026`, `1.00 pt` solid ink outer frame, `#E5E5E2` shaded header with dark bold title and `Opening bookend (constructed)` subline):** (1) Dashboard surface bezel (`Export W-17` paired with solid `#16697A` `JOB: GREEN` pill holding a white circle checkmark glyph), captioned `Green at 05:58 EDT (09:58 UTC)`; (2) Constructed linear UTC timeline spanning `09:40` to `10:10 UTC` (`128.0 pt` track, `4.27 pt/min`) marking hollow circle `Warn 09:40`, filled `#16697A` circle `Green 09:58`, tall vertical dashed ink rule `Due 10:00 / 06:00 EDT`, solid `#1A1A1A` late overshoot bar extending past the deadline, and solid `#1A1A1A` diamond `File arrived 10:07 (06:07 EDT)`, above an inverted solid `#1A1A1A` outcome pill with white circle-X glyph reading `LATE FILE: 06:07 EDT` and subline `Late; both clocks honest`; (3) White `0.90 pt` dashed gray `Team and artifact` box reading `Original export team`, `Three operator sentences`, and `Artifact: annotated request`; (4) Uncounted schematic six-tile `Autonomy scorecard` strip showing mostly diagonally hatched `unknown` tiles (pure-vector analytically clipped 45-degree `#5E5E5E` hatch, `step = 5.0 pt`, `sw = 0.88 pt` over opaque white) beside a solid `#E5E5E2` tile, labeled `Most cells unknown` / `(schematic; no count or names)`. **Center gutter (`31.2 pt`):** circled equals badge (`Same` / `=` / `view`) aligned horizontally with the identical `JOB: GREEN` bezels, and a dashed rightward `#1A1A1A` arrow (`19.9 pt` bare visible shaft, stopping `1.5 pt` clear of both card outer edges) aligned with both clock tracks beneath the stacked bold label `One / year / later`. **Right card (`Station 21: later station`, `1.55 pt` solid `#16697A` outer frame, inverted solid `#16697A` header with bold white title and `No calendar year stated` subline, zero calendar year printed):** (1) Pixel-identical dashboard surface bezel (`Export W-17` + solid `#16697A` `JOB: GREEN` check badge), captioned `Same badge; minute unstated`; (2) Open-ended constructed delivery clock (dashed open tails, zero invented start/end ticks or UTC offset) anchored solely to the vertical dashed `Due 06:00 / New York` rule positioned at the exact same relative horizontal offset as Station 1's deadline, with a filled `#16697A` ink-rimmed diamond `File arrived / 05:52` connected to the deadline rule by a `#16697A` ink-bordered lead bar (`sw = 0.85 pt`), subline `Job-green minute: unstated`, white double-bordered outcome pill (outer `1.40 pt` solid `#16697A`, inner `0.85 pt` solid `#1A1A1A`, teal circle-check glyph) reading `ON-TIME FILE: 05:52`, and subline `Before 06:00 America/New_York`; (3) `#E5E5E2`-shaded `0.95 pt` solid ink-bordered `Team and provenance` box with a solid `#16697A` left accent bar reading `Second team: regenerated`, `Did not write code (not E-9)`, and `Pilot agreement; read-only`; (4) Matching schematic six-tile `Autonomy scorecard` strip displaying fewer diagonally hatched `unknown` tiles and more solid `#E5E5E2` tiles, labeled `Fewer cells unknown` / `(which cells filled: unstated)` with zero counts or named cells. Beneath Station 21, a solid vertical downward `#1A1A1A` arrow (`14.7 pt` bare shaft, stopping `1.5 pt` clear of outer borders) labeled `Then, in the Lab` enters a full-width `#E5E5E2`-shaded next-step strip (`Next step in the Lab (constructed closing move):`) pairing white box `Empty repository`, solid rightward arrow (`14.9 pt` bare shaft), and `#16697A`-bordered white box `Initial commit: a contract (intent plus a check)`. A two-row monochrome-safe legend identifies all five clock symbols and both schematic scorecard tile patterns above a `0.85 pt` light-gray divider rule and a three-line italic footer reiterating that all clocks, outcomes, and scorecard strips are constructed Lab illustrations for order `W-17`, not a firm record and not an `E-9` drill, noting that Station 21 states no calendar year and leaves the job-green minute and filled scorecard cells unstated, and referencing the caption. Typeface is `Linux Biolinum O` only (`8.0` to `10.4 pt`), every non-zero stroke is `0.85` to `1.55 pt`, zero em dashes, zero raster tags, and zero transparency attributes.
- **The one thing to see:** The green job badge looked identical on both constructed nights; what changed across the bookend was on-time customer file arrival (`05:52` before `06:00` instead of `06:07` late), fewer unknown scorecard cells, and a service regenerated by a second team rather than inherited.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch21_two_dashboards.py`. Do not redraw or relabel; change the generator.
"""


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def top_rounded_rect(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Filled rectangle with rounded top corners and square bottom corners."""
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


def left_rounded_rect(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Filled accent stripe with rounded left corners and square right edge."""
    r = min(r, w, h / 2.0)
    d = (
        f"M{x + w:.2f},{y:.2f} "
        f"L{x + r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x:.2f},{y + r:.2f} "
        f"L{x:.2f},{y + h - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x + r:.2f},{y + h:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def circle(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    if stroke == "none" or sw <= 0:
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def diamond(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    pts = f"{cx:.2f},{cy - r:.2f} {cx + r:.2f},{cy:.2f} {cx:.2f},{cy + r:.2f} {cx - r:.2f},{cy:.2f}"
    if stroke == "none" or sw <= 0:
        return f'<polygon points="{pts}" fill="{fill}" stroke="none"/>'
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def check_icon(cx: float, cy: float, r: float, bg: str, fg: str, rim: str = "none", rim_sw: float = 0.0) -> list[str]:
    """Crisp circular checkmark glyph for color-independent status badges."""
    d = (
        f"M{cx - 0.48 * r:.2f},{cy + 0.04 * r:.2f} "
        f"L{cx - 0.12 * r:.2f},{cy + 0.39 * r:.2f} "
        f"L{cx + 0.50 * r:.2f},{cy - 0.35 * r:.2f}"
    )
    return [
        circle(cx, cy, r, fill=bg, stroke=rim, sw=rim_sw),
        f'<path d="{d}" fill="none" stroke="{fg}" stroke-width="1.20" stroke-linecap="round" stroke-linejoin="round"/>',
    ]


def cross_icon(cx: float, cy: float, r: float, bg: str, fg: str) -> list[str]:
    """Crisp circular X glyph for color-independent late-outcome badge."""
    k = 0.37 * r
    d = (
        f"M{cx - k:.2f},{cy - k:.2f} L{cx + k:.2f},{cy + k:.2f} "
        f"M{cx + k:.2f},{cy - k:.2f} L{cx - k:.2f},{cy + k:.2f}"
    )
    return [
        circle(cx, cy, r, fill=bg, stroke="none"),
        f'<path d="{d}" fill="none" stroke="{fg}" stroke-width="1.20" stroke-linecap="round"/>',
    ]


def hatch_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    bg: str = PAPER,
    hatch_color: str = GRAY_DARK,
    border: str = INK,
    step: float = 5.0,
    hatch_sw: float = 0.88,
    border_sw: float = 0.90,
    rx: float = 1.2,
    inset: float = 0.55,
    min_len: float = 1.6,
) -> list[str]:
    """Draw a pure-vector 45-degree (SW-to-NE) analytically clipped hatched box."""
    assert step >= 5.0, f"hatch spacing below 5.0 pt: {step}"
    assert hatch_sw >= 0.80, f"hatch stroke below 0.80 pt: {hatch_sw}"
    assert border_sw >= 0.80, f"border stroke below 0.80 pt: {border_sw}"

    out: list[str] = [fill_rect(x, y, w, h, bg, rx=rx)]
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    dc = step * math.sqrt(2.0)

    # Start slightly shifted from the exact top-left vertex for balanced diagonal coverage.
    c = (x0 + y0) + 0.55 * dc
    c_max = x1 + y1
    while c < c_max:
        # Intersect x + y = c with axis-aligned box [x0, x1] x [y0, y1].
        pts: list[tuple[float, float]] = []
        # Left edge x = x0
        yl = c - x0
        if y0 <= yl <= y1:
            pts.append((x0, yl))
        # Top edge y = y0
        xt = c - y0
        if x0 <= xt <= x1:
            pts.append((xt, y0))
        # Right edge x = x1
        yr = c - x1
        if y0 <= yr <= y1:
            pts.append((x1, yr))
        # Bottom edge y = y1
        xb = c - y1
        if x0 <= xb <= x1:
            pts.append((xb, y1))

        # Deduplicate corner hits.
        uniq: list[tuple[float, float]] = []
        for px, py in pts:
            if not any(math.hypot(px - qx, py - qy) < 1e-6 for qx, qy in uniq):
                uniq.append((px, py))

        if len(uniq) == 2:
            (ax, ay), (bx, by) = uniq
            if math.hypot(bx - ax, by - ay) >= min_len:
                out.append(
                    f'<line x1="{ax:.2f}" y1="{ay:.2f}" x2="{bx:.2f}" y2="{by:.2f}" '
                    f'stroke="{hatch_color}" stroke-width="{hatch_sw:.2f}" stroke-linecap="butt"/>'
                )
        c += dc

    out.append(rect(x, y, w, h, fill="none", stroke=border, sw=border_sw, rx=rx))
    return out


def dashboard_bezel(in_x: float, y: float, in_w: float) -> list[str]:
    """Identical JOB: GREEN surface bezel drawn on both Station 1 and Station 21."""
    bh = 23.0
    out: list[str] = [
        rect(in_x, y, in_w, bh, fill=PAPER, stroke=INK, sw=1.00, rx=2.4),
        text(in_x + 7.5, y + 14.2, "Export W-17", size=8.0, weight="bold", fill=INK, anchor="start"),
    ]
    pw, ph = 72.5, 16.0
    px = in_x + in_w - pw - 4.0
    py = y + (bh - ph) / 2.0
    out.append(rect(px, py, pw, ph, fill=ACCENT, stroke=INK, sw=0.85, rx=2.2))
    out.extend(check_icon(px + 9.5, py + ph / 2.0, r=4.5, bg=PAPER, fg=ACCENT))
    out.append(text(px + 42.5, py + 10.7, "JOB: GREEN", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    return out


def scorecard_strip(in_x: float, y: float, in_w: float, filled_count: int, total: int = 6) -> list[str]:
    """Draw a schematic, uncounted horizontal strip of filled (shaded) and unknown (hatched) cells."""
    gap = 3.2
    tile_w = (in_w - gap * (total - 1)) / total
    tile_h = 16.5
    out: list[str] = []
    for idx in range(total):
        tx = in_x + idx * (tile_w + gap)
        if idx < filled_count:
            out.append(rect(tx, y, tile_w, tile_h, fill=SHADE, stroke=INK, sw=0.90, rx=1.2))
        else:
            out.extend(
                hatch_rect(
                    tx,
                    y,
                    tile_w,
                    tile_h,
                    bg=PAPER,
                    hatch_color=GRAY_DARK,
                    border=INK,
                    step=5.0,
                    hatch_sw=0.88,
                    border_sw=0.90,
                    rx=1.2,
                )
            )
    return out


def build_svg() -> str:
    body: list[str] = []

    # 0. Opaque white KDP backdrop (no border stroke).
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # 1. Header bar.
    body.append(text(ML, 17.5, DISPLAY_TITLE, size=10.4, weight="bold", fill=INK, anchor="start"))
    body.append(text(ML, 28.5, SUBTITLE, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    pill_w, pill_h = 74.0, 14.5
    pill_x, pill_y = W - MR - pill_w, 7.2
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=SHADE, stroke=INK, sw=0.95, rx=2.0))
    body.append(
        text(pill_x + pill_w / 2.0, pill_y + 10.0, "Illustrative only", size=8.0, weight="bold", fill=INK, anchor="middle")
    )
    body.append(line(ML, 33.8, W - MR, 33.8, stroke=INK, sw=1.15))

    # 2. Full-width inverted disclaimer banner.
    ban_y, ban_h = 39.2, 19.0
    body.append(fill_rect(ML, ban_y, CW, ban_h, INK, rx=2.2))
    body.append(
        text(
            CX,
            ban_y + 12.2,
            "The Lab (constructed): illustrative, not a firm record and not an E-9 drill",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # 3. Side-by-side comparison cards geometry.
    card_y = 66.0
    card_h = 291.0
    card_w = 165.0
    gutter = CW - 2.0 * card_w  # 31.2 pt
    lx = ML  # 3.0
    rx = ML + card_w + gutter  # 199.2
    lcx = lx + card_w / 2.0  # 85.5
    rcx = rx + card_w / 2.0  # 281.7
    pad = 8.5
    in_w = card_w - 2.0 * pad  # 148.0
    lin_x = lx + pad  # 11.5
    rin_x = rx + pad  # 207.7
    card_r = 3.0
    hdr_h = 29.0
    hdr_bot = card_y + hdr_h  # 95.0
    l_sw = 1.00
    r_sw = 1.55

    # Card white bases and header fills.
    body.append(fill_rect(lx, card_y, card_w, card_h, PAPER, rx=card_r))
    body.append(top_rounded_rect(lx, card_y, card_w, hdr_h, card_r, SHADE))
    body.append(line(lx, hdr_bot, lx + card_w, hdr_bot, stroke=INK, sw=0.90))
    body.append(text(lcx, card_y + 12.6, "Station 1: July 15, 2026", size=8.6, weight="bold", fill=INK))
    body.append(text(lcx, card_y + 23.2, "Opening bookend (constructed)", size=8.0, style="italic", fill=GRAY_DARK))

    body.append(fill_rect(rx, card_y, card_w, card_h, PAPER, rx=card_r))
    body.append(top_rounded_rect(rx, card_y, card_w, hdr_h, card_r, ACCENT))
    body.append(line(rx, hdr_bot, rx + card_w, hdr_bot, stroke=INK, sw=0.90))
    body.append(text(rcx, card_y + 12.6, "Station 21: later station", size=8.6, weight="bold", fill=PAPER))
    body.append(text(rcx, card_y + 23.2, "No calendar year stated", size=8.0, style="italic", fill=PAPER))

    # Zone 1: Identical dashboard JOB: GREEN surface (y = 95.0 .. 140.0).
    bezel_y = 102.0
    body.extend(dashboard_bezel(lin_x, bezel_y, in_w))
    body.append(text(lcx, 134.8, "Green at 05:58 EDT (09:58 UTC)", size=8.0, fill=GRAY_DARK))
    body.append(line(lin_x, 140.2, lin_x + in_w, 140.2, stroke=GRAY_LIGHT, sw=0.85))

    body.extend(dashboard_bezel(rin_x, bezel_y, in_w))
    body.append(text(rcx, 134.8, "Same green badge (illustrative)", size=8.0, fill=GRAY_DARK))
    body.append(line(rin_x, 140.2, rin_x + in_w, 140.2, stroke=GRAY_LIGHT, sw=0.85))

    # Center gutter motif between identical bezels: Same / [=] / view.
    eq_y = bezel_y + 11.5
    body.append(text(CX, eq_y - 10.6, "Same", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(circle(CX, eq_y, r=7.0, fill=PAPER, stroke=INK, sw=0.95))
    body.append(line(CX - 3.6, eq_y - 1.8, CX + 3.6, eq_y - 1.8, stroke=INK, sw=1.15))
    body.append(line(CX - 3.6, eq_y + 1.8, CX + 3.6, eq_y + 1.8, stroke=INK, sw=1.15))
    body.append(text(CX, eq_y + 15.8, "view", size=8.0, style="italic", fill=GRAY_DARK))

    # Zone 2: Constructed delivery clocks & outcomes (y = 140.2 .. 240.2).
    tx_off = 10.0
    tx_span = 128.0  # 30-minute visual width (4.2667 pt/min)
    due_rel = (20.0 / 30.0) * tx_span  # 85.33 pt from tx0
    y_trk = 184.5

    # Left card timeline: 09:40 to 10:10 UTC (constructed Station 1 fixed clocks).
    l_tx0 = lin_x + tx_off  # 21.50 (09:40 UTC)
    l_tx1 = l_tx0 + tx_span  # 149.50 (10:10 UTC)
    l_warn = l_tx0  # 21.50
    l_green = l_tx0 + (18.0 / 30.0) * tx_span  # 98.30 (09:58 UTC)
    l_due = l_tx0 + due_rel  # 106.83 (10:00 UTC / 06:00 EDT)
    l_arr = l_tx0 + (27.0 / 30.0) * tx_span  # 136.70 (10:07 UTC / 06:07 EDT)

    body.append(text(lin_x, 151.0, "09:40 to 10:10 UTC", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(lin_x + in_w, 151.0, "constructed", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))
    body.append(line(l_tx0, y_trk, l_tx1, y_trk, stroke=GRAY_DARK, sw=1.15))
    body.append(line(l_tx0, y_trk - 3.2, l_tx0, y_trk + 3.2, stroke=GRAY_DARK, sw=0.85))
    body.append(line(l_tx1, y_trk - 3.2, l_tx1, y_trk + 3.2, stroke=GRAY_DARK, sw=0.85))
    # Late overshoot solid ink bar from deadline (10:00) to arrival (10:07).
    body.append(fill_rect(l_due + 0.6, y_trk - 2.6, (l_arr - l_due) - 0.6, 5.2, INK))
    # Vertical dashed contractual deadline rule.
    body.append(line(l_due, 159.5, l_due, 194.0, stroke=INK, sw=1.10, dash="3.2,2.2"))
    # Event markers (paper halo beneath diamond so vertex reads crisp over bar).
    body.append(circle(l_warn, y_trk, r=3.2, fill=PAPER, stroke=INK, sw=1.05))
    body.append(circle(l_green, y_trk, r=3.2, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(diamond(l_arr, y_trk, r=5.9, fill=PAPER))
    body.append(diamond(l_arr, y_trk, r=4.5, fill=INK))

    # Station 1 event labels + short vertical ticks (staggered clear of dashed deadline).
    body.append(text(lin_x + 1.0, 163.0, "Warn", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(lin_x + 1.0, 172.0, "09:40", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(l_warn, 174.5, l_warn, 179.8, stroke=GRAY_DARK, sw=0.85))

    body.append(text(l_due - 5.2, 163.0, "Green", size=8.0, weight="bold", fill=ACCENT, anchor="end"))
    body.append(text(l_due - 5.2, 172.0, "09:58", size=8.0, fill=INK, anchor="end"))
    body.append(line(l_green, 174.5, l_green, 179.8, stroke=ACCENT, sw=0.85))

    body.append(text(l_due + 4.0, 163.0, "Due 10:00", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(l_due + 4.0, 172.0, "06:00 EDT", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(line(l_arr, 190.5, l_arr, 194.2, stroke=INK, sw=0.85))
    body.append(text(lin_x + in_w - 0.5, 202.0, "File arrived 10:07 (06:07 EDT)", size=8.0, fill=INK, anchor="end"))

    # Station 1 outcome badge: inverted solid INK pill + white circle-X glyph.
    out_y, out_h = 207.8, 17.8
    body.append(fill_rect(lin_x, out_y, in_w, out_h, INK, rx=2.0))
    body.extend(cross_icon(lin_x + 12.5, out_y + out_h / 2.0, r=4.6, bg=PAPER, fg=INK))
    body.append(text(lcx + 5.5, out_y + 11.7, "LATE FILE: 06:07 EDT", size=8.0, weight="bold", fill=PAPER))
    body.append(text(lcx, 234.0, "Late; both clocks honest", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(line(lin_x, 240.2, lin_x + in_w, 240.2, stroke=GRAY_LIGHT, sw=0.85))

    # Right card timeline: open-ended track anchored solely to 06:00 America/New_York.
    r_tx0 = rin_x + tx_off  # 217.70
    r_tx1 = r_tx0 + tx_span  # 345.70
    r_due = r_tx0 + due_rel  # 303.03 (exact same card-relative offset as l_due)
    r_arr = r_due - (8.0 / 30.0) * tx_span  # 268.90 (05:52, 8 min before 06:00)

    body.append(text(rin_x, 151.0, "Anchored to 06:00 due", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(rin_x + in_w, 151.0, "constructed", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))
    # Dashed open tails signal no unstated left/right clock endpoints or UTC ticks.
    body.append(line(r_tx0, y_trk, r_tx0 + 18.0, y_trk, stroke=GRAY_LIGHT, sw=1.10, dash="2.8,2.2"))
    body.append(line(r_tx0 + 18.0, y_trk, r_due + 24.0, y_trk, stroke=GRAY_DARK, sw=1.15))
    body.append(line(r_due + 24.0, y_trk, r_tx1, y_trk, stroke=GRAY_LIGHT, sw=1.10, dash="2.8,2.2"))
    # Early-arrival lead bar (teal fill with dark ink keyline, distinct from solid black late bar).
    body.append(rect(r_arr, y_trk - 2.6, (r_due - r_arr) - 0.6, 5.2, fill=ACCENT, stroke=INK, sw=0.85))
    # Vertical dashed contractual deadline rule.
    body.append(line(r_due, 159.5, r_due, 194.0, stroke=INK, sw=1.10, dash="3.2,2.2"))
    # Customer file arrival diamond (matching shape, distinct teal fill + ink rim).
    body.append(diamond(r_arr, y_trk, r=5.9, fill=PAPER))
    body.append(diamond(r_arr, y_trk, r=4.5, fill=ACCENT, stroke=INK, sw=0.90))

    # Station 21 event labels (zero invented calendar year, DST code, or job-green minute).
    body.append(text(r_arr, 163.0, "File arrived", size=8.0, weight="bold", fill=ACCENT))
    body.append(text(r_arr, 172.0, "05:52", size=8.0, weight="bold", fill=INK))
    body.append(line(r_arr, 174.5, r_arr, 178.4, stroke=ACCENT, sw=0.85))

    body.append(text(r_due + 4.0, 163.0, "Due 06:00", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(r_due + 4.0, 172.0, "New York", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(text(rcx, 202.0, "Arrives 8 min before cutoff", size=8.0, style="italic", fill=GRAY_DARK))

    # Station 21 outcome badge: white double-bordered pill + teal circle-check glyph.
    body.append(rect(rin_x, out_y, in_w, out_h, fill=PAPER, stroke=ACCENT, sw=1.40, rx=2.0))
    body.append(rect(rin_x + 2.2, out_y + 2.2, in_w - 4.4, out_h - 4.4, fill="none", stroke=INK, sw=0.85, rx=1.0))
    body.extend(check_icon(rin_x + 13.5, out_y + out_h / 2.0, r=4.4, bg=ACCENT, fg=PAPER, rim=INK, rim_sw=0.85))
    body.append(text(rcx + 5.5, out_y + 11.7, "ON-TIME FILE: 05:52", size=8.0, weight="bold", fill=INK))
    body.append(text(rcx, 234.0, "Before 06:00 America/New_York", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(line(rin_x, 240.2, rin_x + in_w, 240.2, stroke=GRAY_LIGHT, sw=0.85))

    # Center gutter rightward dashed arrow: One / year / later.
    # Outer right stroke edge of left card = lx + card_w + l_sw / 2 = 168.50.
    # Outer left stroke edge of right card = rx - r_sw / 2 = 198.425.
    # refX=9, markerWidth=7 -> tip projects +0.70 pt beyond x2; tail ends 6.30 pt before x2.
    ga_x1 = 170.00  # 1.50 pt clear of left card outer stroke
    ga_x2 = 196.20  # tip at 196.90, 1.525 pt clear of right card outer stroke; bare shaft = 19.90 pt
    assert (ga_x2 - 6.30) - ga_x1 >= 12.0, "gutter arrow bare shaft below 12 pt"
    body.append(text(CX, y_trk - 25.5, "One", size=8.0, weight="bold", fill=INK))
    body.append(text(CX, y_trk - 16.5, "year", size=8.0, weight="bold", fill=INK))
    body.append(text(CX, y_trk - 7.5, "later", size=8.0, weight="bold", fill=INK))
    body.append(line(ga_x1, y_trk, ga_x2, y_trk, stroke=INK, sw=1.20, dash="3.4,2.0", marker="arrow"))

    # Zone 3: Team and service provenance (y = 240.2 .. 296.5).
    prov_y, prov_h = 255.0, 35.8
    body.append(text(lin_x, 250.8, "Team and artifact", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(rect(lin_x, prov_y, in_w, prov_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=2.0, dash="3.6,2.2"))
    body.append(text(lin_x + 6.5, prov_y + 10.4, "Original export team", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(lin_x + 6.5, prov_y + 20.6, "Three operator sentences", size=8.0, fill=INK, anchor="start"))
    body.append(text(lin_x + 6.5, prov_y + 30.8, "Artifact: annotated request", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(lin_x, 296.6, lin_x + in_w, 296.6, stroke=GRAY_LIGHT, sw=0.85))

    body.append(text(rin_x, 250.8, "Team and provenance", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(fill_rect(rin_x, prov_y, in_w, prov_h, SHADE, rx=2.0))
    body.append(left_rounded_rect(rin_x, prov_y, 3.8, prov_h, r=2.0, fill=ACCENT))
    body.append(rect(rin_x, prov_y, in_w, prov_h, fill="none", stroke=INK, sw=0.95, rx=2.0))
    body.append(
        text(rin_x + 8.5, prov_y + 10.4, "Second team: regenerated", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(text(rin_x + 8.5, prov_y + 20.6, "Did not write code (not E-9)", size=8.0, fill=INK, anchor="start"))
    body.append(text(rin_x + 8.5, prov_y + 30.8, "Pilot agreement; read-only", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(rin_x, 296.6, rin_x + in_w, 296.6, stroke=GRAY_LIGHT, sw=0.85))

    # Zone 4: Autonomy scorecard schematic strip (uncounted, zero named cells; y = 296.6 .. 357.0).
    sc_y = 313.2
    body.append(text(lin_x, 307.6, "Autonomy scorecard", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(lin_x + in_w, 307.6, "uncounted", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))
    body.extend(scorecard_strip(lin_x, sc_y, in_w, filled_count=1, total=6))
    body.append(text(lcx, 340.5, "Most cells unknown", size=8.0, weight="bold", fill=INK))
    body.append(text(lcx, 350.0, "(schematic; no count or names)", size=8.0, style="italic", fill=GRAY_DARK))

    body.append(text(rin_x, 307.6, "Autonomy scorecard", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(rin_x + in_w, 307.6, "uncounted", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))
    body.extend(scorecard_strip(rin_x, sc_y, in_w, filled_count=4, total=6))
    body.append(text(rcx, 340.5, "Fewer cells unknown", size=8.0, weight="bold", fill=INK))
    body.append(text(rcx, 350.0, "(e.g. tokens, 14-day, stop drill)", size=8.0, style="italic", fill=GRAY_DARK))

    # Outer card frames stroked last for crisp, unclipped rounded corners.
    body.append(rect(lx, card_y, card_w, card_h, fill="none", stroke=INK, sw=l_sw, rx=card_r))
    body.append(rect(rx, card_y, card_w, card_h, fill="none", stroke=ACCENT, sw=r_sw, rx=card_r))

    # 4. Vertical downward transition arrow from Station 21 into next-step strip.
    strip_y, strip_h, strip_sw = 383.0, 37.0, 1.00
    va_y1 = card_y + card_h + r_sw / 2.0 + 1.50  # 359.275
    va_y2 = strip_y - strip_sw / 2.0 - 1.50 - 0.70  # 380.30 (tip at 381.00)
    assert (va_y2 - 6.30) - va_y1 >= 12.0, "vertical arrow bare shaft below 12 pt"
    body.append(line(rcx, va_y1, rcx, va_y2, stroke=INK, sw=1.15, marker="arrow"))
    body.append(text(rcx - 7.5, (va_y1 + va_y2) / 2.0 + 2.8, "Then, in the Lab", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # Bottom full-width next-step band.
    body.append(rect(ML, strip_y, CW, strip_h, fill=SHADE, stroke=INK, sw=strip_sw, rx=2.4))
    body.append(
        text(
            CX,
            strip_y + 11.4,
            "Next step in the Lab (constructed closing move):",
            size=8.0,
            weight="bold",
            fill=INK,
        )
    )
    box_y, box_h = strip_y + 16.0, 16.2
    b1_x, b1_w, b1_sw = 20.0, 88.0, 0.90
    b2_x, b2_w, b2_sw = 134.0, 213.2, 1.15
    ba_y = box_y + box_h / 2.0
    ba_x1 = b1_x + b1_w + b1_sw / 2.0 + 1.55  # 110.00
    ba_x2 = b2_x - b2_sw / 2.0 - 1.55 - 0.70  # 131.175 (tip at 131.875; bare shaft = 14.875 pt)
    assert (ba_x2 - 6.30) - ba_x1 >= 12.0, "bottom strip arrow bare shaft below 12 pt"

    body.append(rect(b1_x, box_y, b1_w, box_h, fill=PAPER, stroke=INK, sw=b1_sw, rx=2.0))
    body.append(text(b1_x + b1_w / 2.0, box_y + 10.8, "Empty repository", size=8.0, weight="bold", fill=INK))
    body.append(line(ba_x1, ba_y, ba_x2, ba_y, stroke=INK, sw=1.15, marker="arrow"))
    body.append(rect(b2_x, box_y, b2_w, box_h, fill=PAPER, stroke=ACCENT, sw=b2_sw, rx=2.0))
    body.append(
        text(
            b2_x + b2_w / 2.0,
            box_y + 10.8,
            "Initial commit: a contract (intent plus a check)",
            size=8.0,
            weight="bold",
            fill=INK,
        )
    )

    # 5. Two-row monochrome-safe inline legend.
    leg1_y = 434.2
    # Row 1: clock symbols (balanced x anchors centered on W = 367.2 pt).
    dx_leg = 10.0
    body.append(circle(26.5 + dx_leg, leg1_y - 2.6, r=3.0, fill=PAPER, stroke=INK, sw=1.00))
    body.append(text(33.0 + dx_leg, leg1_y, "Warning", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(circle(79.5 + dx_leg, leg1_y - 2.6, r=3.0, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(86.0 + dx_leg, leg1_y, "Job green", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(line(136.5 + dx_leg, leg1_y - 7.0, 136.5 + dx_leg, leg1_y + 1.8, stroke=INK, sw=1.10, dash="2.4,1.6"))
    body.append(text(142.0 + dx_leg, leg1_y, "Due 06:00", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(diamond(196.0 + dx_leg, leg1_y - 2.6, r=3.9, fill=INK))
    body.append(text(203.2 + dx_leg, leg1_y, "Late arrival", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(diamond(263.5 + dx_leg, leg1_y - 2.6, r=3.9, fill=ACCENT, stroke=INK, sw=0.88))
    body.append(text(270.7 + dx_leg, leg1_y, "On-time arrival", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Row 2: schematic scorecard tile keys.
    leg2_y = 446.8
    sw_w, sw_h = 12.0, 8.8
    body.extend(
        hatch_rect(
            42.0,
            leg2_y - 7.2,
            sw_w,
            sw_h,
            bg=PAPER,
            hatch_color=GRAY_DARK,
            border=INK,
            step=5.0,
            hatch_sw=0.85,
            border_sw=0.88,
            rx=1.0,
            inset=0.5,
            min_len=1.2,
        )
    )
    body.append(text(58.0, leg2_y, "Unknown scorecard cell (schematic)", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(rect(198.0, leg2_y - 7.2, sw_w, sw_h, fill=SHADE, stroke=INK, sw=0.88, rx=1.0))
    body.append(text(214.0, leg2_y, "Filled cell (illustrative closed metric)", size=8.0, fill=GRAY_DARK, anchor="start"))

    # 6. Footer disclaimer rule and three-line note.
    body.append(line(ML, 455.2, W - MR, 455.2, stroke=GRAY_LIGHT, sw=0.85))
    footer_lines = [
        "All clocks, outcomes, and scorecard strips are constructed Lab illustrations for order W-17:",
        "not a firm record and not an E-9 drill. Station 21 states no calendar year and shows",
        "illustrative closed scorecard cells (tokens, 14-day window, stop drill). See caption.",
    ]
    for i, fl in enumerate(footer_lines):
        body.append(text(ML, 465.5 + i * 9.5, fl, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    raw = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in raw, "em dash found in generated SVG"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "disallowed char in ALT"
    return raw


def main() -> int:
    out_dir = FIGURES / "ch21"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    src_svg.write_text(build_svg(), encoding="utf-8")
    finish(src_svg)

    spec_text = SPEC.format(
        title=TITLE,
        fig_id=FIG_ID,
        slug=SLUG,
        caption=CAPTION,
        alt=ALT,
    )
    assert "\u2014" not in spec_text, "em dash found in spec"
    spec_md.write_text(spec_text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
