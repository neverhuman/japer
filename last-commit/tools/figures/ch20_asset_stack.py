#!/usr/bin/env python3
"""Draw Figure 20-2: Dynamic IP asset stack with a per-component rights ledger.

Signature exhibit for Chapter 20 (Section 20.4, cross-referenced in Section
20.5.1): pure-vector, Amazon KDP monochrome-safe structural template built on
tools/figures/theme.py. Data-free inventory template mapped from Parts II to IV
Asset Notes: prints zero legal rulings, zero ownership verdicts, zero legal
advice, zero empirical measurements, zero filesystem paths, zero account
handles, zero project code names, and zero vendor or model names.

Layout at the 5.10 in (367.2 pt) printed text block (height 480.0 pt):
  - Editorial header with bold sentence-case title, right-aligned dashed
    "Template exhibit" pill, single-line subtitle stating the operating-concept
    and non-legal-advice boundary, and a 1.25 pt solid ink divider rule.
  - Panel eyebrows aligned above a flush architectural horizon (y = 68.0 pt):
      * Left (x = 2.0 to 128.5 pt, w = 126.5 pt): "Dynamic IP asset stack"
        with a 1.45 pt accent underline carrying a centered ink-rimmed diamond.
      * Right (x = 149.7 to 365.2 pt, w = 215.5 pt): "Per-component rights
        ledger" (right cue "one row per artifact") with a 1.20 pt ink underline.
  - Flush header band (y = 68.0 to 102.0 pt, h = 34.0 pt) joined cleanly to
    five aligned 44.0 pt horizontal rows (y = 102.0 to 322.0 pt):
      * Left stack: inverted black cap ("Retained generator layers / Layers 1
        to 5 (durable asset)") atop five distinct, progressively framed layers
        using redundant monochrome encodings (double accent frame + inverted
        accent badge on Layer 1, solid ink rail + inverted ink badge on Layer 2,
        shaded rail + solid bordered badge on Layer 3, analytically clipped
        45-degree diagonal-hatched 7.5 pt rail + dashed badge on Layer 4 for
        mixed third-party intake, and shaded foundation band + dark-gray rail
        on Layer 5).
      * Center mapping gutter (x = 128.5 to 149.7 pt, w = 21.2 pt): five solid
        ink horizontal mapping arrows with 13.05 pt visible bare shafts,
        stopping at least 0.95 pt clear of adjacent outer border ink.
      * Right ledger grid: six continuous columns (Origin, Train, Retain,
        Transfer, Distrib., Cadence), with the four action columns grouped
        under an inverted black "Core action checks" super-header. Each action
        cell holds one of three B&W-distinct template check glyphs paired with
        an 8.0 pt bold letter (solid dot C = verify written grant, half-filled
        accent/white circle S = scoped or conditional, open diamond H = hold if
        unknown). Row 4 shades Origin and Cadence to reinforce mixed intake.
  - Vertical transition band (y = 322.0 to 346.0 pt, h = 24.0 pt): downward
    solid ink arrow under the stack ("on demand / generates", 15.85 pt bare
    shaft) and upward solid dark-gray arrow beneath the ledger ("digest links /
    to ledger rows", 15.85 pt bare shaft).
  - Companion output and digest strip (y = 346.0 to 385.0 pt, h = 39.0 pt):
    dashed white "Repository code (output)" card linked rightward by a dashed
    dark-gray arrow (13.05 pt bare shaft) to a shaded solid-bordered "Deployed
    release digest" card ("Built artifact + config (never artifact alone)").
  - Full-width shaded takeaway banner (y = 393.5 to 423.5 pt, h = 30.0 pt) with
    a solid accent left rail: "Full ledger also tracks access, modify, and
    serve. A digest proves identity; only a sourced grant records permission."
  - Thin separator rule, two aligned monochrome-safe legend rows decoding the
    three cell prompt glyphs and two stack/output conventions, and a quiet
    italic non-legal-advice footer.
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
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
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

# ---------------------------------------------------------------------------
# Canvas geometry and KDP monochrome-safe palette
# ---------------------------------------------------------------------------
W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed block)
H = 480.0  # one-page signature exhibit (comfortably <= 540.0 pt)

# >= 10% neutral warm-gray ink density per channel (229/255 = 89.8% luminance)
# so shaded headers, foundation band, and callout banners hold cleanly on KDP.
SHADE = "#E5E5E2"

ML = 2.0
MR = 2.0
USABLE_W = round(W - ML - MR, 2)  # 363.2 pt

STACK_X = ML
STACK_W = 126.5
STACK_R = round(STACK_X + STACK_W, 2)  # 128.5 pt

GRID_W = 215.5
GRID_X = round(W - MR - GRID_W, 2)  # 149.7 pt
GRID_R = round(GRID_X + GRID_W, 2)  # 365.2 pt
# Gutter between STACK_R (128.5) and GRID_X (149.7) is 21.2 pt.

# Six right-ledger column widths summing exactly to 215.5 pt.
COL_SPECS: list[tuple[str, float]] = [
    ("Origin", 44.5),
    ("Train", 26.0),
    ("Retain", 29.5),
    ("Transfer", 36.5),
    ("Distrib.", 33.0),
    ("Cadence", 46.0),
]
assert abs(sum(w for _, w in COL_SPECS) - GRID_W) < 1e-6

HDR_TOP = 68.0
HDR_H = 34.0
HDR_BOT = HDR_TOP + HDR_H  # 102.0 pt
SUPER_H = 15.5
SUB_H = HDR_H - SUPER_H  # 18.5 pt

ROW_H = 44.0
N_ROWS = 5
GRID_BOT = HDR_BOT + N_ROWS * ROW_H  # 322.0 pt

OUT_TOP = 346.0  # 24.0 pt vertical arrow corridor beneath y = 322.0
OUT_H = 39.0
OUT_BOT = OUT_TOP + OUT_H  # 385.0 pt

BANNER_TOP = 393.5
BANNER_H = 30.0
BANNER_BOT = BANNER_TOP + BANNER_H  # 423.5 pt

# ---------------------------------------------------------------------------
# Metadata and accessibility strings (zero em dashes; zero quotes/braces in ALT)
# ---------------------------------------------------------------------------
TITLE = "The Dynamic IP asset stack and rights ledger"

CAPTION = (
    "Figure 20-2. Five-layer Dynamic IP asset stack aligned with a "
    "per-component rights ledger template tracking origin, core action "
    "permissions, and improvement cadence."
)

ALT = (
    "Two-panel structural template diagram titled The Dynamic IP asset stack "
    "and rights ledger, carrying a dashed pill reading Template exhibit and a "
    "subtitle stating five generator layers paired with per-component rights "
    "fields as an operating concept, not legal advice. The left panel, headed "
    "Dynamic IP asset stack with an accent underline and diamond mark, sits "
    "under an inverted black header bar reading Retained generator layers, "
    "Layers 1 to 5 durable asset, and stacks five equal horizontal layers from "
    "top to bottom with distinct monochrome edge styling and numbered badges. "
    "Layer 1, Contracts and oracles, double-bordered in accent with a solid "
    "accent left rail and inverted accent badge 1, lists Specs, schemas, "
    "gating tests and Part II Intent, Verification. Layer 2, Canon and "
    "workplans, framed in solid black with a solid black left rail and "
    "inverted black badge 2, lists Repo canon, decompositions and Part II "
    "Substrate, Planning. Layer 3, Harness rules and evals, with a shaded left "
    "rail and solid bordered badge 3, lists Stored fixes, regression suites "
    "and Part II Execution, Learning. Layer 4, Traces, weights, solvers, "
    "marked by a wide diagonally hatched left rail and dashed badge 4 to flag "
    "mixed third-party intake, lists Routing logs, tuned models and Parts II "
    "to III Orch. to Single-Shot. Layer 5, Provenance, intent logs, set on a "
    "shaded gray foundation band with a dark-gray rail and badge 5, lists "
    "Release records, cards, voice and Parts II to IV Integ. to Voice. Five "
    "solid black horizontal arrows cross a center gutter from the layers into "
    "five aligned rows of the right panel, headed Per-component rights ledger, "
    "one row per artifact. The six-column grid is labeled Origin source, four "
    "action columns Train, Retain, Transfer, and Distrib. grouped under an "
    "inverted black header reading Core action checks, and Cadence updates. "
    "Each action cell contains one of three grayscale-distinct template prompt "
    "glyphs above its bold letter without asserting legal ownership: a solid "
    "black circle C for verify written grant, a half-filled accent and white "
    "circle S for scoped or conditional, and an open white diamond H for hold "
    "if unknown. Row 1 lists Internal or client origin, prompts S, C, S, H, "
    "and cadence Per release. Row 2 lists Internal or open origin, prompts C, "
    "C, C, S, and cadence Per milestone. Row 3 lists Internal or bugs origin, "
    "prompts S, C, C, H, and cadence Per escaped defect. Row 4 shades its "
    "Origin and Cadence cells gray and lists Mixed or third-party origin, "
    "prompts H, S, H, H, and cadence Per tune or campaign. Row 5 lists "
    "System-generated origin, prompts H, S, S, H, and cadence Continuous. "
    "Below the left stack, a downward black arrow labeled on demand generates "
    "points to a white dashed-border box reading Repository code output, "
    "Snapshot rebuilt when specs, data, or constraints change. A horizontal "
    "dashed arrow links that box rightward to a shaded solid-bordered box "
    "reading Deployed release digest, Built artifact plus config never "
    "artifact alone, Joins running bytes to lineage and grant IDs. From that "
    "digest box, an upward dark-gray arrow labeled digest links to ledger rows "
    "points back to the rights ledger grid. Across the full bottom width sits "
    "a shaded banner with a solid accent left bar stating Full ledger also "
    "tracks access, modify, and serve, and A digest proves identity, only a "
    "sourced grant records permission. Below a light divider rule, two legend "
    "rows explain the three cell prompt glyphs C, S, and H, the hatched layer "
    "4 stripe for mixed third-party intake, and the dashed output box for "
    "regenerable output not part of the stack. An italic footer states this is "
    "a template only with illustrative prompts, not legal advice or ownership "
    "rulings, mapped from Parts II to IV."
)

# ---------------------------------------------------------------------------
# Row definitions: template review prompts only (zero fabricated verdicts)
# ---------------------------------------------------------------------------
ROWS: list[dict[str, object]] = [
    {
        "num": "1",
        "title": "Contracts and oracles",
        "artifacts": "Specs, schemas, gating tests",
        "stages": "Part II: Intent, Verification",
        "origin": ["Internal /", "client"],
        "checks": ("S", "C", "S", "H"),
        "cadence": ["Per release"],
        "kind": "accent_top",
    },
    {
        "num": "2",
        "title": "Canon and workplans",
        "artifacts": "Repo canon, decompositions",
        "stages": "Part II: Substrate, Planning",
        "origin": ["Internal /", "open"],
        "checks": ("C", "C", "C", "S"),
        "cadence": ["Per", "milestone"],
        "kind": "ink_solid",
    },
    {
        "num": "3",
        "title": "Harness rules and evals",
        "artifacts": "Stored fixes, regression suites",
        "stages": "Part II: Execution, Learning",
        "origin": ["Internal /", "bugs"],
        "checks": ("S", "C", "C", "H"),
        "cadence": ["Per escaped", "defect"],
        "kind": "mid_rail",
    },
    {
        "num": "4",
        "title": "Traces, weights, solvers",
        "artifacts": "Routing logs, tuned models",
        "stages": "Parts II-III: Orch. to Single-Shot",
        "origin": ["Mixed /", "third-party"],
        "checks": ("H", "S", "H", "H"),
        "cadence": ["Per tune or", "campaign"],
        "kind": "hatched_mixed",
    },
    {
        "num": "5",
        "title": "Provenance, intent logs",
        "artifacts": "Release records, cards, voice",
        "stages": "Parts II-IV: Integ. to Voice",
        "origin": ["System-", "generated"],
        "checks": ("H", "S", "S", "H"),
        "cadence": ["Continuous"],
        "kind": "foundation",
    },
]

SPEC = """# Figure 20-2: {title}

- **Figure ID:** fig-20-2
- **Title:** {title}
- **Kind:** layered architecture diagram joined to an aligned ledger grid (signature exhibit; `docs/04-format.md`, Figures)
- **Section:** 20.4 (end of `20.4`, following Table 20-1; cross-referenced in `20.5.1`)
- **Purpose:** Show all five layers of the Dynamic IP generator stack side by side with the typical origin, per-action permission prompt slots, and improvement cadence tracked for every component, separating the retained generator stack from regenerated repository code.
- **Data:** none (data-free structural inventory template mapped from Parts II and III Asset Notes plus provenance and intent records; illustrative review prompts only, with zero empirical measurements, ledger metrics, legal rulings, or ownership verdicts).
- **Elements:** Pure-vector two-panel signature exhibit on an opaque white (`#FFFFFF`) backdrop at full printed text width (`367.2` pt / `5.10` in) by `480.0` pt height (`6.67` in, fitting on one `7 x 10` in paperback page with its caption), rendered strictly in `Linux Biolinum O` (`8.0` pt to `10.8` pt), horizontal sentence-case text only, every non-zero stroke width at least `0.85` pt (clearing KDP's `0.75` pt minimum with scaling margin), zero raster `<image>` nodes, zero opacity or gradients, and zero em dashes:
  - *Header block (`y = 6.0` to `38.5` pt):* Bold title (`The Dynamic IP asset stack and rights ledger`), right-aligned `0.95` pt dashed dark-gray pill (`Template exhibit`), one-line subtitle (`Five generator layers paired with per-component rights fields (operating concept, not legal advice)`), and a full-width `1.25` pt solid ink horizontal divider rule.
  - *Eyebrows (`y = 48.0` to `60.5` pt):* Flush left eyebrow `Dynamic IP asset stack` over a `1.45` pt solid accent (`#16697A`) underline bearing a centered ink-rimmed accent diamond; flush right eyebrow `Per-component rights ledger` paired with italic right cue `one row per artifact` over a `1.20` pt solid ink underline.
  - *Left panel, retained generator stack (`x = 2.0` to `128.5` pt, width `126.5` pt, `y = 68.0` to `322.0` pt):* Inverted `#1A1A1A` roof header (`Retained generator layers` / `Layers 1 to 5 (durable asset)`, `y = 68.0` to `100.0` pt separated by a `2.0` pt white groove above Layer 1) atop five stacked `44.0` pt horizontal slabs with aligned numbered `12.5 x 12.5` pt badges and redundant grayscale encodings:
    1. `Contracts and oracles` (`Specs, schemas, gating tests`; `Part II: Intent, Verification`): double-framed top slab (`1.50` pt solid accent outer border, inset `0.85` pt accent bottom and right echo rim), `4.8` pt solid accent left rail with `0.85` pt ink seam, inverted solid accent badge `1` rimmed in ink.
    2. `Canon and workplans` (`Repo canon, decompositions`; `Part II: Substrate, Planning`): `1.20` pt solid ink border, `4.8` pt solid ink left rail, inverted solid ink badge `2`.
    3. `Harness rules and evals` (`Stored fixes, regression suites`; `Part II: Execution, Learning`): `1.10` pt solid ink border, `4.8` pt shaded (`#E5E5E2`) left rail with `0.85` pt ink seam, white badge `3` with `1.15` pt solid ink border.
    4. `Traces, weights, solvers` (`Routing logs, tuned models`; `Parts II-III: Orch. to Single-Shot`): `1.15` pt solid ink border, `7.5` pt analytically clipped 45-degree diagonal-hatched left rail (`#E5E5E2` base, `#5E5E5E` strokes, perpendicular step `5.0` pt, stroke width `0.85` pt, `0.90` pt ink seam) highlighting mixed third-party intake, shaded badge `4` with `1.00` pt dashed ink border.
    5. `Provenance, intent logs` (`Release records, cards, voice`; `Parts II-IV: Integ. to Voice`): shaded (`#E5E5E2`) foundation slab fill (`1.10` pt solid ink border), `4.8` pt solid dark-gray left rail, white badge `5` with `0.95` pt dark-gray border.
  - *Center mapping gutter (`x = 128.5` to `149.7` pt, width `21.2` pt):* Five solid ink (`1.05` pt) horizontal mapping arrows centered on `y = 124.0, 168.0, 212.0, 256.0, 300.0` pt with explicit filled triangular heads (`4.80` pt long), visible bare shafts `13.05` pt (strictly `>= 12.0` pt), stopping `0.95` to `1.05` pt clear of outer ink borders.
  - *Right panel, per-component rights ledger (`x = 149.7` to `365.2` pt, width `215.5` pt, `y = 68.0` to `322.0` pt):* Flush six-column grid (`Origin` `44.5` pt, `Train` `26.0` pt, `Retain` `29.5` pt, `Transfer` `36.5` pt, `Distrib.` `33.0` pt, `Cadence` `46.0` pt) framed by a `1.15` pt solid ink outer border and `1.00` pt ink borders isolating the four core action columns beneath an inverted black super-header (`Core action checks`). Column headers sit on `#E5E5E2` shading. Interior vertical rules between the four action columns are `0.85` pt `#C9C9C6`; horizontal row separators are `0.85` pt `#5E5E5E`. Row 4 (`Traces, weights, solvers`) shades `Origin` and `Cadence` in `#E5E5E2` to echo the hatched third-party intake edge. Each of the 20 action cells displays one of three B&W-distinct template check glyphs paired with an `8.0` pt bold code letter (solid black circle `C` = verify written grant; vertically split `#16697A` / `#FFFFFF` circle rimmed and bisected in ink `S` = scoped or conditional; open white diamond with `1.20` pt ink stroke `H` = hold if unknown): Row 1 (`Internal / client`, `S C S H`, `Per release`), Row 2 (`Internal / open`, `C C C S`, `Per milestone`), Row 3 (`Internal / bugs`, `S C C H`, `Per escaped defect`), Row 4 (`Mixed / third-party`, `H S H H`, `Per tune or campaign`), Row 5 (`System-generated`, `H S S H`, `Continuous`).
  - *Vertical connectors and companion output row (`y = 322.0` to `385.0` pt):* A `1.15` pt solid ink downward arrow beneath the stack (`15.85` pt bare shaft, stopping `>= 1.00` pt clear at both ends, flanked by `on demand` and `generates`) enters a `1.10` pt dashed dark-gray white card (`Repository code (output)` / `Snapshot rebuilt when specs,` / `data, or constraints change`). A `1.00` pt dashed dark-gray horizontal arrow across the center gutter (`13.05` pt bare shaft) links it to a `#E5E5E2` shaded, `1.10` pt solid ink card (`Deployed release digest` / `Built artifact + config (never artifact alone)` / `Joins running bytes to lineage and grant IDs`), from which a `1.05` pt solid dark-gray upward arrow (`15.85` pt bare shaft, flanked by `digest links` and `to ledger rows`) points back to the rights ledger.
  - *Bottom takeaway banner (`x = 2.0` to `365.2` pt, `y = 393.5` to `423.5` pt):* `#E5E5E2` shaded box framed by a `1.20` pt solid ink border with a `5.0` pt solid accent left rail reading `Full ledger also tracks access, modify, and serve.` above `A digest proves identity; only a sourced grant records permission.`
  - *Legend and footer (`y = 432.0` to `475.0` pt):* `0.85` pt light-gray rule above two left-aligned legend rows (`Cell prompts:` decoding `C`, `S`, and `H`; `Stack notes:` decoding the diagonally hatched mixed third-party intake stripe and the dashed regenerable output box) and an italic footer: `Template only; illustrative prompts, not legal advice or ownership rulings. Mapped from Parts II to IV.`
- **The one thing to see:** The repository code is an output of the five-layer stack, and every layer needs separate per-action rights fields because mixed origins enter at different cadences.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch20_asset_stack.py`. Do not redraw or relabel; change the generator.
"""


# ---------------------------------------------------------------------------
# Pure-vector drawing helpers (all non-zero strokes strictly >= 0.85 pt)
# ---------------------------------------------------------------------------
def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit an opaque filled rectangle with no stroke."""
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Return 45-degree (/) diagonal line segments clipped analytically to a rectangle.

    ``step`` is the perpendicular spacing between adjacent lines (pt).
    """
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.80, f"hatch stroke below 0.80 pt: {sw}"
    dc = step * math.sqrt(2.0)
    x0, y0, x1, y1 = x, y, x + w, y + h
    c_min = x0 + y0
    c_max = x1 + y1
    segs: list[str] = []
    c = c_min + dc * 0.45
    while c < c_max:
        pts: list[tuple[float, float]] = []
        # Intersect X + Y = c with each rectangle side.
        ya = c - x0
        if y0 <= ya <= y1:
            pts.append((x0, ya))
        yb = c - x1
        if y0 <= yb <= y1:
            pts.append((x1, yb))
        xa = c - y0
        if x0 < xa < x1:
            pts.append((xa, y0))
        xb = c - y1
        if x0 < xb < x1:
            pts.append((xb, y1))
        if len(pts) >= 2:
            # Deduplicate near-identical corner hits.
            p_start = pts[0]
            p_end = max(pts[1:], key=lambda p: math.hypot(p[0] - p_start[0], p[1] - p_start[1]))
            if math.hypot(p_end[0] - p_start[0], p_end[1] - p_start[1]) >= 1.1:
                segs.append(
                    f'<line x1="{p_start[0]:.2f}" y1="{p_start[1]:.2f}" '
                    f'x2="{p_end[0]:.2f}" y2="{p_end[1]:.2f}" '
                    f'stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="butt"/>'
                )
        c += dc
    return segs


def h_arrow_right(
    x_left_ink: float,
    x_right_ink: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.05,
    dash: str = "",
    clear: float = 0.95,
    head_len: float = 4.80,
    head_half_h: float = 2.40,
) -> list[str]:
    """Horizontal rightward arrow with verified outer-ink clearance and bare shaft >= 12 pt."""
    assert clear >= 0.70, f"clearance below 0.70 pt: {clear}"
    assert sw >= 0.80, f"arrow stroke below 0.80 pt: {sw}"
    x1 = x_left_ink + clear
    x_tip = x_right_ink - clear
    x_base = x_tip - head_len
    bare = x_base - x1
    assert bare >= 12.0, f"horizontal bare shaft too short: {bare:.2f} pt"
    # Overlap shaft end slightly inside the solid triangle base so zoom shows no gap.
    shaft = line(x1, y, x_base + 0.45, y, stroke=stroke, sw=sw, dash=dash)
    head_d = (
        f"M{x_tip:.2f},{y:.2f} "
        f"L{x_base:.2f},{y - head_half_h:.2f} "
        f"L{x_base:.2f},{y + head_half_h:.2f} Z"
    )
    head = f'<path d="{head_d}" fill="{stroke}" stroke="none"/>'
    return [shaft, head]


def v_arrow(
    x: float,
    y_top_ink: float,
    y_bot_ink: float,
    direction: str = "down",
    stroke: str = INK,
    sw: float = 1.10,
    clear: float = 1.00,
    head_len: float = 5.00,
    head_half_w: float = 2.60,
) -> list[str]:
    """Vertical arrow (up or down) with verified outer-ink clearance and bare shaft >= 12 pt."""
    assert direction in ("down", "up")
    assert clear >= 0.70, f"clearance below 0.70 pt: {clear}"
    assert sw >= 0.80, f"arrow stroke below 0.80 pt: {sw}"
    y1 = y_top_ink + clear
    y2 = y_bot_ink - clear
    bare = (y2 - y1) - head_len
    assert bare >= 12.0, f"vertical bare shaft too short: {bare:.2f} pt"
    if direction == "down":
        y_base = y2 - head_len
        shaft = line(x, y1, x, y_base + 0.45, stroke=stroke, sw=sw)
        head_d = (
            f"M{x:.2f},{y2:.2f} "
            f"L{x - head_half_w:.2f},{y_base:.2f} "
            f"L{x + head_half_w:.2f},{y_base:.2f} Z"
        )
    else:
        y_base = y1 + head_len
        shaft = line(x, y2, x, y_base - 0.45, stroke=stroke, sw=sw)
        head_d = (
            f"M{x:.2f},{y1:.2f} "
            f"L{x - head_half_w:.2f},{y_base:.2f} "
            f"L{x + head_half_w:.2f},{y_base:.2f} Z"
        )
    head = f'<path d="{head_d}" fill="{stroke}" stroke="none"/>'
    return [shaft, head]


def prompt_glyph(cx: float, cy: float, code: str, r: float = 4.4) -> list[str]:
    """Draw one B&W-distinct template check glyph centered at (cx, cy).

    C: solid filled ink circle (verify written grant)
    S: left accent / right white vertically split circle rimmed and bisected in ink
    H: open white diamond with bold ink stroke (hold if unknown)
    """
    out: list[str] = []
    if code == "C":
        out.append(
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
            f'fill="{INK}" stroke="{INK}" stroke-width="0.85"/>'
        )
    elif code == "S":
        # Full opaque white circle, accent left semicircle overlay, black bisecting chord and rim.
        out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="none"/>')
        left_semi = (
            f"M{cx:.2f},{cy - r:.2f} "
            f"A{r:.2f},{r:.2f} 0 0,0 {cx:.2f},{cy + r:.2f} Z"
        )
        out.append(f'<path d="{left_semi}" fill="{ACCENT}" stroke="none"/>')
        out.append(line(cx, cy - r, cx, cy + r, stroke=INK, sw=0.85))
        out.append(
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
            f'fill="none" stroke="{INK}" stroke-width="1.05"/>'
        )
    elif code == "H":
        d_half = r + 0.75
        diamond = (
            f"M{cx:.2f},{cy - d_half:.2f} "
            f"L{cx + d_half:.2f},{cy:.2f} "
            f"L{cx:.2f},{cy + d_half:.2f} "
            f"L{cx - d_half:.2f},{cy:.2f} Z"
        )
        out.append(path(diamond, stroke=INK, sw=1.20, fill=PAPER))
    else:
        raise ValueError(f"Unknown template glyph code: {code!r}")
    return out


def draw_diamond_marker(cx: float, cy: float, rx: float, ry: float, fill: str = ACCENT) -> str:
    d = (
        f"M{cx:.2f},{cy - ry:.2f} "
        f"L{cx + rx:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + ry:.2f} "
        f"L{cx - rx:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=INK, sw=0.85, fill=fill)


# ---------------------------------------------------------------------------
# Main SVG assembly
# ---------------------------------------------------------------------------
def draw() -> str:
    body: list[str] = []

    # 1. Opaque white paper backdrop (required for KDP print export).
    body.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # 2. Editorial header block.
    body.append(text(ML, 18.2, TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))

    pill_w, pill_h = 77.0, 14.5
    pill_x = GRID_R - pill_w
    pill_y = 7.2
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=2.4, dash="3.2,1.8"))
    body.append(text(pill_x + pill_w / 2.0, pill_y + 9.9, "Template exhibit", size=8.0, weight="bold", fill=GRAY_DARK))

    subtitle = "Five generator layers paired with per-component rights fields (operating concept, not legal advice)"
    body.append(text(ML, 31.6, subtitle, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(ML, 39.0, GRID_R, 39.0, stroke=INK, sw=1.25))

    # 3. Aligned panel eyebrows and weighted accent/ink divider rules.
    eyebrow_y = 55.2
    under_y = 60.5
    body.append(text(STACK_X, eyebrow_y, "Dynamic IP asset stack", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(line(STACK_X, under_y, STACK_R, under_y, stroke=ACCENT, sw=1.45))
    body.append(draw_diamond_marker(STACK_X + STACK_W / 2.0, under_y, 3.4, 2.5, fill=ACCENT))

    body.append(text(GRID_X, eyebrow_y, "Per-component rights ledger", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(GRID_R, eyebrow_y, "one row per artifact", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))
    body.append(line(GRID_X, under_y, GRID_R, under_y, stroke=INK, sw=1.20))

    # 4. Column boundary computation for the six-column ledger.
    col_x: list[float] = [GRID_X]
    for _, cw in COL_SPECS:
        col_x.append(round(col_x[-1] + cw, 2))
    assert abs(col_x[-1] - GRID_R) < 1e-6
    col_cx = [round((col_x[i] + col_x[i + 1]) / 2.0, 2) for i in range(len(COL_SPECS))]

    # 5. Left roof header (inverted black cap, 2.0 pt crisp white reveal above Layer 1's accent border).
    cap_h = HDR_H - 2.0  # 32.0 pt (y = 68.0 to 100.0)
    body.append(rect(STACK_X, HDR_TOP, STACK_W, cap_h, fill=INK, stroke=INK, sw=1.10))
    body.append(
        text(STACK_X + STACK_W / 2.0, HDR_TOP + 13.0, "Retained generator layers", size=8.1, weight="bold", fill=PAPER)
    )
    body.append(
        text(STACK_X + STACK_W / 2.0, HDR_TOP + 24.4, "Layers 1 to 5 (durable asset)", size=8.0, fill=PAPER)
    )

    # 6. Right ledger column headers (y = 68.0 to 102.0 pt).
    # Origin merged full-height header
    body.append(rect(col_x[0], HDR_TOP, COL_SPECS[0][1], HDR_H, fill=SHADE, stroke=INK, sw=1.00))
    body.append(text(col_cx[0], HDR_TOP + 14.5, "Origin", size=8.0, weight="bold", fill=INK))
    body.append(text(col_cx[0], HDR_TOP + 25.0, "(source)", size=8.0, fill=INK))

    # Super-header over Train, Retain, Transfer, Distrib.
    act_x = col_x[1]
    act_w = round(col_x[5] - col_x[1], 2)  # 125.0 pt
    body.append(rect(act_x, HDR_TOP, act_w, SUPER_H, fill=INK, stroke=INK, sw=1.00))
    body.append(text(act_x + act_w / 2.0, HDR_TOP + 10.4, "Core action checks", size=8.0, weight="bold", fill=PAPER))

    # Four individual action column sub-headers
    sub_y = HDR_TOP + SUPER_H
    for idx in range(1, 5):
        label, cw = COL_SPECS[idx]
        body.append(rect(col_x[idx], sub_y, cw, SUB_H, fill=SHADE, stroke=INK, sw=0.85))
        body.append(text(col_cx[idx], sub_y + 12.1, label, size=8.0, weight="bold", fill=INK))

    # Cadence merged full-height header
    body.append(rect(col_x[5], HDR_TOP, COL_SPECS[5][1], HDR_H, fill=SHADE, stroke=INK, sw=1.00))
    body.append(text(col_cx[5], HDR_TOP + 14.5, "Cadence", size=8.0, weight="bold", fill=INK))
    body.append(text(col_cx[5], HDR_TOP + 25.0, "(updates)", size=8.0, fill=INK))

    # 7. Five aligned horizontal rows: left stack layers + center arrows + right ledger rows.
    # Draw right-panel cell backgrounds first so borders render crisply above fills.
    for i, row in enumerate(ROWS):
        ry = HDR_BOT + i * ROW_H
        is_mixed = row["kind"] == "hatched_mixed"
        side_fill = SHADE if is_mixed else PAPER
        body.append(fill_rect(col_x[0], ry, COL_SPECS[0][1], ROW_H, side_fill))
        body.append(fill_rect(act_x, ry, act_w, ROW_H, PAPER))
        body.append(fill_rect(col_x[5], ry, COL_SPECS[5][1], ROW_H, side_fill))

    # Subtle vertical grid rules inside the four action columns.
    for idx in (2, 3, 4):
        body.append(line(col_x[idx], HDR_BOT, col_x[idx], GRID_BOT, stroke=GRAY_LIGHT, sw=0.85))

    # Horizontal row divider rules across the right ledger grid.
    for i in range(1, N_ROWS):
        ry = HDR_BOT + i * ROW_H
        # Slightly firmer ink boundaries framing Row 4 (mixed third-party layer).
        is_mixed_edge = i in (3, 4)
        body.append(
            line(
                GRID_X,
                ry,
                GRID_R,
                ry,
                stroke=INK if is_mixed_edge else GRAY_DARK,
                sw=1.00 if is_mixed_edge else 0.85,
            )
        )

    # Stronger vertical group rails bracketing Core action checks from header through Row 5.
    body.append(line(col_x[1], HDR_TOP, col_x[1], GRID_BOT, stroke=INK, sw=1.00))
    body.append(line(col_x[5], HDR_TOP, col_x[5], GRID_BOT, stroke=INK, sw=1.00))
    # Header/body baseline rule across the right ledger.
    body.append(line(GRID_X, HDR_BOT, GRID_R, HDR_BOT, stroke=INK, sw=1.10))

    # Populate right-panel row contents (Origin, 4 action glyphs + codes, Cadence).
    for i, row in enumerate(ROWS):
        ry = HDR_BOT + i * ROW_H
        cy = ry + ROW_H / 2.0

        origin_lines: list[str] = row["origin"]  # type: ignore[assignment]
        if len(origin_lines) == 1:
            body.append(text(col_cx[0], cy + 2.7, origin_lines[0], size=8.0, fill=INK))
        else:
            body.append(text(col_cx[0], cy - 2.1, origin_lines[0], size=8.0, fill=INK))
            body.append(text(col_cx[0], cy + 8.3, origin_lines[1], size=8.0, fill=INK))

        checks: tuple[str, str, str, str] = row["checks"]  # type: ignore[assignment]
        for j, code in enumerate(checks):
            cx = col_cx[1 + j]
            body.extend(prompt_glyph(cx, cy - 4.8, code, r=4.35))
            body.append(text(cx, cy + 10.6, code, size=8.0, weight="bold", fill=INK))

        cadence_lines: list[str] = row["cadence"]  # type: ignore[assignment]
        if len(cadence_lines) == 1:
            body.append(text(col_cx[5], cy + 2.7, cadence_lines[0], size=8.0, fill=INK))
        else:
            body.append(text(col_cx[5], cy - 2.1, cadence_lines[0], size=8.0, fill=INK))
            body.append(text(col_cx[5], cy + 8.3, cadence_lines[1], size=8.0, fill=INK))

    # Outer mitered frame of the right ledger grid drawn last for crisp corners.
    grid_outer_sw = 1.15
    body.append(rect(GRID_X, HDR_TOP, GRID_W, HDR_H + N_ROWS * ROW_H, fill="none", stroke=INK, sw=grid_outer_sw))

    # Draw left stack layers 2..5 first, then Layer 1 last so its bold accent frame sits cleanest on top.
    badge_x = STACK_X + 10.2  # 12.2 pt (clears even Layer 4's 7.5 pt hatched rail by 2.7 pt)
    badge_s = 12.2
    title_x = badge_x + badge_s + 3.4  # 27.8 pt (leaves 98.0+ pt inside STACK_R = 128.5)
    sub_x = badge_x  # 12.2 pt (shared Swiss left text track across all five slabs)

    for i in (1, 2, 3, 4, 0):
        row = ROWS[i]
        kind = str(row["kind"])
        ry = HDR_BOT + i * ROW_H
        slab_fill = SHADE if kind == "foundation" else PAPER
        body.append(fill_rect(STACK_X, ry, STACK_W, ROW_H, slab_fill))

        # Left identity rail (redundant luminance, weight, and 45-degree hatch encoding).
        rail_w = 7.5 if kind == "hatched_mixed" else 4.8
        if kind == "accent_top":
            body.append(fill_rect(STACK_X, ry, rail_w, ROW_H, ACCENT))
            body.append(line(STACK_X + rail_w, ry, STACK_X + rail_w, ry + ROW_H, stroke=INK, sw=0.85))
        elif kind == "ink_solid":
            body.append(fill_rect(STACK_X, ry, rail_w, ROW_H, INK))
        elif kind == "mid_rail":
            body.append(fill_rect(STACK_X, ry, rail_w, ROW_H, SHADE))
            body.append(line(STACK_X + rail_w, ry, STACK_X + rail_w, ry + ROW_H, stroke=INK, sw=0.85))
        elif kind == "hatched_mixed":
            body.append(fill_rect(STACK_X, ry, rail_w, ROW_H, SHADE))
            body.extend(
                clip_diag_hatch(
                    STACK_X + 0.50,
                    ry + 0.50,
                    rail_w - 0.95,
                    ROW_H - 1.00,
                    step=5.0,
                    stroke=GRAY_DARK,
                    sw=0.85,
                )
            )
            body.append(line(STACK_X + rail_w, ry, STACK_X + rail_w, ry + ROW_H, stroke=INK, sw=0.90))
        elif kind == "foundation":
            body.append(fill_rect(STACK_X, ry, rail_w, ROW_H, GRAY_DARK))
            body.append(line(STACK_X + rail_w, ry, STACK_X + rail_w, ry + ROW_H, stroke=INK, sw=0.85))

        # Outer slab border (progressive from 1.50 pt double-echo accent at top to 1.05 pt ink below).
        if kind == "accent_top":
            body.append(rect(STACK_X, ry, STACK_W, ROW_H, fill="none", stroke=ACCENT, sw=1.50))
            # Inset accent echo lines along top, right, and bottom inside the content field (B&W double frame).
            body.append(
                rect(
                    STACK_X + rail_w + 2.0,
                    ry + 2.1,
                    STACK_W - rail_w - 4.1,
                    ROW_H - 4.2,
                    fill="none",
                    stroke=ACCENT,
                    sw=0.85,
                )
            )
        elif kind == "ink_solid":
            body.append(rect(STACK_X, ry, STACK_W, ROW_H, fill="none", stroke=INK, sw=1.20))
        elif kind == "mid_rail":
            body.append(rect(STACK_X, ry, STACK_W, ROW_H, fill="none", stroke=INK, sw=1.10))
        elif kind == "hatched_mixed":
            body.append(rect(STACK_X, ry, STACK_W, ROW_H, fill="none", stroke=INK, sw=1.15))
        elif kind == "foundation":
            body.append(rect(STACK_X, ry, STACK_W, ROW_H, fill="none", stroke=INK, sw=1.10))

        # Numbered badge (progressive fill and border encoding matching row tier).
        by = ry + (5.2 if kind == "accent_top" else 4.6)
        b_cx = badge_x + badge_s / 2.0
        b_bl = by + 8.9
        num_str = str(row["num"])
        if kind == "accent_top":
            body.append(rect(badge_x, by, badge_s, badge_s, fill=ACCENT, stroke=INK, sw=0.90, rx=1.4))
            body.append(text(b_cx, b_bl, num_str, size=8.0, weight="bold", fill=PAPER))
        elif kind == "ink_solid":
            body.append(rect(badge_x, by, badge_s, badge_s, fill=INK, stroke=INK, sw=0.90, rx=1.4))
            body.append(text(b_cx, b_bl, num_str, size=8.0, weight="bold", fill=PAPER))
        elif kind == "mid_rail":
            body.append(rect(badge_x, by, badge_s, badge_s, fill=PAPER, stroke=INK, sw=1.15, rx=1.4))
            body.append(text(b_cx, b_bl, num_str, size=8.0, weight="bold", fill=INK))
        elif kind == "hatched_mixed":
            body.append(
                rect(badge_x, by, badge_s, badge_s, fill=SHADE, stroke=INK, sw=0.95, rx=1.4, dash="2.4,1.3")
            )
            body.append(text(b_cx, b_bl, num_str, size=8.0, weight="bold", fill=INK))
        elif kind == "foundation":
            body.append(rect(badge_x, by, badge_s, badge_s, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=1.4))
            body.append(text(b_cx, b_bl, num_str, size=8.0, weight="bold", fill=INK))

        # Horizontal sentence-case text lines (high-contrast INK on shaded Layer 5).
        stage_fill = INK if kind == "foundation" else GRAY_DARK
        title_bl = b_bl
        art_bl = ry + (27.4 if kind == "accent_top" else 26.8)
        stg_bl = ry + (37.6 if kind == "accent_top" else 37.3)
        body.append(text(title_x, title_bl, str(row["title"]), size=8.1, weight="bold", fill=INK, anchor="start"))
        body.append(text(sub_x, art_bl, str(row["artifacts"]), size=8.0, fill=INK, anchor="start"))
        body.append(text(sub_x, stg_bl, str(row["stages"]), size=8.0, style="italic", fill=stage_fill, anchor="start"))

    # Five horizontal mapping arrows spanning the 21.2 pt center gutter (bare shaft = 13.05 pt).
    # Use the widest outer half-stroke (Layer 1: 1.50 / 2 = 0.75 pt) so all five tails align vertically.
    left_arrow_ink = STACK_R + 0.75  # 129.25 pt
    right_arrow_ink = GRID_X - grid_outer_sw / 2.0  # 149.125 pt
    for i in range(N_ROWS):
        cy = HDR_BOT + i * ROW_H + ROW_H / 2.0
        body.extend(
            h_arrow_right(
                left_arrow_ink,
                right_arrow_ink,
                cy,
                stroke=INK,
                sw=1.05,
                clear=1.00,
                head_len=4.80,
                head_half_h=2.40,
            )
        )

    # 8. Vertical transition corridor (y = 322.0 to 346.0 pt, bare shafts = 15.85 pt).
    stack_cx = STACK_X + STACK_W / 2.0  # 65.25 pt
    grid_cx = GRID_X + GRID_W / 2.0  # 257.45 pt
    top_ink_y = GRID_BOT + grid_outer_sw / 2.0  # 322.575 pt
    out_sw = 1.10
    bot_ink_y = OUT_TOP - out_sw / 2.0  # 345.45 pt

    body.extend(v_arrow(stack_cx, top_ink_y, bot_ink_y, direction="down", stroke=INK, sw=1.15, clear=1.00))
    body.append(text(stack_cx - 6.2, 336.5, "on demand", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))
    body.append(text(stack_cx + 6.2, 336.5, "generates", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.extend(v_arrow(grid_cx, top_ink_y, bot_ink_y, direction="up", stroke=GRAY_DARK, sw=1.05, clear=1.00))
    body.append(text(grid_cx - 6.2, 336.5, "digest links", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(grid_cx + 6.2, 336.5, "to ledger rows", size=8.0, fill=GRAY_DARK, anchor="start"))

    # 9. Companion output snapshot and deployed release digest cards (y = 346.0 to 385.0 pt).
    body.append(rect(STACK_X, OUT_TOP, STACK_W, OUT_H, fill=PAPER, stroke=GRAY_DARK, sw=out_sw, rx=2.5, dash="4.2,2.2"))
    body.append(text(stack_cx, OUT_TOP + 13.0, "Repository code (output)", size=8.2, weight="bold", fill=INK))
    body.append(text(stack_cx, OUT_TOP + 23.6, "Snapshot rebuilt when specs,", size=8.0, fill=GRAY_DARK))
    body.append(text(stack_cx, OUT_TOP + 33.4, "data, or constraints change", size=8.0, fill=GRAY_DARK))

    body.extend(
        h_arrow_right(
            left_arrow_ink,
            right_arrow_ink,
            OUT_TOP + OUT_H / 2.0,
            stroke=GRAY_DARK,
            sw=1.00,
            dash="3.0,1.8",
            clear=1.00,
            head_len=4.80,
            head_half_h=2.35,
        )
    )

    body.append(rect(GRID_X, OUT_TOP, GRID_W, OUT_H, fill=SHADE, stroke=INK, sw=out_sw))
    body.append(text(grid_cx, OUT_TOP + 13.0, "Deployed release digest", size=8.2, weight="bold", fill=INK))
    body.append(text(grid_cx, OUT_TOP + 23.6, "Built artifact + config (never artifact alone)", size=8.0, fill=INK))
    body.append(
        text(grid_cx, OUT_TOP + 33.4, "Joins running bytes to lineage and grant IDs", size=8.0, style="italic", fill=INK)
    )

    # 10. Full-width key-rule takeaway banner (y = 393.5 to 423.5 pt).
    b_rail_w = 5.0
    body.append(fill_rect(ML, BANNER_TOP, USABLE_W, BANNER_H, SHADE))
    body.append(fill_rect(ML, BANNER_TOP, b_rail_w, BANNER_H, ACCENT))
    body.append(line(ML + b_rail_w, BANNER_TOP, ML + b_rail_w, BANNER_BOT, stroke=INK, sw=0.85))
    body.append(rect(ML, BANNER_TOP, USABLE_W, BANNER_H, fill="none", stroke=INK, sw=1.20))

    banner_cx = ML + b_rail_w + (USABLE_W - b_rail_w) / 2.0
    body.append(
        text(
            banner_cx,
            BANNER_TOP + 12.2,
            "Full ledger also tracks access, modify, and serve.",
            size=8.2,
            weight="bold",
            fill=INK,
        )
    )
    body.append(
        text(
            banner_cx,
            BANNER_TOP + 23.6,
            "A digest proves identity; only a sourced grant records permission.",
            size=8.0,
            fill=INK,
        )
    )

    # 11. Light divider rule, two aligned legend rows, and non-legal-advice footer.
    body.append(line(ML, 432.0, GRID_R, 432.0, stroke=GRAY_LIGHT, sw=0.85))

    # Legend row 1: template cell glyphs.
    leg1_bl = 444.8
    leg1_cy = 442.1
    body.append(text(ML, leg1_bl, "Cell prompts:", size=8.0, weight="bold", fill=INK, anchor="start"))

    g1_cx = 64.5
    body.extend(prompt_glyph(g1_cx, leg1_cy, "C", r=3.9))
    body.append(text(g1_cx + 7.6, leg1_bl, "C", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(g1_cx + 15.8, leg1_bl, "Verify written grant", size=8.0, fill=INK, anchor="start"))

    g2_cx = 171.0
    body.extend(prompt_glyph(g2_cx, leg1_cy, "S", r=3.9))
    body.append(text(g2_cx + 7.6, leg1_bl, "S", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(g2_cx + 14.6, leg1_bl, "Scoped / conditional", size=8.0, fill=INK, anchor="start"))

    g3_cx = 278.5
    body.extend(prompt_glyph(g3_cx, leg1_cy, "H", r=3.9))
    body.append(text(g3_cx + 8.0, leg1_bl, "H", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(g3_cx + 16.8, leg1_bl, "Hold if unknown", size=8.0, fill=INK, anchor="start"))

    # Legend row 2: structural edge encodings aligned on the exact swatch left edge (x = 60.6).
    leg2_bl = 459.4
    sw_w, sw_h = 10.5, 8.6
    sw_y = leg2_bl - 6.8
    body.append(text(ML, leg2_bl, "Stack notes:", size=8.0, weight="bold", fill=INK, anchor="start"))

    s1_x = 60.4
    body.append(fill_rect(s1_x, sw_y, sw_w, sw_h, SHADE))
    body.extend(clip_diag_hatch(s1_x + 0.45, sw_y + 0.45, sw_w - 0.90, sw_h - 0.90, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(s1_x, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.90))
    body.append(text(s1_x + sw_w + 5.2, leg2_bl, "Mixed third-party intake (layer 4)", size=8.0, fill=INK, anchor="start"))

    s2_x = 205.5
    body.append(rect(s2_x, sw_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=1.4, dash="3.0,1.6"))
    body.append(
        text(s2_x + sw_w + 5.2, leg2_bl, "Regenerable output (not the stack)", size=8.0, fill=INK, anchor="start")
    )

    # Quiet italic footer.
    footer = (
        "Template only; illustrative prompts, not legal advice or ownership rulings. "
        "Mapped from Parts II to IV."
    )
    body.append(text(ML, 473.2, footer, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Em dash found inside SVG source"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Disallowed quote or brace in Alt text"
    assert "<image" not in out, "Raster image tag found inside SVG source"
    _ = escape  # explicit import parity check
    return out


def main() -> int:
    dest = FIGURES / "ch20" / "fig-20-2-asset-stack-rights-ledger"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found inside spec markdown"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch20_asset_stack: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
