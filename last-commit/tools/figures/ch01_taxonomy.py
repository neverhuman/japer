#!/usr/bin/env python3
"""Draw Figure 1-3: Five neighboring practices by action scope and verification owner.

Chapter 1 nested conceptual classification map (Section 1.3.4, paired with Table 1-1)
for The Last Commit, rendered via tools/figures/theme.py at full printed text width
(5.10 in = 367.2 pt):
- Outer enclosing frame (5): AI engineering, the wider field of building applications
  with foundation models (light-tint fill, 1.20 pt dashed dark-gray border, dashed
  white badge, top-right owner pill).
- Open-top, open-right pure-white 2D conceptual plot bounded by solid ink directional
  arrows: horizontal action scope (narrow editor suggestion to full lifecycle) and
  vertical structured verification rigor (no numeric scales or tick marks).
- Dashed internal region guides separating open-loop invocation on the left from
  optional or closed-loop operation on the right, and marking the threshold above
  which gated harness verification applies.
- Four neighboring coding practices placed by action scope and structured verification
  rigor, each stating unit, loop status, and primary verification owner in neutral,
  non-polemical terms with redundant B&W-safe border, badge, fill/hatch, and geometric
  marker encodings:
  1. Autocomplete (lower left): dotted dark-gray border, dotted white badge, hollow
     circle glyph.
  2. Assisted coding (mid left, higher and right of 1): dashed ink border, dashed
     white badge, hollow diamond glyph.
  3. Vibe coding (lower right, wider scope than 2, lower structured verification):
     dash-dot ink border, light-gray dash-dot badge, hollow triangle glyph, and an
     analytically clipped 45-degree diagonal vector-hatched left tab (5.2 pt
     perpendicular spacing, 0.95 pt stroke, zero <pattern> tags).
  4. Agentic engineering (upper right, broadest lifecycle scope, highest rigor):
     heavy double solid border (1.90 pt outer ink frame, white separation channel,
     1.00 pt inner accent frame), inverted dark-accent header banner with white bold
     title, inverted ink badge, and filled square glyph.
- Spine equation callout card in the upper-left open pocket (Agent = model + harness)
  linked horizontally into practice 4 with a clean arrow stopping clear of both
  painted box edges and crossing the dashed guide over a white knockout gap.
- Upward accent arrow from practice 3 to practice 4 with an opaque white knockout
  label illustrating that broader loop reach requires harness constraints, lifecycle
  gates, and a named owner to cross into agentic engineering.
- Full-width bottom boundary bar affirming that agentic engineering never means zero
  human accountability.
- Single-row five-swatch grayscale-safe legend and italic conceptual footer.

Conceptual diagram (Data: none; holds no measured claims). Complies with Amazon KDP
paperback guidelines: pure vector, zero raster <image> elements, opaque white backdrop,
Linux Biolinum O only (>= 8.0 pt), every non-zero stroke >= 0.85 pt, zero Unicode em
dashes in visible text or SVG source, and B&W-redundant encoding.

    python3 tools/figures/ch01_taxonomy.py
"""

from __future__ import annotations

import math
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
    TINT,
    finish,
    line,
    rect,
    svg,
    text,
)

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 478.0  # 6.64 in, strictly <= 545.0 pt KDP single-page limit with caption
MX = 4.0
RIGHT = W - MX  # 363.2 pt
LIVE_W = RIGHT - MX  # 359.2 pt
CENTER_X = W / 2.0  # 183.6 pt

TITLE = "Five neighboring practices by action scope and verification owner"
HEADER_TITLE = "Five neighboring practices by scope and owner"
HEADER_SUBTITLE = "Separating four software practices inside the wider field of AI engineering"
CAPTION = (
    "Figure 1-3. Conceptual taxonomy placing autocomplete, assisted coding, "
    "vibe coding, and agentic engineering relative to action scope, structured "
    "verification, and the wider field of AI engineering."
)

# Strictly zero double quotes, curly braces, ledger IDs, or em dashes.
ALT = (
    "A conceptual two-dimensional classification diagram framed inside a large "
    "light-tinted dashed rectangle labeled 5 AI engineering, the wider enclosing "
    "field of building applications with foundation models, whose owner pill reads "
    "Owner: app engineering team and where loop closure varies by system design. "
    "Inside sits a white plot with no numeric scales, bounded on the left by an "
    "upward arrow labeled Structured verification rigor and on the bottom by a "
    "rightward arrow labeled Action scope from narrow editor suggestion to full "
    "lifecycle, with cues reading Tokens, Proposed diff, Prototype, and Full "
    "lifecycle. A vertical dashed guide separates Open loop: person invokes step "
    "on the left from Optional or closed loop on the right. A horizontal dotted "
    "guide across the middle carries a white knockout label reading Gated harness "
    "checks above. Four distinct bordered cards compare unit, loop status, and "
    "verification owner. At lower left, card 1 Autocomplete has a dotted dark-gray "
    "border, dotted white badge, and hollow circle marker: unit next tokens in "
    "editor, loop open with person stepping, owner person at keyboard. Above and "
    "slightly right of card 1, card 2 Assisted coding has a dashed black border, "
    "dashed white badge, and hollow diamond marker: unit proposed code diff, loop "
    "open with person stepping, owner person reads diff. At lower right, farther "
    "right than card 2 and lower on verification rigor than both cards 2 and 1, "
    "card 3 Vibe coding has a dash-dot black border, a diagonally hatched left tab, "
    "a dash-dot light-gray badge, and a hollow triangle marker: unit exploratory "
    "prototype, loop optional and loosely gated, owner person by informal review. "
    "At upper right, above the gated harness threshold and farthest right on scope, "
    "card 4 Agentic engineering has a heavy double solid border with an outer black "
    "frame, white channel, inner teal frame, an inverted teal header banner with an "
    "inverted black badge and white filled square marker: unit validated outcome, "
    "loop closed inside harness, owner protected checks and a named human owner. "
    "In the upper-left open pocket, a bordered white inset box with a teal left "
    "rail reads Unit directed in practice 4, Agent equals model plus harness, "
    "harness sets context, tools, stop rules, and done checks, connected rightward "
    "by a black arrow into card 4. Between cards 3 and 4, an upward teal arrow "
    "crosses the gate threshold through a white knockout label reading Add harness, "
    "lifecycle gates, and named owner. Beneath the outer field frame, a solid "
    "black-bordered white bar with a teal left rail states Boundary: agentic "
    "engineering never means zero human accountability. A single-row five-swatch "
    "monochrome legend maps 1 Dotted, 2 Dashed, 3 Dash-dot, 4 Double plus bar, and "
    "5 Field tint, followed by an italic note stating this is a conceptual taxonomy "
    "with no numeric scales or measured claims, paired with Table 1-1."
)

SPEC_TEMPLATE = """# Figure 1-3: {title}

- **Figure ID:** fig-01-3 (`figures/ch01/fig-01-3-taxonomy-of-practices.svg`)
- **Title:** {title}
- **Kind:** nested conceptual classification diagram (two-dimensional non-numeric map inside wider field frame; `docs/04-format.md`, Figures)
- **Section:** 1.3 (What Is Agentic Engineering?, after `1.3.4`, paired with Table 1-1)
- **Purpose:** Visually separate autocomplete, assisted coding, vibe coding, agentic engineering, and the wider AI engineering umbrella by action scope, loop closure, and verification owner so adjacent practices do not borrow the wrong name, paired with the `Agent = model + harness` equation card and the human-accountability boundary bar.
- **Data:** none (pure conceptual taxonomy with no numeric scales or measured performance claims; Chapter 1 prose pairs this terminology with lineage and reference traces `M-04`, `M-05`, `X-26`, and `L-68b`).
- **Elements:** Opaque white (`#FFFFFF`) pure-vector canvas measuring `367.2 pt` wide by `478.0 pt` tall (`5.10 in` by `6.64 in`, within the `545.0 pt` Amazon KDP single-page ceiling with caption clearance). Top header band (`y = 4.0` to `36.5 pt`) with bold `10.1 pt` title (`{header_title}`), right-aligned `8.0 pt` light-tint `Conceptual map` pill (`0.85 pt` solid dark-gray border), `8.1 pt` dark-gray subtitle (`{header_subtitle}`), and a full-width `1.10 pt` solid ink bottom rule. Outer container (`5`, `x = 4.0` to `363.2 pt`, `y = 44.0` to `401.0 pt`, `rx = 5.0`, light-tint `#F1F1EE` fill, `1.20 pt` dashed dark-gray border `6.5,3.2`) framing **AI engineering** (`wider enclosing field`), tagged with a dashed white badge `5`, a dashed white right pill reading `Owner: app engineering team`, and a descriptive line noting foundation-model applications whose loop closure varies by system design. Inside sits an opaque white open-top, open-right 2D plot (`x = 24.0` to `354.0 pt`, `y = 95.0` to `368.0 pt`) bounded by `1.25 pt` solid ink directional axes with filled pure-vector triangular arrowheads: upward vertical axis headed horizontally by bold `8.0 pt` `Structured verification rigor` (paired right with italic `No numeric scale`) and rightward horizontal axis labeled beneath with conceptual progression cues `Tokens`, `Proposed diff`, `Prototype`, and `Full lifecycle` above bold `8.2 pt` `Action scope (narrow editor suggestion to full lifecycle)`. Internal `0.85 pt` dashed guides separate `Open loop: person invokes step` (`x < 189.0 pt`) from `Optional or closed loop` (`x > 189.0 pt`) and cross horizontally at `y = 205.5 pt` with a left-centered white knockout label and upward triangle cue reading `Gated harness checks above`. Four practice cards use parallel `Unit / Loop / Owner` descriptors with strictly neutral wording and redundant monochrome encodings: (1) `Autocomplete` (`x = 30.0` to `164.0`, `y = 288.0` to `347.0 pt`, white fill, `1.10 pt` dotted dark-gray border `1.4,2.2`, dotted white `1` badge, hollow circle marker); (2) `Assisted coding` (`x = 48.0` to `182.0`, `y = 219.0` to `278.0 pt`, white fill, `1.10 pt` dashed ink border `5.5,2.8`, dashed white `2` badge, hollow diamond marker); (3) `Vibe coding` (`x = 195.0` to `341.0`, `y = 300.0` to `359.0 pt`, white fill with a `9.5 pt` left tinted tab containing analytically clipped 45-degree diagonal light-gray `#C9C9C6` pure-vector hatching at `5.2 pt` perpendicular spacing and `0.95 pt` stroke, `1.20 pt` dash-dot ink border `7.5,2.2,1.5,2.2`, light-gray dash-dot `3` badge, hollow triangle marker); and (4) `Agentic engineering` (`x = 200.0` to `348.0`, `y = 114.0` to `194.0 pt`, heavy double solid border combining a `1.90 pt` outer ink frame, white separation channel, and `1.00 pt` inner accent `#16697A` frame, flush inverted accent header banner with `0.90 pt` ink underline, white-bordered inverted ink `4` badge, bold white title, white filled square marker, and black-on-white body rows naming validated outcome, closed loop inside harness, and protected checks plus a named human owner). In the open upper-left pocket (`x = 30.0` to `172.0`, `y = 126.0` to `182.0 pt`), a white solid-bordered inset box anchored by a flush `4.0 pt` accent left rail reads `Unit directed in practice 4`, bold `8.7 pt` `Agent = model + harness`, and `Harness sets context, tools, stop rules, and done checks.`, linking horizontally at `y = 154.0 pt` via a `1.15 pt` solid ink arrow across a white knockout gap straight to card 4 (stopping clear of both painted borders; bare visible shaft `18.3 pt`). Centered on `x = 274.0 pt`, an upward `1.30 pt` solid accent arrow rises from card 3 across the horizontal gate line (over a white knockout gap) to card 4 through a white knockout label reading `Add harness, lifecycle gates, and named owner` (bare visible shafts `33.5 pt` below and `36.8 pt` above the halo, crossing the `y = 205.5 pt` horizontal gate over a white knockout gap). Beneath the outer frame sits a full-width rounded white bar (`y = 409.0` to `434.0 pt`, `1.15 pt` solid ink border, flush `4.2 pt` accent left rail) stating `Boundary: agentic engineering never means zero human accountability.` Below an `0.85 pt` light-gray divider sit a single-row five-swatch grayscale-safe legend (`1 Dotted`, `2 Dashed`, `3 Dash-dot`, `4 Double + bar`, `5 Field tint`, with `5.0 pt` perpendicular hatch spacing and `0.85 pt` stroke inside swatch 3) and an italic `8.0 pt` centered footer (`Conceptual taxonomy; no numeric scales or measured claims. Paired with Table 1-1.`). All text is horizontal `Linux Biolinum O` (`8.0` to `10.1 pt`), every non-zero stroke is `0.85` to `1.90 pt`, and zero Unicode em dashes, `<pattern>` fills, transparency attributes, or raster images appear.
- **The one thing to see:** Moving rightward increases what the tool can act on, while agentic engineering is distinguished upward by harness constraints, lifecycle verification, and named human accountability.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch01_taxonomy.py`. Do not redraw or relabel; change the generator.
"""


def rich_text(
    x: float,
    y: float,
    inner_markup: str,
    size: float = 8.0,
    fill: str = INK,
    anchor: str = "start",
    style: str = "normal",
    weight: str = "normal",
) -> str:
    """Emit a Linux Biolinum O <text> element wrapping pre-escaped inner markup."""
    assert size >= MIN_PT, f"text below {MIN_PT} pt: {inner_markup!r}"
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" font-style="{style}" fill="{fill}" '
        f'text-anchor="{anchor}">{inner_markup}</text>'
    )


def kv_line(x: float, y: float, key: str, value: str, size: float = 8.0) -> str:
    """Emit a bold-key, regular-value taxonomy descriptor line."""
    markup = f'<tspan font-weight="bold">{escape(key)}</tspan> {escape(value)}'
    return rich_text(x, y, markup, size=size, fill=INK, anchor="start")


def rounded_left_strip_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Return path data for a rectangle rounded only on its left two corners."""
    rc = min(r, w, h / 2.0)
    x1 = x + w
    y1 = y + h
    return (
        f"M{x1:.2f},{y:.2f} "
        f"L{x + rc:.2f},{y:.2f} "
        f"A{rc:.2f},{rc:.2f} 0 0 0 {x:.2f},{y + rc:.2f} "
        f"L{x:.2f},{y1 - rc:.2f} "
        f"A{rc:.2f},{rc:.2f} 0 0 0 {x + rc:.2f},{y1:.2f} "
        f"L{x1:.2f},{y1:.2f} Z"
    )


def rounded_top_band_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Return path data for a rectangle rounded only on its top two corners."""
    rc = min(r, w / 2.0, h)
    x1 = x + w
    y1 = y + h
    return (
        f"M{x:.2f},{y1:.2f} "
        f"L{x:.2f},{y + rc:.2f} "
        f"A{rc:.2f},{rc:.2f} 0 0 1 {x + rc:.2f},{y:.2f} "
        f"L{x1 - rc:.2f},{y:.2f} "
        f"A{rc:.2f},{rc:.2f} 0 0 1 {x1:.2f},{y + rc:.2f} "
        f"L{x1:.2f},{y1:.2f} Z"
    )


def clipped_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step_perp: float = 5.2,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.95,
    inset: float = 0.6,
    phase: float = 0.0,
) -> list[str]:
    """Emit analytically clipped 45-degree '/' diagonal lines inside a rectangle.

    Uses pure vector line segments with zero <pattern> or <clipPath> dependencies.
    """
    assert step_perp >= 5.0, f"hatch perpendicular step too small: {step_perp}"
    assert sw >= 0.80, f"hatch stroke width too thin: {sw}"
    x0 = x + inset
    y0 = y + inset
    x1 = x + w - inset
    y1 = y + h - inset
    if x1 <= x0 or y1 <= y0:
        return []
    dc = step_perp * math.sqrt(2.0)
    c_min = x0 + y0
    c_max = x1 + y1
    c = c_min + (dc * 0.45) + phase
    out: list[str] = []
    while c < c_max:
        px_a = max(x0, c - y1)
        px_b = min(x1, c - y0)
        if px_b > px_a:
            py_a = c - px_a
            py_b = c - px_b
            seg_len = math.hypot(px_b - px_a, py_b - py_a)
            if seg_len >= 1.2:
                out.append(line(px_a, py_a, px_b, py_b, stroke=stroke, sw=sw))
        c += dc
    return out


def arrow_head(
    tip_x: float,
    tip_y: float,
    direction: str,
    length: float = 6.8,
    half_width: float = 3.1,
    fill: str = INK,
) -> str:
    """Return a pure-vector filled triangular arrowhead pointing up, down, left, or right."""
    if direction == "right":
        p1 = (tip_x - length, tip_y - half_width)
        p2 = (tip_x - length, tip_y + half_width)
    elif direction == "left":
        p1 = (tip_x + length, tip_y - half_width)
        p2 = (tip_x + length, tip_y + half_width)
    elif direction == "up":
        p1 = (tip_x - half_width, tip_y + length)
        p2 = (tip_x + half_width, tip_y + length)
    elif direction == "down":
        p1 = (tip_x - half_width, tip_y - length)
        p2 = (tip_x + half_width, tip_y - length)
    else:
        raise ValueError(f"unsupported arrow direction: {direction}")
    d = f"M{tip_x:.2f},{tip_y:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def number_badge(
    x: float,
    y: float,
    label: str,
    fill: str,
    stroke: str,
    text_fill: str,
    dash: str = "",
    sw: float = 0.90,
    w: float = 13.8,
    h: float = 12.6,
    rx: float = 2.0,
) -> list[str]:
    """Emit a crisp numbered classification badge with a B&W-distinct outline."""
    return [
        rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash),
        text(
            x + w / 2.0,
            y + 9.0,
            label,
            size=8.0,
            weight="bold",
            fill=text_fill,
            anchor="middle",
        ),
    ]


def build_svg() -> str:
    body: list[str] = []

    # 1. Opaque white page backdrop (zero stroke).
    body.append(
        f'<rect x="0.00" y="0.00" width="{W:.2f}" height="{H:.2f}" fill="{PAPER}" stroke="none"/>'
    )

    # 2. Header band.
    body.append(text(MX, 17.6, HEADER_TITLE, size=10.1, weight="bold", fill=INK, anchor="start"))
    pill_w, pill_h = 72.0, 14.4
    pill_x, pill_y = RIGHT - pill_w, 6.8
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=7.2))
    body.append(
        text(
            pill_x + pill_w / 2.0,
            pill_y + 9.8,
            "Conceptual map",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(text(MX, 29.8, HEADER_SUBTITLE, size=8.1, fill=GRAY_DARK, anchor="start"))
    body.append(line(MX, 36.2, RIGHT, 36.2, stroke=INK, sw=1.10))

    # 3. Outer enclosing frame: practice 5 (AI engineering, wider field).
    fx, fy, fw, fh = MX, 43.8, LIVE_W, 357.2  # bottom = 401.0
    body.append(rect(fx, fy, fw, fh, fill=TINT, stroke=GRAY_DARK, sw=1.20, rx=5.0, dash="6.5,3.2"))

    # Outer frame header strip.
    body.extend(
        number_badge(
            fx + 8.0,
            fy + 6.4,
            "5",
            fill=PAPER,
            stroke=GRAY_DARK,
            text_fill=INK,
            dash="3.2,1.8",
            sw=0.90,
        )
    )
    body.append(
        rich_text(
            fx + 26.8,
            fy + 15.6,
            '<tspan font-weight="bold">AI engineering</tspan>'
            f'<tspan fill="{GRAY_DARK}">: wider enclosing field</tspan>',
            size=8.5,
            fill=INK,
            anchor="start",
        )
    )
    own_w, own_h = 124.0, 13.8
    own_x, own_y = fx + fw - own_w - 8.0, fy + 5.8
    body.append(
        rect(own_x, own_y, own_w, own_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=2.5, dash="3.8,2.0")
    )
    body.append(
        rich_text(
            own_x + own_w / 2.0,
            own_y + 9.5,
            '<tspan font-weight="bold">Owner:</tspan> app engineering team',
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            fx + 8.0,
            fy + 29.8,
            "Building applications with foundation models; loop closure varies by system design.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # 4. Two-dimensional conceptual plot area (opaque white, open top & right).
    px0, py0 = 24.0, 95.0
    px1, py1 = 354.0, 368.0
    pw, ph = px1 - px0, py1 - py0  # 330.0 x 273.0 pt
    split_x = 189.0  # midpoint separating open loop vs optional/closed loop
    gate_y = 205.5  # threshold above which gated harness verification applies

    # Horizontal Y-axis title anchored right above upward axis tip.
    body.append(
        text(
            fx + 8.0,
            86.2,
            "Structured verification rigor",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            px1,
            86.2,
            "No numeric scale",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Pure white plot backdrop (no stroke).
    body.append(
        f'<rect x="{px0:.2f}" y="{py0:.2f}" width="{pw:.2f}" height="{ph:.2f}" '
        f'fill="{PAPER}" stroke="none"/>'
    )

    # Subtle internal region guide lines.
    body.append(line(split_x, py0 + 1.0, split_x, py1 - 1.0, stroke=GRAY_LIGHT, sw=0.90, dash="4.0,3.0"))
    body.append(line(px0 + 1.0, gate_y, px1, gate_y, stroke=GRAY_DARK, sw=0.85, dash="2.2,2.8"))

    # Top column zone labels inside the plot.
    left_cx = (px0 + split_x) / 2.0  # 106.5
    right_cx = (split_x + px1) / 2.0  # 271.5
    body.append(
        text(left_cx, py0 + 11.2, "Open loop: person invokes step", size=8.0, fill=GRAY_DARK, anchor="middle")
    )
    body.append(
        text(right_cx, py0 + 11.2, "Optional or closed loop", size=8.0, fill=GRAY_DARK, anchor="middle")
    )

    # White knockout halo on the horizontal gate threshold (left zone), symmetrically padded.
    gk_w, gk_h = 110.0, 13.0
    gk_x, gk_y = left_cx - gk_w / 2.0, gate_y - gk_h / 2.0
    body.append(
        f'<rect x="{gk_x:.2f}" y="{gk_y:.2f}" width="{gk_w:.2f}" height="{gk_h:.2f}" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    # Tiny upward filled vector triangle indicator + label.
    tri_cx, tri_top = gk_x + 7.2, gate_y - 2.7
    body.append(
        f'<path d="M{tri_cx:.2f},{tri_top:.2f} L{tri_cx - 2.9:.2f},{tri_top + 5.1:.2f} '
        f'L{tri_cx + 2.9:.2f},{tri_top + 5.1:.2f} Z" fill="{INK}" stroke="none"/>'
    )
    body.append(
        text(
            gk_x + 13.4,
            gate_y + 2.6,
            "Gated harness checks above",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # 5. Card 4: Agentic engineering (hero card, upper right).
    c4x, c4y, c4w, c4h = 200.0, 114.0, 148.0, 80.0
    c4_outer_sw = 1.90
    c4_inset = 3.6
    ix, iy = c4x + c4_inset, c4y + c4_inset
    iw, ih = c4w - 2.0 * c4_inset, c4h - 2.0 * c4_inset
    hdr_h = 20.6
    # Outer white shell + heavy ink stroke.
    body.append(rect(c4x, c4y, c4w, c4h, fill=PAPER, stroke=INK, sw=c4_outer_sw, rx=4.0))
    # Inner white interior + inverted accent header band.
    body.append(rect(ix, iy, iw, ih, fill=PAPER, stroke="none", rx=1.8))
    body.append(f'<path d="{rounded_top_band_path(ix, iy, iw, hdr_h, 1.8)}" fill="{ACCENT}" stroke="none"/>')
    body.append(line(ix, iy + hdr_h, ix + iw, iy + hdr_h, stroke=INK, sw=0.90))
    # Inner accent border drawn cleanly over band edges.
    body.append(rect(ix, iy, iw, ih, fill="none", stroke=ACCENT, sw=1.00, rx=1.8))
    # Hero badge (inverted ink framed in white), bold white title, white filled square marker.
    body.extend(
        number_badge(
            ix + 5.0,
            iy + 4.0,
            "4",
            fill=INK,
            stroke=PAPER,
            text_fill=PAPER,
            sw=0.85,
            rx=1.8,
        )
    )
    body.append(
        text(ix + 23.2, iy + 13.2, "Agentic engineering", size=8.5, weight="bold", fill=PAPER, anchor="start")
    )
    body.append(
        f'<rect x="{ix + iw - 11.4:.2f}" y="{iy + 7.2:.2f}" width="6.00" height="6.00" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    # Hero card body (high-contrast black on pure white for crisp B&W paperback legibility).
    c4_tx = ix + 6.0
    body.append(kv_line(c4_tx, iy + hdr_h + 11.6, "Unit:", "validated outcome"))
    body.append(kv_line(c4_tx, iy + hdr_h + 22.8, "Loop:", "closed, inside harness"))
    body.append(kv_line(c4_tx, iy + hdr_h + 34.0, "Owner:", "protected checks and"))
    body.append(text(c4_tx + 27.6, iy + hdr_h + 44.2, "named human owner", size=8.0, fill=INK, anchor="start"))

    # 6. Inset callout box: Agent = model + harness (upper-left open pocket).
    eqx, eqy, eqw, eqh = 30.0, 126.0, 142.0, 56.0
    eq_sw = 1.10
    rail_w = 4.2
    body.append(rect(eqx, eqy, eqw, eqh, fill=PAPER, stroke="none", rx=3.0))
    body.append(f'<path d="{rounded_left_strip_path(eqx, eqy, rail_w, eqh, 3.0)}" fill="{ACCENT}" stroke="none"/>')
    body.append(line(eqx + rail_w, eqy + 0.4, eqx + rail_w, eqy + eqh - 0.4, stroke=INK, sw=0.85))
    body.append(rect(eqx, eqy, eqw, eqh, fill="none", stroke=INK, sw=eq_sw, rx=3.0))
    eq_tx = eqx + rail_w + 6.5
    body.append(
        text(eq_tx, eqy + 12.6, "Unit directed in practice 4", size=8.0, style="italic", fill=GRAY_DARK, anchor="start")
    )
    body.append(text(eq_tx, eqy + 25.0, "Agent = model + harness", size=8.7, weight="bold", fill=INK, anchor="start"))
    body.append(line(eq_tx, eqy + 29.8, eqx + eqw - 6.5, eqy + 29.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(eq_tx, eqy + 40.0, "Harness sets context, tools,", size=8.0, fill=INK, anchor="start"))
    body.append(text(eq_tx, eqy + 50.0, "stop rules, and done checks.", size=8.0, fill=INK, anchor="start"))

    # Horizontal connector arrow from equation card right edge to card 4 left edge.
    conn_y = eqy + eqh / 2.0  # 154.0, matching card 4 vertical centerline
    conn_x0 = eqx + eqw + (eq_sw / 2.0) + 0.90  # 173.45 (clear of painted border)
    conn_tip = c4x - (c4_outer_sw / 2.0) - 0.90  # 198.15 (clear of painted outer border)
    conn_head_len = 6.4
    # Knockout white gap where connector crosses the vertical dashed guide.
    body.append(
        f'<rect x="{split_x - 3.4:.2f}" y="{conn_y - 3.6:.2f}" width="6.80" height="7.20" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    body.append(line(conn_x0, conn_y, conn_tip - conn_head_len + 0.4, conn_y, stroke=INK, sw=1.15))
    body.append(arrow_head(conn_tip, conn_y, "right", length=conn_head_len, half_width=3.0, fill=INK))

    # 7. Card 2: Assisted coding (mid left, dashed border, hollow diamond marker).
    c2x, c2y, c2w, c2h = 48.0, 219.0, 134.0, 59.0
    c2_hdr = 18.8
    body.append(rect(c2x, c2y, c2w, c2h, fill=PAPER, stroke=INK, sw=1.10, rx=3.0, dash="5.5,2.8"))
    body.append(line(c2x + 0.8, c2y + c2_hdr, c2x + c2w - 0.8, c2y + c2_hdr, stroke=GRAY_LIGHT, sw=0.85, dash="4.0,2.2"))
    body.extend(
        number_badge(
            c2x + 5.2,
            c2y + 3.1,
            "2",
            fill=PAPER,
            stroke=INK,
            text_fill=INK,
            dash="3.2,1.7",
            sw=0.90,
        )
    )
    body.append(text(c2x + 23.2, c2y + 12.2, "Assisted coding", size=8.4, weight="bold", fill=INK, anchor="start"))
    # Hollow diamond marker.
    dx, dy, dr = c2x + c2w - 9.2, c2y + 9.4, 3.3
    body.append(
        f'<path d="M{dx:.2f},{dy - dr:.2f} L{dx + dr:.2f},{dy:.2f} '
        f'L{dx:.2f},{dy + dr:.2f} L{dx - dr:.2f},{dy:.2f} Z" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="0.95"/>'
    )
    c2_tx = c2x + 6.0
    body.append(kv_line(c2_tx, c2y + c2_hdr + 11.4, "Unit:", "proposed code diff"))
    body.append(kv_line(c2_tx, c2y + c2_hdr + 22.6, "Loop:", "open (person steps)"))
    body.append(kv_line(c2_tx, c2y + c2_hdr + 33.8, "Owner:", "person reads diff"))

    # 8. Card 1: Autocomplete (lower left, dotted border, hollow circle marker).
    c1x, c1y, c1w, c1h = 30.0, 288.0, 134.0, 59.0
    c1_hdr = 18.8
    body.append(rect(c1x, c1y, c1w, c1h, fill=PAPER, stroke=GRAY_DARK, sw=1.10, rx=3.0, dash="1.4,2.2"))
    body.append(line(c1x + 0.8, c1y + c1_hdr, c1x + c1w - 0.8, c1y + c1_hdr, stroke=GRAY_LIGHT, sw=0.85, dash="1.4,2.2"))
    body.extend(
        number_badge(
            c1x + 5.2,
            c1y + 3.1,
            "1",
            fill=PAPER,
            stroke=GRAY_DARK,
            text_fill=INK,
            dash="1.3,1.8",
            sw=0.90,
        )
    )
    body.append(text(c1x + 23.2, c1y + 12.2, "Autocomplete", size=8.4, weight="bold", fill=INK, anchor="start"))
    # Hollow circle marker.
    body.append(
        f'<circle cx="{c1x + c1w - 9.2:.2f}" cy="{c1y + 9.4:.2f}" r="3.10" '
        f'fill="{PAPER}" stroke="{GRAY_DARK}" stroke-width="0.95"/>'
    )
    c1_tx = c1x + 6.0
    body.append(kv_line(c1_tx, c1y + c1_hdr + 11.4, "Unit:", "next tokens in editor"))
    body.append(kv_line(c1_tx, c1y + c1_hdr + 22.6, "Loop:", "open (person steps)"))
    body.append(kv_line(c1_tx, c1y + c1_hdr + 33.8, "Owner:", "person at keyboard"))

    # 9. Card 3: Vibe coding (lower right, dash-dot border + hatched left tab + hollow triangle).
    c3x, c3y, c3w, c3h = 195.0, 300.0, 146.0, 59.0
    c3_sw = 1.20
    c3_tab = 9.6
    c3_hdr = 18.8
    body.append(rect(c3x, c3y, c3w, c3h, fill=PAPER, stroke="none", rx=3.0))
    body.append(f'<path d="{rounded_left_strip_path(c3x, c3y, c3_tab, c3h, 3.0)}" fill="{TINT}" stroke="none"/>')
    body.extend(clipped_diag_hatch(c3x, c3y, c3_tab, c3h, step_perp=5.2, stroke=GRAY_LIGHT, sw=0.95, inset=0.8))
    body.append(line(c3x + c3_tab, c3y + 0.5, c3x + c3_tab, c3y + c3h - 0.5, stroke=INK, sw=0.85))
    body.append(
        line(
            c3x + c3_tab + 0.5,
            c3y + c3_hdr,
            c3x + c3w - 0.8,
            c3y + c3_hdr,
            stroke=GRAY_LIGHT,
            sw=0.85,
            dash="5.0,2.0,1.4,2.0",
        )
    )
    # Outer dash-dot frame drawn on top for flush corners.
    body.append(rect(c3x, c3y, c3w, c3h, fill="none", stroke=INK, sw=c3_sw, rx=3.0, dash="7.5,2.2,1.5,2.2"))
    body.extend(
        number_badge(
            c3x + c3_tab + 5.0,
            c3y + 3.1,
            "3",
            fill=GRAY_LIGHT,
            stroke=INK,
            text_fill=INK,
            dash="3.8,1.4,1.1,1.4",
            sw=0.90,
        )
    )
    body.append(
        text(c3x + c3_tab + 22.8, c3y + 12.2, "Vibe coding", size=8.4, weight="bold", fill=INK, anchor="start")
    )
    # Hollow upward triangle marker.
    tx, ty = c3x + c3w - 9.2, c3y + 6.4
    body.append(
        f'<path d="M{tx:.2f},{ty:.2f} L{tx + 3.4:.2f},{ty + 5.9:.2f} L{tx - 3.4:.2f},{ty + 5.9:.2f} Z" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="0.95"/>'
    )
    c3_tx = c3x + c3_tab + 5.8
    body.append(kv_line(c3_tx, c3y + c3_hdr + 11.4, "Unit:", "exploratory prototype"))
    body.append(kv_line(c3_tx, c3y + c3_hdr + 22.6, "Loop:", "optional, loosely gated"))
    body.append(kv_line(c3_tx, c3y + c3_hdr + 33.8, "Owner:", "person, informal review"))

    # 10. Upward thesis arrow connecting card 3 (Vibe coding) to card 4 (Agentic engineering).
    up_x = c4x + c4w / 2.0  # 274.0 (centered on card 4, inside card 3)
    up_y_start = c3y - (c3_sw / 2.0) - 0.90  # 298.50 (clear of card 3 painted border)
    up_y_tip = c4y + c4h + (c4_outer_sw / 2.0) + 0.90  # 195.85 (clear of card 4 painted border)
    up_head_len = 6.8
    # White knockout where upward arrow crosses the horizontal gate threshold line.
    body.append(
        f'<rect x="{up_x - 3.8:.2f}" y="{gate_y - 3.0:.2f}" width="7.60" height="6.00" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    body.append(line(up_x, up_y_start, up_x, up_y_tip + up_head_len - 0.4, stroke=ACCENT, sw=1.35))
    body.append(arrow_head(up_x, up_y_tip, "up", length=up_head_len, half_width=3.2, fill=ACCENT))
    # Opaque white knockout label mid-shaft (leaves > 33 pt bare visible shaft on both sides).
    halo_w, halo_h = 108.0, 25.6
    halo_x, halo_y = up_x - halo_w / 2.0, 239.4
    body.append(
        f'<rect x="{halo_x:.2f}" y="{halo_y:.2f}" width="{halo_w:.2f}" height="{halo_h:.2f}" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    body.append(text(up_x, halo_y + 10.4, "Add harness, lifecycle", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(up_x, halo_y + 21.0, "gates, and named owner", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # 11. Primary plot axes drawn crisp on top (left upward Y-axis, bottom rightward X-axis).
    axis_sw = 1.25
    y_tip = py0 - 2.0  # 93.0, cleanly below horizontal label baseline 87.2
    x_tip = px1 + 1.0  # 355.0
    body.append(line(px0, py1 + (axis_sw / 2.0), px0, y_tip + 6.4, stroke=INK, sw=axis_sw))
    body.append(arrow_head(px0, y_tip, "up", length=6.8, half_width=3.1, fill=INK))
    body.append(line(px0 - (axis_sw / 2.0), py1, x_tip - 6.4, py1, stroke=INK, sw=axis_sw))
    body.append(arrow_head(x_tip, py1, "right", length=6.8, half_width=3.1, fill=INK))

    # Conceptual horizontal progression cues (zero numeric ticks) + bold X-axis title.
    body.append(text(px0 + 4.0, py1 + 11.6, "Tokens", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(116.0, py1 + 11.6, "Proposed diff", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(254.0, py1 + 11.6, "Prototype", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(px1 - 2.0, py1 + 11.6, "Full lifecycle", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(
        text(
            split_x,
            py1 + 24.4,
            "Action scope (narrow editor suggestion to full lifecycle)",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # 12. Full-width bottom accountability boundary bar.
    bx, by, bw, bh = MX, 409.0, LIVE_W, 25.0
    b_rail = 4.2
    body.append(rect(bx, by, bw, bh, fill=PAPER, stroke="none", rx=3.0))
    body.append(f'<path d="{rounded_left_strip_path(bx, by, b_rail, bh, 3.0)}" fill="{ACCENT}" stroke="none"/>')
    body.append(line(bx + b_rail, by + 0.4, bx + b_rail, by + bh - 0.4, stroke=INK, sw=0.85))
    body.append(rect(bx, by, bw, bh, fill="none", stroke=INK, sw=1.15, rx=3.0))
    body.append(
        rich_text(
            bx + b_rail + (bw - b_rail) / 2.0,
            by + 15.5,
            '<tspan font-weight="bold">Boundary:</tspan> agentic engineering never means zero human accountability.',
            size=8.2,
            fill=INK,
            anchor="middle",
        )
    )

    # 13. Monochrome-safe five-swatch legend + italic conceptual footer.
    body.append(line(MX, 441.6, RIGHT, 441.6, stroke=GRAY_LIGHT, sw=0.85))
    sw_y, sw_w, sw_h = 447.6, 15.0, 9.6
    leg_base = sw_y + 7.6
    leg_xs = [4.5, 71.0, 141.0, 219.0, 306.0]

    # Swatch 1: dotted.
    sx = leg_xs[0]
    body.append(rect(sx, sw_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=1.05, rx=1.2, dash="1.3,1.9"))
    body.append(text(sx + sw_w + 4.0, leg_base, "1 Dotted", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Swatch 2: dashed.
    sx = leg_xs[1]
    body.append(rect(sx, sw_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.05, rx=1.2, dash="4.0,2.0"))
    body.append(text(sx + sw_w + 4.0, leg_base, "2 Dashed", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Swatch 3: dash-dot + vector hatch.
    sx = leg_xs[2]
    body.append(rect(sx, sw_y, sw_w, sw_h, fill=TINT, stroke="none", rx=1.2))
    body.extend(clipped_diag_hatch(sx, sw_y, sw_w, sw_h, step_perp=5.0, stroke=GRAY_LIGHT, sw=0.85, inset=0.6))
    body.append(rect(sx, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=1.05, rx=1.2, dash="5.0,1.6,1.2,1.6"))
    body.append(text(sx + sw_w + 4.0, leg_base, "3 Dash-dot", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Swatch 4: double solid + dark top banner.
    sx = leg_xs[3]
    body.append(rect(sx, sw_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.35, rx=1.2))
    body.append(
        f'<rect x="{sx + 2.0:.2f}" y="{sw_y + 2.0:.2f}" width="{sw_w - 4.0:.2f}" height="2.80" '
        f'fill="{ACCENT}" stroke="none"/>'
    )
    body.append(rect(sx + 2.0, sw_y + 2.0, sw_w - 4.0, sw_h - 4.0, fill="none", stroke=ACCENT, sw=0.85, rx=0.5))
    body.append(text(sx + sw_w + 4.0, leg_base, "4 Double + bar", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Swatch 5: dashed light-tint outer field.
    sx = leg_xs[4]
    body.append(rect(sx, sw_y, sw_w, sw_h, fill=TINT, stroke=GRAY_DARK, sw=1.05, rx=1.2, dash="4.0,2.0"))
    body.append(text(sx + sw_w + 4.0, leg_base, "5 Field tint", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(
        text(
            CENTER_X,
            470.4,
            "Conceptual taxonomy; no numeric scales or measured claims. Paired with Table 1-1.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def write_spec(spec_path: Path) -> None:
    content = SPEC_TEMPLATE.format(
        title=TITLE,
        header_title=HEADER_TITLE,
        header_subtitle=HEADER_SUBTITLE,
        caption=CAPTION,
        alt=ALT,
    )
    spec_path.write_text(content, encoding="utf-8")


def main() -> int:
    out_dir = FIGURES / "ch01"
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = "fig-01-3-taxonomy-of-practices"
    src_svg = out_dir / f"{stem}.src.svg"
    spec_md = out_dir / f"{stem}.spec.md"

    src_svg.write_text(build_svg(), encoding="utf-8")
    finish(src_svg)
    write_spec(spec_md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
