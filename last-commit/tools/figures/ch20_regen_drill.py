#!/usr/bin/env python3
"""Draw Figure 20-5: Staged timeline of a regeneration drill and three verdicts.

Chapter 20 (Section 20.8, The Regeneration Drill, 20.8.3 to 20.8.4) pure-vector
two-swimlane operational protocol timeline built strictly with
tools/figures/theme.py (zero raster images, zero SVG patterns, zero opacity,
zero em dashes, every non-zero stroke >= 0.85 pt, every label >= 8.0 pt in
Linux Biolinum O, every arrow bare visible shaft >= 12.0 pt stopping >= 0.70 pt
clear of box outer stroke edges).

Data policy: operational protocol schematic with no wall-clock durations, no
measured scores, and no drill results. Experiment E-9 has not run and is named
strictly in the spec Data line (never inside visible SVG labels or caption).
The drill is an operational test only, not a legal clean-room protocol.

    python3 tools/figures/ch20_regen_drill.py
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
    MIN_PT,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

# KDP-compliant >= 10% black-ink gray shading (ch20 plan global rule).
SHADE = "#E6E6E3"

FIG_ID = "fig-20-5"
SLUG = "fig-20-5-regeneration-drill-timeline"
TITLE = "Staged timeline of a regeneration drill and three verdicts"
DISPLAY_TITLE = "Staged timeline of a regeneration drill and three verdicts"
DISPLAY_SUBTITLE = (
    "Five sequential phases across an isolated team boundary; sequence only, no durations assumed"
)

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 530.0  # <= 545.0 pt single-page KDP budget with caption

CAPTION = (
    "Figure 20-5. Five-phase protocol timeline for a staged regeneration drill "
    "across an isolated team boundary, ending in one of three verdicts and a "
    "closure list."
)

ALT = (
    "Pure-vector two-swimlane horizontal operational protocol timeline titled "
    "Staged timeline of a regeneration drill and three verdicts, with an inverted "
    "black Protocol schematic pill at the top right and a subtitle noting five "
    "sequential phases across an isolated team boundary with sequence only and no "
    "durations assumed. A top milestone strip links four rounded stadium badges "
    "left to right: Phase 1, Phase 2, Phase 3, and Phase 4. Below it, Lane 1, "
    "labeled Original team and steward on a light gray shaded background, holds "
    "three blocks left to right: a teal-header card P1 Setup, Freeze dossier, "
    "instructing teams to seal artifacts, rights ledger, evaluators, and baseline; "
    "a centered dashed box reading Isolated during drill execution with no "
    "off-record coaching, hints, or edits to the sealed dossier; and a dotted-border "
    "card labeled Gated role, Logged reply, to answer logged questions only with "
    "written record and no live help. A middle horizontal white band framed by "
    "double dashed black isolation walls and diagonally hatched end anchors is "
    "labeled Clarification and help log, every question recorded, no off-record "
    "help. Below the wall, Lane 2, labeled Second team (independent) on a white "
    "background, shows a bold teal orthogonal arrow dropping from P1 across the "
    "isolation band and turning right beside a Sealed dossier label into three "
    "sequential solid-bordered black-header cards linked left to right by solid "
    "black arrows: P2 Base, Baseline rebuild, reproduce unchanged capability first "
    "and verify parity; P3 Shock 1, Requirement shift, one changed contract or "
    "interface scored alone; and P4 Shock 2, Grant withdrawal, mark tainted DAG "
    "branch, strip input, replace or retrain, and re-verify. A small shaded dashed "
    "Start log box tucked below the handoff arrow notes recording prior team "
    "knowledge. One vertical bidirectional dotted black arrow with a white diamond "
    "gate marker passes straight between P4 and the Logged reply card across the "
    "help log, labeled Gated Q and A (logged). From the bottom of P4, a solid black "
    "orthogonal return arrow labeled Rebuild outputs, lineage, receipts, and help "
    "log enter Phase 5 feeds down into a full-width Phase 5 panel titled Verdict "
    "and closure, spanning both lanes plus counsel check. Inside Phase 5, a left "
    "card titled Joint and counsel check lists scoring four modes (reproduce, "
    "rebuild, adapt, improve), auditing the logged questions and retained utility, "
    "and a counsel check of lawful rebuildability. An orthogonal arrow bus branches "
    "into three stacked grayscale-distinct verdict badges: Qualified scope in solid "
    "teal with white text, solid black border, and a circle checkmark; Partial "
    "capability in shaded gray with dashed black border, dark text, and a "
    "half-filled circle; and Blocked framed by dark-gray diagonal hatching around "
    "an inner white bordered plate with a circle X mark. A converging arrow bus "
    "joins all three verdicts into a shaded left-striped card titled Plus closure "
    "list covering missing deps, rights gaps, tacit steps, and retest owners. A "
    "note at the bottom of Phase 5 states one verdict per drill always pairs with "
    "a closure list and a partial or blocked drill is a valid result. Beneath a "
    "four-item inline legend for protocol step, sealed handoff, gated logged "
    "questions, and isolation wall, a footer states this is a protocol schematic "
    "with no drill run for this book, and is an operational test only, not a legal "
    "clean-room protocol."
)

SPEC = """# Figure 20-5: {title}

- **Figure ID:** {fig_id} (`figures/ch20/{slug}.svg`)
- **Title:** {title}
- **Kind:** phased two-swimlane operational protocol timeline (horizontal left-to-right Phases 1 to 4 across an isolated team boundary, feeding a full-width Phase 5 verdict and closure panel; horizontal sentence-case labels throughout)
- **Section:** 20.8 The Regeneration Drill (`20.8.3` to `20.8.4`, `s08-the-regeneration-drill.md`; pairs with Table 20-3 scorecard template)
- **Purpose:** Specify the five-phase, staged regeneration drill, showing the logged clarification boundary that blocks off-record help from the original team, isolating each shock sequentially before combining them, and mapping joint technical plus counsel review to the three possible closing verdicts and mandatory closure list.
- **Data:** none (operational protocol schematic; experiment `E-9` has not run; zero wall-clock durations, costs, scores, or drill results; distinct from the constructed station 20 running-case box)
- **Elements:** Opaque white `{w:.1f} x {h:.1f} pt` (`5.10 x {h_in:.2f} in`) backdrop (`stroke="none"`, `stroke-width="0"`); header carrying bold `10.0 pt` sentence-case title `{display_title}`, right-aligned inverted monochrome `INK` pill `Protocol schematic`, `8.0 pt` gray subtitle `{display_subtitle}`, and a full-width `1.15 pt` solid ink rule. Sequential milestone strip aligning four white stadium pills (`Phase 1` to `Phase 4`, `0.95 pt` solid ink borders) linked left to right by solid ink arrows (bare shafts `32.2` to `34.8 pt`). **Lane 1 (`Original team and steward`, `#E6E6E3` KDP-safe >= 10% gray fill, `1.00 pt` solid ink border, inverted `Lane 1` tag):** `P1: Setup` card (`Freeze dossier`: teal filled header bar, `1.25 pt` teal border, `Seal artifacts, rights ledger, evaluators, and baseline.`), centered dashed standby card (`Isolated during drill execution`: `No off-record coaching, hints, or edits to the sealed dossier.`), and dotted-border `Gated role` card (`Logged reply`: `Answer logged questions only; written record, no live help.`). **Middle isolation band (`Clarification and help log`):** white `30.0 pt` channel framed by twin `1.20 pt` dashed ink walls (`5.2,2.8`) separated by `3.0 pt` gutters from both swimlane borders and anchored at both ends by analytically clipped pure-vector 45-degree diagonal hatch bars (`step = 5.2 pt`, `sw = 0.85 pt`, `GRAY_DARK`), centered horizontal text `Clarification and help log` and `Every question recorded; no off-record help`. **Lane 2 (`Second team (independent)`, `#FFFFFF` fill, `1.00 pt` solid ink border, hollow thick-bordered `Lane 2` tag):** small shaded dashed `Start log` box (`Record team prior knowledge.`) below the `P1` to `P2` handoff, and three sequential white rounded cards (`1.00 pt` solid ink border, inverted black headers) linked by solid black arrows (bare shafts `13.2 pt`, `0.90 pt` clear of box outer stroke edges): `P2: Base` (`Baseline rebuild`: `Reproduce unchanged capability first; verify parity.`), `P3: Shock 1` (`Requirement shift`: `One changed contract or interface; score alone.`), and `P4: Shock 2` (`Grant withdrawal`: `Mark tainted DAG; strip, replace or retrain; re-verify.`). Cross-boundary routing: one bold solid teal orthogonal handoff arrow (`1.35 pt`, white knockout crossings through dashed walls, horizontal bare terminal shaft `49.6 pt`, paired with a teal-bordered `Sealed dossier` white pill) dropping from `P1` into `P2`; one bidirectional dotted black vertical arrow (`1.20 pt`, dash `1.5,2.7`, filled heads both ends, labeled `Gated Q and A (logged)`) joining `P4` to `Logged reply` through a centered white diamond gate inside the help log (upper bare dotted shaft `15.1 pt`, lower bare dotted shaft `25.1 pt`). Full-width inter-tier orthogonal return arrow (`1.20 pt` solid ink, `260.6 pt` horizontal leg carrying unobstructed label `Rebuild outputs, lineage, receipts, and help log enter Phase 5`, terminal vertical bare shaft `14.0 pt`) connecting `P4` bottom to **Phase 5 (`P5 Verdict and closure`, full-width white panel with `1.15 pt` solid ink frame and `#E6E6E3` header reading `Spans both lanes plus counsel check`):** left `Joint and counsel check` box (`Four modes: reproduce, rebuild, adapt, improve; Audit logged help and retained utility; Counsel check: lawful rebuildability`), orthogonal distributor arrow bus (stem `13.5 pt`, branch bare shafts `13.2 pt`), three stacked grayscale-distinct verdict badges: `Qualified scope` (solid `#16697A` teal fill, `1.15 pt` solid ink border, white circle checkmark, inverted white text, `Within tested shocks`), `Partial capability` (`#E6E6E3` gray fill, `1.15 pt` dashed ink border `4.6,2.4`, half-filled circle glyph, `Gaps or logged aid`), and `Blocked` (`1.20 pt` solid ink border framing analytically clipped pure-vector 45-degree `GRAY_DARK` diagonal hatch at `step = 5.2 pt`, `sw = 0.85 pt` with a `16.0 pt` hatched right tab around a `0.85 pt` ink-bordered opaque white inner plate carrying a circle-X glyph, `Tech or rights stop`), orthogonal collector arrow bus (feeder bare shafts `13.5 pt`, exit bare shaft `13.2 pt`), and shaded left-striped `Plus closure list` card (`Missing deps, Rights gaps, Tacit steps, Retest owners`), above an italic line noting one verdict per drill always pairs with a closure list and a partial or blocked drill is a valid result. Four-item inline grayscale-safe legend (`Protocol step`, `Sealed handoff`, `Gated logged Q and A`, `Isolation wall`; all arrow swatches `>= 14.0 pt` bare shaft) and footer `Protocol schematic (no drill run for this book). Operational test only, not a legal clean-room protocol.` All text uses horizontal sentence-case `Linux Biolinum O` (`8.0` to `10.0 pt`), every non-zero stroke is `0.85` to `1.35 pt`, zero em dashes, zero raster tags, and zero transparency attributes.
- **The one thing to see:** Staging the baseline, the requirement shift, and the grant withdrawal behind a logged team boundary isolates which dependency broke and catches silent tribal knowledge.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch20_regen_drill.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Double quote in ALT"
assert "{" not in ALT and "}" not in ALT, "Brace in ALT"
for _field in (TITLE, DISPLAY_TITLE, DISPLAY_SUBTITLE, CAPTION, ALT):
    assert "\u2014" not in _field, f"Em dash found in {_field!r}"

# Track arrow visible bare shaft lengths (pt) and endpoint outer clearances (pt).
ARROW_CHECKS: list[tuple[str, float]] = []
HEAD_LEN = 6.0
HEAD_HALF_W = 2.75
STROKE_TUCK = 0.35


def arrow_head(tx: float, ty: float, dx: float, dy: float, color: str = INK,
               length: float = HEAD_LEN, half_w: float = HEAD_HALF_W) -> str:
    """Emit a pure-vector filled triangular arrowhead pointing along (dx, dy) with tip (tx, ty)."""
    mag = math.hypot(dx, dy)
    ux, uy = dx / mag, dy / mag
    px, py = -uy, ux
    bx, by = tx - ux * length, ty - uy * length
    p1 = f"{tx:.2f},{ty:.2f}"
    p2 = f"{bx + px * half_w:.2f},{by + py * half_w:.2f}"
    p3 = f"{bx - px * half_w:.2f},{by - py * half_w:.2f}"
    return f'<polygon points="{p1} {p2} {p3}" fill="{color}" stroke="none"/>'


def h_arrow(label: str, x1: float, x2: float, y: float, color: str = INK,
            sw: float = 1.10, dash: str = "", head_len: float = HEAD_LEN,
            min_shaft: float = 12.0) -> list[str]:
    """Horizontal arrow from x1 to arrowhead tip x2 at vertical level y."""
    direction = 1.0 if x2 > x1 else -1.0
    bare = abs(x2 - x1) - head_len
    assert bare >= min_shaft, f"{label}: bare horizontal shaft {bare:.2f} pt < {min_shaft} pt"
    ARROW_CHECKS.append((label, bare))
    line_end = x2 - direction * (head_len - STROKE_TUCK)
    seg = line(x1, y, line_end, y, stroke=color, sw=sw, dash=dash)
    head = arrow_head(x2, y, direction, 0.0, color=color, length=head_len)
    return [seg, head]


def v_arrow_bidir_gated(label: str, x: float, y_top_tip: float, y_bot_tip: float,
                        gate_yc: float, gate_r: float, color: str = INK,
                        sw: float = 1.20, dash: str = "1.5,2.7",
                        head_len: float = HEAD_LEN) -> list[str]:
    """Vertical bidirectional dotted arrow split cleanly by a hollow white diamond gate."""
    top_base = y_top_tip + head_len
    bot_base = y_bot_tip - head_len
    upper_bare = (gate_yc - gate_r) - top_base
    lower_bare = bot_base - (gate_yc + gate_r)
    assert upper_bare >= 12.0, f"{label} upper bare shaft {upper_bare:.2f} pt < 12.0 pt"
    assert lower_bare >= 12.0, f"{label} lower bare shaft {lower_bare:.2f} pt < 12.0 pt"
    ARROW_CHECKS.append((f"{label}:upper", upper_bare))
    ARROW_CHECKS.append((f"{label}:lower", lower_bare))
    top_line = line(x, top_base - STROKE_TUCK, x, gate_yc - gate_r, stroke=color, sw=sw, dash=dash)
    bot_line = line(x, gate_yc + gate_r, x, bot_base + STROKE_TUCK, stroke=color, sw=sw, dash=dash)
    h_up = arrow_head(x, y_top_tip, 0.0, -1.0, color=color, length=head_len)
    h_dn = arrow_head(x, y_bot_tip, 0.0, 1.0, color=color, length=head_len)
    pts = (
        f"{x:.2f},{gate_yc - gate_r:.2f} "
        f"{x + gate_r:.2f},{gate_yc:.2f} "
        f"{x:.2f},{gate_yc + gate_r:.2f} "
        f"{x - gate_r:.2f},{gate_yc:.2f}"
    )
    diamond = f'<polygon points="{pts}" fill="{PAPER}" stroke="{INK}" stroke-width="1.05"/>'
    return [top_line, bot_line, h_up, h_dn, diamond]


def clip_diag_hatch(x: float, y: float, w: float, h: float, step: float = 5.2,
                    stroke: str = GRAY_DARK, sw: float = 0.85) -> list[str]:
    """Emit analytically clipped 45-degree (/) vector hatch lines inside (x, y, w, h).

    step is the perpendicular spacing in pt (strictly >= 5.0 pt for KDP print).
    """
    assert step >= 5.0, f"hatch step {step} < 5.0 pt"
    assert sw >= 0.80, f"hatch stroke {sw} < 0.80 pt"
    dc = step * math.sqrt(2.0)
    x0, y0, x1, y1 = x, y, x + w, y + h
    c_min = x0 + y0 + dc * 0.5
    c_max = x1 + y1 - dc * 0.1
    segs: list[str] = []
    c = c_min
    while c <= c_max:
        # Line x + y = c clipped to [x0, x1] x [y0, y1]
        pts: list[tuple[float, float]] = []
        for xv in (x0, x1):
            yv = c - xv
            if y0 - 1e-6 <= yv <= y1 + 1e-6:
                pts.append((xv, max(y0, min(y1, yv))))
        for yv in (y0, y1):
            xv = c - yv
            if x0 - 1e-6 <= xv <= x1 + 1e-6:
                pts.append((max(x0, min(x1, xv)), yv))
        # Deduplicate near corners
        uniq: list[tuple[float, float]] = []
        for pt in pts:
            if not any(math.hypot(pt[0] - q[0], pt[1] - q[1]) < 0.05 for q in uniq):
                uniq.append(pt)
        if len(uniq) == 2 and math.hypot(uniq[0][0] - uniq[1][0], uniq[0][1] - uniq[1][1]) >= 0.8:
            segs.append(line(uniq[0][0], uniq[0][1], uniq[1][0], uniq[1][1], stroke=stroke, sw=sw))
        c += dc
    return segs


def left_band_rect(x: float, y: float, w: float, h: float, rx: float, fill: str) -> str:
    """Return a rectangle rounded only on its top-left and bottom-left corners."""
    r = min(rx, w, h * 0.5)
    d = (
        f"M{x + w:.2f},{y:.2f} "
        f"L{x + r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x:.2f},{y + r:.2f} "
        f"L{x:.2f},{y + h - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x + r:.2f},{y + h:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def top_band_rect(x: float, y: float, w: float, h: float, rx: float, fill: str) -> str:
    """Return a rectangle rounded only on its top-left and top-right corners (no clipPath)."""
    r = min(rx, w * 0.5, h)
    d = (
        f"M{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def draw_phase_card(
    x: float,
    y: float,
    w: float,
    h: float,
    tag: str,
    title_lines: list[str],
    body_lines: list[str],
    header_fill: str = INK,
    header_text_fill: str = PAPER,
    border_color: str = INK,
    border_sw: float = 1.00,
    border_dash: str = "",
    body_leading: float = 9.7,
) -> list[str]:
    """Render a crisp phase card with flush top tag bar, bold title, and centered body."""
    out: list[str] = []
    rx = 2.5
    hdr_h = 14.5
    cx = x + w * 0.5
    # Base card fill (drawn without stroke so flush header strip never overwrites outer ink)
    out.append(
        f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
        f'rx="{rx}" fill="{PAPER}" stroke="none"/>'
    )
    out.append(top_band_rect(x, y, w, hdr_h, rx, header_fill))
    out.append(line(x, y + hdr_h, x + w, y + hdr_h, stroke=border_color, sw=0.85, dash=border_dash))
    # Outer stroke cleanly on top
    out.append(rect(x, y, w, h, fill="none", stroke=border_color, sw=border_sw, rx=rx, dash=border_dash))
    out.append(text(cx, y + 10.1, tag, size=8.0, weight="bold", fill=header_text_fill))

    ty = y + hdr_h + 11.4
    for tl in title_lines:
        out.append(text(cx, ty, tl, size=8.1, weight="bold", fill=INK))
        ty += 9.8
    by = ty + 2.2
    for bl in body_lines:
        out.append(text(cx, by, bl, size=8.0, weight="normal", fill=INK))
        by += body_leading
    assert by - body_leading + 2.0 <= y + h - 3.0, f"Card {tag!r} text too close to bottom"
    return out


def circle_check(cx: float, cy: float, r: float = 5.7) -> list[str]:
    """High-contrast white circle with dark checkmark for the solid accent verdict pill."""
    circ = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="0.90"/>'
    )
    chk = (
        f'<path d="M{cx - 2.65:.2f},{cy + 0.10:.2f} '
        f'L{cx - 0.65:.2f},{cy + 2.15:.2f} '
        f'L{cx + 2.85:.2f},{cy - 2.10:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="1.35" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return [circ, chk]


def circle_half(cx: float, cy: float, r: float = 5.7) -> list[str]:
    """Half-filled circle encoding partial capability in grayscale and digital editions."""
    base = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    left_half = (
        f'<path d="M{cx:.2f},{cy - r:.2f} '
        f'A{r:.2f},{r:.2f} 0 0 0 {cx:.2f},{cy + r:.2f} Z" '
        f'fill="{INK}" stroke="none"/>'
    )
    ring = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="0.95"/>'
    )
    return [base, left_half, ring]


def circle_cross(cx: float, cy: float, r: float = 5.5) -> list[str]:
    """White circle with bold diagonal X encoding blocked outcome."""
    circ = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="1.00"/>'
    )
    d = 2.35
    x1 = line(cx - d, cy - d, cx + d, cy + d, stroke=INK, sw=1.25)
    x2 = line(cx - d, cy + d, cx + d, cy - d, stroke=INK, sw=1.25)
    return [circ, x1, x2]


def build_svg() -> str:
    """Assemble Figure 20-5 pure-vector source SVG."""
    ARROW_CHECKS.clear()
    body: list[str] = []

    # Opaque PAPER backdrop (no border stroke)
    body.append(
        f'<rect x="0.00" y="0.00" width="{W:.2f}" height="{H:.2f}" '
        f'fill="{PAPER}" stroke="none" stroke-width="0"/>'
    )

    x0, x1 = 4.0, W - 4.0
    cw = x1 - x0  # 359.2 pt
    cx_mid = (x0 + x1) * 0.5  # 183.6 pt

    # ------------------------------------------------------------------
    # 1. Header block
    # ------------------------------------------------------------------
    body.append(text(x0, 17.5, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 80.0, 15.2
    badge_x, badge_y = x1 - badge_w, 6.2
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke="none", sw=0, rx=2.5))
    body.append(text(badge_x + badge_w * 0.5, badge_y + 10.5, "Protocol schematic", size=8.0, weight="bold", fill=PAPER))
    body.append(text(x0, 30.0, DISPLAY_SUBTITLE, size=8.0, weight="normal", fill=GRAY_DARK, anchor="start"))
    body.append(line(x0, 36.2, x1, 36.2, stroke=INK, sw=1.15))

    # ------------------------------------------------------------------
    # Column grid for Phases 1 to 4 (22.0 pt inter-column gaps)
    # ------------------------------------------------------------------
    c1_x, c1_w = 10.0, 70.0
    c2_x, c2_w = 102.0, 68.0
    c3_x, c3_w = 192.0, 70.0
    c4_x, c4_w = 284.0, 73.2
    c1_cx = c1_x + c1_w * 0.5  # 45.0
    c2_cx = c2_x + c2_w * 0.5  # 136.0
    c3_cx = c3_x + c3_w * 0.5  # 227.0
    c4_cx = c4_x + c4_w * 0.5  # 320.6

    # ------------------------------------------------------------------
    # 2. Top phase milestone strip (sequence only, no durations)
    # ------------------------------------------------------------------
    pill_y, pill_h, pill_w, pill_sw = 42.6, 16.0, 50.0, 0.95
    pill_cy = pill_y + pill_h * 0.5
    pill_centers = (c1_cx, c2_cx, c3_cx, c4_cx)
    for idx, pcx in enumerate(pill_centers, start=1):
        px = pcx - pill_w * 0.5
        p_fill = ACCENT if idx == 1 else PAPER
        p_txt = PAPER if idx == 1 else INK
        p_stroke = INK
        body.append(rect(px, pill_y, pill_w, pill_h, fill=p_fill, stroke=p_stroke, sw=pill_sw, rx=8.0))
        body.append(text(pcx, pill_y + 10.9, f"Phase {idx}", size=8.0, weight="bold", fill=p_txt))
    clear = 0.90
    for idx in range(3):
        lx = pill_centers[idx] + pill_w * 0.5 + pill_sw * 0.5 + clear
        rx = pill_centers[idx + 1] - pill_w * 0.5 - pill_sw * 0.5 - clear
        body.extend(h_arrow(f"milestone_p{idx + 1}_p{idx + 2}", lx, rx, pill_cy, color=INK, sw=1.00))

    # ------------------------------------------------------------------
    # 3. Lane 1: Original team and steward (shaded >= 10% gray)
    # ------------------------------------------------------------------
    l1_y, l1_h = 65.0, 106.0
    body.append(rect(x0, l1_y, cw, l1_h, fill=SHADE, stroke=INK, sw=1.00))
    # Lane 1 badge and title
    body.append(rect(10.0, l1_y + 4.8, 34.0, 12.6, fill=INK, stroke="none", sw=0, rx=2.0))
    body.append(text(27.0, l1_y + 13.9, "Lane 1", size=8.0, weight="bold", fill=PAPER))
    body.append(text(49.5, l1_y + 14.0, "Original team and steward", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(x1 - 6.0, l1_y + 14.0, "Frozen dossier side", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    l1_card_y, l1_card_h = 87.0, 75.0
    p1_sw = 1.25
    body.extend(
        draw_phase_card(
            c1_x,
            l1_card_y,
            c1_w,
            l1_card_h,
            tag="P1: Setup",
            title_lines=["Freeze dossier"],
            body_lines=["Seal artifacts,", "rights ledger,", "evaluators, and", "baseline."],
            header_fill=ACCENT,
            header_text_fill=PAPER,
            border_color=ACCENT,
            border_sw=p1_sw,
            body_leading=9.7,
        )
    )

    # Standby status panel across Columns 2 and 3
    sb_x, sb_y, sb_w, sb_h = c2_x, 99.0, (c3_x + c3_w) - c2_x, 51.0  # 160.0 x 51.0 pt
    sb_cx = sb_x + sb_w * 0.5
    body.append(rect(sb_x, sb_y, sb_w, sb_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=2.5, dash="4.0,2.6"))
    body.append(text(sb_cx, sb_y + 16.5, "Isolated during drill execution", size=8.0, weight="bold", fill=INK))
    body.append(text(sb_cx, sb_y + 28.2, "No off-record coaching, hints,", size=8.0, weight="normal", fill=GRAY_DARK))
    body.append(text(sb_cx, sb_y + 39.0, "or edits to the sealed dossier.", size=8.0, weight="normal", fill=GRAY_DARK))

    # Logged reply card directly above P4
    reply_sw = 1.00
    body.extend(
        draw_phase_card(
            c4_x,
            l1_card_y,
            c4_w,
            l1_card_h,
            tag="Gated role",
            title_lines=["Logged reply"],
            body_lines=["Answer logged", "questions only;", "written record,", "no live help."],
            header_fill=SHADE,
            header_text_fill=INK,
            border_color=INK,
            border_sw=reply_sw,
            border_dash="1.8,2.4",
            body_leading=9.7,
        )
    )

    # ------------------------------------------------------------------
    # 4. Middle isolation band: Clarification and help log
    # ------------------------------------------------------------------
    wall_y1, wall_y2 = 174.0, 204.0
    wall_h = wall_y2 - wall_y1  # 30.0 pt
    wall_mid = (wall_y1 + wall_y2) * 0.5  # 189.0 pt
    anchor_w = 8.0
    body.append(
        f'<rect x="{x0:.2f}" y="{wall_y1:.2f}" width="{cw:.2f}" height="{wall_h:.2f}" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    # Left and right hatched firewall anchor strips
    for ax in (x0, x1 - anchor_w):
        body.extend(clip_diag_hatch(ax + 0.5, wall_y1 + 0.5, anchor_w - 1.0, wall_h - 1.0, step=5.2, stroke=GRAY_DARK, sw=0.85))
        body.append(line(ax, wall_y1, ax, wall_y2, stroke=INK, sw=0.90))
        body.append(line(ax + anchor_w, wall_y1, ax + anchor_w, wall_y2, stroke=INK, sw=0.90))
    # Twin dashed isolation walls
    body.append(line(x0, wall_y1, x1, wall_y1, stroke=INK, sw=1.20, dash="5.2,2.8"))
    body.append(line(x0, wall_y2, x1, wall_y2, stroke=INK, sw=1.20, dash="5.2,2.8"))
    # Band title placed in the wide unobstructed corridor between x = 45.0 and x = 266.0
    log_cx = 162.0
    body.append(text(log_cx, wall_mid - 2.6, "Clarification and help log", size=8.2, weight="bold", fill=INK))
    body.append(text(log_cx, wall_mid + 8.3, "Every question recorded; no off-record help", size=8.0, weight="normal", fill=GRAY_DARK))

    # ------------------------------------------------------------------
    # 5. Lane 2: Second team (independent) (opaque white)
    # ------------------------------------------------------------------
    l2_y, l2_h, l2_sw = 207.0, 110.0, 1.00
    body.append(rect(x0, l2_y, cw, l2_h, fill=PAPER, stroke=INK, sw=l2_sw))
    # Aligned with P2 left edge so vertical arrows at x = 45.0 and x = 320.6 stay clear
    body.append(rect(c2_x, l2_y + 3.6, 34.0, 12.2, fill=PAPER, stroke=INK, sw=1.00, rx=2.0))
    body.append(text(c2_x + 17.0, l2_y + 12.5, "Lane 2", size=8.0, weight="bold", fill=INK))
    body.append(text(c2_x + 39.5, l2_y + 12.6, "Second team (independent)", size=8.2, weight="bold", fill=INK, anchor="start"))

    l2_card_y, l2_card_h, card_sw = 226.0, 83.0, 1.00
    l2_card_mid = l2_card_y + l2_card_h * 0.5  # 267.5 pt

    # Start-log note tucked cleanly beneath the P1 -> P2 handoff elbow
    sl_x, sl_y, sl_w, sl_h = 10.0, 275.0, 76.0, 34.0
    sl_cx = sl_x + sl_w * 0.5
    body.append(rect(sl_x, sl_y, sl_w, sl_h, fill=SHADE, stroke=GRAY_DARK, sw=0.85, rx=2.0, dash="3.6,2.4"))
    body.append(text(sl_cx, sl_y + 10.8, "Start log", size=8.0, weight="bold", fill=INK))
    body.append(text(sl_cx, sl_y + 20.2, "Record team", size=8.0, weight="normal", fill=INK))
    body.append(text(sl_cx, sl_y + 29.0, "prior knowledge.", size=8.0, weight="normal", fill=INK))

    body.extend(
        draw_phase_card(
            c2_x,
            l2_card_y,
            c2_w,
            l2_card_h,
            tag="P2: Base",
            title_lines=["Baseline", "rebuild"],
            body_lines=["Reproduce", "unchanged", "capability first;", "verify parity."],
            header_fill=INK,
            header_text_fill=PAPER,
            border_color=INK,
            border_sw=card_sw,
            body_leading=9.6,
        )
    )
    body.extend(
        draw_phase_card(
            c3_x,
            l2_card_y,
            c3_w,
            l2_card_h,
            tag="P3: Shock 1",
            title_lines=["Requirement", "shift"],
            body_lines=["One changed", "contract or", "interface;", "score alone."],
            header_fill=INK,
            header_text_fill=PAPER,
            border_color=INK,
            border_sw=card_sw,
            body_leading=9.6,
        )
    )
    body.extend(
        draw_phase_card(
            c4_x,
            l2_card_y,
            c4_w,
            l2_card_h,
            tag="P4: Shock 2",
            title_lines=["Grant", "withdrawal"],
            body_lines=["Mark tainted", "DAG; strip input,", "replace or retrain;", "re-verify."],
            header_fill=INK,
            header_text_fill=PAPER,
            border_color=INK,
            border_sw=card_sw,
            body_leading=9.6,
        )
    )

    # Sequential solid arrows P2 -> P3 and P3 -> P4 (bare shaft = 13.20 pt each)
    body.extend(h_arrow("p2_to_p3", c2_x + c2_w + card_sw * 0.5 + clear, c3_x - card_sw * 0.5 - clear, l2_card_mid, color=INK, sw=1.15))
    body.extend(h_arrow("p3_to_p4", c3_x + c3_w + card_sw * 0.5 + clear, c4_x - card_sw * 0.5 - clear, l2_card_mid, color=INK, sw=1.15))

    # Cross-boundary arrow 1: P1 -> P2 bold solid accent orthogonal handoff
    p1_exit_y = l1_card_y + l1_card_h + p1_sw * 0.5 + clear  # 163.525
    handoff_y = 260.0  # 15.0 pt clear above Start log card (y = 275.0)
    p2_tip_x = c2_x - card_sw * 0.5 - clear  # 100.60
    handoff_h_bare = (p2_tip_x - c1_cx) - HEAD_LEN  # 49.60 pt
    handoff_v_len = handoff_y - p1_exit_y  # 96.48 pt
    assert handoff_h_bare >= 12.0 and handoff_v_len >= 12.0
    ARROW_CHECKS.append(("p1_to_p2:vert", handoff_v_len))
    ARROW_CHECKS.append(("p1_to_p2:horiz", handoff_h_bare))
    # Tight knockout sleeves centered exactly on horizontal boundary strokes (preserving Lane 1 tint)
    for ky in (l1_y + l1_h, wall_y1, wall_y2, l2_y):
        body.append(
            f'<rect x="{c1_cx - 2.3:.2f}" y="{ky - 0.80:.2f}" width="4.60" height="1.60" '
            f'fill="{PAPER}" stroke="none"/>'
        )
    body.append(
        path(
            f"M{c1_cx:.2f},{p1_exit_y:.2f} L{c1_cx:.2f},{handoff_y:.2f} L{p2_tip_x - HEAD_LEN + STROKE_TUCK:.2f},{handoff_y:.2f}",
            stroke=ACCENT,
            sw=1.35,
        )
    )
    body.append(arrow_head(p2_tip_x, handoff_y, 1.0, 0.0, color=ACCENT))
    # Framed Sealed dossier callout pill neatly above the horizontal elbow (clear of both lines)
    sd_x, sd_y, sd_w, sd_h = 51.0, 229.0, 44.0, 23.0
    body.append(rect(sd_x, sd_y, sd_w, sd_h, fill=PAPER, stroke=ACCENT, sw=0.85, rx=2.5))
    body.append(text(sd_x + sd_w * 0.5, sd_y + 10.0, "Sealed", size=8.0, weight="bold", fill=ACCENT))
    body.append(text(sd_x + sd_w * 0.5, sd_y + 19.2, "dossier", size=8.0, weight="bold", fill=ACCENT))

    # Cross-boundary arrow 2: ONE gated bidirectional dotted arrow (P4 <-> Logged reply)
    reply_tip_y = l1_card_y + l1_card_h + reply_sw * 0.5 + clear  # 163.40
    p4_tip_y = l2_card_y - card_sw * 0.5 - clear  # 224.60
    gate_r = 4.6
    for ky in (l1_y + l1_h, wall_y1, wall_y2, l2_y):
        body.append(
            f'<rect x="{c4_cx - 2.2:.2f}" y="{ky - 0.80:.2f}" width="4.40" height="1.60" '
            f'fill="{PAPER}" stroke="none"/>'
        )
    body.extend(v_arrow_bidir_gated("p4_gated_qa", c4_cx, reply_tip_y, p4_tip_y, wall_mid, gate_r, color=INK, sw=1.20))
    # Clear horizontal label right-aligned beside the diamond gate inside the middle help-log band
    qa_rx = c4_cx - gate_r - 4.0  # 312.0 pt
    body.append(text(qa_rx, wall_mid - 2.3, "Gated Q and A", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.append(text(qa_rx, wall_mid + 7.5, "(logged)", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # ------------------------------------------------------------------
    # 6. Inter-tier orthogonal return arrow (P4 -> Phase 5)
    # ------------------------------------------------------------------
    p5_y, p5_h, p5_sw = 358.0, 137.0, 1.15
    jr_x, jr_w = 10.0, 100.0
    jr_cx = jr_x + jr_w * 0.5  # 60.0 pt
    ret_start_y = l2_card_y + l2_card_h + card_sw * 0.5 + clear  # 310.40
    bus_y = 336.5
    p5_tip_y = p5_y - p5_sw * 0.5 - clear  # 356.525
    ret_drop1 = bus_y - ret_start_y  # 26.10 pt
    ret_horiz = c4_cx - jr_cx  # 260.60 pt
    ret_drop2_bare = (p5_tip_y - bus_y) - HEAD_LEN  # 14.025 pt
    assert ret_drop1 >= 12.0 and ret_horiz >= 12.0 and ret_drop2_bare >= 12.0
    ARROW_CHECKS.append(("p4_to_p5:drop1", ret_drop1))
    ARROW_CHECKS.append(("p4_to_p5:horiz", ret_horiz))
    ARROW_CHECKS.append(("p4_to_p5:drop2", ret_drop2_bare))
    # Clean PAPER sleeve crossing Lane 2 bottom border
    body.append(
        f'<rect x="{c4_cx - 2.3:.2f}" y="{l2_y + l2_h - 0.80:.2f}" width="4.60" height="1.60" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    body.append(
        path(
            f"M{c4_cx:.2f},{ret_start_y:.2f} L{c4_cx:.2f},{bus_y:.2f} "
            f"L{jr_cx:.2f},{bus_y:.2f} L{jr_cx:.2f},{p5_tip_y - HEAD_LEN + STROKE_TUCK:.2f}",
            stroke=INK,
            sw=1.20,
        )
    )
    body.append(arrow_head(jr_cx, p5_tip_y, 0.0, 1.0, color=INK))
    body.append(
        text(
            (jr_cx + c4_cx) * 0.5,
            329.8,
            "Rebuild outputs, lineage, receipts, and help log enter Phase 5",
            size=8.0,
            weight="normal",
            fill=INK,
        )
    )

    # ------------------------------------------------------------------
    # 7. Phase 5: Verdict and closure (full width, spans both lanes)
    # ------------------------------------------------------------------
    p5_hdr_h = 19.0
    body.append(
        f'<rect x="{x0:.2f}" y="{p5_y:.2f}" width="{cw:.2f}" height="{p5_h:.2f}" '
        f'rx="2.5" fill="{PAPER}" stroke="none"/>'
    )
    body.append(top_band_rect(x0, p5_y, cw, p5_hdr_h, 2.5, SHADE))
    body.append(line(x0, p5_y + p5_hdr_h, x1, p5_y + p5_hdr_h, stroke=INK, sw=0.95))
    body.append(rect(x0, p5_y, cw, p5_h, fill="none", stroke=INK, sw=p5_sw, rx=2.5))
    body.append(rect(10.0, p5_y + 3.2, 22.0, 12.6, fill=INK, stroke="none", sw=0, rx=2.0))
    body.append(text(21.0, p5_y + 12.3, "P5", size=8.0, weight="bold", fill=PAPER))
    body.append(text(37.2, p5_y + 12.5, "Verdict and closure", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(x1 - 6.0, p5_y + 12.4, "Spans both lanes plus counsel check", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    z_top, z_h = 385.0, 93.0
    z_mid = z_top + z_h * 0.5  # 431.5 pt

    # 7a. Left box: Joint review and counsel check
    jr_sw = 1.00
    body.append(
        f'<rect x="{jr_x:.2f}" y="{z_top:.2f}" width="{jr_w:.2f}" height="{z_h:.2f}" '
        f'rx="2.0" fill="{PAPER}" stroke="none"/>'
    )
    body.append(top_band_rect(jr_x, z_top, jr_w, 15.0, 2.0, SHADE))
    body.append(line(jr_x, z_top + 15.0, jr_x + jr_w, z_top + 15.0, stroke=INK, sw=0.85))
    body.append(rect(jr_x, z_top, jr_w, z_h, fill="none", stroke=INK, sw=jr_sw, rx=2.0))
    body.append(text(jr_cx, z_top + 10.5, "Joint and counsel check", size=8.0, weight="bold", fill=INK))
    jr_items = [
        ("Four scored modes:", True, 410.0),
        ("reproduce, rebuild,", False, 419.3),
        ("adapt, improve", False, 428.5),
        ("Audit help log and", True, 440.8),
        ("retained utility", False, 450.0),
        ("Counsel verifies:", True, 462.3),
        ("lawful rebuildability", False, 471.5),
    ]
    for s_item, is_bold, iy in jr_items:
        body.append(
            text(
                jr_x + 6.0,
                iy,
                s_item,
                size=8.0,
                weight="bold" if is_bold else "normal",
                fill=INK,
                anchor="start",
            )
        )

    # 7b. Middle column: Three stacked grayscale-distinct verdict badges
    vp_x, vp_w = 146.0, 107.2
    vp_h, vp_gap = 27.0, 6.0
    vp_ys = (z_top, z_top + vp_h + vp_gap, z_top + 2.0 * (vp_h + vp_gap))  # 385, 418, 451
    vp_mids = tuple(vy + vp_h * 0.5 for vy in vp_ys)  # 398.5, 431.5, 464.5
    icon_x = vp_x + 12.2
    lbl_x = vp_x + 22.0

    # Verdict 1: Qualified scope (solid accent + solid black border + circle checkmark + inverted white text)
    v1_y, v1_sw = vp_ys[0], 1.15
    body.append(rect(vp_x, v1_y, vp_w, vp_h, fill=ACCENT, stroke=INK, sw=v1_sw, rx=4.5))
    body.extend(circle_check(icon_x, vp_mids[0]))
    body.append(text(lbl_x, v1_y + 11.4, "Qualified scope", size=8.2, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(lbl_x, v1_y + 21.3, "Within tested shocks", size=8.0, weight="normal", fill=PAPER, anchor="start"))

    # Verdict 2: Partial capability (shaded >= 10% gray + dashed black border + half-filled circle)
    v2_y, v2_sw = vp_ys[1], 1.15
    body.append(rect(vp_x, v2_y, vp_w, vp_h, fill=SHADE, stroke=INK, sw=v2_sw, rx=4.5, dash="4.6,2.4"))
    body.extend(circle_half(icon_x, vp_mids[1]))
    body.append(text(lbl_x, v2_y + 11.4, "Partial capability", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(lbl_x, v2_y + 21.3, "Gaps or logged aid", size=8.0, weight="normal", fill=INK, anchor="start"))

    # Verdict 3: Blocked (full pure-vector 45-deg dark-gray diagonal hatch + double solid ink frame + white plate)
    v3_y, v3_sw = vp_ys[2], 1.20
    body.append(
        f'<rect x="{vp_x:.2f}" y="{v3_y:.2f}" width="{vp_w:.2f}" height="{vp_h:.2f}" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    body.extend(
        clip_diag_hatch(
            vp_x + 0.6,
            v3_y + 0.6,
            vp_w - 1.2,
            vp_h - 1.2,
            step=5.2,
            stroke=GRAY_DARK,
            sw=0.85,
        )
    )
    # Crisp bordered inner knockout plate leaving a 14.5 pt bold hatched right danger band and hatched top/bot rim
    kp_x, kp_y, kp_w, kp_h = vp_x + 3.4, v3_y + 2.4, vp_w - 17.8, vp_h - 4.8
    body.append(rect(kp_x, kp_y, kp_w, kp_h, fill=PAPER, stroke=INK, sw=0.85, rx=1.2))
    body.append(rect(vp_x, v3_y, vp_w, vp_h, fill="none", stroke=INK, sw=v3_sw, rx=0))
    body.extend(circle_cross(icon_x, vp_mids[2], r=5.3))
    body.append(text(lbl_x, v3_y + 11.3, "Blocked", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(lbl_x, v3_y + 20.9, "Tech or rights stop", size=8.0, weight="normal", fill=INK, anchor="start"))

    # Left branching distributor bus (every horizontal segment bare shaft >= 13.0 pt)
    bus_l_start = jr_x + jr_w + jr_sw * 0.5 + clear  # 111.40
    bus_l_spine = 124.90
    stem_l_len = bus_l_spine - bus_l_start  # 13.50 pt
    assert stem_l_len >= 12.0
    ARROW_CHECKS.append(("p5_dist_stem", stem_l_len))
    body.append(line(bus_l_start, z_mid, bus_l_spine, z_mid, stroke=INK, sw=1.10))
    body.append(line(bus_l_spine, vp_mids[0], bus_l_spine, vp_mids[2], stroke=INK, sw=1.10))
    vp_sws = (v1_sw, v2_sw, v3_sw)
    for idx, (vy_mid, vsw) in enumerate(zip(vp_mids, vp_sws), start=1):
        tip_x = vp_x - vsw * 0.5 - clear
        body.extend(h_arrow(f"p5_branch_{idx}", bus_l_spine, tip_x, vy_mid, color=INK, sw=1.10))

    # 7c. Right box: Plus closure list
    cl_x, cl_w, cl_sw = 289.2, 68.0, 1.05
    stripe_w = 3.2
    cl_cx = cl_x + stripe_w + (cl_w - stripe_w) * 0.5
    body.append(
        f'<rect x="{cl_x:.2f}" y="{z_top:.2f}" width="{cl_w:.2f}" height="{z_h:.2f}" '
        f'rx="2.0" fill="{SHADE}" stroke="none"/>'
    )
    body.append(left_band_rect(cl_x, z_top, stripe_w, z_h, 2.0, INK))
    body.append(rect(cl_x, z_top, cl_w, z_h, fill="none", stroke=INK, sw=cl_sw, rx=2.0))
    body.append(text(cl_cx, z_top + 13.5, "Plus closure", size=8.1, weight="bold", fill=INK))
    body.append(text(cl_cx, z_top + 23.2, "list", size=8.1, weight="bold", fill=INK))
    body.append(line(cl_x + stripe_w + 4.5, z_top + 28.5, cl_x + cl_w - 4.5, z_top + 28.5, stroke=INK, sw=0.85))
    cl_lines = [
        "Missing deps",
        "Rights gaps",
        "Tacit steps",
        "Retest owners",
    ]
    cly = z_top + 42.2
    for cl_item in cl_lines:
        body.append(text(cl_cx, cly, cl_item, size=8.0, weight="normal", fill=INK))
        cly += 11.4

    # Right converging collector bus (every feeder and exit bare shaft >= 13.0 pt)
    bus_r_spine = 268.60
    for idx, (vy_mid, vsw) in enumerate(zip(vp_mids, vp_sws), start=1):
        f_start = vp_x + vp_w + vsw * 0.5 + clear
        f_len = bus_r_spine - f_start  # >= 13.90 pt
        assert f_len >= 12.0, f"p5_feed_{idx} bare length {f_len:.2f} < 12.0"
        ARROW_CHECKS.append((f"p5_feed_{idx}", f_len))
        body.append(line(f_start, vy_mid, bus_r_spine, vy_mid, stroke=INK, sw=1.10))
    body.append(line(bus_r_spine, vp_mids[0], bus_r_spine, vp_mids[2], stroke=INK, sw=1.10))
    cl_tip_x = cl_x - cl_sw * 0.5 - clear  # 287.775
    body.extend(h_arrow("p5_to_closure", bus_r_spine, cl_tip_x, z_mid, color=INK, sw=1.15))

    # Bottom note inside Phase 5
    body.append(
        text(
            cx_mid,
            489.2,
            "One verdict per drill, paired with a closure list; a partial or blocked drill is a valid result.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
        )
    )

    # ------------------------------------------------------------------
    # 8. Compact inline legend + footer
    # ------------------------------------------------------------------
    leg_y = 508.2
    sw_len = 20.0
    # Item 1: Protocol step
    lx1 = 14.0
    body.extend(h_arrow("legend_step", lx1, lx1 + sw_len, leg_y, color=INK, sw=1.15, head_len=5.5))
    body.append(text(lx1 + sw_len + 4.0, leg_y + 2.7, "Protocol step", size=8.0, fill=INK, anchor="start"))
    # Item 2: Sealed handoff
    lx2 = 94.0
    body.extend(h_arrow("legend_handoff", lx2, lx2 + sw_len, leg_y, color=ACCENT, sw=1.35, head_len=5.5))
    body.append(text(lx2 + sw_len + 4.0, leg_y + 2.7, "Sealed handoff", size=8.0, fill=INK, anchor="start"))
    # Item 3: Gated logged Q and A
    lx3 = 180.0
    body.extend(h_arrow("legend_qa", lx3, lx3 + sw_len, leg_y, color=INK, sw=1.20, dash="1.5,2.7", head_len=5.5))
    body.append(text(lx3 + sw_len + 4.0, leg_y + 2.7, "Gated logged Q and A", size=8.0, fill=INK, anchor="start"))
    # Item 4: Isolation wall
    lx4 = 289.0
    body.append(line(lx4, leg_y - 2.0, lx4 + 17.5, leg_y - 2.0, stroke=INK, sw=1.15, dash="4.6,2.4"))
    body.append(line(lx4, leg_y + 2.0, lx4 + 17.5, leg_y + 2.0, stroke=INK, sw=1.15, dash="4.6,2.4"))
    body.append(text(lx4 + 21.5, leg_y + 2.7, "Isolation wall", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            cx_mid,
            522.4,
            "Protocol schematic (no drill run for this book). Operational test only, not a legal clean-room protocol.",
            size=8.0,
            weight="normal",
            fill=GRAY_DARK,
        )
    )

    doc = svg(W, H, body, TITLE, ALT)
    _self_check_src(doc)
    return doc


def _self_check_src(doc: str) -> None:
    """Assert typography, stroke-width, raster, opacity, and em-dash invariants on .src.svg."""
    assert "\u2014" not in doc, "Unicode em dash detected in SVG source"
    assert "<image" not in doc.lower(), "Raster <image> tag detected"
    assert "<pattern" not in doc.lower(), "SVG <pattern> tag detected"
    assert "opacity" not in doc.lower(), "Opacity attribute detected"
    fonts = re.findall(r'font-size="([0-9.]+)"', doc)
    assert fonts and min(float(f) for f in fonts) >= MIN_PT, f"Font below {MIN_PT} pt"
    strokes = [float(s) for s in re.findall(r'stroke-width="([0-9.]+)"', doc) if float(s) > 0]
    assert strokes and min(strokes) >= 0.80, f"Non-zero stroke below 0.80 pt: {min(strokes)}"
    assert ARROW_CHECKS and min(v for _, v in ARROW_CHECKS) >= 12.0, "Arrow bare shaft below 12.0 pt"
    for f_fam in re.findall(r'font-family="([^"]+)"', doc):
        assert f_fam == "Linux Biolinum O", f"Unexpected font-family: {f_fam!r}"
    # Guard against unintended unescaped title/desc contamination
    assert f"<title>{escape(TITLE)}</title>" in doc


def main() -> int:
    out_dir = FIGURES / "ch20"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    src_svg.write_text(build_svg(), encoding="utf-8")
    finish(src_svg)

    spec_text = SPEC.format(
        fig_id=FIG_ID,
        slug=SLUG,
        title=TITLE,
        display_title=DISPLAY_TITLE,
        display_subtitle=DISPLAY_SUBTITLE,
        w=W,
        h=H,
        h_in=H / PT_PER_IN,
        caption=CAPTION,
        alt=ALT,
    )
    spec_md.write_text(spec_text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
