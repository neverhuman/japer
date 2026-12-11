#!/usr/bin/env python3
"""Draw Figure 19-3: Identity, authority, and accountability separated.

Chapter 19 (Section 19.5, Identity; placed after 19.5.1 and cross-referenced in
19.5.2, 19.6.3, and 19.7.1) pure-vector stacked two-panel architecture diagram
built strictly with tools/figures/theme.py (zero raster images, zero SVG
patterns, zero transparency, zero em dashes, every non-zero stroke >= 0.85 pt,
every label >= 8.0 pt in Linux Biolinum O).

Conceptual structure:
- Panel A (Collapsed pattern): three callers (Session A, Session B, Other
  service) funnel through a merged dashed bus into a single diagonally hatched
  shared standing account (one standing token, self-reachable scope), fanning
  out to three coupled failure cards (attribution lost, revocation halts all
  work, name on change is nominal).
- Panel B (Separated pattern): three distinct linked vertical columns separating
  1. Identity (who acted), 2. Authority (what it may do), and 3. Accountable
  human (who answers, double-bordered focal anchor with inverted accent header
  and human-owner emblem), joined left-to-right by labeled arrows and tied below
  by a collector bracket into the accountability ledger bar.

    python3 tools/figures/ch19_identity_authority.py
"""

from __future__ import annotations

import math
import re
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

FIG_ID = "fig-19-3"
SLUG = "fig-19-3-identity-authority-accountability"
TITLE = "Identity, authority, and accountability separated"
DISPLAY_TITLE = "Identity, authority, and accountability separated"
DISPLAY_SUBTITLE = (
    "Collapsed shared credentials fail together  \u00b7  "
    "Separated records restore independent control"
)

MIN_STROKE = 0.85
MIN_BARE_SHAFT = 12.0
MIN_CLEARANCE = 0.70

CAPTION = (
    "Figure 19-3. Comparison between a collapsed shared-account pattern and a "
    "separated design linking distinct agent identity, bounded authority, and "
    "one accountable human."
)

ALT = (
    "Two stacked horizontal comparison panels titled Identity, authority, and "
    "accountability separated, with a Conceptual model badge at the top right "
    "and a compact visual key and footer line below. "
    "Panel A at the top is a lightly tinted box with a dashed dark gray border "
    "and a boxed X icon headed A. Collapsed pattern: one shared standing "
    "account, tagged Coupled failure on the right. On the left under Callers, "
    "three stacked dashed white boxes labeled Session A, Session B, and Other "
    "service feed into a single vertical merge bus and one dashed arrow "
    "pointing into a wide center box labeled Single credential. That center "
    "box has a heavy dashed black border filled with diagonal light gray "
    "hatching around a white knockout plate reading Shared service account, "
    "One standing token, and Self-reachable scope. A dashed splitter bus fans "
    "out to three stacked dashed failure cards on the right under Coupled "
    "failures, each marked with a small X badge: Log cannot tell actors apart, "
    "Revoking halts all work, and Name on change is nominal. "
    "A thin gray divider rule between the panels carries a centered white pill "
    "reading Split one bucket into three linked objects. "
    "Panel B below is a white box with a solid black border and an inverted "
    "black check icon headed B. Separated pattern: three linked objects, "
    "tagged Target pattern on the right. Inside are three tall side-by-side "
    "columns linked left to right by solid black horizontal arrows. "
    "Column 1, bordered in solid black with a white header and hollow badge 1, "
    "is titled Identity and subtitled Who acted. It specifies a unique "
    "principal per agent or session, not a human login, an inset tinted box "
    "headed Model pair logged listing requested_model and served_model with "
    "the note Log both (may differ), and a bottom outcome label Clear "
    "attribution. "
    "An arrow labeled holds connects Column 1 to Column 2. "
    "Column 2, bordered in heavier solid black with a light gray fill, a "
    "medium gray header, and tinted badge 2, is titled Authority and subtitled "
    "What it may do. It specifies a scoped action list granting least "
    "privilege for the declared task, an inset white box listing Hard expiry "
    "and stop, Expires; active stop, and Rule: worker never submits approval, "
    "and a bottom outcome label Scoped revocation. "
    "An arrow labeled owned by connects Column 2 to Column 3. "
    "Column 3 serves as the focal human owner anchor with a double frame of "
    "thick black outside and teal accent inside, a solid teal header with "
    "white text and an inverted black badge 3, titled Accountable human and "
    "subtitled Who answers. It displays a small person emblem beside One named "
    "person, per accepted change, not a mailing list, an inset tinted box with "
    "a solid teal left stripe headed Must hold all three listing Knowledge: "
    "inspect, Power: refuse, revoke, and Time: review window, and a bottom "
    "outcome label Real accountability. "
    "Beneath all three columns, a solid black three-tine bracket collects their "
    "centers and sends a single downward arrow labeled recorded together into "
    "a full-width tinted ledger bar with a teal left stripe reading Linked in "
    "the accountability ledger for every accepted change. "
    "A legend row distinguishes the hatched dashed style for collapsed and "
    "coupled credentials, plain white solid for Identity, shaded with gray "
    "header for Authority, and double frame with teal header for the Human "
    "owner anchor. An italic footer states that this is a conceptual model "
    "splitting attribution, revocation, and ownership into independent "
    "controls."
)

SPEC = """# Figure 19-3: {title}

- **Figure ID:** {fig_id} (Figure 19-3; `figures/ch19/{slug}.svg`)
- **Title:** {title}
- **Kind:** Stacked two-panel before-and-after architecture diagram (three linked vertical columns with named human owner anchor in Panel B; pure vector, horizontal sentence-case labels throughout)
- **Section:** 19.5 Identity (placed after 19.5.1; cross-referenced in 19.5.2, 19.6.3, and 19.7.1)
- **Purpose:** Contrast a collapsed shared-account setup (where logs, revocation, and human accountability fail together) against separating identity, authority, and the accountable human into three distinct, linked objects recorded together in the accountability ledger.
- **Data:** `none` (conceptual architecture model; zero empirical measurements, zero fleet counts, and zero private identifiers; chapter-plan trace `spine`).
- **Elements:** Opaque white `367.2 x 480.0 pt` backdrop (`5.10 x 6.67 in`, `stroke="none"`, `sw = 0`). Header with `10.0 pt` bold title `Identity, authority, and accountability separated`, right-aligned bordered tinted pill `Conceptual model` (`sw = 0.90 pt`), `8.0 pt` muted subtitle, and full-width `1.05 pt` solid ink divider rule. **Panel A (`A. Collapsed pattern: one shared standing account`, `358.0 x 130.0 pt`, tinted `#F1F1EE` fill, dashed `0.95 pt` dark-gray border, vector boxed `X` badge, right dashed pill `Coupled failure`):** three aligned zone headers (`Callers`, `Single credential`, `Coupled failures`); left stack of three dashed white rounded boxes (`Session A`, `Session B`, `Other service`) joining via orthogonal dashed stubs and a merge dot (`r = 2.0 pt`) into one dashed horizontal arrow (`bare shaft = 14.5 pt`, stopping `>= 0.95 pt` clear of box outer borders); wide center bottleneck box (`110.0 x 83.0 pt`, dashed `1.20 pt` ink border) filled with analytically clipped 45-degree pure-vector diagonal hatching (`step = 5.4 pt`, `sw = 0.85 pt`, `#C9C9C6`) framing a centered solid-bordered white knockout plate (`Shared service account`, `One standing token`, `Self-reachable scope`); symmetric right dashed splitter bus fanning out via three dashed horizontal arrows (`bare shaft = 14.5 pt`, stopping `>= 0.95 pt` clear) to three dashed failure cards each tagged with a boxed vector `X` emblem (`Log cannot tell actors apart`, `Revoking halts all work`, `Name on change is nominal`). Inter-panel `0.90 pt` light-gray horizontal separator crossed by a centered rounded white knockout pill (`Split one bucket into three linked objects`). **Panel B (`B. Separated pattern: three linked objects`, `358.0 x 242.0 pt`, white `#FFFFFF` fill, solid `1.15 pt` ink border, inverted black vector checkmark badge, right inverted pill `Target pattern`):** three equal-datum side-by-side vertical columns (`152.0 pt` tall) separated by symmetric `28.5 pt` gutters carrying solid `1.10 pt` ink rightward arrows (`bare shaft = 19.6 pt` and `19.5 pt`, stopping `>= 0.95 pt` clear of outer strokes) labeled `holds` and `owned by` (regular weight with white knockout backing). **Column 1 (`1. Identity`, solid `1.05 pt` ink, white fill, white header with hollow `1` badge, italic kicker `Who acted`):** `Unique principal` (`Per agent or session; not a human login`), tinted inset box `Model pair logged` (`requested_model`, `served_model`, italic `Log both (may differ)`), and bottom outcome label `Clear attribution`. **Column 2 (`2. Authority`, solid `1.20 pt` ink, tinted `#F1F1EE` fill, `#C9C9C6` gray header with tinted `2` badge, italic kicker `What it may do`):** `Scoped action list` (`Least privilege for the declared task`), white inset box (`Hard expiry and stop`, `Expires; active stop`, divided above `Rule: worker never submits approval`), and bottom outcome label `Scoped revocation`. **Column 3 (`3. Accountable human`, focal anchor: double frame `1.30 pt` solid ink outer, `1.8 pt` white channel, `1.05 pt` solid `#16697A` accent inner; solid teal header with white text and white-rimmed black `3` badge; italic kicker `Who answers`):** minimal vector person emblem beside `One named person` (`Per accepted change; not a mailing list`), tinted inset box with solid teal left stripe (`Must hold all three`: `Knowledge: inspect`, `Power: refuse, revoke`, `Time: review window`), and bottom outcome label `Real accountability`. Beneath the three columns, a solid `1.05 pt` ink three-tine bracket collects all column centers (stopping `1.1 pt` clear of outer bottom strokes) into one centered downward solid ink arrow (`bare shaft = 14.5 pt`, side note `recorded together`, stopping `1.0 pt` clear) entering a full-width tinted accountability ledger bar (`1.10 pt` ink frame, solid teal left accent stripe) reading `Linked in the accountability ledger for every accepted change`. Bottom compact grayscale-safe legend strip (hatched dashed swatch, plain white solid swatch, gray-header tinted swatch, double-framed teal-header swatch) above an italic conceptual-model footer note. All visible text uses `Linux Biolinum O` (`8.0` to `10.0 pt`), zero em dashes, zero ledger IDs, and every non-zero drawn stroke is `>= 0.85 pt`.
- **The one thing to see:** Collapsing multiple agents onto one shared standing credential breaks attribution, revocation, and human accountability at once; splitting the three restores each control independently.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch19_identity_authority.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "No double quotes in alt text"
assert "{" not in ALT and "}" not in ALT, "No braces in alt text"
for _label, _val in (("TITLE", TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_label}"


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.4,
    slope: int = 1,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped pure-vector diagonal hatch segments inside (x, y, w, h).

    Avoids SVG <pattern> tags that some PDF converters rasterize.
    slope=1 runs bottom-left to top-right (/); slope=-1 runs top-left to bottom-right (\\).
    """
    assert step >= 5.0, f"Hatch step below 5.0 pt: {step}"
    assert sw >= MIN_STROKE, f"Hatch stroke below {MIN_STROKE} pt: {sw}"
    out: list[str] = []
    if w <= 1.0 or h <= 1.0:
        return out
    if slope == 1:
        c = step * 0.5
        while c < w + h:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
            if math.hypot(x2 - x1, y2 - y1) >= 1.5:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if math.hypot(x2 - x1, y2 - y1) >= 1.5:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def arrow_right(
    x_start: float,
    x_tip: float,
    y: float,
    color: str = INK,
    sw: float = 1.05,
    dash: str = "",
    head_len: float = 5.8,
    head_half: float = 2.9,
) -> list[str]:
    """Draw a pure-vector horizontal arrow pointing right with exact tip placement."""
    assert sw >= MIN_STROKE, f"Arrow stroke below {MIN_STROKE} pt: {sw}"
    x_base = x_tip - head_len
    bare_shaft = x_base - x_start
    assert bare_shaft >= MIN_BARE_SHAFT, (
        f"Horizontal arrow bare shaft too short: {bare_shaft:.2f} pt (< {MIN_BARE_SHAFT})"
    )
    shaft = line(x_start, y, x_base + 0.3, y, stroke=color, sw=sw, dash=dash)
    head = (
        f'<path d="M{x_base:.2f},{y - head_half:.2f} '
        f'L{x_tip:.2f},{y:.2f} '
        f'L{x_base:.2f},{y + head_half:.2f} Z" '
        f'fill="{color}" stroke="none"/>'
    )
    return [shaft, head]


def arrow_down(
    x: float,
    y_start: float,
    y_tip: float,
    color: str = INK,
    sw: float = 1.05,
    dash: str = "",
    head_len: float = 5.8,
    head_half: float = 2.9,
) -> list[str]:
    """Draw a pure-vector vertical arrow pointing down with exact tip placement."""
    assert sw >= MIN_STROKE, f"Arrow stroke below {MIN_STROKE} pt: {sw}"
    y_base = y_tip - head_len
    bare_shaft = y_base - y_start
    assert bare_shaft >= MIN_BARE_SHAFT, (
        f"Vertical arrow bare shaft too short: {bare_shaft:.2f} pt (< {MIN_BARE_SHAFT})"
    )
    shaft = line(x, y_start, x, y_base + 0.3, stroke=color, sw=sw, dash=dash)
    head = (
        f'<path d="M{x - head_half:.2f},{y_base:.2f} '
        f'L{x:.2f},{y_tip:.2f} '
        f'L{x + head_half:.2f},{y_base:.2f} Z" '
        f'fill="{color}" stroke="none"/>'
    )
    return [shaft, head]


def box_x_icon(
    x: float,
    y: float,
    size: float,
    fill: str = PAPER,
    border: str = GRAY_DARK,
    x_color: str = INK,
    border_sw: float = 0.90,
    x_sw: float = 1.25,
) -> list[str]:
    """Draw a crisp bordered square carrying a centered vector X glyph."""
    pad = size * 0.26
    return [
        rect(x, y, size, size, fill=fill, stroke=border, sw=border_sw, rx=1.4),
        (
            f'<line x1="{x + pad:.2f}" y1="{y + pad:.2f}" '
            f'x2="{x + size - pad:.2f}" y2="{y + size - pad:.2f}" '
            f'stroke="{x_color}" stroke-width="{x_sw:.2f}" stroke-linecap="round"/>'
        ),
        (
            f'<line x1="{x + size - pad:.2f}" y1="{y + pad:.2f}" '
            f'x2="{x + pad:.2f}" y2="{y + size - pad:.2f}" '
            f'stroke="{x_color}" stroke-width="{x_sw:.2f}" stroke-linecap="round"/>'
        ),
    ]


def box_check_icon(
    x: float,
    y: float,
    size: float,
    fill: str = INK,
    border: str = INK,
    chk_color: str = PAPER,
    border_sw: float = 0.90,
    chk_sw: float = 1.40,
) -> list[str]:
    """Draw an inverted bordered square carrying a crisp white vector checkmark."""
    d = (
        f"M{x + size * 0.23:.2f},{y + size * 0.53:.2f} "
        f"L{x + size * 0.43:.2f},{y + size * 0.74:.2f} "
        f"L{x + size * 0.78:.2f},{y + size * 0.30:.2f}"
    )
    return [
        rect(x, y, size, size, fill=fill, stroke=border, sw=border_sw, rx=1.4),
        (
            f'<path d="{d}" fill="none" stroke="{chk_color}" '
            f'stroke-width="{chk_sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    ]


def person_emblem(cx: float, cy: float, color: str = ACCENT) -> list[str]:
    """Draw a filled geometric head-and-shoulders emblem (zero thin strokes)."""
    head = f'<circle cx="{cx:.2f}" cy="{cy - 2.35:.2f}" r="1.95" fill="{color}" stroke="none"/>'
    shoulders = (
        f'<path d="M{cx - 3.65:.2f},{cy + 3.55:.2f} '
        f'C{cx - 3.65:.2f},{cy + 0.95:.2f} {cx - 1.95:.2f},{cy + 0.15:.2f} {cx:.2f},{cy + 0.15:.2f} '
        f'C{cx + 1.95:.2f},{cy + 0.15:.2f} {cx + 3.65:.2f},{cy + 0.95:.2f} {cx + 3.65:.2f},{cy + 3.55:.2f} Z" '
        f'fill="{color}" stroke="none"/>'
    )
    return [head, shoulders]


def dot(cx: float, cy: float, r: float, fill: str = INK) -> str:
    """Emit a small filled circular junction or bullet marker (no stroke)."""
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'


def draw() -> tuple[str, float, float]:
    w = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    h = 480.0  # 6.67 in (<= 545.0 pt; fits one 7 x 10 in page with caption)

    mx = 4.6
    right = w - mx  # 362.6 pt
    panel_w = right - mx  # 358.0 pt
    pad_x = 6.0
    in_left = mx + pad_x  # 10.6 pt
    in_right = right - pad_x  # 356.6 pt
    in_w = in_right - in_left  # 346.0 pt
    mid_x = w / 2.0  # 183.6 pt

    body: list[str] = []

    # Opaque PAPER backdrop (KDP print compliance; zero stroke)
    body.append(rect(0.0, 0.0, w, h, fill=PAPER, stroke="none", sw=0))

    # =========================================================================
    # Header Block
    # =========================================================================
    body.append(
        text(mx, 16.2, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start")
    )

    tag_w, tag_h = 77.0, 14.4
    tag_x, tag_y = right - tag_w, 5.8
    body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke=INK, sw=0.90, rx=1.8))
    body.append(
        text(
            tag_x + tag_w / 2.0,
            tag_y + 9.8,
            "Conceptual model",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    body.append(text(mx, 29.0, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 35.8, right, 35.8, stroke=INK, sw=1.05))

    # =========================================================================
    # Panel A: Collapsed pattern (one shared standing account)
    # =========================================================================
    pa_y = 43.0
    pa_h = 130.0
    pa_hdr_h = 20.0
    body.append(rect(mx, pa_y, panel_w, pa_h, fill=TINT, stroke=GRAY_DARK, sw=0.95, dash="4.6,2.6"))
    body.append(
        line(mx, pa_y + pa_hdr_h, right, pa_y + pa_hdr_h, stroke=GRAY_DARK, sw=0.85, dash="3.2,2.2")
    )

    body.extend(box_x_icon(in_left + 1.0, pa_y + 4.0, 12.0, fill=PAPER, border=GRAY_DARK, x_color=INK))
    body.append(
        text(
            in_left + 17.5,
            pa_y + 12.9,
            "A. Collapsed pattern: one shared standing account",
            size=8.5,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    pa_pill_w, pa_pill_h = 62.0, 12.6
    pa_pill_x = in_right - pa_pill_w
    pa_pill_y = pa_y + 3.7
    body.append(
        rect(pa_pill_x, pa_pill_y, pa_pill_w, pa_pill_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.0", rx=1.5)
    )
    body.append(
        text(
            pa_pill_x + pa_pill_w / 2.0,
            pa_pill_y + 8.9,
            "Coupled failure",
            size=8.0,
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # Panel A horizontal geometry (inner span 10.6..356.6 = 346.0 pt)
    caller_x, caller_w = in_left, 70.0  # 10.6..80.6
    gutter_a_l = 33.0  # 80.6..113.6
    hub_x, hub_w = caller_x + caller_w + gutter_a_l, 110.0  # 113.6..223.6
    gutter_a_r = 33.0  # 223.6..256.6
    fail_x, fail_w = hub_x + hub_w + gutter_a_r, 100.0  # 256.6..356.6
    assert abs((fail_x + fail_w) - in_right) < 1e-6

    zone_lbl_y = pa_y + 30.8
    body.append(text(caller_x + caller_w / 2.0, zone_lbl_y, "Callers", size=8.0, weight="bold", fill=GRAY_DARK))
    body.append(text(hub_x + hub_w / 2.0, zone_lbl_y, "Single credential", size=8.0, weight="bold", fill=GRAY_DARK))
    body.append(text(fail_x + fail_w / 2.0, zone_lbl_y, "Coupled failures", size=8.0, weight="bold", fill=GRAY_DARK))

    row_ys = (pa_y + 49.5, pa_y + 79.0, pa_y + 108.5)  # 92.5, 122.0, 151.5
    hub_y = pa_y + 37.5  # 80.5
    hub_h = 83.0  # 80.5..163.5 (centered on 122.0)

    # Left caller cards
    caller_sw = 0.90
    caller_h = 22.8
    for cy, label in zip(row_ys, ("Session A", "Session B", "Other service")):
        cy_top = cy - caller_h / 2.0
        body.append(
            rect(caller_x, cy_top, caller_w, caller_h, fill=PAPER, stroke=GRAY_DARK, sw=caller_sw, dash="3.4,2.2", rx=1.8)
        )
        body.append(text(caller_x + caller_w / 2.0, cy + 2.7, label, size=8.0, fill=INK, anchor="middle"))

    # Left merge bus -> single dashed arrow into hub
    caller_outer_r = caller_x + caller_w + caller_sw / 2.0  # 81.05
    hub_sw = 1.20
    hub_outer_l = hub_x - hub_sw / 2.0  # 113.00
    hub_outer_r = hub_x + hub_w + hub_sw / 2.0  # 224.20
    merge_x = 91.7
    stub_l_start = caller_outer_r + 0.95  # 82.00
    assert stub_l_start - caller_outer_r >= MIN_CLEARANCE
    for cy in row_ys:
        body.append(line(stub_l_start, cy, merge_x, cy, stroke=GRAY_DARK, sw=0.95, dash="3.0,2.0"))
    body.append(line(merge_x, row_ys[0], merge_x, row_ys[2], stroke=GRAY_DARK, sw=0.95, dash="3.0,2.0"))
    body.append(dot(merge_x, row_ys[1], 2.05, fill=GRAY_DARK))

    arr_l_tip = hub_outer_l - 1.00  # 112.00
    assert hub_outer_l - arr_l_tip >= MIN_CLEARANCE
    body.extend(arrow_right(merge_x, arr_l_tip, row_ys[1], color=GRAY_DARK, sw=0.95, dash="3.2,1.9"))

    # Center hatched shared-account hub
    body.append(rect(hub_x, hub_y, hub_w, hub_h, fill=PAPER, stroke=INK, sw=hub_sw, dash="5.0,2.5"))
    body.extend(
        clip_diag_hatch(
            hub_x + 1.0,
            hub_y + 1.0,
            hub_w - 2.0,
            hub_h - 2.0,
            step=5.4,
            slope=1,
            stroke=GRAY_LIGHT,
            sw=0.85,
        )
    )
    plate_pad_x, plate_pad_y = 9.5, 9.0
    plate_x = hub_x + plate_pad_x
    plate_y = hub_y + plate_pad_y
    plate_w = hub_w - 2.0 * plate_pad_x  # 91.0 pt
    plate_h = hub_h - 2.0 * plate_pad_y  # 65.0 pt
    hub_cx = hub_x + hub_w / 2.0
    body.append(rect(plate_x, plate_y, plate_w, plate_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=1.2))
    body.append(text(hub_cx, plate_y + 15.2, "Shared service", size=8.2, weight="bold", fill=INK))
    body.append(text(hub_cx, plate_y + 25.2, "account", size=8.2, weight="bold", fill=INK))
    body.append(line(plate_x + 9.0, plate_y + 31.6, plate_x + plate_w - 9.0, plate_y + 31.6, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(hub_cx, plate_y + 43.2, "One standing token", size=8.0, fill=GRAY_DARK))
    body.append(text(hub_cx, plate_y + 53.6, "Self-reachable scope", size=8.0, fill=GRAY_DARK))

    # Right fan-out splitter bus -> three dashed arrows to failure cards
    fail_sw = 0.90
    fail_outer_l = fail_x - fail_sw / 2.0  # 256.15
    split_x = 234.8
    trunk_r_start = hub_outer_r + 1.00  # 225.20
    assert trunk_r_start - hub_outer_r >= MIN_CLEARANCE
    body.append(line(trunk_r_start, row_ys[1], split_x, row_ys[1], stroke=GRAY_DARK, sw=0.95, dash="3.0,2.0"))
    body.append(line(split_x, row_ys[0], split_x, row_ys[2], stroke=GRAY_DARK, sw=0.95, dash="3.0,2.0"))
    body.append(dot(split_x, row_ys[1], 2.05, fill=GRAY_DARK))

    arr_r_tip = fail_outer_l - 1.00  # 255.15
    assert fail_outer_l - arr_r_tip >= MIN_CLEARANCE
    for cy in row_ys:
        body.extend(arrow_right(split_x, arr_r_tip, cy, color=GRAY_DARK, sw=0.95, dash="3.2,1.9"))

    # Right three failure cards
    fail_h = 24.4
    failures = (
        ("Log cannot tell", "actors apart"),
        ("Revoking halts", "all work"),
        ("Name on change", "is nominal"),
    )
    for cy, (line1, line2) in zip(row_ys, failures):
        fy_top = cy - fail_h / 2.0
        body.append(
            rect(fail_x, fy_top, fail_w, fail_h, fill=PAPER, stroke=GRAY_DARK, sw=fail_sw, dash="3.4,2.2", rx=1.8)
        )
        body.extend(
            box_x_icon(
                fail_x + 5.2,
                cy - 5.25,
                10.5,
                fill=TINT,
                border=GRAY_DARK,
                x_color=INK,
                border_sw=0.85,
                x_sw=1.15,
            )
        )
        tx = fail_x + 20.8
        body.append(text(tx, cy - 1.6, line1, size=8.0, fill=INK, anchor="start"))
        body.append(text(tx, cy + 7.7, line2, size=8.0, fill=INK, anchor="start"))

    # =========================================================================
    # Inter-panel Separator & Transition Pill
    # =========================================================================
    sep_y = 186.5
    body.append(line(mx, sep_y, right, sep_y, stroke=GRAY_LIGHT, sw=0.90))
    trans_w, trans_h = 172.0, 14.8
    trans_x = mid_x - trans_w / 2.0
    trans_y = sep_y - trans_h / 2.0
    body.append(rect(trans_x, trans_y, trans_w, trans_h, fill=PAPER, stroke=INK, sw=0.90, rx=7.4))
    body.append(
        text(
            mid_x,
            sep_y + 2.7,
            "Split one bucket into three linked objects",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # =========================================================================
    # Panel B: Separated pattern (three linked columns + human owner anchor)
    # =========================================================================
    pb_y = 200.0
    pb_h = 242.0
    pb_hdr_h = 20.0
    body.append(rect(mx, pb_y, panel_w, pb_h, fill=PAPER, stroke=INK, sw=1.15))
    body.append(line(mx, pb_y + pb_hdr_h, right, pb_y + pb_hdr_h, stroke=INK, sw=0.90))

    body.extend(box_check_icon(in_left + 1.0, pb_y + 4.0, 12.0, fill=INK, border=INK, chk_color=PAPER))
    body.append(
        text(
            in_left + 17.5,
            pb_y + 12.9,
            "B. Separated pattern: three linked objects",
            size=8.5,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    pb_pill_w, pb_pill_h = 64.0, 12.6
    pb_pill_x = in_right - pb_pill_w
    pb_pill_y = pb_y + 3.7
    body.append(rect(pb_pill_x, pb_pill_y, pb_pill_w, pb_pill_h, fill=INK, stroke=INK, sw=0.85, rx=1.5))
    body.append(
        text(
            pb_pill_x + pb_pill_w / 2.0,
            pb_pill_y + 8.9,
            "Target pattern",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # Three linked columns across in_left..in_right (346.0 pt)
    col_gap = 28.5
    c1_w, c2_w, c3_w = 93.5, 94.5, 101.0  # c3 gets extra width to balance its double-border channel
    c1_x = in_left  # 10.6..104.1
    c2_x = c1_x + c1_w + col_gap  # 132.6..227.1
    c3_x = c2_x + c2_w + col_gap  # 255.6..356.6
    assert abs((c3_x + c3_w) - in_right) < 1e-6

    c1_cx = c1_x + c1_w / 2.0  # 57.35
    c2_cx = c2_x + c2_w / 2.0  # 179.85
    c3_cx = c3_x + c3_w / 2.0  # 306.10

    col_y = pb_y + 28.0  # 228.0
    col_h = 152.0  # 228.0..380.0
    col_bot = col_y + col_h  # 380.0

    hdr_bot = col_y + 26.0  # 254.0
    kick_bot = hdr_bot + 14.0  # 268.0
    inset_y = col_y + 75.5  # 303.5
    inset_h = 54.5  # 303.5..358.0
    foot_rule_y = col_y + 133.5  # 361.5
    foot_txt_y = col_y + 144.4  # 372.4

    # --- Column 1: 1. Identity (who acted) ---
    c1_sw = 1.05
    body.append(rect(c1_x, col_y, c1_w, col_h, fill=PAPER, stroke=INK, sw=c1_sw))
    body.append(line(c1_x, hdr_bot, c1_x + c1_w, hdr_bot, stroke=INK, sw=1.05))
    body.append(rect(c1_x + 6.5, col_y + 7.2, 11.6, 11.6, fill=PAPER, stroke=INK, sw=0.95, rx=1.4))
    body.append(text(c1_x + 12.3, col_y + 15.8, "1", size=8.0, weight="bold", fill=INK))
    body.append(text(c1_x + 22.8, col_y + 15.9, "Identity", size=8.6, weight="bold", fill=INK, anchor="start"))

    body.append(rect(c1_x + 0.55, hdr_bot + 0.55, c1_w - 1.1, kick_bot - hdr_bot - 0.55, fill=TINT, stroke="none", sw=0))
    body.append(line(c1_x, kick_bot, c1_x + c1_w, kick_bot, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c1_cx, hdr_bot + 9.7, "Who acted", size=8.0, style="italic", fill=GRAY_DARK))

    c1_tx = c1_x + 6.5
    body.append(text(c1_tx, kick_bot + 11.4, "Unique principal", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(c1_tx, kick_bot + 20.8, "Per agent or session;", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(c1_tx, kick_bot + 29.8, "not a human login", size=8.0, fill=GRAY_DARK, anchor="start"))

    c1_in_x, c1_in_w = c1_x + 5.2, c1_w - 10.4  # 84.6 pt
    body.append(rect(c1_in_x, inset_y, c1_in_w, inset_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=1.5))
    body.append(text(c1_in_x + 4.8, inset_y + 11.2, "Model pair logged", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(line(c1_in_x + 4.5, inset_y + 15.8, c1_in_x + c1_in_w - 4.5, inset_y + 15.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c1_in_x + 4.8, inset_y + 26.1, "requested_model", size=8.0, fill=INK, anchor="start"))
    body.append(text(c1_in_x + 4.8, inset_y + 35.6, "served_model", size=8.0, fill=INK, anchor="start"))
    body.append(line(c1_in_x + 4.5, inset_y + 40.4, c1_in_x + c1_in_w - 4.5, inset_y + 40.4, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c1_cx, inset_y + 49.6, "Log both (may differ)", size=8.0, style="italic", fill=GRAY_DARK))

    body.append(line(c1_x, foot_rule_y, c1_x + c1_w, foot_rule_y, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c1_cx, foot_txt_y, "Clear attribution", size=8.0, weight="bold", fill=INK))

    # --- Column 2: 2. Authority (what it may do) ---
    c2_sw = 1.20
    body.append(rect(c2_x, col_y, c2_w, col_h, fill=TINT, stroke=INK, sw=c2_sw))
    body.append(rect(c2_x + 0.6, col_y + 0.6, c2_w - 1.2, hdr_bot - col_y - 0.6, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(line(c2_x, hdr_bot, c2_x + c2_w, hdr_bot, stroke=INK, sw=1.05))
    body.append(rect(c2_x + 6.5, col_y + 7.2, 11.6, 11.6, fill=TINT, stroke=INK, sw=0.95, rx=1.4))
    body.append(text(c2_x + 12.3, col_y + 15.8, "2", size=8.0, weight="bold", fill=INK))
    body.append(text(c2_x + 22.8, col_y + 15.9, "Authority", size=8.6, weight="bold", fill=INK, anchor="start"))

    body.append(rect(c2_x + 0.6, hdr_bot + 0.55, c2_w - 1.2, kick_bot - hdr_bot - 0.55, fill=PAPER, stroke="none", sw=0))
    body.append(line(c2_x, kick_bot, c2_x + c2_w, kick_bot, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c2_cx, hdr_bot + 9.7, "What it may do", size=8.0, style="italic", fill=GRAY_DARK))

    c2_tx = c2_x + 6.5
    body.append(text(c2_tx, kick_bot + 11.4, "Scoped action list", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(c2_tx, kick_bot + 20.8, "Least privilege for", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(c2_tx, kick_bot + 29.8, "the declared task", size=8.0, fill=GRAY_DARK, anchor="start"))

    c2_in_x, c2_in_w = c2_x + 5.2, c2_w - 10.4  # 85.6 pt
    body.append(rect(c2_in_x, inset_y, c2_in_w, inset_h, fill=PAPER, stroke=INK, sw=0.85, rx=1.5))
    body.append(text(c2_in_x + 4.8, inset_y + 11.6, "Hard expiry and stop", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(c2_in_x + 4.8, inset_y + 21.8, "Expires; active stop", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(c2_in_x + 4.5, inset_y + 27.8, c2_in_x + c2_in_w - 4.5, inset_y + 27.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c2_in_x + 4.8, inset_y + 38.8, "Rule: worker never", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(c2_in_x + 4.8, inset_y + 48.5, "submits approval", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.append(line(c2_x, foot_rule_y, c2_x + c2_w, foot_rule_y, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c2_cx, foot_txt_y, "Scoped revocation", size=8.0, weight="bold", fill=INK))

    # --- Column 3: 3. Accountable human (focal named human owner anchor) ---
    c3_sw_out = 1.30
    c3_sw_in = 1.05
    chan = 2.95  # center-to-center inset yielding ~1.8 pt white channel
    c3i_x = c3_x + chan
    c3i_y = col_y + chan
    c3i_w = c3_w - 2.0 * chan  # 95.1 pt
    c3i_h = col_h - 2.0 * chan  # 146.1 pt
    body.append(rect(c3_x, col_y, c3_w, col_h, fill=PAPER, stroke=INK, sw=c3_sw_out))
    body.append(rect(c3i_x, c3i_y, c3i_w, c3i_h, fill=PAPER, stroke=ACCENT, sw=c3_sw_in))

    # Inverted ACCENT header bar inside inner frame
    body.append(
        rect(c3i_x + 0.52, c3i_y + 0.52, c3i_w - 1.04, hdr_bot - c3i_y - 0.52, fill=ACCENT, stroke="none", sw=0)
    )
    body.append(line(c3i_x, hdr_bot, c3i_x + c3i_w, hdr_bot, stroke=INK, sw=0.95))
    body.append(rect(c3i_x + 5.2, c3i_y + 5.7, 11.6, 11.6, fill=INK, stroke=PAPER, sw=0.85, rx=1.4))
    body.append(text(c3i_x + 11.0, c3i_y + 14.3, "3", size=8.0, weight="bold", fill=PAPER))
    body.append(text(c3i_x + 21.0, c3i_y + 9.7, "Accountable", size=8.1, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(c3i_x + 21.0, c3i_y + 18.8, "human", size=8.1, weight="bold", fill=PAPER, anchor="start"))

    body.append(
        rect(c3i_x + 0.52, hdr_bot + 0.5, c3i_w - 1.04, kick_bot - hdr_bot - 0.5, fill=TINT, stroke="none", sw=0)
    )
    body.append(line(c3i_x, kick_bot, c3i_x + c3i_w, kick_bot, stroke=ACCENT, sw=0.85))
    body.append(text(c3_cx, hdr_bot + 9.7, "Who answers", size=8.0, style="italic", fill=INK))

    # Named human owner anchor block with geometric person emblem
    body.extend(person_emblem(c3i_x + 9.2, kick_bot + 8.7, color=ACCENT))
    body.append(text(c3i_x + 15.8, kick_bot + 11.4, "One named person", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(c3i_x + 5.6, kick_bot + 20.8, "Per accepted change;", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(c3i_x + 5.6, kick_bot + 29.8, "not a mailing list", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Required three conditions inset box with solid ACCENT left anchor stripe
    c3_in_x, c3_in_w = c3i_x + 3.8, c3i_w - 7.6  # 87.5 pt
    stripe_w = 2.6
    body.append(rect(c3_in_x, inset_y, c3_in_w, inset_h, fill=TINT, stroke=ACCENT, sw=0.85, rx=1.2))
    body.append(
        rect(c3_in_x + 0.42, inset_y + 0.42, stripe_w, inset_h - 0.84, fill=ACCENT, stroke="none", sw=0)
    )
    c3_btx = c3_in_x + stripe_w + 3.3
    body.append(text(c3_btx, inset_y + 11.2, "Must hold all three", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(line(c3_btx, inset_y + 15.8, c3_in_x + c3_in_w - 3.3, inset_y + 15.8, stroke=GRAY_LIGHT, sw=0.85))
    reqs = (
        (inset_y + 26.8, "Knowledge: inspect"),
        (inset_y + 37.6, "Power: refuse, revoke"),
        (inset_y + 48.4, "Time: review window"),
    )
    for ry, rlabel in reqs:
        body.append(dot(c3_btx + 1.3, ry - 2.4, 1.15, fill=ACCENT))
        body.append(text(c3_btx + 4.3, ry, rlabel, size=8.0, fill=INK, anchor="start"))

    body.append(line(c3i_x, foot_rule_y, c3i_x + c3i_w, foot_rule_y, stroke=ACCENT, sw=0.85))
    body.append(text(c3_cx, col_y + 143.8, "Real accountability", size=8.0, weight="bold", fill=INK))

    # --- Horizontal linking arrows between columns ---
    link_y = 312.0
    g1_cx = (c1_x + c1_w + c2_x) / 2.0  # 119.1
    g2_cx = (c2_x + c2_w + c3_x) / 2.0  # 242.1

    c1_outer_r = c1_x + c1_w + c1_sw / 2.0  # 106.125
    c2_outer_l = c2_x - c2_sw / 2.0  # 132.000
    c2_outer_r = c2_x + c2_w + c2_sw / 2.0  # 229.200
    c3_outer_l = c3_x - c3_sw_out / 2.0  # 254.950

    a1_start, a1_tip = c1_outer_r + 1.00, c2_outer_l - 1.00
    a2_start, a2_tip = c2_outer_r + 1.00, c3_outer_l - 1.00
    assert a1_start - c1_outer_r >= MIN_CLEARANCE and c2_outer_l - a1_tip >= MIN_CLEARANCE
    assert a2_start - c2_outer_r >= MIN_CLEARANCE and c3_outer_l - a2_tip >= MIN_CLEARANCE

    body.extend(arrow_right(a1_start, a1_tip, link_y, color=INK, sw=1.10))
    body.append(rect(g1_cx - 10.2, link_y - 12.6, 20.4, 9.8, fill=PAPER, stroke="none", sw=0))
    body.append(text(g1_cx, link_y - 5.2, "holds", size=8.0, fill=INK))

    body.extend(arrow_right(a2_start, a2_tip, link_y, color=INK, sw=1.10))
    body.append(rect(g2_cx - 12.0, link_y - 21.8, 24.0, 19.0, fill=PAPER, stroke="none", sw=0))
    body.append(text(g2_cx, link_y - 14.0, "owned", size=8.0, fill=INK))
    body.append(text(g2_cx, link_y - 5.2, "by", size=8.0, fill=INK))

    # --- Three-tine collector bracket -> Accountability ledger bar ---
    col_outer_bot = col_bot + c3_sw_out / 2.0  # 380.65
    stem_top = col_outer_bot + 1.15  # 381.80
    rail_y = 389.6
    assert stem_top - col_outer_bot >= MIN_CLEARANCE

    for cx, dcol in ((c1_cx, INK), (c2_cx, INK), (c3_cx, ACCENT)):
        body.append(line(cx, stem_top, cx, rail_y, stroke=INK, sw=1.05))
        body.append(dot(cx, rail_y, 1.85, fill=dcol))
    body.append(line(c1_cx, rail_y, c3_cx, rail_y, stroke=INK, sw=1.05))

    ledger_y = 411.4
    ledger_h = 22.0
    ledger_sw = 1.10
    ledger_outer_top = ledger_y - ledger_sw / 2.0  # 410.85
    down_tip = ledger_outer_top - 1.00  # 409.85
    assert ledger_outer_top - down_tip >= MIN_CLEARANCE
    body.extend(arrow_down(c2_cx, rail_y, down_tip, color=INK, sw=1.05))
    body.append(
        text(c2_cx + 7.2, (rail_y + down_tip) / 2.0 + 2.0, "recorded together", size=8.0, style="italic", fill=GRAY_DARK, anchor="start")
    )

    body.append(rect(in_left, ledger_y, in_w, ledger_h, fill=TINT, stroke=INK, sw=ledger_sw))
    body.append(rect(in_left + 0.55, ledger_y + 0.55, 3.8, ledger_h - 1.10, fill=ACCENT, stroke="none", sw=0))
    body.append(line(in_left + 4.4, ledger_y, in_left + 4.4, ledger_y + ledger_h, stroke=INK, sw=0.85))
    body.append(
        text(
            mid_x + 2.0,
            ledger_y + 13.7,
            "Linked in the accountability ledger for every accepted change",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # =========================================================================
    # Bottom Visual Key & Conceptual-Model Footer
    # =========================================================================
    leg_y = 449.5
    sw_w, sw_h = 15.0, 10.2
    sw_txt_y = leg_y + 7.8

    # 1. Collapsed, coupled
    lx1 = mx
    body.append(rect(lx1, leg_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, dash="3.0,1.8"))
    body.extend(clip_diag_hatch(lx1 + 0.6, leg_y + 0.6, sw_w - 1.2, sw_h - 1.2, step=5.0, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(lx1 + sw_w + 4.8, sw_txt_y, "Collapsed, coupled", size=8.0, fill=GRAY_DARK, anchor="start"))

    # 2. Identity
    lx2 = 113.5
    body.append(rect(lx2, leg_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=0.95))
    body.append(text(lx2 + sw_w + 4.8, sw_txt_y, "Identity", size=8.0, fill=GRAY_DARK, anchor="start"))

    # 3. Authority
    lx3 = 186.5
    body.append(rect(lx3, leg_y, sw_w, sw_h, fill=TINT, stroke=INK, sw=1.05))
    body.append(rect(lx3 + 0.5, leg_y + 0.5, sw_w - 1.0, 3.6, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(text(lx3 + sw_w + 4.8, sw_txt_y, "Authority", size=8.0, fill=GRAY_DARK, anchor="start"))

    # 4. Human owner anchor
    lx4 = 266.0
    body.append(rect(lx4, leg_y, sw_w + 1.6, sw_h, fill=PAPER, stroke=INK, sw=1.00))
    body.append(rect(lx4 + 2.0, leg_y + 2.0, sw_w - 2.4, sw_h - 4.0, fill=PAPER, stroke=ACCENT, sw=0.85))
    body.append(rect(lx4 + 2.4, leg_y + 2.4, sw_w - 3.2, 2.7, fill=ACCENT, stroke="none", sw=0))
    body.append(text(lx4 + sw_w + 6.4, sw_txt_y, "Human owner anchor", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(
        text(
            mx,
            471.5,
            "Conceptual pattern; separates who acted, what it may do, and who answers.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    doc = svg(w, h, body, TITLE, ALT)
    return doc, w, h


def self_check(src_text: str) -> None:
    """Validate typography, strokes, raster exclusion, and em-dash hygiene in source SVG."""
    assert "\u2014" not in src_text, "Em dash detected in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> tag detected in source SVG"
    assert "<pattern" not in src_text.lower(), "SVG <pattern> tag detected in source SVG"
    sizes = [float(m) for m in re.findall(r'font-size="([0-9.]+)"', src_text)]
    assert sizes and min(sizes) >= 8.0, f"Font size below 8.0 pt: {min(sizes) if sizes else None}"
    strokes = [float(m) for m in re.findall(r'stroke-width="([0-9.]+)"', src_text) if float(m) > 0.0]
    assert strokes and min(strokes) >= 0.80, f"Stroke width below 0.80 pt: {min(strokes) if strokes else None}"


def main() -> int:
    out_dir = FIGURES / "ch19"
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
