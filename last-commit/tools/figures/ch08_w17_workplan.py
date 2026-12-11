#!/usr/bin/env python3
"""Draw Figure 8-4: Constructed contract W-17 and its seven-leaf linted workplan.

Chapter 8 signature exhibit (Section 8.5.1, From Contract to Workplan) for
*The Last Commit*, rendered as a pure-vector, Amazon KDP monochrome-safe
single-page card using tools/figures/theme.py.

Design and print geometry (72 pt = 1 in):
- Exact printed text width W = 367.2 pt (5.10 in); height H = 532.0 pt (7.39 in),
  comfortably under both the 540.0 pt card target and the 545.0 pt ceiling so
  the exhibit and its one-sentence caption fit on one 7.00 x 10.00 in page.
- Opaque white PAPER backdrop (stroke="none", sw=0) beneath a crisp 1.40 pt INK
  outer frame echoing Chapter 7's Contract W-17 signature exhibit.
- Single typeface: Linux Biolinum O only; every text element >= 8.0 pt; zero
  Unicode em dashes (U+2014) in visible text, caption, alt text, or spec.
- Every non-zero stroke-width >= 0.85 pt (strictly clearing KDP's 0.75 pt floor
  and the 0.80 pt figure threshold with rounding headroom).
- Zero raster <image> elements; diagonal hatching drawn with explicit clipped
  lines in user coordinates (step = 5.2 pt, sw = 0.85 pt).
- Crossing-free arrows throughout, with every visible bare arrow shaft >= 13 pt
  and every arrowhead tip stopping 0.75 to 0.95 pt clear of target outer strokes.
- Monochrome-safe redundant encoding across tiers, arrow semantics, and status
  rows so no meaning depends on ACCENT versus GRAY_DARK hue alone.

Constructed example (The Lab); no real system, ledger metrics, clock times,
dates, host paths, vendor or model names, or private identifiers appear.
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

FIG_ID = "fig-08-4"
TITLE = "Constructed contract W-17 and its seven-leaf linted workplan"
CAPTION = (
    "Figure 8-4. Constructed contract W-17 mapped side by side to its "
    "seven-leaf workplan, showing owned paths, checks, starting tiers, and lint pass."
)
ALT = (
    "Framed side-by-side pure-vector diagram with a dark top banner reading The Lab "
    "constructed, Order W-17, and Constructed; not evidence. A shaded top strip shows "
    "a read-only frontier-tier planner box connected by a horizontal arrow labeled "
    "after lint to a human reviewer box for product owner or engineer. Below, the left "
    "column titled Contract W-17 stacks five numbered contract groups in workflow "
    "order above a shaded parent-order rule footer: 1, Read-only queue, leave queue "
    "unchanged; 2, Miss detection and customer time zone, events in UTC with customer "
    "zone deadlines and flag likely deadline misses; 3, Warn once, per attempt, "
    "revision, and recipient with no reset; 4, Sink record and reconcile before any "
    "retry; 5, CSV bytes unchanged and no deploy, refuse deploy via grant; and the "
    "footer covering all five groups and the authority grant, signed by the product "
    "owner. Seven parallel dashed horizontal arrows cross the center gutter with no "
    "crossings to seven leaf cards on the right titled Linted workplan draft 3. Six "
    "producer leaves carry single-bordered open white pills labeled small: W-17-1 "
    "Queue reader in wave 1 owning queue-reader/ with read-only fixture check; W-17-2 "
    "Zone resolver in wave 1 owning zone-resolver/ with cross-zone unit suite; W-17-3 "
    "Delivery predictor in wave 2 after 1 and 2 owning predictor/ with lateness suite "
    "and a dashed badge noting UTC fix in review; W-17-4 Warning ledger in wave 1 "
    "owning notify-ledger/ with dedup and non-reset suite; W-17-5 Sink notifier in "
    "wave 1 owning sink-client/ with unconfirmed-delivery suite; and W-17-6 CSV parity "
    "guard in wave 1 owning csv-parity/ with byte-compare check. Beneath a dashed wave "
    "divider, a double-bordered seventh card for W-17-7 Integration order in wave 3 "
    "after 3, 4, 5, and 6 owns service-wire/, runs the end-to-end contract suite, "
    "carries a double-bordered inverted accent pill labeled mid, and notes written "
    "rationale for mid tier. On the far right, two non-overlapping orthogonal DAG "
    "dependency rails route without crossings: a solid black inner rail merges W-17-1 "
    "and W-17-2 into W-17-3, and a heavier solid accent outer rail merges W-17-3 "
    "through W-17-6 into W-17-7. A two-band full-width status strip at the bottom of "
    "the frame carries a top row with a checkmark badge stating Static lint draft 3 "
    "PASS, DAG acyclic, 7 disjoint write paths, and 7 declared checks, and a shaded "
    "bottom row with a diagonally hatched left rail, a cross icon noting 2 earlier "
    "drafts rejected for path clash and missing check, and a diamond exclamation icon "
    "noting 1 UTC bug caught in review on W-17-3. A two-row legend below the frame "
    "keys the small and mid tier pills and the three arrow styles."
)

SPEC = """# Figure 8-4: {title}

- **Figure ID:** {fig_id} (Figure 8-4)
- **Title:** {title}
- **Kind:** side-by-side contract-to-DAG mapping exhibit (The Lab, constructed), drawn as a pure-vector single-page card
- **Section:** 8.5.1 (`s05-from-contract-to-workplan.md`; Chapter 8 signature exhibit)
- **Purpose:** link one condensed executable contract directly to seven disjoint, independently checked, tier-assigned workplan leaves, their topological wave dependencies, and the passing static lint and human-review status strip
- **Data:** illustrative / constructed; Lab order W-17 fixed facts (`docs/02-spine.md`, `records/ch07.handoff-agy.md`, `cards/lab-station-08.md`, and `records/ch08.plan-agy.md` lines 80-89). Module paths and starting tiers are constructed; no real system, empirical measurement, clock time, date, or ledger ID.
- **Elements:** framed single-page vector card sized at {width:.1f} pt wide by {height:.1f} pt tall (5.10 in by {height_in:.2f} in, clearing both 540.0 pt and 545.0 pt limits so figure and caption sit together on one 7.00 x 10.00 in Amazon KDP page); opaque white backdrop beneath a 1.40 pt ink outer frame; inverted dark banner reading The Lab (constructed), Order W-17, and Constructed; not evidence underlined by a 2.0 pt accent rule; top shaded governance strip pairing a read-only frontier-tier planner box with a product owner / engineer reviewer box linked by a solid horizontal arrow labeled after lint (bare shaft {gov_bare:.1f} pt); left column titled Contract W-17 (106.0 pt wide) listing five condensed obligation, constraint, and non-goal groups aligned top to bottom with workflow leaves (1. Read-only queue; 2. Miss detection and customer time zone; 3. Warn once; 4. Sink record and reconcile; 5. CSV bytes unchanged; no deploy) plus a tinted parent-order rule footer covering all five groups and the authority grant (signed by the product owner); center mapping gutter (24.0 pt wide) carrying seven strictly parallel dashed gray horizontal arrows (zero crossings, bare straight shafts {map_bare:.1f} pt minimum, arrowhead tips stopping 0.75 pt clear of target strokes); right column titled Linted workplan (draft 3) (191.5 pt wide) stacking six producer leaf cards (W-17-1 Queue reader, W-17-2 Zone resolver, W-17-3 Delivery predictor with dashed UTC fix in review callout badge, W-17-4 Warning ledger, W-17-5 Sink notifier, W-17-6 CSV parity guard; 5 in wave 1 and 1 in wave 2, each with exclusive owned write path, declared check, and open single-bordered small tier pill) separated by a dashed divider from the focal double-bordered integration card (W-17-7 Integration order in wave 3 owning service-wire/, end-to-end contract suite, written rationale note, and double-bordered inverted accent mid tier pill); far-right DAG dependency gutter (31.7 pt wide) hosting two vertically and horizontally disjoint orthogonal merge buses with filled junction dots and zero crossings (solid 1.00 pt ink inner rail merging W-17-1 and W-17-2 into upper W-17-3 with {bus1_bare:.1f} pt horizontal entry bare shaft; heavier solid 1.35 pt accent outer rail merging lower W-17-3 through W-17-6 into W-17-7 with {bus2_bare:.1f} pt horizontal entry bare shaft); two-band bottom status strip showing a top row (checkmark badge, solid accent left bar, inverted PASS tag, DAG acyclic, 7 disjoint write paths, 7 declared checks) and a shaded bottom row (6.6 pt clipped diagonal-hatch left rail with step 5.2 pt and stroke 0.85 pt, cross icon for 2 earlier drafts rejected for path clash and missing check, diamond exclamation icon for 1 UTC bug caught in review on W-17-3); two-row monochrome-safe legend beneath the outer frame. All text uses Linux Biolinum O at >= 8.0 pt; all non-zero strokes are >= 0.85 pt; zero em dashes and zero raster images.
- **The one thing to see:** Every line of Contract W-17 maps to seven non-overlapping, independently checked leaves, and lint certifies graph shape while human review catches semantic zone bugs.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch08_w17_workplan.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, (
    "Metadata must not contain em dashes"
)

# ---------------------------------------------------------------------------
# Geometry constants (typographic points; 72 pt = 1 in)
# ---------------------------------------------------------------------------
W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in exact)
FX = 1.6
FY = 1.6
FW = W - 2.0 * FX  # 364.0 pt (x = 1.6 .. 365.6)

# Vertical skeleton
BANNER_H = 19.0
ACCENT_BAR_H = 2.0
GOV_H = 31.0
TOP_PAD = 6.4
COL_HDR_H = 17.5
PRE_CARD_GAP = 5.0

CARD_H = 42.0
CARD_GAP = 6.2
INTEG_GAP = 9.5
CARD7_H = 56.0

PRE_STATUS_GAP = 9.0
STATUS_R1_H = 24.0
STATUS_R2_H = 23.0
STATUS_H = STATUS_R1_H + STATUS_R2_H  # 47.0 pt
FRAME_BOT_PAD = 7.0

LEG_GAP = 6.5
LEG_H = 27.0
CANVAS_BOT_PAD = 4.5

# Horizontal skeleton inside outer frame (x = 7.0 .. 360.2, usable 353.2 pt)
INNER_L = 7.0
INNER_R = 360.2

CON_X = INNER_L
CON_W = 106.0
CON_R = CON_X + CON_W  # 113.0 pt

MAP_GAP = 24.0  # bare straight horizontal shafts > 14 pt

CARD_X = CON_R + MAP_GAP  # 137.0 pt
CARD_W = 191.5
CARD_R = CARD_X + CARD_W  # 328.5 pt

BUS1_X = 350.0  # Wave 1 -> Wave 2 (W-17-1, W-17-2 -> W-17-3)
BUS2_X = 357.2  # Wave 1/2 -> Wave 3 (W-17-3..6 -> W-17-7)

# theme.markers() uses markerWidth=7 on viewBox 0..10 with refX=9, so the arrow
# tip extends 0.70 pt past the path endpoint and the shaft hides 6.30 pt behind it.
HEAD_EXT = 0.70
HEAD_BACK = 6.30
TIP_CLEAR = 0.75  # white gap between arrow tip and outer ink edge of target rect

# ---------------------------------------------------------------------------
# Leaf data (constructed Lab order W-17; 5 wave-1 + 1 wave-2 + 1 wave-3)
# ---------------------------------------------------------------------------
LEAVES = [
    {
        "id": "W-17-1",
        "role": "Queue reader",
        "path": "queue-reader/",
        "check": "read-only fixture check",
        "wave_note": "wave 1",
        "tier": "small",
        "review_tag": None,
        "tier_note": None,
    },
    {
        "id": "W-17-2",
        "role": "Zone resolver",
        "path": "zone-resolver/",
        "check": "cross-zone unit suite",
        "wave_note": "wave 1",
        "tier": "small",
        "review_tag": None,
        "tier_note": None,
    },
    {
        "id": "W-17-3",
        "role": "Delivery predictor",
        "path": "predictor/",
        "check": "lateness suite",
        "wave_note": "wave 2: after 1, 2",
        "tier": "small",
        "review_tag": "UTC fix in review",
        "tier_note": None,
    },
    {
        "id": "W-17-4",
        "role": "Warning ledger",
        "path": "notify-ledger/",
        "check": "dedup and non-reset suite",
        "wave_note": "wave 1",
        "tier": "small",
        "review_tag": None,
        "tier_note": None,
    },
    {
        "id": "W-17-5",
        "role": "Sink notifier",
        "path": "sink-client/",
        "check": "unconfirmed-delivery suite",
        "wave_note": "wave 1",
        "tier": "small",
        "review_tag": None,
        "tier_note": None,
    },
    {
        "id": "W-17-6",
        "role": "CSV parity guard",
        "path": "csv-parity/",
        "check": "byte-compare check",
        "wave_note": "wave 1",
        "tier": "small",
        "review_tag": None,
        "tier_note": None,
    },
    {
        "id": "W-17-7",
        "role": "Integration order",
        "path": "service-wire/",
        "check": "end-to-end contract suite",
        "wave_note": "wave 3: after 3, 4, 5, 6",
        "tier": "mid",
        "review_tag": None,
        "tier_note": "written rationale for mid tier",
    },
]


# ---------------------------------------------------------------------------
# Small pure-vector helpers
# ---------------------------------------------------------------------------
def circle(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    if stroke == "none" or sw == 0.0:
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw:.2f}"/>'
    )


def rich_label(x: float, y: float, prefix: str, body_txt: str, size: float = 8.0,
               prefix_fill: str = GRAY_DARK, body_fill: str = INK,
               body_style: str = "normal", prefix_weight: str = "bold",
               body_weight: str = "normal", extra_dx: float = 0.0) -> str:
    """Emit a single-baseline mixed-weight <text> element using Linux Biolinum O.

    Place the separating space outside the child <tspan> tags (with optional dx)
    so librsvg does not collapse trailing whitespace at tspan boundaries while
    preserving normal word separation during PDF text extraction.
    """
    p_clean = prefix.rstrip(" ")
    b_clean = body_txt.lstrip(" ")
    dx_attr = f' dx="{extra_dx:.2f}"' if extra_dx else ""
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="Linux Biolinum O" '
        f'font-size="{size}" text-anchor="start" fill="{body_fill}">'
        f'<tspan font-weight="{prefix_weight}" fill="{prefix_fill}">{escape(p_clean)}</tspan>'
        f'&#160;<tspan{dx_attr} font-weight="{body_weight}" font-style="{body_style}" fill="{body_fill}">'
        f'{escape(b_clean)}</tspan></text>'
    )


def diagonal_hatch(clip_id: str, x: float, y: float, w: float, h: float,
                   step: float = 5.2, stroke: str = INK, sw: float = 0.85,
                   bg: str = TINT) -> list[str]:
    """Render clipped 45-degree diagonal hatching with true user-space stroke width."""
    elems = [
        f'<clipPath id="{clip_id}"><rect x="{x:.2f}" y="{y:.2f}" '
        f'width="{w:.2f}" height="{h:.2f}"/></clipPath>',
        rect(x, y, w, h, fill=bg, stroke="none", sw=0),
        f'<g clip-path="url(#{clip_id})">',
    ]
    start = -h
    end = w + h
    offset = start
    while offset <= end + 0.01:
        x1 = x + offset
        y1 = y + h
        x2 = x + offset + h
        y2 = y
        elems.append(line(x1, y1, x2, y2, stroke=stroke, sw=sw))
        offset += step
    elems.append("</g>")
    return elems


def tier_pill(right_x: float, cy: float, tier: str, pill_w: float = 34.0) -> list[str]:
    """Draw a monochrome-safe tier pill aligned to right_x and vertically centered at cy."""
    px = right_x - pill_w
    if tier == "small":
        ph = 12.2
        py = cy - ph / 2.0
        return [
            rect(px, py, pill_w, ph, fill=PAPER, stroke=INK, sw=0.90, rx=5.5),
            text(px + pill_w / 2.0, cy + 2.65, "small", size=8.0, weight="normal", fill=INK),
        ]
    # Focal mid tier: thick double-bordered outer INK ring + inverted ACCENT fill
    ph = 14.8
    py = cy - ph / 2.0
    inset = 2.1
    return [
        rect(px, py, pill_w, ph, fill=PAPER, stroke=INK, sw=1.10, rx=6.2),
        rect(
            px + inset,
            py + inset,
            pill_w - 2.0 * inset,
            ph - 2.0 * inset,
            fill=ACCENT,
            stroke="none",
            sw=0,
            rx=4.1,
        ),
        text(px + pill_w / 2.0, cy + 2.65, "mid", size=8.0, weight="bold", fill=PAPER),
    ]


def draw_check_badge(cx: float, cy: float, r: float = 6.8) -> list[str]:
    """Inverted ACCENT circular checkmark badge ringed in INK."""
    d = (
        f"M{cx - 3.1:.2f},{cy + 0.2:.2f} "
        f"L{cx - 0.9:.2f},{cy + 2.5:.2f} "
        f"L{cx + 3.4:.2f},{cy - 2.3:.2f}"
    )
    return [
        circle(cx, cy, r, fill=PAPER, stroke=INK, sw=1.00),
        circle(cx, cy, r - 1.5, fill=ACCENT, stroke="none"),
        (
            f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="1.40" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    ]


def draw_reject_icon(cx: float, cy: float, size: float = 9.8) -> list[str]:
    """Square monochrome X marker for static lint rejections."""
    half = size / 2.0
    arm = 2.5
    return [
        rect(cx - half, cy - half, size, size, fill=PAPER, stroke=INK, sw=0.90, rx=1.2),
        line(cx - arm, cy - arm, cx + arm, cy + arm, stroke=INK, sw=1.05),
        line(cx - arm, cy + arm, cx + arm, cy - arm, stroke=INK, sw=1.05),
    ]


def draw_review_diamond(cx: float, cy: float, r: float = 5.7) -> list[str]:
    """Diamond monochrome exclamation marker for human review catch."""
    d = (
        f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    )
    return [
        path(d, stroke=INK, sw=0.95, fill=PAPER),
        line(cx, cy - 2.7, cx, cy + 0.6, stroke=INK, sw=1.15),
        circle(cx, cy + 2.4, 0.85, fill=INK, stroke="none"),
    ]


def draw() -> tuple[str, float, dict[str, float]]:
    # Compute vertical coordinates for the 7 leaf cards
    y_banner = FY
    y_accent = y_banner + BANNER_H
    y_gov = y_accent + ACCENT_BAR_H
    y_hdr = y_gov + GOV_H + TOP_PAD
    y_cards_top = y_hdr + COL_HDR_H + PRE_CARD_GAP

    card_boxes: list[tuple[float, float, float]] = []
    cur_y = y_cards_top
    for i in range(6):
        top = cur_y
        bot = top + CARD_H
        card_boxes.append((top, bot, (top + bot) / 2.0))
        cur_y = bot + (CARD_GAP if i < 5 else INTEG_GAP)
    c7_top = cur_y
    c7_bot = c7_top + CARD7_H
    card_boxes.append((c7_top, c7_bot, (c7_top + c7_bot) / 2.0))

    y_wave_div = (card_boxes[5][1] + c7_top) / 2.0  # midpoint between W-17-6 and W-17-7
    y_status = c7_bot + PRE_STATUS_GAP
    y_frame_bot = y_status + STATUS_H + FRAME_BOT_PAD
    fh = y_frame_bot - FY
    y_leg_top = y_frame_bot + LEG_GAP
    total_h = round(y_leg_top + LEG_H + CANVAS_BOT_PAD, 1)

    body: list[str] = []

    # 1. Opaque white canvas backdrop (zero transparency)
    body.append(rect(0, 0, W, total_h, fill=PAPER, stroke="none", sw=0))

    # 2. Outer frame white interior fill
    body.append(rect(FX, FY, FW, fh, fill=PAPER, stroke="none", sw=0))

    # 3. Top inverted banner (matches Chapter 7 Contract W-17 family language)
    body.append(rect(FX, y_banner, FW, BANNER_H, fill=INK, stroke="none", sw=0))
    body.append(rect(FX, y_accent, FW, ACCENT_BAR_H, fill=ACCENT, stroke="none", sw=0))
    banner_base = y_banner + 12.6
    body.append(
        text(INNER_L + 2.0, banner_base, "The Lab (constructed)", size=8.4, weight="bold", fill=PAPER, anchor="start")
    )
    body.append(line(124.0, y_banner + 4.3, 124.0, y_banner + BANNER_H - 4.3, stroke=GRAY_DARK, sw=0.85))
    body.append(
        text(184.0, banner_base, "Order W-17", size=8.4, weight="bold", fill=PAPER, anchor="middle")
    )
    body.append(line(244.0, y_banner + 4.3, 244.0, y_banner + BANNER_H - 4.3, stroke=GRAY_DARK, sw=0.85))
    body.append(
        text(INNER_R - 2.0, banner_base, "Constructed; not evidence", size=8.0, style="italic", fill=PAPER, anchor="end")
    )

    # 4. Top governance strip: Planner (read-only) -> Reviewer
    body.append(rect(FX, y_gov, FW, GOV_H, fill=TINT, stroke="none", sw=0))
    body.append(line(FX, y_gov + GOV_H, FX + FW, y_gov + GOV_H, stroke=INK, sw=1.00))

    chip_h = 20.4
    chip_y = y_gov + (GOV_H - chip_h) / 2.0
    chip_base = chip_y + 13.0

    p_x, p_w = INNER_L + 1.0, 134.0
    p_r = p_x + p_w
    body.append(rect(p_x, chip_y, p_w, chip_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(p_x, chip_y, 2.8, chip_h, fill=INK, stroke="none", sw=0))
    body.append(rect(p_x, chip_y, p_w, chip_h, fill="none", stroke=INK, sw=0.90))
    body.append(rich_label(p_x + 12.2, chip_base, "Planner:", "frontier tier (read-only)", size=8.0, prefix_fill=INK))

    r_w = 149.2
    r_x = INNER_R - 1.0 - r_w
    body.append(rect(r_x, chip_y, r_w, chip_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(r_x, chip_y, 2.8, chip_h, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(r_x, chip_y, r_w, chip_h, fill="none", stroke=INK, sw=0.90))
    body.append(rich_label(r_x + 13.0, chip_base, "Reviewer:", "product owner / engineer", size=8.0, prefix_fill=INK))

    gov_arrow_y = y_gov + 18.8
    gov_x1 = p_r + 0.45
    gov_x2 = r_x - 0.45 - TIP_CLEAR - HEAD_EXT
    gov_bare_shaft = (gov_x2 - HEAD_BACK) - gov_x1
    assert gov_bare_shaft >= 12.0, f"governance arrow bare shaft too short: {gov_bare_shaft:.2f}"
    body.append(line(gov_x1, gov_arrow_y, gov_x2, gov_arrow_y, stroke=INK, sw=1.00, marker="arrow"))
    body.append(
        text(
            (p_r + r_x) / 2.0,
            gov_arrow_y - 4.8,
            "after lint",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # 5. Column headers (left panel, mapping gutter eyebrow, right panel, DAG gutter eyebrow)
    hdr_base = y_hdr + 11.7
    body.append(rect(CON_X, y_hdr, CON_W, COL_HDR_H, fill=GRAY_LIGHT, stroke=INK, sw=0.95))
    body.append(text(CON_X + 4.8, hdr_base, "Contract W-17", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(CON_R - 4.4, hdr_base, "5 groups", size=8.0, fill=GRAY_DARK, anchor="end"))

    body.append(
        text((CON_R + CARD_X) / 2.0, hdr_base, "Maps", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle")
    )

    body.append(rect(CARD_X, y_hdr, CARD_W, COL_HDR_H, fill=GRAY_LIGHT, stroke=INK, sw=0.95))
    body.append(
        text(CARD_X + 5.5, hdr_base, "Linted workplan (draft 3)", size=8.2, weight="bold", fill=INK, anchor="start")
    )
    body.append(text(CARD_R - 5.5, hdr_base, "Start tier", size=8.0, weight="bold", fill=INK, anchor="end"))

    dag_cx = (CARD_R + BUS2_X) / 2.0 + 0.5
    body.append(text(dag_cx, y_hdr + 7.4, "DAG", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(dag_cx, y_hdr + 15.8, "edges", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # 6. Left column: condensed Contract W-17 box with 5 aligned groups + parent-order footer
    y_con_body = y_hdr + COL_HDR_H
    con_body_h = c7_bot - y_con_body
    body.append(rect(CON_X, y_con_body, CON_W, con_body_h, fill=PAPER, stroke="none", sw=0))

    div12 = (card_boxes[0][1] + card_boxes[1][0]) / 2.0
    div23 = (card_boxes[2][1] + card_boxes[3][0]) / 2.0
    div34 = (card_boxes[3][1] + card_boxes[4][0]) / 2.0
    div45 = (card_boxes[4][1] + card_boxes[5][0]) / 2.0
    div5f = y_wave_div
    sub2_mid = (card_boxes[1][1] + card_boxes[2][0]) / 2.0

    # Shaded footer band covering parent-order integration anchor
    body.append(rect(CON_X, div5f, CON_W, c7_bot - div5f, fill=TINT, stroke="none", sw=0))
    body.append(rect(CON_X, div5f, 2.8, c7_bot - div5f, fill=ACCENT, stroke="none", sw=0))

    # Horizontal group rules inside Contract W-17
    for dy in (div12, div23, div34, div45):
        body.append(line(CON_X, dy, CON_R, dy, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(CON_X + 5.0, sub2_mid, CON_R - 5.0, sub2_mid, stroke=GRAY_LIGHT, sw=0.85, dash="2.0,2.2"))
    body.append(line(CON_X, div5f, CON_R, div5f, stroke=INK, sw=1.00))

    tx = CON_X + 5.0
    # Group 1 (aligned with W-17-1 Queue reader)
    body.append(text(tx, 93.4, "Outcome", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(tx, 103.8, "1. Read-only queue", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(tx, 114.2, "Leave queue unchanged", size=8.0, fill=INK, anchor="start"))

    # Group 2 (spans W-17-2 Zone resolver and W-17-3 Delivery predictor)
    body.append(text(tx, 139.2, "Outcome and constraint", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(tx, 149.4, "2. Miss detection and", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(tx, 159.0, "customer time zone", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(tx, 169.4, "Events UTC; local zone", size=8.0, fill=INK, anchor="start"))

    body.append(text(tx, 191.5, "Flag exports likely to", size=8.0, fill=INK, anchor="start"))
    body.append(text(tx, 201.4, "miss contractual", size=8.0, fill=INK, anchor="start"))
    body.append(text(tx, 211.3, "deadline", size=8.0, fill=INK, anchor="start"))

    # Group 3 (aligned with W-17-4 Warning ledger)
    body.append(text(tx, 235.2, "Outcome", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(tx, 245.2, "3. Warn once", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(tx, 255.1, "Per attempt, revision,", size=8.0, fill=INK, anchor="start"))
    body.append(text(tx, 264.8, "and recipient; no reset", size=8.0, fill=INK, anchor="start"))

    # Group 4 (aligned with W-17-5 Sink notifier)
    body.append(text(tx, 283.4, "Constraint", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(tx, 293.4, "4. Sink record and", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(tx, 303.1, "reconcile", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(tx, 313.1, "Record before any retry", size=8.0, fill=INK, anchor="start"))

    # Group 5 (aligned with W-17-6 CSV parity guard)
    body.append(text(tx, 332.0, "Non-goals", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(tx, 342.1, "5. CSV bytes unchanged;", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(tx, 351.8, "no deploy", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(tx, 361.8, "Refuse deploy via grant", size=8.0, fill=INK, anchor="start"))

    # Parent-order footer cell (aligned with W-17-7 Integration order)
    ftx = CON_X + 6.2
    body.append(text(ftx, 384.8, "Parent-order rule", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(ftx, 396.0, "All 5 groups and", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(ftx, 406.0, "authority grant", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(ftx, 418.2, "Signed: product owner", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Outer border of Contract W-17 box drawn cleanly on top
    body.append(rect(CON_X, y_con_body, CON_W, con_body_h, fill="none", stroke=INK, sw=0.95))

    # 7. Subtle dashed integration-boundary rule between producer waves and W-17-7
    body.append(line(CARD_X, y_wave_div, CARD_R, y_wave_div, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.5"))

    # 8. Right column: seven workplan leaf cards (W-17-1 .. W-17-7)
    for idx, (leaf, (top, bot, mid)) in enumerate(zip(LEAVES, card_boxes)):
        is_integ = leaf["tier"] == "mid"
        ch = bot - top
        if not is_integ:
            hdr_h = 16.0
            body.append(rect(CARD_X, top, CARD_W, ch, fill=PAPER, stroke="none", sw=0))
            body.append(rect(CARD_X, top, CARD_W, hdr_h, fill=TINT, stroke="none", sw=0))
            body.append(line(CARD_X, top + hdr_h, CARD_R, top + hdr_h, stroke=GRAY_LIGHT, sw=0.85))
            # Subtle wave-2 left bar on W-17-3 to mark dependency tier visually
            if leaf["id"] == "W-17-3":
                body.append(rect(CARD_X, top, 2.8, ch, fill=INK, stroke="none", sw=0))
            body.append(rect(CARD_X, top, CARD_W, ch, fill="none", stroke=INK, sw=0.90))

            lx = CARD_X + (6.6 if leaf["id"] == "W-17-3" else 5.5)
            body.append(
                rich_label(
                    lx,
                    top + 10.9,
                    leaf["id"],
                    leaf["role"],
                    size=8.1,
                    prefix_fill=INK,
                    body_fill=INK,
                    prefix_weight="bold",
                    body_weight="bold",
                    extra_dx=2.4,
                )
            )
            body.extend(tier_pill(CARD_R - 4.8, top + hdr_h / 2.0, "small"))

            wave_y = top + (25.4 if leaf["review_tag"] else 26.6)
            body.append(rich_label(lx, top + 26.6, "Write:", leaf["path"], size=8.0))
            body.append(
                text(
                    CARD_R - 5.0,
                    wave_y,
                    leaf["wave_note"],
                    size=8.0,
                    style="italic",
                    fill=GRAY_DARK,
                    anchor="end",
                )
            )
            body.append(rich_label(lx, top + 37.1, "Check:", leaf["check"], size=8.0))

            if leaf["review_tag"]:
                tag_w = 64.0
                tag_h = 11.2
                tag_x = CARD_R - 4.8 - tag_w
                tag_y = top + 28.9
                body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke=INK, sw=0.85, rx=1.8, dash="2.2,1.6"))
                body.append(
                    text(
                        tag_x + tag_w / 2.0,
                        tag_y + 8.15,
                        leaf["review_tag"],
                        size=8.0,
                        style="italic",
                        fill=INK,
                        anchor="middle",
                    )
                )
        else:
            # Focal card: W-17-7 Integration order (double-bordered frame + ACCENT rail)
            hdr_h = 19.6
            inset = 2.0
            body.append(rect(CARD_X, top, CARD_W, ch, fill=PAPER, stroke="none", sw=0))
            body.append(
                rect(
                    CARD_X + inset,
                    top + inset,
                    CARD_W - 2.0 * inset,
                    hdr_h - inset,
                    fill=TINT,
                    stroke="none",
                    sw=0,
                )
            )
            body.append(
                rect(
                    CARD_X + inset,
                    top + inset,
                    3.2,
                    ch - 2.0 * inset,
                    fill=ACCENT,
                    stroke="none",
                    sw=0,
                )
            )
            body.append(
                line(
                    CARD_X + inset,
                    top + hdr_h,
                    CARD_R - inset,
                    top + hdr_h,
                    stroke=INK,
                    sw=0.85,
                )
            )
            body.append(
                rect(
                    CARD_X + inset,
                    top + inset,
                    CARD_W - 2.0 * inset,
                    ch - 2.0 * inset,
                    fill="none",
                    stroke=ACCENT,
                    sw=0.90,
                )
            )
            body.append(rect(CARD_X, top, CARD_W, ch, fill="none", stroke=INK, sw=1.20))

            lx = CARD_X + 8.6
            hdr_cy = top + inset + (hdr_h - inset) / 2.0
            body.append(
                rich_label(
                    lx,
                    hdr_cy + 2.8,
                    leaf["id"],
                    leaf["role"],
                    size=8.1,
                    prefix_fill=INK,
                    body_fill=INK,
                    prefix_weight="bold",
                    body_weight="bold",
                    extra_dx=2.4,
                )
            )
            body.extend(tier_pill(CARD_R - 5.2, hdr_cy, "mid"))

            body.append(rich_label(lx, top + 29.8, "Write:", leaf["path"], size=8.0))
            body.append(
                text(
                    CARD_R - 5.6,
                    top + 29.8,
                    leaf["wave_note"],
                    size=8.0,
                    style="italic",
                    fill=GRAY_DARK,
                    anchor="end",
                )
            )
            body.append(rich_label(lx, top + 39.8, "Check:", leaf["check"], size=8.0))
            body.append(
                rich_label(
                    lx,
                    top + 49.6,
                    "Tier note:",
                    leaf["tier_note"],
                    size=8.0,
                    prefix_fill=INK,
                    body_fill=GRAY_DARK,
                    body_style="italic",
                )
            )

        # Contract-to-leaf traceability arrow (dead-straight horizontal, zero crossings)
        target_half_sw = 0.60 if is_integ else 0.45
        mx1 = CON_R + 0.48
        mx2 = CARD_X - target_half_sw - TIP_CLEAR - HEAD_EXT
        bare_map = (mx2 - HEAD_BACK) - mx1
        assert bare_map >= 12.0, f"mapping arrow {idx + 1} bare shaft too short: {bare_map:.2f}"
        body.append(
            line(mx1, mid, mx2, mid, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.0", marker="arrow-gray")
        )

    # 9. Right-hand orthogonal DAG dependency buses (disjoint in both x and y, zero crossings)
    y1_mid = card_boxes[0][2]
    y2_mid = card_boxes[1][2]
    y3_top, y3_bot, _ = card_boxes[2]
    y3_in = y3_top + 11.8
    y3_out = y3_bot - 11.2
    assert y3_out - y3_in >= 15.0, "Insufficient separation between incoming and outgoing W-17-3 buses"

    y4_mid = card_boxes[3][2]
    y5_mid = card_boxes[4][2]
    y6_mid = card_boxes[5][2]
    y7_in = card_boxes[6][2]

    # Bus 1: W-17-1 and W-17-2 -> W-17-3 (solid INK 1.00 pt)
    b_start = CARD_R + 0.45
    b1_end = CARD_R + 0.45 + TIP_CLEAR + HEAD_EXT
    bus1_entry_bare = BUS1_X - (b1_end + HEAD_BACK)
    assert bus1_entry_bare >= 12.0, f"Bus 1 horizontal entry shaft too short: {bus1_entry_bare:.2f}"
    body.append(
        path(
            f"M{b_start:.2f},{y1_mid:.2f} L{BUS1_X:.2f},{y1_mid:.2f} "
            f"L{BUS1_X:.2f},{y3_in:.2f} L{b1_end:.2f},{y3_in:.2f}",
            stroke=INK,
            sw=1.00,
            marker="arrow",
        )
    )
    body.append(line(b_start, y2_mid, BUS1_X, y2_mid, stroke=INK, sw=1.00))
    body.append(circle(BUS1_X, y2_mid, 2.05, fill=INK, stroke="none"))

    # Bus 2: W-17-3, W-17-4, W-17-5, W-17-6 -> W-17-7 (heavy solid ACCENT 1.35 pt)
    b2_end = CARD_R + 0.60 + TIP_CLEAR + HEAD_EXT
    bus2_entry_bare = BUS2_X - (b2_end + HEAD_BACK)
    assert bus2_entry_bare >= 12.0, f"Bus 2 horizontal entry shaft too short: {bus2_entry_bare:.2f}"
    body.append(
        path(
            f"M{b_start:.2f},{y3_out:.2f} L{BUS2_X:.2f},{y3_out:.2f} "
            f"L{BUS2_X:.2f},{y7_in:.2f} L{b2_end:.2f},{y7_in:.2f}",
            stroke=ACCENT,
            sw=1.35,
            marker="arrow-accent",
        )
    )
    for ym in (y4_mid, y5_mid, y6_mid):
        body.append(line(b_start, ym, BUS2_X, ym, stroke=ACCENT, sw=1.35))
        body.append(circle(BUS2_X, ym, 2.25, fill=ACCENT, stroke="none"))

    # 10. Bottom full-width two-band static lint and human-review status strip
    st_x = INNER_L
    st_w = INNER_R - INNER_L  # 353.2 pt
    y_st_r2 = y_status + STATUS_R1_H

    # Row 1: PASS summary (graph shape certified by static lint)
    body.append(rect(st_x, y_status, st_w, STATUS_R1_H, fill=PAPER, stroke="none", sw=0))
    body.append(rect(st_x, y_status, 4.4, STATUS_R1_H, fill=ACCENT, stroke="none", sw=0))
    r1_cy = y_status + STATUS_R1_H / 2.0
    r1_base = r1_cy + 2.8
    body.extend(draw_check_badge(st_x + 15.8, r1_cy, r=6.6))
    body.append(
        text(st_x + 27.0, r1_base, "Static lint (draft 3):", size=8.1, weight="bold", fill=INK, anchor="start")
    )
    pass_x, pass_w, pass_h = st_x + 99.8, 28.0, 12.8
    body.append(rect(pass_x, r1_cy - pass_h / 2.0, pass_w, pass_h, fill=INK, stroke="none", sw=0, rx=1.8))
    body.append(text(pass_x + pass_w / 2.0, r1_base, "PASS", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    body.append(text(st_x + 157.8, r1_base, "DAG acyclic", size=8.0, fill=INK, anchor="middle"))
    body.append(line(st_x + 188.0, y_status + 5.8, st_x + 188.0, y_st_r2 - 5.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(st_x + 232.6, r1_base, "7 disjoint write paths", size=8.0, fill=INK, anchor="middle"))
    body.append(line(st_x + 277.4, y_status + 5.8, st_x + 277.4, y_st_r2 - 5.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(st_x + 315.2, r1_base, "7 declared checks", size=8.0, fill=INK, anchor="middle"))

    # Row 2: Earlier lint rejections + human review semantic catch (clipped diagonal-hatch rail)
    body.append(rect(st_x, y_st_r2, st_w, STATUS_R2_H, fill=TINT, stroke="none", sw=0))
    body.extend(diagonal_hatch("hatch-review", st_x, y_st_r2, 6.6, STATUS_R2_H, step=5.2, stroke=INK, sw=0.85, bg=PAPER))
    body.append(line(st_x + 6.6, y_st_r2, st_x + 6.6, y_status + STATUS_H, stroke=INK, sw=0.85))
    body.append(line(st_x, y_st_r2, st_x + st_w, y_st_r2, stroke=INK, sw=0.90))

    r2_cy = y_st_r2 + STATUS_R2_H / 2.0
    r2_base = r2_cy + 2.7
    body.extend(draw_reject_icon(st_x + 16.2, r2_cy, size=9.6))
    body.append(
        rich_label(
            st_x + 24.4,
            r2_base,
            "2 earlier drafts rejected:",
            "path clash; no check",
            size=8.0,
            prefix_fill=INK,
            body_fill=GRAY_DARK,
        )
    )
    body.append(line(st_x + 191.5, y_st_r2 + 5.2, st_x + 191.5, y_status + STATUS_H - 5.2, stroke=GRAY_DARK, sw=0.85))
    body.extend(draw_review_diamond(st_x + 201.8, r2_cy, r=5.6))
    body.append(
        rich_label(
            st_x + 210.8,
            r2_base,
            "1 UTC bug caught in review",
            "(W-17-3)",
            size=8.0,
            prefix_fill=INK,
            body_fill=GRAY_DARK,
        )
    )

    body.append(rect(st_x, y_status, st_w, STATUS_H, fill="none", stroke=INK, sw=1.15))

    # 11. Crisp outer card border drawn last for clean corners
    body.append(rect(FX, FY, FW, fh, fill="none", stroke=INK, sw=1.40))

    # 12. Two-row monochrome-safe legend beneath the frame
    leg_r1_cy = y_leg_top + 7.2
    leg_r2_cy = y_leg_top + 21.2

    # Row 1: tier pills (centered horizontally across W = 367.2)
    body.extend(tier_pill(75.2, leg_r1_cy, "small", pill_w=32.0))
    body.append(text(80.2, leg_r1_cy + 2.7, "Small tier (6 leaves)", size=8.0, fill=INK, anchor="start"))

    body.extend(tier_pill(208.7, leg_r1_cy, "mid", pill_w=32.0))
    body.append(
        text(213.7, leg_r1_cy + 2.7, "Mid tier, written rationale (1 leaf)", size=8.0, fill=INK, anchor="start")
    )

    # Row 2: three arrow types (each drawn 21.3 pt tip-to-tail -> 15.0 pt bare shaft, centered across W)
    leg_arrow_len = 21.3
    leg_items = [
        (34.1, GRAY_DARK, 0.85, "3.0,2.0", "arrow-gray", "Contract trace"),
        (137.1, INK, 1.00, "", "arrow", "Leaf dependency"),
        (248.1, ACCENT, 1.35, "", "arrow-accent", "Integration fan-in"),
    ]
    for lx, col, sw, dash, mk, label in leg_items:
        body.append(line(lx, leg_r2_cy, lx + leg_arrow_len, leg_r2_cy, stroke=col, sw=sw, dash=dash, marker=mk))
        body.append(text(lx + leg_arrow_len + 5.2, leg_r2_cy + 2.7, label, size=8.0, fill=INK, anchor="start"))

    metrics = {
        "width_pt": W,
        "height_pt": total_h,
        "gov_bare_shaft_pt": gov_bare_shaft,
        "map_bare_shaft_pt": (CARD_X - 0.60 - TIP_CLEAR - HEAD_EXT - HEAD_BACK) - (CON_R + 0.48),
        "bus1_entry_bare_pt": bus1_entry_bare,
        "bus2_entry_bare_pt": bus2_entry_bare,
    }
    markup = svg(W, total_h, body, TITLE, ALT)
    assert "\u2014" not in markup, "Em dash detected in generated SVG markup"
    return markup, total_h, metrics


def main() -> int:
    dest = FIGURES / "ch08" / "fig-08-4-contract-to-workplan"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    markup, height, metrics = draw()
    src.write_text(markup, encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(
        fig_id=FIG_ID,
        title=TITLE,
        caption=CAPTION,
        alt=ALT,
        width=W,
        height=height,
        height_in=height / PT_PER_IN,
        gov_bare=metrics["gov_bare_shaft_pt"],
        map_bare=metrics["map_bare_shaft_pt"],
        bus1_bare=metrics["bus1_entry_bare_pt"],
        bus2_bare=metrics["bus2_entry_bare_pt"],
    )
    assert "\u2014" not in spec_text, "Em dash detected in spec markdown"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(
        f"ch08_w17_workplan: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, "
        f"{dest.name}.spec.md ({W:.1f} x {height:.1f} pt; "
        f"min bare shaft = {min(metrics['gov_bare_shaft_pt'], metrics['map_bare_shaft_pt'], metrics['bus1_entry_bare_pt'], metrics['bus2_entry_bare_pt']):.2f} pt)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
