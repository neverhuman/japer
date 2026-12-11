#!/usr/bin/env python3
"""Draw Figure 5-2: Control plane and data plane.

Chapter 5 (section 5.3.2) architectural block diagram built using tools/figures/theme.py:
- Upper band (Control plane): five boxes in two spacious rows (Identity, Grants, Routing;
  The oracle, The merge gate) grouped together, with a double-bordered Accountable owner
  box beside them linked by a solid governance arrow.
- Boundary channel: a double-ruled plane boundary separating the bands, crossed by three
  heavy solid downward arrows (Grants, Limits, Stop) and two lighter dotted upward arrows
  (Traces, Receipts), plus an explicit barrier badge stating no rule edits from below.
- Lower band (Data plane): four equal boxes (Workers, The checkout, Their tools, The bytes
  they change).
- Legend encoding solid rule arrows, dotted evidence arrows, and the double-bordered
  accountable human marker, plus a two-line conceptual note.

Pure vector, Linux Biolinum O only (>= 8.0 pt), all non-zero strokes >= 0.80 pt, and
redundant non-color encodings (position, fill inversion, border weight, double border,
solid vs. dotted strokes, and arrow direction) for monochrome KDP print.
"""

from __future__ import annotations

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

TITLE = "Control plane and data plane"
CAPTION = "Figure 5-2. Control plane over data plane, with rules flowing down and evidence flowing up."
ALT = (
    "Two horizontal bands. The upper band, labeled control plane, holds five boxes: "
    "identity, grants, routing, the oracle, and the merge gate, with a box labeled "
    "accountable owner beside them. The lower band, labeled data plane, holds four boxes: "
    "workers, the checkout, their tools, and the bytes they change. Solid arrows run down, "
    "labeled grants, limits, and stop. Dotted arrows run up, labeled traces and receipts. "
    "No arrow from the data plane changes a rule."
)

SPEC = """# Figure 5-2: {title}

- **Figure ID:** fig-05-2
- **Title:** {title}
- **Kind:** two-band architectural block diagram (docs/04-format.md, Figures)
- **Section:** 5.3.2 (Control plane and data plane)
- **Purpose:** show the one-way separation between the control plane, where rules for agents are set and enforced under human accountability, and the data plane, where workers act and from which only evidence may return
- **Data:** none; conceptual diagram (makes no empirical claim)
- **Elements:** full-width header and subtitle above two equal-width horizontal bands separated by a double-ruled plane boundary channel. The upper band (Control plane: TINT fill, bold 1.35 pt INK border, inverted white-on-ACCENT title tab, gloss stating where rules for agents are set and enforced) contains a framed group of five white PAPER boxes with 2.0 pt ACCENT top bars and 0.95 pt INK borders arranged in two balanced rows (Identity, Grants, Routing; The oracle, The merge gate), each with a brief horizontal sentence-case gloss, paired on the right with a double-bordered Accountable owner box (named human authority) linked leftward into the five-box frame by a solid INK governance arrow labeled governs. Along the bottom apron of the upper band sit parallel headings: Rules flow down and Only evidence flows up. Across the boundary channel, three heavy solid ACCENT downward arrows (1.9 pt, solid-bordered PAPER label pills centered on the boundary strip) carry Grants, Limits, and Stop, and two dotted INK upward arrows (1.3 pt, dash 1.4,2.8, dotted-bordered PAPER label pills) carry Traces and Receipts. Aligned under Accountable owner on the right sits a capped barrier card with a geometric barred circle reading No rule edits from below, with zero upward arrow reaching any rule box. The lower band (Data plane: white PAPER fill, 1.0 pt GRAY_DARK border, black-on-GRAY_LIGHT title tab, gloss stating where the work happens and italic qualifier Runs under control-plane rules) contains four equal TINT boxes (Workers, The checkout, Their tools, The bytes they change). A compact legend identifies solid rule/control arrows, dotted evidence-only arrows, and the double-bordered accountable human box, followed by a two-line note stating that no arrow from the data plane changes a rule and that one process may host both planes if no worker writes what a gate reads.
- **The one thing to see:** Rules run down and only evidence runs up, so nothing in the data plane changes a rule.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch05_planes.py`. Do not redraw or relabel; change the generator.
"""


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector arrowhead with zero stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def arrow_vertical_with_pill(
    x: float,
    y_start: float,
    y_end: float,
    label: str,
    pill_w: float,
    pill_h: float,
    stroke: str,
    sw: float,
    dash: str = "",
    pill_dash: str = "",
    head_len: float = 7.4,
    head_w: float = 6.0,
) -> list[str]:
    """Draw a vertical arrow from y_start to y_end broken cleanly by a centered pill label.

    Uses an explicit filled triangle head so heavy solid caps never poke beyond the tip
    and dotted shafts end cleanly behind/below the head base.
    """
    elems: list[str] = []
    ym = (y_start + y_end) / 2.0
    pill_top = ym - pill_h / 2.0
    pill_bot = ym + pill_h / 2.0
    hw = head_w / 2.0

    if y_end > y_start:
        # Downward arrow: tail at y_start, tip at y_end.
        base_y = y_end - head_len
        shaft_end = base_y + (1.4 if not dash else -0.8)
        elems.append(line(x, y_start, x, pill_top, stroke=stroke, sw=sw, dash=dash))
        elems.append(line(x, pill_bot, x, shaft_end, stroke=stroke, sw=sw, dash=dash))
        elems.append(filled_triangle([(x - hw, base_y), (x + hw, base_y), (x, y_end)], stroke))
    else:
        # Upward arrow: tail at y_start, tip at y_end.
        base_y = y_end + head_len
        shaft_end = base_y - (1.4 if not dash else -1.0)
        # Draw both segments moving upward so dot cadence stays crisp approaching the head.
        pad_dot = 1.6 if dash else 0.0
        elems.append(line(x, y_start, x, pill_bot + pad_dot, stroke=stroke, sw=sw, dash=dash))
        elems.append(line(x, pill_top - pad_dot, x, shaft_end, stroke=stroke, sw=sw, dash=dash))
        elems.append(filled_triangle([(x - hw, base_y), (x + hw, base_y), (x, y_end)], stroke))

    # Opaque knockout pad slightly wider than the pill clears the horizontal boundary rules cleanly.
    px = x - pill_w / 2.0
    elems.append(rect(px - 1.2, pill_top - 0.6, pill_w + 2.4, pill_h + 1.2, fill=PAPER, stroke="none", sw=0, rx=2.8))
    elems.append(rect(px, pill_top, pill_w, pill_h, fill=PAPER, stroke=stroke, sw=0.9, rx=2.5, dash=pill_dash))
    elems.append(text(x, ym + 2.75, label, size=8.2, weight="bold", fill=stroke, anchor="middle"))
    return elems


def arrow_horizontal(
    x_start: float,
    x_end: float,
    y: float,
    stroke: str,
    sw: float,
    dash: str = "",
    head_len: float = 6.6,
    head_w: float = 5.2,
) -> list[str]:
    """Draw a horizontal arrow from x_start to x_end with an explicit filled head."""
    hw = head_w / 2.0
    if x_end > x_start:
        base_x = x_end - head_len
        shaft_end = base_x + (1.2 if not dash else -0.8)
        tri = [(base_x, y - hw), (base_x, y + hw), (x_end, y)]
    else:
        base_x = x_end + head_len
        shaft_end = base_x - (1.2 if not dash else -0.8)
        tri = [(base_x, y - hw), (base_x, y + hw), (x_end, y)]
    return [line(x_start, y, shaft_end, y, stroke=stroke, sw=sw, dash=dash), filled_triangle(tri, stroke)]


def control_box(x: float, y: float, w: float, h: float, heading: str, gloss: str) -> list[str]:
    """Draw one protected control-plane component box."""
    cx = x + w / 2.0
    return [
        rect(x, y, w, h, fill=PAPER, stroke=INK, sw=0.95),
        rect(x + 0.45, y + 0.45, w - 0.9, 2.2, fill=ACCENT, stroke="none", sw=0),
        text(cx, y + 13.8, heading, size=8.5, weight="bold", fill=INK, anchor="middle"),
        text(cx, y + 23.6, gloss, size=8.0, fill=GRAY_DARK, anchor="middle"),
    ]


def data_box(x: float, y: float, w: float, h: float, line1: str, line2: str, line2_bold: bool = False) -> list[str]:
    """Draw one execution-side data-plane component box."""
    cx = x + w / 2.0
    return [
        rect(x, y, w, h, fill=TINT, stroke=GRAY_DARK, sw=0.95),
        text(cx, y + 15.0, line1, size=8.5, weight="bold", fill=INK, anchor="middle"),
        text(
            cx,
            y + 25.5,
            line2,
            size=8.5 if line2_bold else 8.0,
            weight="bold" if line2_bold else "normal",
            fill=INK if line2_bold else GRAY_DARK,
            anchor="middle",
        ),
    ]


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 351.0  # comfortably fits single printed page with caption
    mx = 4.0
    right = W - mx
    cw = right - mx  # 359.2 pt

    body: list[str] = [rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)]

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 15.0, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            26.8,
            "Rules flow down from the control plane; only evidence returns from the data plane",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 33.5, right, 33.5, stroke=INK, sw=0.85))

    # ── Upper band: Control plane ────────────────────────────────────────────
    cp_y = 43.0
    cp_h = 112.0
    cp_bot = cp_y + cp_h  # 155.0
    body.append(rect(mx, cp_y, cw, cp_h, fill=TINT, stroke=INK, sw=1.35))

    # Inverted title tab + plane definition gloss
    tab_h = 17.5
    cp_tab_w = 72.0
    body.append(rect(mx, cp_y, cp_tab_w, tab_h, fill=ACCENT, stroke=INK, sw=1.2))
    body.append(text(mx + cp_tab_w / 2.0, cp_y + 11.6, "Control plane", size=8.6, weight="bold", fill=PAPER))
    body.append(
        text(
            mx + cp_tab_w + 8.5,
            cp_y + 11.6,
            "Where rules for agents are set and enforced",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Subtle framing container around the five control-plane boxes
    grp_x = mx + 8.0  # 12.0
    grp_y = 66.0
    grp_w = 239.0  # right edge 251.0 (gives generous clearance for 'governs' arrow)
    grp_h = 72.5  # bottom edge 138.5
    grp_cy = grp_y + grp_h / 2.0  # 102.25
    body.append(rect(grp_x, grp_y, grp_w, grp_h, fill="none", stroke=GRAY_DARK, sw=0.8))

    # Row 1: Identity, Grants, Routing
    r1_w = 71.5
    r1_h = 28.5
    r1_gap = 4.75
    r1_x0 = grp_x + (grp_w - (3 * r1_w + 2 * r1_gap)) / 2.0  # 19.5
    r1_y = 71.5
    row1 = [
        ("Identity", "who acts"),
        ("Grants", "scoped reach"),
        ("Routing", "which tier runs"),
    ]
    for i, (heading, gloss) in enumerate(row1):
        body.extend(control_box(r1_x0 + i * (r1_w + r1_gap), r1_y, r1_w, r1_h, heading, gloss))

    # Row 2: The oracle, The merge gate
    r2_w = 104.0
    r2_h = 28.5
    r2_gap = 12.0
    r2_x0 = grp_x + (grp_w - (2 * r2_w + r2_gap)) / 2.0  # 23.0
    r2_y = 104.5
    row2 = [
        ("The oracle", "what counts as pass"),
        ("The merge gate", "what may merge"),
    ]
    for i, (heading, gloss) in enumerate(row2):
        body.extend(control_box(r2_x0 + i * (r2_w + r2_gap), r2_y, r2_w, r2_h, heading, gloss))

    # Companion box beside the five rule boxes: Accountable owner (double border)
    own_w = 70.0
    own_h = 66.0
    own_x = right - 8.0 - own_w  # 285.2
    own_y = grp_cy - own_h / 2.0  # 69.25
    own_cx = own_x + own_w / 2.0  # 320.2
    inset = 2.8
    body.append(rect(own_x, own_y, own_w, own_h, fill=PAPER, stroke=INK, sw=1.3))
    body.append(rect(own_x + inset, own_y + inset, own_w - 2 * inset, own_h - 2 * inset, fill="none", stroke=INK, sw=0.8))
    body.append(rect(own_x + inset + 0.4, own_y + inset + 0.4, own_w - 2 * inset - 0.8, 3.8, fill=INK, stroke="none", sw=0))
    body.append(text(own_cx, own_y + 22.8, "Accountable", size=8.4, weight="bold", fill=INK))
    body.append(text(own_cx, own_y + 32.8, "owner", size=8.4, weight="bold", fill=INK))
    body.append(line(own_x + 12.0, own_y + 38.4, own_x + own_w - 12.0, own_y + 38.4, stroke=GRAY_LIGHT, sw=0.8))
    body.append(text(own_cx, own_y + 48.6, "named human", size=8.0, fill=GRAY_DARK))
    body.append(text(own_cx, own_y + 57.6, "authority", size=8.0, fill=GRAY_DARK))

    # Solid governance arrow from Accountable owner into the five-box frame (>= 24 pt visible shaft)
    gov_x_start = own_x - 1.5  # 283.7 (0.85 pt clear of outer 1.3 pt stroke edge at 284.55)
    gov_x_end = grp_x + grp_w + 1.2  # 252.2 (0.80 pt clear of outer 0.8 pt stroke edge at 251.4)
    gov_mid_x = ((grp_x + grp_w) + own_x) / 2.0
    body.extend(arrow_horizontal(gov_x_start, gov_x_end, grp_cy, stroke=INK, sw=1.3))
    body.append(text(gov_mid_x, grp_cy - 5.2, "governs", size=8.0, fill=INK))

    # Flow-zone headers seated along the Control plane bottom apron
    down_xs = (35.0, 85.0, 135.0)
    up_xs = (191.0, 243.0)
    body.append(text(down_xs[1], cp_bot - 5.6, "Rules flow down", size=8.0, weight="bold", fill=ACCENT))
    body.append(text((up_xs[0] + up_xs[1]) / 2.0, cp_bot - 5.6, "Only evidence flows up", size=8.0, weight="bold", fill=INK))

    # ── Middle boundary channel ──────────────────────────────────────────────
    dp_y = 227.0
    dp_h = 68.5
    mid_y = (cp_bot + dp_y) / 2.0  # 191.0

    # Double horizontal boundary strip separating control plane from data plane
    strip_h = 4.0
    body.append(rect(mx, mid_y - strip_h / 2.0, cw, strip_h, fill=TINT, stroke="none", sw=0))
    body.append(line(mx, mid_y - strip_h / 2.0, right, mid_y - strip_h / 2.0, stroke=GRAY_DARK, sw=0.8))
    body.append(line(mx, mid_y + strip_h / 2.0, right, mid_y + strip_h / 2.0, stroke=GRAY_DARK, sw=0.8))

    # Outer edge clearances: cp_bot outer ink = 154.68 -> 155.5; dp_y outer ink = 225.50 -> 224.7
    ch_top = cp_bot + 1.5  # 155.5
    ch_bot = dp_y - 1.3  # 224.7
    pill_h = 16.0

    # Downward solid arrows: Grants, Limits, Stop
    for ax, lbl, pw in [
        (down_xs[0], "Grants", 40.0),
        (down_xs[1], "Limits", 40.0),
        (down_xs[2], "Stop", 38.0),
    ]:
        body.extend(
            arrow_vertical_with_pill(
                x=ax,
                y_start=ch_top,
                y_end=ch_bot,
                label=lbl,
                pill_w=pw,
                pill_h=pill_h,
                stroke=ACCENT,
                sw=1.9,
                head_len=7.4,
                head_w=6.2,
            )
        )

    # Upward dotted arrows: Traces, Receipts
    for ax, lbl, pw in [
        (up_xs[0], "Traces", 42.0),
        (up_xs[1], "Receipts", 48.0),
    ]:
        body.extend(
            arrow_vertical_with_pill(
                x=ax,
                y_start=ch_bot,
                y_end=ch_top,
                label=lbl,
                pill_w=pw,
                pill_h=pill_h,
                stroke=INK,
                sw=1.3,
                dash="1.4,2.8",
                pill_dash="1.4,2.0",
                head_len=7.4,
                head_w=6.0,
            )
        )

    # Right-side invariant card aligned beneath Accountable owner (no arrow crosses here)
    bar_w = own_w  # 70.0
    bar_h = 45.0
    bar_x = own_x  # 285.2
    bar_y = mid_y - bar_h / 2.0  # 167.5
    bar_cx = bar_x + bar_w / 2.0  # 320.2
    body.append(rect(bar_x - 1.2, bar_y - 0.6, bar_w + 2.4, bar_h + 1.2, fill=PAPER, stroke="none", sw=0))
    body.append(rect(bar_x, bar_y, bar_w, bar_h, fill=PAPER, stroke=INK, sw=1.05))
    body.append(rect(bar_x, bar_y, bar_w, 2.6, fill=INK, stroke="none", sw=0))
    body.append(rect(bar_x, bar_y + bar_h - 2.6, bar_w, 2.6, fill=INK, stroke="none", sw=0))
    # Geometric stop-cross glyph
    gx, gy = bar_cx, bar_y + 13.0
    body.append(f'<circle cx="{gx:.2f}" cy="{gy:.2f}" r="5.3" fill="{TINT}" stroke="{INK}" stroke-width="1.05"/>')
    body.append(line(gx - 2.6, gy - 2.6, gx + 2.6, gy + 2.6, stroke=INK, sw=1.15))
    body.append(line(gx - 2.6, gy + 2.6, gx + 2.6, gy - 2.6, stroke=INK, sw=1.15))
    body.append(text(bar_cx, bar_y + 28.0, "No rule edits", size=8.0, weight="bold", fill=INK))
    body.append(text(bar_cx, bar_y + 37.6, "from below", size=8.0, fill=GRAY_DARK))

    # ── Lower band: Data plane ───────────────────────────────────────────────
    body.append(rect(mx, dp_y, cw, dp_h, fill=PAPER, stroke=GRAY_DARK, sw=1.0))

    # Light-gray title tab (inverted contrast relative to Control plane in B&W)
    dp_tab_w = 62.0
    body.append(rect(mx, dp_y, dp_tab_w, tab_h, fill=GRAY_LIGHT, stroke=GRAY_DARK, sw=1.0))
    body.append(text(mx + dp_tab_w / 2.0, dp_y + 11.6, "Data plane", size=8.6, weight="bold", fill=INK))
    body.append(
        text(
            mx + dp_tab_w + 8.5,
            dp_y + 11.6,
            "Where the work happens",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            right - 8.0,
            dp_y + 11.6,
            "Runs under control-plane rules",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Four equal horizontal data-plane boxes
    d_pad = 8.0
    d_gap = 7.4
    d_w = (cw - 2 * d_pad - 3 * d_gap) / 4.0  # 80.25
    d_h = 36.0
    d_x0 = mx + d_pad  # 12.0
    d_y = dp_y + 24.5  # 250.5
    data_items = [
        ("Workers", "execute tasks", False),
        ("The checkout", "working tree", False),
        ("Their tools", "bounded actions", False),
        ("The bytes", "they change", True),
    ]
    for i, (l1, l2, l2_bold) in enumerate(data_items):
        body.extend(data_box(d_x0 + i * (d_w + d_gap), d_y, d_w, d_h, l1, l2, line2_bold=l2_bold))

    # ── Footer: Legend and conceptual note ───────────────────────────────────
    leg_rule_y = dp_y + dp_h + 9.0  # 303.5
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.8))

    leg_yc = leg_rule_y + 11.3  # 314.8
    leg_ty = leg_yc + 2.6  # 317.4

    # Item 1: solid rule/control arrow (24 pt span -> 17.6 pt visible shaft)
    body.extend(arrow_horizontal(mx, mx + 24.0, leg_yc, stroke=ACCENT, sw=1.9, head_len=6.4, head_w=5.2))
    body.append(text(mx + 28.5, leg_ty, "Rule or control (solid)", size=8.0, fill=INK, anchor="start"))

    # Item 2: dotted evidence arrow (24 pt span -> 17.6 pt visible shaft)
    l2_x = 134.0
    body.extend(arrow_horizontal(l2_x, l2_x + 24.0, leg_yc, stroke=INK, sw=1.3, dash="1.4,2.8", head_len=6.4, head_w=5.0))
    body.append(text(l2_x + 28.5, leg_ty, "Evidence only (dotted)", size=8.0, fill=INK, anchor="start"))

    # Item 3: double-bordered accountable human swatch
    l3_x = 266.0
    sw_w, sw_h = 13.0, 10.6
    body.append(rect(l3_x, leg_yc - sw_h / 2.0, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.1))
    body.append(rect(l3_x + 2.4, leg_yc - sw_h / 2.0 + 2.4, sw_w - 4.8, sw_h - 4.8, fill="none", stroke=INK, sw=0.8))
    body.append(text(l3_x + sw_w + 5.0, leg_ty, "Accountable human", size=8.0, fill=INK, anchor="start"))

    # Two-line conceptual grounding note
    body.append(
        text(
            mx,
            332.5,
            "No arrow from the data plane changes a rule.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            343.0,
            "One process may host both planes if no worker writes what a gate reads.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch05" / "fig-05-2-control-data-planes"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch05_planes: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
