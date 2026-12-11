#!/usr/bin/env python3
"""Draw Figure 11-4: Merge witness flow with posture score, hard cap, and closed decision set.

Chapter 11 (Section 11.5, cross-referenced from The Lab box and Section 11.13.4):
pure-vector, Amazon KDP monochrome-safe three-column decision-flow block diagram
built on tools/figures/theme.py. Uses an illustrative static score (88 / 100,
floor 85) with no measured run, zero filesystem paths, zero account handles,
zero project code names, and zero vendor or model names.

Layout at the 5.10 in (367.2 pt) printed text block (height 416.0 pt):
  - Title header, single-line subtitle, and quiet horizontal divider rule.
  - Three top- and bottom-aligned columns (y = 63.0 to 333.0 pt) separated by
    wide gutters (28.0 pt and 29.0 pt) so every visible arrow shaft clears
    12.0 pt and stops at least 1.1 pt clear of adjacent outer box ink edges:
      * Column 1 (x = 2.5 to 101.0 pt, w = 98.5 pt), "Pinned receipts":
        three stacked receipt cards with redundant shape/status icons:
          1. Static audit: checkmark-in-circle, 88 / 100, pass chip,
             zero-baseline 0-to-100 posture bar with floor-85 notch,
             "floor 85 (illustrative)", "static scan, no run".
          2. Visible suite: checkmark-in-circle, Result: pass chip,
             "worker-visible tests".
          3. Protected oracle: diagonally hatched tinted rim framed by a bold
             1.65 pt ink border around an opaque white inset card, filled black
             octagon-with-cross icon, inverted black fail chip,
             "held-out check", "required by gate".
      * Gutter 1 (x = 101.0 to 129.0 pt):
          - Straight horizontal round-dotted dark-gray arrow labeled "score"
            from Static audit into Posture summary.
          - Thin solid dark-gray collector joining Static audit ("floor") and
            Visible suite (junction dot) with a PAPER knockout halo reading
            "2 pass" over its vertical spine, entering Hard-cap & rule check.
          - Bold solid ink arrow labeled "fail" firing straight from Protected
            oracle into Hard-cap & rule check.
      * Column 2 (x = 129.0 to 239.0 pt, w = 110.0 pt), "Witness evaluator":
        framed container headed by tinted strip "actor: gate host", split into
        two isolated horizontal sub-tracks separated by a quiet dashed divider:
          - Top sub-track: dashed tinted "Posture summary" box (Score: 88 / 100,
            above floor 85), a vertical round-dotted dark-gray arrow crossing a
            PAPER knockout halo ("context only, / cannot override") and halting
            at a heavy flat dead-end stop bar above a dotted rounded badge
            carrying a barred-circle icon and "Not a merge decision".
          - Bottom sub-track: bold solid ink-framed "Hard-cap & rule check" card
            with an inverted black header bar, "Inputs: 2 pass, 1 fail", an
            inset gate bar rimmed on the left by a heavy ink rail ("Any required
            fail / blocks (no averaging)"), and a diamond-marked verdict line
            ("Hard cap fires").
      * Gutter 2 (x = 239.0 to 268.0 pt):
          - Open white space beside the top Posture summary sub-track (no route
            into the decision set).
          - Bold solid accent stepped orthogonal arrow from the gate bar center
            up to the selected "block" pill, crossing a PAPER knockout halo
            reading "hard / cap" centered on its long vertical riser.
      * Column 3 (x = 268.0 to 364.7 pt, w = 96.7 pt), "Closed decision set":
          - Rounded tinted container ("5 exact values") listing the exact
            five-value decision set as stacked code-like pills styled in Linux
            Biolinum O (with mutually exclusive radio markers): pass, review,
            block (selected: solid accent fill, bold ink outer border, inset
            white inner frame, filled white dot, bold white "block" and
            "[chosen]"), ratchet_fail, and release_fail.
          - Outside container bottom: detached dashed white box crossed corner
            to corner by a diagonal X behind a tight PAPER knockout halo reading
            "No soft yes" and "e.g. pass with follow-up".
  - Full-width bottom binding bar (y = 345.0 to 371.0 pt) with a closed padlock
    icon: "Bound to exact target head revision + witness issuer identity".
  - Thin rule, single-row four-item B&W-safe legend, and quiet italic footer.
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 416.0  # comfortably <= 545.0 pt for one 7 x 10 in page with caption

TITLE = "Merge witness flow with posture score, hard cap, and closed decision set"

CAPTION = (
    "Figure 11-4. Merge witness flow routing pinned illustrative receipts "
    "through posture reporting and a hard-cap check into a closed five-value "
    "decision set."
)

ALT = (
    "Three-column decision-flow block diagram titled Merge witness flow with "
    "posture score, hard cap, and closed decision set, anchored above a "
    "full-width bottom binding bar reading Bound to exact target head revision "
    "plus witness issuer identity beside a closed padlock icon. The left "
    "column, headed Pinned receipts, stacks three illustrative receipt cards: "
    "Static audit with a checkmark icon, score 88 of 100, a pass chip, a "
    "zero-to-100 posture bar showing 88 clearing a vertical floor notch at 85, "
    "and notes floor 85 illustrative and static scan no run; Visible suite "
    "with a checkmark icon, a pass chip, and note worker-visible tests; and "
    "Protected oracle framed by a bold black border and a diagonally hatched "
    "tinted rim around an opaque white inset card with a filled black octagon "
    "cross icon, an inverted black fail chip, and notes held-out check and "
    "required by gate. The center column, headed Witness evaluator and labeled "
    "actor gate host, splits horizontally across a dashed divider into two "
    "isolated sub-tracks. The top sub-track receives a dotted horizontal arrow "
    "labeled score from Static audit into a dashed tinted box titled Posture "
    "summary showing Score 88 of 100 and above floor 85; a vertical dotted "
    "arrow leaves downward through a white knockout label reading context only "
    "cannot override and terminates at a heavy horizontal dead-end stop bar "
    "above a dotted badge carrying a barred circle and the text Not a merge "
    "decision, with open blank space separating it from the right column. The "
    "bottom sub-track holds a bold black-framed card with an inverted black "
    "header bar titled Hard-cap and rule check; it receives a thin solid "
    "gray collector arrow combining floor from Static audit and the pass from "
    "Visible suite labeled 2 pass in a white knockout halo, together with a "
    "heavy solid black arrow labeled fail straight from Protected oracle. "
    "Inside Hard-cap and rule check appear Inputs 2 pass 1 fail, an inset gate "
    "bar with a heavy left rail reading Any required fail blocks no averaging, "
    "and a diamond-marked line reading Hard cap fires. A bold solid accent "
    "stepped arrow leaves the gate bar rightward, rises vertically through a "
    "white knockout label reading hard cap, and turns right into the right "
    "column, headed Closed decision set. That column contains a rounded tinted "
    "frame labeled 5 exact values stacking five radio-marked pills styled in "
    "Linux Biolinum O: pass, review, block, ratchet_fail, and release_fail. "
    "Four pills are inactive with hollow circles; block is highlighted with a "
    "solid accent fill, a bold black outer border, an inset white inner frame, "
    "a filled white dot, and bold white text block and chosen in square "
    "brackets. Outside the bottom of the closed container sits a detached "
    "dashed white box crossed corner to corner by a diagonal X behind a white "
    "knockout label reading No soft yes and e.g. pass with follow-up. Below "
    "the binding bar sit a four-item monochrome-safe legend decoding posture "
    "non-binding, passing receipt, required fail, and chosen decision, and an "
    "italic footer noting the illustrative score 88 of 100 with floor 85, no "
    "measured run, and sources in the caption."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden characters"

SPEC = """# Figure 11-4: {title}

- **Figure ID:** fig-11-4
- **Title:** {title}
- **Kind:** decision-flow block diagram (`docs/04-format.md`, Figures)
- **Section:** 11.5 (`11.5.1-11.5.3`; cross-referenced from `The Lab` box and `11.13.4`)
- **Purpose:** Make concrete how a merge witness separates continuous posture scoring from non-compensable hard caps and reduces pinned receipts to a closed five-value decision set with no soft approval.
- **Data:** illustrative (uses illustrative static score `88 / 100` against `floor 85` to stay distinct from any recorded repository posture score; no measured run; pairs `R-JK-03`'s exact five-value closed decision enum with `R-JY-02`'s exact-head gate-host binding context).
- **Elements:** Pure-vector three-column decision-flow diagram on an opaque white (`#FFFFFF`) backdrop at full printed text width (`367.2` pt / `5.10` in) by `416.0` pt height (`5.78` in, fitting comfortably on one `7 x 10` in page with its caption), rendered strictly in `Linux Biolinum O` (`8.0` pt to `10.3` pt; the five decision-token pills are styled as code-like pills in `Linux Biolinum O` to uphold the single-typeface rule), horizontal text only, every non-zero stroke width at least `0.85` pt (strictly clearing KDP's `0.75` pt print floor with margin), zero raster `<image>` nodes, zero transparency, and zero em dashes. A header block (`{title}`, single-line subtitle, and `0.85` pt divider rule) sits above three flush top- and bottom-aligned columns (`y = 63.0` to `333.0` pt) separated by `28.0` pt and `29.0` pt gutters, with explicit opaque white (`#FFFFFF`) knockout halos behind every label crossing a line and knockout frame bridges where arrows cross outer container borders; all visible bare arrow shafts and horizontal legs are at least `12.3` pt and stop at least `1.1` pt clear of box outer ink edges:
  - *Column 1 (`x = 2.5` to `101.0` pt, width `98.5` pt), eyebrow `Pinned receipts` with `1.05` pt solid ink underline:* Three stacked illustrative receipt cards using redundant shape, fill, hatching, and border encodings:
    1. `Static audit` (`y = 63.0` to `149.0` pt): `#FFFFFF` fill, `1.05` pt solid `#5E5E5E` border, checkmark-in-circle glyph, bold `88 / 100` readout paired with a tinted `pass` chip, a zero-baseline `0`-to-`100` horizontal posture bar filled to `88%` in `#16697A` with a crisp notched vertical threshold marker at `85%`, `floor 85 (illustrative)`, and italic `static scan, no run`.
    2. `Visible suite` (`y = 163.0` to `226.0` pt): `#FFFFFF` fill, `1.05` pt solid `#5E5E5E` border, checkmark-in-circle glyph, `Result:` paired with a tinted `pass` chip, and italic `worker-visible tests`.
    3. `Protected oracle` (`y = 240.0` to `333.0` pt): `#F1F1EE` tint fill overlaid with analytically clipped 45-degree `#5E5E5E` diagonal hatching (step `5.2` pt, stroke `0.85` pt) framed by a bold `1.65` pt solid `#1A1A1A` outer border, enclosing an opaque `#FFFFFF` inset card (`0.85` pt ink border) for sharp text legibility, a filled `#1A1A1A` octagon-with-cross glyph, `Result:` paired with an inverted solid `#1A1A1A` `fail` chip, `held-out check`, and italic `required by gate`.
  - *Gutter 1 connectors (`x = 101.0` to `129.0` pt, feeding inner cards at `x = 135.6` pt):*
    - Straight horizontal round-dotted `#5E5E5E` arrow (`1.25` pt) labeled `score` routing `Static audit` into `Posture summary` (`31.2` pt total, `24.9` pt bare shaft ahead of arrowhead).
    - Thin solid `#5E5E5E` collector (`1.00` pt) combining `Static audit` (`floor`, `12.5` pt stub) and `Visible suite` (`12.5` pt stub with solid junction dot) down a `133.5` pt vertical spine through a `#FFFFFF` knockout halo labeled `2 pass`, entering `Hard-cap & rule check` (`18.6` pt terminal leg, `12.3` pt bare shaft ahead of arrowhead).
    - Bold solid `#1A1A1A` arrow (`2.25` pt) labeled `fail` firing straight horizontally from `Protected oracle` into `Hard-cap & rule check` (`30.5` pt total, `23.9` pt bare shaft ahead of arrowhead).
  - *Column 2 (`x = 129.0` to `239.0` pt, width `110.0` pt), eyebrow `Witness evaluator` with `1.05` pt solid ink underline:* Solid `1.00` pt `#5E5E5E` container topped by a `#F1F1EE` header strip (`actor: gate host`), split by a dashed `0.90` pt horizontal divider (`y = 234.8` pt) into two non-mixing sub-tracks:
    - *Top sub-track (non-binding):* Dashed `1.00` pt `#5E5E5E` tinted box `Posture summary` (`Score: 88 / 100`, `above floor 85`), followed by a vertical round-dotted `#5E5E5E` arrow (`1.25` pt) passing through an opaque `#FFFFFF` knockout halo reading `context only,` / `cannot override` (`15.5` pt bare dotted shaft visible above halo, `16.4` pt bare dotted shaft visible below halo ahead of arrowhead) and terminating at a heavy horizontal `1.90` pt `#1A1A1A` dead-end stop bar above a round-dotted `#5E5E5E` white rounded badge carrying a native-vector barred-circle icon and bold `Not a merge decision`.
    - *Bottom sub-track (binding):* Bold `1.35` pt solid `#1A1A1A` card with an inverted `#1A1A1A` header bar (`Hard-cap & rule check`), summary line `Inputs: 2 pass, 1 fail`, inset tinted gate bar (`0.95` pt ink border with a `3.5` pt solid `#1A1A1A` left rail) reading `Any required fail` / `blocks (no averaging)`, and a diamond-marked verdict line reading `Hard cap fires`.
  - *Gutter 2 connector (`x = 239.0` to `268.0` pt, routing `x = 234.3` to `272.4` pt):* Open blank space beside `Posture summary` reinforces that posture has no transition into the decision set. A bold `2.25` pt solid `#16697A` orthogonal stepped arrow leaves the vertical midpoint of the gate bar (`19.2` pt lower horizontal leg), rises `120.1` pt vertically along the gutter centerline (`x = 253.5` pt) through an opaque `#FFFFFF` knockout halo reading `hard` / `cap` (`49.4` pt bare riser above halo, `49.5` pt below), and turns horizontally into the `block` pill (`18.9` pt upper leg, `12.3` pt bare shaft ahead of arrowhead).
  - *Column 3 (`x = 268.0` to `364.7` pt, width `96.7` pt), eyebrow `Closed decision set` with `1.35` pt accent underline carrying a centered ink-rimmed accent diamond:*
    - *Closed container (`y = 63.0` to `265.0` pt):* `#F1F1EE` tint fill with a `1.30` pt solid `#1A1A1A` rounded border (`rx = 4.0`), inner italic subtitle `5 exact values`, and five evenly stacked horizontal pills (`pass`, `review`, `block`, `ratchet_fail`, `release_fail`). The four unselected options sit on `#FFFFFF` fill with `0.90` pt `#5E5E5E` borders and hollow radio circles; the chosen option `block` uses solid `#16697A` fill, a bold `1.65` pt `#1A1A1A` outer border, an inset `0.85` pt `#FFFFFF` inner frame, a filled white radio dot, and bold white text reading `block` on the left and `[chosen]` on the right.
    - *Excluded soft approval (`y = 279.0` to `333.0` pt, outside container bottom):* Detached `#FFFFFF` box with a `1.05` pt dashed `#5E5E5E` border crossed corner to corner by a `1.00` pt `#5E5E5E` diagonal `X` passing behind a tight opaque `#FFFFFF` knockout halo reading `No soft yes` and `e.g. pass with follow-up`.
  - *Full-width bottom binding bar (`x = 2.5` to `364.7` pt, `y = 345.0` to `371.0` pt):* `#F1F1EE` tint foundation bar framed by a `1.20` pt solid `#1A1A1A` border with `2.8` pt solid `#16697A` interior end caps, carrying a native-vector closed padlock icon beside bold `Bound to exact target head revision + witness issuer identity`.
  - *Legend and footer (`y = 381.5` to `416.0` pt):* `0.85` pt `#C9C9C6` rule above a single-row four-item monochrome-safe legend (`Posture (non-binding)`, `Passing receipt`, `Required fail`, `Chosen decision`) and italic footer `Illustrative score (88/100, floor 85); no measured run. See the sources in the caption.`
- **The one thing to see:** A high posture score cannot average away a failed required receipt; hard caps route the revision strictly into a closed decision set with no informal override.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch11_merge_witness.py`. Do not redraw or relabel; change the generator.
"""


def filled_poly(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit an opaque filled polygon path with zero stroke."""
    d = " ".join(f"{'M' if i == 0 else 'L'}{px:.2f},{py:.2f}" for i, (px, py) in enumerate(pts)) + " Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def arrow_head_right(tip_x: float, tip_y: float, length: float = 6.3, half_w: float = 3.1, fill: str = INK) -> str:
    """Crisp filled right-pointing triangular arrowhead terminating exactly at (tip_x, tip_y)."""
    return filled_poly(
        [
            (tip_x, tip_y),
            (tip_x - length, tip_y - half_w),
            (tip_x - length, tip_y + half_w),
        ],
        fill=fill,
    )


def arrow_head_down(tip_x: float, tip_y: float, length: float = 6.3, half_w: float = 3.1, fill: str = INK) -> str:
    """Crisp filled downward-pointing triangular arrowhead terminating exactly at (tip_x, tip_y)."""
    return filled_poly(
        [
            (tip_x, tip_y),
            (tip_x - half_w, tip_y - length),
            (tip_x + half_w, tip_y - length),
        ],
        fill=fill,
    )


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.2,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal hatch lines inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.80
    out: list[str] = []
    if w <= 0.5 or h <= 0.5:
        return out
    c = step * 0.50
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if abs(x2 - x1) >= 0.9 and abs(y2 - y1) >= 0.9:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def dotted_rect(x: float, y: float, w: float, h: float, fill: str, stroke: str, sw: float, dash: str, rx: float = 0.0) -> str:
    """Rectangle with round linecaps for crisp dotted borders in monochrome print."""
    return (
        f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx:.2f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" '
        f'stroke-dasharray="{dash}" stroke-linecap="round"/>'
    )


def diamond_marker(cx: float, cy: float, r: float = 2.7, fill: str = ACCENT, stroke: str = INK, sw: float = 0.85) -> str:
    """Solid diamond outlined in ink for B&W-redundant structural accent."""
    d = (
        f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw, fill=fill)


def check_circle_icon(cx: float, cy: float, r: float = 5.3) -> list[str]:
    """Hollow tinted circle containing a crisp dark checkmark (passing receipt)."""
    d = (
        f"M{cx - 2.45:.2f},{cy + 0.10:.2f} "
        f"L{cx - 0.70:.2f},{cy + 1.95:.2f} "
        f"L{cx + 2.65:.2f},{cy - 1.90:.2f}"
    )
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{TINT}" stroke="{GRAY_DARK}" stroke-width="1.05"/>',
        f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.30" stroke-linecap="round" stroke-linejoin="round"/>',
    ]


def cross_octagon_icon(cx: float, cy: float, r: float = 5.9) -> list[str]:
    """Filled solid ink regular octagon containing a bold white cross (failing receipt)."""
    pts: list[tuple[float, float]] = []
    for k in range(8):
        angle = math.radians(22.5 + 45.0 * k)
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    arm = 2.45
    return [
        filled_poly(pts, fill=INK),
        f'<path d="M{cx - arm:.2f},{cy - arm:.2f} L{cx + arm:.2f},{cy + arm:.2f}" '
        f'fill="none" stroke="{PAPER}" stroke-width="1.45" stroke-linecap="round"/>',
        f'<path d="M{cx + arm:.2f},{cy - arm:.2f} L{cx - arm:.2f},{cy + arm:.2f}" '
        f'fill="none" stroke="{PAPER}" stroke-width="1.45" stroke-linecap="round"/>',
    ]


def barred_circle_icon(cx: float, cy: float, r: float = 4.2) -> list[str]:
    """Prohibition circle-with-slash glyph marking a non-decision badge."""
    off = r * 0.68
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.15"/>',
        f'<path d="M{cx - off:.2f},{cy - off:.2f} L{cx + off:.2f},{cy + off:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="1.15" stroke-linecap="butt"/>',
    ]


def padlock_icon(cx: float, cy: float) -> list[str]:
    """Crisp native-vector closed padlock glyph centered near (cx, cy)."""
    body_w = 9.4
    body_h = 6.8
    bx = cx - body_w / 2.0
    by = cy - 0.5
    shackle_r = 2.8
    shackle_top = by - 4.0
    shackle_d = (
        f"M{cx - shackle_r:.2f},{by + 0.25:.2f} "
        f"L{cx - shackle_r:.2f},{shackle_top + shackle_r:.2f} "
        f"A{shackle_r:.2f},{shackle_r:.2f} 0 0 1 {cx + shackle_r:.2f},{shackle_top + shackle_r:.2f} "
        f"L{cx + shackle_r:.2f},{by + 0.25:.2f}"
    )
    return [
        f'<path d="{shackle_d}" fill="none" stroke="{INK}" stroke-width="1.25" stroke-linecap="butt"/>',
        rect(bx, by, body_w, body_h, fill=INK, stroke=INK, sw=0.85, rx=1.0),
        f'<circle cx="{cx:.2f}" cy="{by + 2.65:.2f}" r="1.05" fill="{PAPER}" stroke="none"/>',
        rect(cx - 0.50, by + 3.10, 1.00, 2.10, fill=PAPER, stroke="none", sw=0),
    ]


def status_chip(x: float, y: float, w: float, h: float, label: str, failed: bool = False) -> list[str]:
    """Compact inline receipt status chip with polarity inversion for fail."""
    cx = x + w / 2.0
    if failed:
        return [
            rect(x, y, w, h, fill=INK, stroke=INK, sw=0.85, rx=2.0),
            text(cx, y + h * 0.72, label, size=8.0, weight="bold", fill=PAPER, anchor="middle"),
        ]
    return [
        rect(x, y, w, h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.0),
        text(cx, y + h * 0.65, label, size=8.0, weight="normal", fill=INK, anchor="middle"),
    ]


def draw() -> str:
    body: list[str] = []

    # Opaque white backdrop (zero transparency for KDP print compliance).
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    ml = 2.5
    mr = W - 2.5  # 364.7

    # --- Header: title, single-line subtitle, quiet divider rule ---
    body.append(text(ml, 15.8, TITLE, size=10.3, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            ml,
            27.6,
            "Posture scores track trend only; hard caps route pinned receipts to one closed outcome.",
            size=8.1,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(ml, 34.5, mr, 34.5, stroke=GRAY_LIGHT, sw=0.85))

    # --- Three-column horizontal geometry (flush top/bottom y = 63.0..333.0) ---
    c1_l, c1_r = ml, 101.0          # w = 98.5 pt
    c1_w = c1_r - c1_l
    c2_l, c2_r = 129.0, 239.0       # w = 110.0 pt (Gutter 1 = 28.0 pt)
    c2_w = c2_r - c2_l
    c2_cx = (c2_l + c2_r) / 2.0     # 184.0 pt
    c2_in_l, c2_in_r = 135.6, 232.4  # w = 96.8 pt
    c2_in_w = c2_in_r - c2_in_l
    c3_l, c3_r = 268.0, mr          # w = 96.7 pt (Gutter 2 = 29.0 pt)
    c3_w = c3_r - c3_l
    c3_cx = (c3_l + c3_r) / 2.0     # 316.35 pt

    top_y = 63.0
    bot_y = 333.0

    # --- Column eyebrows ---
    body.append(text(c1_l, 48.2, "Pinned receipts", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(line(c1_l, 55.0, c1_r, 55.0, stroke=INK, sw=1.05))

    body.append(text(c2_l, 48.2, "Witness evaluator", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(line(c2_l, 55.0, c2_r, 55.0, stroke=INK, sw=1.05))

    body.append(text(c3_l, 48.2, "Closed decision set", size=8.6, weight="bold", fill=ACCENT, anchor="start"))
    body.append(line(c3_l, 55.0, c3_r, 55.0, stroke=ACCENT, sw=1.35))
    body.append(diamond_marker(c3_cx, 55.0, r=2.6, fill=ACCENT, stroke=INK, sw=0.85))

    # =========================================================================
    # COLUMN 1: Pinned receipts (illustrative inputs)
    # =========================================================================
    # 1. Static audit (y = 63.0..149.0, h = 86.0)
    r1_y, r1_h = top_y, 86.0
    body.append(rect(c1_l, r1_y, c1_w, r1_h, fill=PAPER, stroke=GRAY_DARK, sw=1.05, rx=1.8))
    body.extend(check_circle_icon(c1_l + 12.2, r1_y + 15.2))
    body.append(text(c1_l + 21.4, r1_y + 18.0, "Static audit", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(c1_l + 7.2, r1_y + 36.2, "88 / 100", size=9.4, weight="bold", fill=INK, anchor="start"))
    body.extend(status_chip(c1_r - 34.5, r1_y + 25.5, 27.3, 13.8, "pass", failed=False))

    # Zero-baseline horizontal posture bar (0 to 100, score 88, floor notch 85).
    bar_x = c1_l + 7.2
    bar_w = c1_w - 14.4  # 84.1 pt
    bar_y = r1_y + 44.8
    bar_h = 6.8
    score_w = bar_w * 0.88
    floor_x = bar_x + bar_w * 0.85
    body.append(rect(bar_x, bar_y, bar_w, bar_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(bar_x + 0.42, bar_y + 0.42, score_w - 0.42, bar_h - 0.84, fill=ACCENT, stroke="none", sw=0))
    # High-contrast floor tick (white core inside bar, solid ink caps above/below).
    body.append(line(floor_x, bar_y + 0.45, floor_x, bar_y + bar_h - 0.45, stroke=PAPER, sw=1.05))
    body.append(line(floor_x, bar_y - 2.4, floor_x, bar_y + 0.4, stroke=INK, sw=1.10))
    body.append(line(floor_x, bar_y + bar_h - 0.4, floor_x, bar_y + bar_h + 2.4, stroke=INK, sw=1.10))
    body.append(text(c1_l + 7.2, r1_y + 65.2, "floor 85 (illustrative)", size=8.0, fill=INK, anchor="start"))
    body.append(text(c1_l + 7.2, r1_y + 76.6, "static scan, no run", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # 2. Visible suite (y = 163.0..226.0, h = 63.0)
    r2_y, r2_h = 163.0, 63.0
    r2_mid = r2_y + r2_h / 2.0  # 194.5
    body.append(rect(c1_l, r2_y, c1_w, r2_h, fill=PAPER, stroke=GRAY_DARK, sw=1.05, rx=1.8))
    body.extend(check_circle_icon(c1_l + 12.2, r2_y + 15.6))
    body.append(text(c1_l + 21.4, r2_y + 18.4, "Visible suite", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(c1_l + 7.2, r2_y + 38.0, "Result:", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.extend(status_chip(c1_l + 33.8, r2_y + 28.0, 27.3, 13.8, "pass", failed=False))
    body.append(text(c1_l + 7.2, r2_y + 53.6, "worker-visible tests", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # 3. Protected oracle (y = 240.0..333.0, h = 93.0; hatched rim + bold border)
    r3_y, r3_h = 240.0, bot_y - 240.0  # 93.0
    inset = 4.3
    body.append(rect(c1_l, r3_y, c1_w, r3_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(c1_l + 0.8, r3_y + 0.8, c1_w - 1.6, r3_h - 1.6, step=5.2, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(c1_l, r3_y, c1_w, r3_h, fill="none", stroke=INK, sw=1.65))
    body.append(
        rect(
            c1_l + inset,
            r3_y + inset,
            c1_w - 2.0 * inset,
            r3_h - 2.0 * inset,
            fill=PAPER,
            stroke=INK,
            sw=0.85,
        )
    )
    body.extend(cross_octagon_icon(c1_l + inset + 9.4, r3_y + inset + 16.2))
    body.append(text(c1_l + inset + 18.2, r3_y + inset + 19.0, "Protected oracle", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(text(c1_l + inset + 5.2, r3_y + inset + 40.8, "Result:", size=8.0, fill=INK, anchor="start"))
    body.extend(status_chip(c1_l + inset + 31.4, r3_y + inset + 30.8, 27.8, 13.8, "fail", failed=True))
    body.append(text(c1_l + inset + 5.2, r3_y + inset + 60.4, "held-out check", size=8.0, fill=INK, anchor="start"))
    body.append(text(c1_l + inset + 5.2, r3_y + inset + 71.8, "required by gate", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # =========================================================================
    # COLUMN 2: Witness evaluator (two isolated sub-tracks)
    # =========================================================================
    body.append(rect(c2_l, top_y, c2_w, bot_y - top_y, fill=PAPER, stroke=GRAY_DARK, sw=1.00, rx=1.8))
    actor_h = 17.0
    body.append(rect(c2_l + 0.5, top_y + 0.5, c2_w - 1.0, actor_h - 0.5, fill=TINT, stroke="none", sw=0))
    body.append(line(c2_l, top_y + actor_h, c2_r, top_y + actor_h, stroke=GRAY_DARK, sw=0.85))
    body.append(text(c2_cx, top_y + 11.4, "actor: gate host", size=8.0, style="italic", fill=INK, anchor="middle"))

    # Top sub-track: Posture summary (non-binding)
    ps_y, ps_h = 89.0, 47.0
    ps_mid = ps_y + ps_h / 2.0  # 112.5
    body.append(rect(c2_in_l, ps_y, c2_in_w, ps_h, fill=TINT, stroke=GRAY_DARK, sw=1.00, rx=1.8, dash="3.8,2.2"))
    body.append(text(c2_cx, ps_y + 15.0, "Posture summary", size=8.3, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c2_cx, ps_y + 28.0, "Score: 88 / 100", size=8.2, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(c2_cx, ps_y + 39.4, "above floor 85", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Dotted downward arrow terminating at a heavy dead-end stop bar.
    dead_y1 = ps_y + ps_h + 1.7     # 137.7 (1.20 pt clear of box outer ink 136.5)
    dead_tip = 197.5
    head_len = 6.3
    body.append(
        f'<line x1="{c2_cx:.2f}" y1="{dead_y1:.2f}" x2="{c2_cx:.2f}" y2="{dead_tip - head_len + 0.8:.2f}" '
        f'stroke="{GRAY_DARK}" stroke-width="1.25" stroke-dasharray="1.2,2.6" stroke-linecap="round"/>'
    )
    body.append(arrow_head_down(c2_cx, dead_tip, length=head_len, half_w=3.0, fill=GRAY_DARK))

    # Opaque PAPER knockout halo crossing the vertical dotted shaft.
    # Bare dotted shaft above halo: 153.2 - 137.7 = 15.5 pt.
    # Bare dotted shaft below halo (ahead of arrowhead at 191.2): 191.2 - 174.8 = 16.4 pt.
    halo_w, halo_h = 64.0, 21.6
    halo_y = 153.2
    body.append(rect(c2_cx - halo_w / 2.0, halo_y, halo_w, halo_h, fill=PAPER, stroke="none", sw=0, rx=1.2))
    body.append(text(c2_cx, halo_y + 8.6, "context only,", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(c2_cx, halo_y + 18.6, "cannot override", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Heavy horizontal dead-end stop bar directly above non-decision badge.
    stop_y = 199.1
    body.append(
        f'<line x1="{c2_cx - 14.0:.2f}" y1="{stop_y:.2f}" x2="{c2_cx + 14.0:.2f}" y2="{stop_y:.2f}" '
        f'stroke="{INK}" stroke-width="1.90" stroke-linecap="square"/>'
    )

    # Dead-end badge: Not a merge decision
    nb_l, nb_r = 134.25, 233.75     # w = 99.5 pt
    nb_y, nb_h = 203.2, 23.0
    nb_cy = nb_y + nb_h / 2.0       # 214.7
    body.append(dotted_rect(nb_l, nb_y, nb_r - nb_l, nb_h, fill=PAPER, stroke=GRAY_DARK, sw=1.05, dash="1.1,2.3", rx=3.2))
    body.extend(barred_circle_icon(nb_l + 9.6, nb_cy, r=4.1))
    body.append(text(nb_l + 16.5, nb_cy + 2.7, "Not a merge decision", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Quiet dashed track-isolation divider (no arrow crosses between tracks).
    body.append(line(c2_in_l, 234.8, c2_in_r, 234.8, stroke=GRAY_LIGHT, sw=0.90, dash="3.0,2.2"))

    # Bottom sub-track: Hard-cap & rule check (binding)
    hc_y, hc_h = 243.5, 82.5        # bottom = 326.0 (7.0 pt inside outer frame)
    hc_hdr_h = 18.0
    body.append(rect(c2_in_l, hc_y, c2_in_w, hc_h, fill=PAPER, stroke=INK, sw=1.35))
    body.append(rect(c2_in_l, hc_y, c2_in_w, hc_hdr_h, fill=INK, stroke="none", sw=0))
    body.append(text(c2_cx, hc_y + 11.7, "Hard-cap & rule check", size=8.1, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(c2_cx, hc_y + 30.8, "Inputs: 2 pass, 1 fail", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Inset gate bar with heavy left stop rail.
    gb_x = c2_in_l + 5.2
    gb_w = c2_in_w - 10.4           # 86.5 pt
    gb_y = hc_y + 37.5              # 281.0
    gb_h = 26.2                     # bottom = 307.2
    gb_mid = gb_y + gb_h / 2.0      # 294.1
    rail_w = 3.5
    gb_tx = gb_x + rail_w + (gb_w - rail_w) / 2.0
    body.append(rect(gb_x, gb_y, gb_w, gb_h, fill=TINT, stroke=INK, sw=0.95))
    body.append(rect(gb_x, gb_y, rail_w, gb_h, fill=INK, stroke="none", sw=0))
    body.append(text(gb_tx, gb_y + 11.2, "Any required fail", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(gb_tx, gb_y + 21.2, "blocks (no averaging)", size=8.0, fill=INK, anchor="middle"))

    # Verdict trigger line (symmetrically centered around c2_cx).
    verd_y = hc_y + 76.2            # 319.7
    body.append(diamond_marker(c2_cx - 26.2, verd_y - 2.7, r=2.7, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(c2_cx - 20.4, verd_y, "Hard cap fires", size=8.0, weight="bold", fill=ACCENT, anchor="start"))

    # =========================================================================
    # COLUMN 3: Closed decision set + excluded soft-yes box
    # =========================================================================
    cd_y, cd_h = top_y, 202.0       # bottom = 265.0
    body.append(rect(c3_l, cd_y, c3_w, cd_h, fill=TINT, stroke=INK, sw=1.30, rx=4.0))
    body.append(text(c3_cx, cd_y + 12.6, "5 exact values", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(line(c3_l + 6.2, cd_y + 18.2, c3_r - 6.2, cd_y + 18.2, stroke=GRAY_LIGHT, sw=0.85))

    pill_x = c3_l + 6.5             # 274.5
    pill_w = c3_w - 13.0            # 83.7
    pill_h = 28.0
    pill_pitch = 35.0
    pill_y0 = 90.0
    decisions = ["pass", "review", "block", "ratchet_fail", "release_fail"]
    block_mid = 0.0

    for idx, label in enumerate(decisions):
        py = pill_y0 + idx * pill_pitch
        pmid = py + pill_h / 2.0
        radio_cx = pill_x + 9.6
        if label == "block":
            block_mid = pmid        # 174.0
            body.append(rect(pill_x, py, pill_w, pill_h, fill=ACCENT, stroke=INK, sw=1.65, rx=3.2))
            body.append(
                rect(
                    pill_x + 2.2,
                    py + 2.2,
                    pill_w - 4.4,
                    pill_h - 4.4,
                    fill="none",
                    stroke=PAPER,
                    sw=0.85,
                    rx=1.8,
                )
            )
            body.append(f'<circle cx="{radio_cx:.2f}" cy="{pmid:.2f}" r="2.70" fill="{PAPER}" stroke="none"/>')
            body.append(text(pill_x + 15.8, pmid + 2.8, "block", size=8.3, weight="bold", fill=PAPER, anchor="start"))
            body.append(text(pill_x + pill_w - 5.6, pmid + 2.7, "[chosen]", size=8.0, weight="bold", fill=PAPER, anchor="end"))
        else:
            body.append(rect(pill_x, py, pill_w, pill_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=3.0))
            body.append(
                f'<circle cx="{radio_cx:.2f}" cy="{pmid:.2f}" r="2.75" fill="{PAPER}" stroke="{GRAY_DARK}" stroke-width="0.90"/>'
            )
            body.append(text(pill_x + 16.4, pmid + 2.6, label, size=8.2, fill=GRAY_DARK, anchor="start"))

    # Detached crossed-out dashed box outside container bottom (no soft approval).
    ns_y = 279.0
    ns_h = bot_y - ns_y             # 54.0
    ns_mid = ns_y + ns_h / 2.0      # 306.0
    body.append(rect(c3_l, ns_y, c3_w, ns_h, fill=PAPER, stroke=GRAY_DARK, sw=1.05, rx=2.5, dash="4.0,2.4"))
    body.append(line(c3_l + 2.0, ns_y + 2.0, c3_r - 2.0, ns_y + ns_h - 2.0, stroke=GRAY_DARK, sw=1.00))
    body.append(line(c3_l + 2.0, ns_y + ns_h - 2.0, c3_r - 2.0, ns_y + 2.0, stroke=GRAY_DARK, sw=1.00))
    # Opaque PAPER knockout halo keeping the rejection text crisp over the X.
    ns_halo_w, ns_halo_h = 84.8, 25.4
    body.append(
        rect(
            c3_cx - ns_halo_w / 2.0,
            ns_mid - ns_halo_h / 2.0,
            ns_halo_w,
            ns_halo_h,
            fill=PAPER,
            stroke="none",
            sw=0,
            rx=1.4,
        )
    )
    body.append(text(c3_cx, ns_mid - 2.0, "No soft yes", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c3_cx, ns_mid + 8.6, "e.g. pass with follow-up", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # =========================================================================
    # CROSS-COLUMN ARROWS (with PAPER container-border bridges & label halos)
    # =========================================================================
    # Gutter 1, Arrow A: Static audit -> Posture summary (round-dotted, non-binding)
    g1_x_start = c1_r + 1.7         # 102.7 (1.18 pt clear of 101.0 + 0.525 ink edge)
    g1_ps_tip = c2_in_l - 1.7       # 134.1 (1.20 pt clear of 135.8 - 0.50 ink edge)
    body.append(rect(c2_l - 1.6, ps_mid - 3.0, 3.2, 6.0, fill=PAPER, stroke="none", sw=0))
    body.append(
        f'<line x1="{g1_x_start:.2f}" y1="{ps_mid:.2f}" x2="{g1_ps_tip - head_len + 0.8:.2f}" y2="{ps_mid:.2f}" '
        f'stroke="{GRAY_DARK}" stroke-width="1.25" stroke-dasharray="1.2,2.5" stroke-linecap="round"/>'
    )
    body.append(arrow_head_right(g1_ps_tip, ps_mid, length=head_len, half_w=3.0, fill=GRAY_DARK))
    body.append(text((c1_r + c2_l) / 2.0, ps_mid - 6.0, "score", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Gutter 1, Arrow B: Static audit (floor) + Visible suite (pass) -> collector -> Hard-cap
    spine_x = 115.2                 # entry stubs: 115.2 - 102.7 = 12.5 pt
    floor_y = 138.0
    pass_in_y = 271.5
    g1_hc_pass_tip = c2_in_l - 1.8  # 134.0 (1.13 pt clear of 135.8 - 0.675 ink edge)
    body.append(rect(c2_l - 1.6, pass_in_y - 3.0, 3.2, 6.0, fill=PAPER, stroke="none", sw=0))
    collector_d = (
        f"M{g1_x_start:.2f},{floor_y:.2f} "
        f"L{spine_x:.2f},{floor_y:.2f} "
        f"L{spine_x:.2f},{pass_in_y:.2f} "
        f"L{g1_hc_pass_tip - head_len + 0.8:.2f},{pass_in_y:.2f}"
    )
    body.append(f'<path d="{collector_d}" fill="none" stroke="{GRAY_DARK}" stroke-width="1.00" stroke-linejoin="miter"/>')
    body.append(line(g1_x_start, r2_mid, spine_x, r2_mid, stroke=GRAY_DARK, sw=1.00))
    body.append(f'<circle cx="{spine_x:.2f}" cy="{r2_mid:.2f}" r="2.10" fill="{GRAY_DARK}" stroke="none"/>')
    body.append(arrow_head_right(g1_hc_pass_tip, pass_in_y, length=head_len, half_w=2.9, fill=GRAY_DARK))
    body.append(text(113.0, floor_y - 5.2, "floor", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Opaque PAPER knockout halo reading "2 pass" across the vertical collector spine.
    p2_cy = 232.0
    p2_w, p2_h = 23.8, 12.6
    body.append(rect(spine_x - p2_w / 2.0, p2_cy - p2_h / 2.0, p2_w, p2_h, fill=PAPER, stroke="none", sw=0, rx=1.0))
    body.append(text(spine_x, p2_cy + 2.7, "2 pass", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Gutter 1, Arrow C: Protected oracle (fail) -> Hard-cap (bold primary solid ink)
    fail_y = 294.1
    g1_fail_start = c1_r + 2.1      # 103.1 (1.28 pt clear of 101.0 + 0.825 outer ink)
    g1_fail_tip = c2_in_l - 2.0     # 133.8 (1.33 pt clear of 135.8 - 0.675 outer ink)
    bold_head_len = 6.6
    body.append(rect(c2_l - 1.6, fail_y - 3.6, 3.2, 7.2, fill=PAPER, stroke="none", sw=0))
    body.append(line(g1_fail_start, fail_y, g1_fail_tip - bold_head_len + 1.0, fail_y, stroke=INK, sw=2.25))
    body.append(arrow_head_right(g1_fail_tip, fail_y, length=bold_head_len, half_w=3.7, fill=INK))
    body.append(text((c1_r + c2_l) / 2.0, fail_y - 6.8, "fail", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Gutter 2: Hard-cap gate bar -> selected "block" pill (bold stepped accent arrow)
    g2_start = c2_in_r + 1.9        # 234.3 (1.22 pt clear of 232.4 + 0.675 outer ink)
    g2_turn = 253.5                 # gutter center; lower leg 19.2 pt, upper leg 18.9 pt (12.3 pt bare)
    g2_tip = pill_x - 2.1           # 272.4 (1.28 pt clear of 274.5 - 0.825 outer ink)
    body.append(rect(c2_r - 1.6, gb_mid - 3.6, 3.2, 7.2, fill=PAPER, stroke="none", sw=0))
    body.append(rect(c3_l - 1.6, block_mid - 3.6, 3.2, 7.2, fill=PAPER, stroke="none", sw=0))
    step_d = (
        f"M{g2_start:.2f},{gb_mid:.2f} "
        f"L{g2_turn:.2f},{gb_mid:.2f} "
        f"L{g2_turn:.2f},{block_mid:.2f} "
        f"L{g2_tip - bold_head_len + 1.0:.2f},{block_mid:.2f}"
    )
    body.append(f'<path d="{step_d}" fill="none" stroke="{ACCENT}" stroke-width="2.25" stroke-linejoin="miter"/>')
    body.append(arrow_head_right(g2_tip, block_mid, length=bold_head_len, half_w=3.7, fill=ACCENT))

    # Opaque PAPER knockout halo reading "hard / cap" centered on the vertical riser.
    hc_lbl_cy = (gb_mid + block_mid) / 2.0  # 234.05
    hc_lbl_w, hc_lbl_h = 21.0, 21.0         # x = 243.0..264.0 (centered with >3.3 pt clear both sides)
    body.append(
        rect(
            g2_turn - hc_lbl_w / 2.0,
            hc_lbl_cy - hc_lbl_h / 2.0,
            hc_lbl_w,
            hc_lbl_h,
            fill=PAPER,
            stroke="none",
            sw=0,
            rx=1.2,
        )
    )
    body.append(text(g2_turn, hc_lbl_cy - 2.0, "hard", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))
    body.append(text(g2_turn, hc_lbl_cy + 7.6, "cap", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))

    # =========================================================================
    # FULL-WIDTH BOTTOM BINDING BAR
    # =========================================================================
    bind_y, bind_h = 345.0, 26.0
    bind_cy = bind_y + bind_h / 2.0  # 358.0
    body.append(rect(ml, bind_y, mr - ml, bind_h, fill=TINT, stroke=INK, sw=1.20))
    body.append(rect(ml + 0.6, bind_y + 0.6, 2.8, bind_h - 1.2, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(mr - 3.4, bind_y + 0.6, 2.8, bind_h - 1.2, fill=ACCENT, stroke="none", sw=0))

    # Centered padlock + label pair (9.4 pt icon + 6.2 pt gap + ~224.5 pt text = ~240.1 pt).
    pair_x = W / 2.0 - 120.0
    body.extend(padlock_icon(pair_x + 4.7, bind_cy + 0.3))
    body.append(
        text(
            pair_x + 15.6,
            bind_cy + 2.8,
            "Bound to exact target head revision + witness issuer identity",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # =========================================================================
    # BOTTOM LEGEND AND FOOTER
    # =========================================================================
    body.append(line(ml, 381.5, mr, 381.5, stroke=GRAY_LIGHT, sw=0.85))
    leg_y = 388.4
    leg_mid = leg_y + 5.0
    leg_bl = leg_y + 8.0
    sw_s = 10.0

    # Item 1: Posture (non-binding) — round-dotted arrow (13.8 pt bare shaft)
    lx1 = ml
    body.append(
        f'<line x1="{lx1:.2f}" y1="{leg_mid:.2f}" x2="{lx1 + 14.4:.2f}" y2="{leg_mid:.2f}" '
        f'stroke="{GRAY_DARK}" stroke-width="1.25" stroke-dasharray="1.1,2.3" stroke-linecap="round"/>'
    )
    body.append(arrow_head_right(lx1 + 19.0, leg_mid, length=5.2, half_w=2.5, fill=GRAY_DARK))
    body.append(text(lx1 + 23.2, leg_bl, "Posture (non-binding)", size=8.0, fill=INK, anchor="start"))

    # Item 2: Passing receipt — thin solid gray arrow (13.8 pt bare shaft)
    lx2 = 117.0
    body.append(line(lx2, leg_mid, lx2 + 14.4, leg_mid, stroke=GRAY_DARK, sw=1.00))
    body.append(arrow_head_right(lx2 + 19.0, leg_mid, length=5.2, half_w=2.5, fill=GRAY_DARK))
    body.append(text(lx2 + 23.2, leg_bl, "Passing receipt", size=8.0, fill=INK, anchor="start"))

    # Item 3: Required fail — hatched bold swatch
    lx3 = 212.0
    body.append(rect(lx3, leg_y, sw_s, sw_s, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx3 + 0.6, leg_y + 0.6, sw_s - 1.2, sw_s - 1.2, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(lx3, leg_y, sw_s, sw_s, fill="none", stroke=INK, sw=1.35))
    body.append(text(lx3 + sw_s + 4.8, leg_bl, "Required fail", size=8.0, fill=INK, anchor="start"))

    # Item 4: Chosen decision — solid accent swatch with bold ink border
    lx4 = 295.5
    body.append(rect(lx4, leg_y, sw_s, sw_s, fill=ACCENT, stroke=INK, sw=1.35))
    body.append(text(lx4 + sw_s + 4.8, leg_bl, "Chosen decision", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            ml,
            410.5,
            "Illustrative score (88/100, floor 85); no measured run. See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Em dash found inside SVG source"
    return out


def main() -> int:
    dest = FIGURES / "ch11" / "fig-11-4-merge-witness-gate"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch11_merge_witness: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
