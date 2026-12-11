#!/usr/bin/env python3
"""Draw Figure 1-4: From autocomplete to agents to fleets, with verified publication marks.

Two-panel horizontal diagram for Chapter 1, Section 1.4 (Evolution of the Engineer)
of The Last Commit:
  - Panel A: Four-stage undated progression of the engineering object
    (Prior abstractions -> Autocomplete || Agent in a harness -> Fleet under controller),
    highlighting the closed act-observe-stop loop discontinuity and tagging the
    multi-agent native path as unqualified.
  - Panel B: Separate, non-linear dated reference strip showing four directly
    verified publication marks as of December 11, 2026 (three published marks up to
    the cutoff tick and one forthcoming 2027 Early Release edition beyond it).

Pure-vector, opaque white backdrop, Linux Biolinum O only (>= 8.0 pt), every
non-zero stroke >= 0.85 pt, zero em dashes in visible text, bare arrow shafts
>= 12.0 pt stopping >= 0.80 pt clear of box edges, and monochrome-safe redundant
encodings for black-and-white Amazon KDP print.

    python3 tools/figures/ch01_evolution.py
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

TITLE = "From autocomplete to agents to fleets"
SUBTITLE = "Structural loop closure paired with selected verified publication marks"
FULL_TITLE = "From autocomplete to agents to fleets, with verified publication marks"
CAPTION = (
    "Figure 1-4. Progression from prior abstractions and autocomplete to a "
    "loop-closing agent and a multi-agent fleet, accompanied by four dated "
    "publication marks verified as of December 11, 2026, including one forthcoming "
    "2027 title in Early Release (M-05, M-04, X-06, X-01)."
)
ALT = (
    "Two-panel horizontal diagram. Panel A, an undated structural progression of four "
    "equal cards joined left to right by horizontal arrows, separates open-loop tools "
    "where a human runs each step from closed-loop tools where the tool cycles inside "
    "a harness. Card 1, Prior abstractions, has a light-tint fill, a solid gray border, "
    "and badge 1; it lists compilers, libraries, and frameworks, shows a tinted square "
    "pointing by a solid arrow to a concentric circle labeled Emit, then person checks, "
    "and concludes Human iterates. Card 2, Autocomplete, has a white fill, a dashed gray "
    "border, and badge 2; it notes Suggests next tokens in the editor, shows a dashed "
    "square pointing by a dashed arrow to a concentric circle labeled Suggest, then "
    "person acts, and concludes Human iterates. Between cards 2 and 3 stands a bold "
    "vertical double divider line topped by a dark solid pill labeled Loop closes here. "
    "Card 3, Agent in a harness, has a white fill, a heavy solid black border, a dark "
    "inverted header bar, and badge 3; it reads Acts, observes, decides when to stop, "
    "shows a closed oval loop with opposing arrows inside a tinted harness box labeled "
    "Act, observe, stop in harness, and displays a solid-bordered tag reading "
    "Harness-gated stop rule. Card 4, Fleet under controller, has a white fill, a "
    "dash-dot accent border, a tinted header with diagonal top hatching, and badge 4; "
    "it reads Many agents, shared state, one owner, shows a dark controller bar linked "
    "to three miniature closed-loop stadiums over a shared-state rail labeled Many loops, "
    "shared state, and carries a dashed tag with a diagonally hatched left strip reading "
    "Native path unqualified. Panel B sits below a horizontal divider rule, titled "
    "Selected verified publication marks, tagged Not to linear scale, and noted as a "
    "separate reference strip not aligned with Panel A stages and not leverage "
    "measurements. Its horizontal axis carries non-linear break slashes between the "
    "first three published marks along a solid black rail: a filled circle at Dec 2024 "
    "to Jan 2025 for AI Engineering by Huyen, digital and print book; a filled circle "
    "at Oct 2025 for Vibe Coding by Kim and Yegge, book edition; and a filled accent "
    "diamond at Nov 2026 for the METR capability update evaluation report. A vertical "
    "dashed cutoff line labeled As of Dec 11, 2026 marks where the rail switches to a "
    "dashed gray rightward arrow carrying a dashed hollow circle at 2027 forthcoming "
    "for Agentic Engineering by Osmani, book in Early Release 2026. A single-row legend "
    "identifies the loop boundary, published book, evaluation update, and forthcoming "
    "book above a footer stating that stage order shows structure rather than adoption "
    "pace and referring readers to the caption for sources."
)

# Stage specifications for Panel A:
# (num, title_lines, body_lines, loop_lines, kind)
STAGES: list[tuple[int, tuple[str, ...], tuple[str, ...], tuple[str, ...], str]] = [
    (
        1,
        ("Prior", "abstractions"),
        ("Compilers,", "libraries,", "frameworks"),
        ("Emit, then", "person checks"),
        "prior",
    ),
    (
        2,
        ("Autocomplete",),
        ("Suggests next", "tokens in", "the editor"),
        ("Suggest, then", "person acts"),
        "autocomplete",
    ),
    (
        3,
        ("Agent in a", "harness"),
        ("Acts, observes,", "decides when", "to stop"),
        ("Act, observe,", "stop in harness"),
        "agent",
    ),
    (
        4,
        ("Fleet under", "controller"),
        ("Many agents,", "shared state,", "one owner"),
        ("Many loops,", "shared state"),
        "fleet",
    ),
]

# Directly verified dated publication marks for Panel B (as of December 11, 2026):
# (cx, date_label, title_lines, italic_title, sub_lines, marker_kind)
MARKS: list[tuple[float, str, tuple[str, ...], bool, tuple[str, ...], str]] = [
    (
        49.0,
        "Dec 2024 / Jan 2025",
        ("AI Engineering",),
        True,
        ("Huyen (book)", "Digital and print"),
        "book",
    ),
    (
        138.5,
        "Oct 2025",
        ("Vibe Coding",),
        True,
        ("Kim and Yegge", "Book edition"),
        "book",
    ),
    (
        228.0,
        "Nov 2026",
        ("METR capability", "update"),
        False,
        ("Evaluation report",),
        "eval",
    ),
    (
        318.3,
        "2027 (forthcoming)",
        ("Agentic Engineering",),
        True,
        ("Osmani (book)", "Early Release 2026"),
        "forthcoming",
    ),
]

SPEC = """# Figure 1-4: {full_title}

- **Figure ID:** fig-01-4 (`figures/ch01/fig-01-4-evolution-timeline.svg`)
- **Title:** {full_title}
- **Kind:** two-panel horizontal four-stage object progression diagram paired with a separate non-linear dated publication-mark reference strip
- **Section:** 1.4 (Evolution of the Engineer, after 1.4.2, bridging to 1.4.3)
- **Purpose:** show that the discontinuity between autocomplete and an agent is the closed act-observe-stop loop inside a harness rather than another syntax wrapper, tag the multi-agent fleet native path as unqualified (`GAP-05`), and display Chapter 1's four directly verified publication marks without inventing unverified historical years or plotting unverified social-post pins
- **Data:** `M-05` (`huyen2025-ai-engineering`, digital First Release Dec 4, 2024; print retail Jan 2025), `M-04` (`kim2025-vibecoding`, Oct 21, 2025), `X-06` (`metr2026-q4`, Nov 20, 2026), and `X-01` (`osmani-agentic-eng`, Early Release Dec 2026, forthcoming in 2027), plus scoped status tag referencing `GAP-05` (components exist; composed, qualified production path for native coding execution does not). Pure structural progression and verified bibliographic dates as of December 11, 2026; zero measured performance curves or leverage numbers.
- **Elements:** opaque white backdrop sized at {w:.1f} pt wide by {h:.1f} pt tall (5.10 in by {h_in:.2f} in, well inside the 545.0 pt single-page Amazon KDP ceiling with caption). Header block with bold sentence-case title (`From autocomplete to agents to fleets`), one-line subtitle, and full-width 1.15 pt solid ink rule. Panel A (badge `A`, `Structural progression of the engineering object`, right-aligned italic note `Undated object sequence`) divides into two bracketed zones above four equal rounded cards (`72.4 pt` wide by `144.0 pt` tall, `rx = 2.8 pt`, centered top numeral circles `1` to `4`): left dashed bracket `Open loop: human runs each step` over Stage 1 (`Prior abstractions`: light-tint fill, 0.90 pt solid dark-gray border, `Compilers, libraries, frameworks`, open schematic showing tinted square and solid 23.1 pt arrow to a concentric observer circle labeled `Emit, then person checks`, footer `Human iterates`) and Stage 2 (`Autocomplete`: white fill, 0.95 pt dashed dark-gray border, `Suggests next tokens in the editor`, open schematic showing dashed square and dashed 23.1 pt arrow to a concentric observer circle labeled `Suggest, then person acts`, footer `Human iterates`); right solid bracket `Closed loop: tool cycles in harness` over focal Stage 3 (`Agent in a harness`: white fill, 1.60 pt solid ink outer border, solid accent inverted header bar with white bold text and 1.00 pt ink bottom rule, `Acts, observes, decides when to stop`, closed accent stadium feedback loop with opposing ink directional arrowheads inside a tinted solid-bordered harness box labeled `Act, observe, stop in harness`, and bottom solid-bordered tinted tag `Harness-gated stop rule`) and Stage 4 (`Fleet under controller`: white fill, 1.45 pt dash-dot accent border, tinted header with clipped 45-degree diagonal top hatch stripe at 5.2 pt spacing and 0.85 pt dark-gray stroke, `Many agents, shared state, one owner`, controller-bar schematic linked symmetrically to three miniature tinted closed-loop stadiums resting over a square-capped shared-state rail labeled `Many loops, shared state`, and bottom dashed tag anchored by a diagonally hatched left stripe reading `Native path unqualified`). Inter-card horizontal progression arrows align along the vertical center of the body text row, each with a custom filled triangular head stopping 0.80 pt clear of adjacent outer painted borders and visible bare shafts of 13.7 pt (Stage 1 to 2), 18.4 pt (Stage 2 to 3, solid accent 1.35 pt crossing over an opaque white knockout halo), and 13.1 pt (Stage 3 to 4). Between Stages 2 and 3 runs a bold vertical double boundary line (1.20 pt solid ink paired with 1.55 pt solid accent across a 2.6 pt white channel) topped by a framed solid-accent inverted pill reading `Loop closes here`. Aligned italic summaries beneath each zone read `Output returned; loop stays with person` and `Tool runs loop; person stays accountable`. Separated by a full-width 0.90 pt light-gray rule, Panel B (badge `B`, `Selected verified publication marks`, right-aligned dashed pill `Not to linear scale`, subtitle noting the strip is separate from Panel A stages and contains no leverage measurements) renders an independent horizontal reference rail with a vertical left endcap, double-slash non-linear break marks over white knockout halos between the first three marks, and three published markers on a solid 1.20 pt ink segment: filled black circle at `Dec 2024 / Jan 2025` (`AI Engineering`, `Huyen (book)`, `Digital and print`), filled black circle at `Oct 2025` (`Vibe Coding`, `Kim and Yegge`, `Book edition`), and filled accent diamond with 0.95 pt ink border at `Nov 2026` (`METR capability update`, `Evaluation report`). A vertical 0.85 pt dashed dark-gray tick labeled `As of Dec 11, 2026` marks the transition to a dashed 1.10 pt dark-gray rightward rail ending in a filled dark-gray arrowhead (28.4 pt bare shaft clear of the fourth marker) holding a dashed hollow ink circle at `2027 (forthcoming)` (`Agentic Engineering`, `Osmani (book)`, `Early Release 2026`). Beneath a 0.85 pt light-gray rule sit a four-item single-row monochrome-safe legend (`Loop boundary`, `Published book`, `Evaluation update`, `Forthcoming book`) and a one-line footer directing readers to the caption for sources. All typography is horizontal `Linux Biolinum O` at 8.0 to 10.2 pt, every non-zero stroke is 0.85 to 1.60 pt, and zero em dashes, ledger IDs in visible SVG text, transparency attributes, or raster images appear.
- **The one thing to see:** Compilers and autocomplete leave the human running every edit-and-observe step; an agent crosses a structural boundary by closing its own act-observe-stop loop inside a harness.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch01_evolution.py`. Do not redraw or relabel; change the generator.
"""


def top_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a pure-vector filled strip rounded on top-left and top-right corners only."""
    r = min(r, w / 2.0, h)
    d = (
        f"M{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def left_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a pure-vector filled strip rounded on top-left and bottom-left corners only."""
    r = min(r, w, h / 2.0)
    d = (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x:.2f},{y + h - r:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def circle(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0, dash: str = "") -> str:
    """Emit a pure-vector circle, omitting stroke-width when unstroked."""
    if stroke == "none" or sw <= 0.0:
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"{ds}/>'


def diamond(cx: float, cy: float, half: float, fill: str, stroke: str = INK, sw: float = 0.95) -> str:
    """Emit a crisp axis-aligned diamond centered at (cx, cy)."""
    pts = (
        f"{cx:.2f},{cy - half:.2f} "
        f"{cx + half:.2f},{cy:.2f} "
        f"{cx:.2f},{cy + half:.2f} "
        f"{cx - half:.2f},{cy:.2f}"
    )
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="miter"/>'


def horiz_arrow(
    x_start: float,
    x_tip: float,
    y: float,
    color: str = INK,
    sw: float = 1.10,
    head_len: float = 5.4,
    head_half: float = 2.85,
    dash: str = "",
) -> list[str]:
    """Emit a horizontal rightward arrow with explicit geometry and bare shaft >= 12.0 pt."""
    base_x = x_tip - head_len
    bare_shaft = base_x - x_start
    assert bare_shaft >= 12.0, f"Bare arrow shaft too short: {bare_shaft:.2f} pt < 12.0 pt"
    # Overlap shaft 0.45 pt inside the filled triangle base to prevent sub-pixel hairline seams.
    shaft = line(x_start, y, base_x + 0.45, y, stroke=color, sw=sw, dash=dash)
    pts = f"{base_x:.2f},{y - head_half:.2f} {x_tip:.2f},{y:.2f} {base_x:.2f},{y + head_half:.2f}"
    head = f'<polygon points="{pts}" fill="{color}" stroke="none"/>'
    return [shaft, head]


def tri_head(x_tip: float, y: float, direction: int, color: str = INK, length: float = 4.6, half_h: float = 2.5) -> str:
    """Emit a compact filled horizontal triangular arrowhead (+1 right, -1 left)."""
    bx = x_tip - direction * length
    pts = f"{bx:.2f},{y - half_h:.2f} {x_tip:.2f},{y:.2f} {bx:.2f},{y + half_h:.2f}"
    return f'<polygon points="{pts}" fill="{color}" stroke="none"/>'


def hatch_rect_45(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float = 5.2,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.45,
) -> list[str]:
    """Emit pure-vector 45-degree diagonal lines clipped analytically inside [x, x+w] x [y, y+h]."""
    ix, iy = x + inset, y + inset
    iw, ih = max(0.0, w - 2.0 * inset), max(0.0, h - 2.0 * inset)
    stride = perp_step * math.sqrt(2.0)
    out: list[str] = []
    c = stride * 0.55
    c_max = iw + ih - 0.35
    while c < c_max:
        t_lo = max(0.0, c - ih)
        t_hi = min(iw, c)
        if (t_hi - t_lo) * math.sqrt(2.0) >= 1.5:
            out.append(line(ix + t_lo, iy + c - t_lo, ix + t_hi, iy + c - t_hi, stroke=stroke, sw=sw))
        c += stride
    return out


def multiline_centered(
    x: float,
    yc: float,
    lines_txt: tuple[str, ...],
    size: float,
    leading: float,
    weight: str = "normal",
    fill: str = INK,
    anchor: str = "middle",
    style: str = "normal",
    cap_ratio: float = 0.65,
) -> list[str]:
    """Emit text lines optically centered around vertical midline yc."""
    n = len(lines_txt)
    y0 = yc - ((n - 1) * leading) / 2.0 + (cap_ratio * size) * 0.5
    return [
        text(x, y0 + i * leading, s, size=size, weight=weight, fill=fill, anchor=anchor, style=style)
        for i, s in enumerate(lines_txt)
    ]


def draw_panel_badge(x: float, y_base: float, letter: str) -> list[str]:
    """Emit a crisp inverted square panel index badge aligned with a heading baseline."""
    side = 11.4
    top = y_base - 8.8
    return [
        rect(x, top, side, side, fill=INK, stroke="none", sw=0, rx=1.4),
        text(x + side / 2.0, y_base - 0.3, letter, size=8.0, weight="bold", fill=PAPER, anchor="middle"),
    ]


def draw_stage_schematic(cx: float, cy: float, kind: str) -> list[str]:
    """Draw the open-loop, closed-loop, or controller-fleet pure-vector glyph centered at (cx, cy)."""
    elems: list[str] = []
    if kind in ("prior", "autocomplete"):
        sq_w = 8.4
        sq_x = cx - 23.6
        obs_cx = cx + 19.6
        obs_r = 4.2
        sq_sw = 0.90
        obs_sw = 0.95
        if kind == "prior":
            elems.append(rect(sq_x, cy - sq_w / 2.0, sq_w, sq_w, fill=GRAY_LIGHT, stroke=GRAY_DARK, sw=sq_sw, rx=1.2))
            dash = ""
        else:
            elems.append(
                rect(sq_x, cy - sq_w / 2.0, sq_w, sq_w, fill=PAPER, stroke=GRAY_DARK, sw=sq_sw, rx=1.2, dash="2.4,1.6")
            )
            dash = "2.8,1.8"
        # Outer painted edge of left square to outer painted edge of concentric observer circle.
        arr_start = sq_x + sq_w + sq_sw / 2.0 + 0.90
        arr_tip = obs_cx - obs_r - obs_sw / 2.0 - 0.90
        elems.extend(horiz_arrow(arr_start, arr_tip, cy, color=GRAY_DARK, sw=1.00, head_len=4.8, head_half=2.45, dash=dash))
        # Concentric ring + center dot represents the human observer checking or acting.
        elems.append(circle(obs_cx, cy, obs_r, fill=PAPER, stroke=INK, sw=obs_sw))
        elems.append(circle(obs_cx, cy, 1.55, fill=INK))
    elif kind == "agent":
        # Rounded solid-bordered harness container framing a continuous closed act-observe-stop loop.
        hw, hh = 49.0, 20.6
        elems.append(rect(cx - hw / 2.0, cy - hh / 2.0, hw, hh, fill=TINT, stroke=INK, sw=0.90, rx=3.6))
        lx = 11.4
        lr = 5.6
        loop_d = (
            f"M{cx - lx:.2f},{cy - lr:.2f} "
            f"L{cx + lx:.2f},{cy - lr:.2f} "
            f"A{lr:.2f},{lr:.2f} 0 0 1 {cx + lx:.2f},{cy + lr:.2f} "
            f"L{cx - lx:.2f},{cy + lr:.2f} "
            f"A{lr:.2f},{lr:.2f} 0 0 1 {cx - lx:.2f},{cy - lr:.2f} Z"
        )
        elems.append(path(loop_d, stroke=ACCENT, sw=1.25))
        elems.append(tri_head(cx + 2.5, cy - lr, direction=+1, color=INK, length=4.6, half_h=2.45))
        elems.append(tri_head(cx - 2.5, cy + lr, direction=-1, color=INK, length=4.6, half_h=2.45))
    elif kind == "fleet":
        # Controller bar above three miniature closed-loop stadiums anchored onto a shared-state rail.
        bar_w, bar_h = 49.0, 4.4
        bar_y = cy - 10.0
        rail_y = cy + 8.6
        mid_y = (bar_y + bar_h + rail_y) / 2.0
        st_w, st_h = 12.2, 7.2
        st_y = mid_y - st_h / 2.0
        elems.append(rect(cx - bar_w / 2.0, bar_y, bar_w, bar_h, fill=INK, stroke="none", sw=0, rx=1.3))
        for dx in (-16.6, 0.0, 16.6):
            ax = cx + dx
            elems.append(line(ax, bar_y + bar_h, ax, st_y, stroke=INK, sw=0.85))
            elems.append(line(ax, st_y + st_h, ax, rail_y, stroke=INK, sw=0.85))
            elems.append(rect(ax - st_w / 2.0, st_y, st_w, st_h, fill=TINT, stroke=ACCENT, sw=1.15, rx=st_h / 2.0))
        elems.append(line(cx - bar_w / 2.0 + 1.4, rail_y, cx + bar_w / 2.0 - 1.4, rail_y, stroke=INK, sw=1.35))
        cap = 2.8
        elems.append(rect(cx - bar_w / 2.0, rail_y - cap / 2.0, cap, cap, fill=INK, stroke="none", sw=0))
        elems.append(rect(cx + bar_w / 2.0 - cap, rail_y - cap / 2.0, cap, cap, fill=INK, stroke="none", sw=0))
    return elems


def draw_axis_break(bx: float, ay: float) -> list[str]:
    """Emit double-slash non-linear spacing break marks over an opaque white knockout halo."""
    dx = 1.65
    dy = 3.55
    sep = 3.3
    return [
        rect(bx - sep / 2.0 - dx - 1.0, ay - 2.2, sep + 2.0 * dx + 2.0, 4.4, fill=PAPER, stroke="none", sw=0),
        line(bx - sep / 2.0 - dx, ay + dy, bx - sep / 2.0 + dx, ay - dy, stroke=GRAY_DARK, sw=0.88),
        line(bx + sep / 2.0 - dx, ay + dy, bx + sep / 2.0 + dx, ay - dy, stroke=GRAY_DARK, sw=0.88),
    ]


def verify_copy(src_text: str) -> None:
    """Enforce copy and accessibility guardrails on the generated source SVG and alt text."""
    assert "\u2014" not in src_text, "SVG source must not contain Unicode em dashes (U+2014)"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    for forbidden in ("M-04", "M-05", "X-06", "X-01", "X-26", "GAP-05", "R-JK-15", "L-68"):
        assert forbidden not in src_text, f"Keep ledger/gap token {forbidden!r} out of visible SVG source"


def build_svg() -> tuple[str, float, float]:
    """Construct Figure 1-4 as a pure-vector SVG string and return (xml, width_pt, height_pt)."""
    w = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    mx = 4.0
    right = w - mx  # 363.2 pt
    mid_x = w / 2.0  # 183.6 pt

    # Panel A horizontal grid: 4 equal cards (72.4 pt wide) with generous arrow gutters.
    cw = 72.4
    gap_outer = 21.4
    gap_mid = 26.8
    x1 = mx  # 4.0
    x2 = x1 + cw + gap_outer  # 97.8
    x3 = x2 + cw + gap_mid  # 197.0
    x4 = x3 + cw + gap_outer  # 290.8
    assert abs((x4 + cw) - right) < 1e-6, "Panel A grid does not balance to right margin"
    card_xs = (x1, x2, x3, x4)
    card_sws = (0.90, 0.95, 1.60, 1.45)

    # Vertical double discontinuity boundary centered in gap_mid (x = 183.6 pt).
    div_ink_x = mid_x - 2.0  # 181.6 pt, sw = 1.20
    div_acc_x = mid_x + 2.0  # 185.6 pt, sw = 1.55

    # Vertical coordinates.
    title_y = 14.6
    sub_y = 25.2
    top_rule_y = 31.2

    pa_base_y = 45.8
    zone_lbl_y = 59.6
    zone_brk_y = 63.8
    zone_tick = 3.2

    pill_w, pill_h = 74.0, 14.2
    pill_y = 69.2
    pill_bot = pill_y + pill_h  # 83.4

    card_y = 95.0
    card_rx = 2.8
    hdr_h = 33.0
    hdr_bot = card_y + hdr_h  # 128.0
    body_bot = 163.0
    arrow_y = (hdr_bot + body_bot) / 2.0  # 145.5
    schem_cy = 177.2
    loop_lbl_yc = 200.0
    status_top = 212.0
    card_h = 144.0
    card_bot = card_y + card_h  # 239.0
    div_bot = card_bot + 4.4  # 243.4
    zone_foot_y = 253.0

    panel_rule_y = 262.4
    pb_base_y = 277.0
    pb_sub_y = 288.2

    cutoff_x = 273.2
    cutoff_lbl_y = 302.2
    date_y = 316.2
    axis_y = 326.8
    rail_left = 11.0
    rail_tip_x = 357.8
    stem_bot = 340.0
    mark_line1_y = 349.6
    mark_lead = 9.7

    leg_rule_y = 378.8
    leg_cy = 390.2
    foot_y = 404.0
    h = round(foot_y + 7.2, 1)  # 411.2 pt (5.71 in <= 545.0 pt KDP cap)

    # Opaque pure-white backdrop rectangle with stroke disabled.
    body: list[str] = [f'<rect x="0.00" y="0.00" width="{w:.2f}" height="{h:.2f}" fill="{PAPER}" stroke="none"/>']

    # ── Header block ─────────────────────────────────────────────────────────
    body.append(text(mx, title_y, TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, sub_y, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, top_rule_y, right, top_rule_y, stroke=INK, sw=1.15))

    # ── Panel A header & open/closed zone brackets ───────────────────────────
    body.extend(draw_panel_badge(mx, pa_base_y, "A"))
    body.append(
        text(
            mx + 15.6,
            pa_base_y - 0.2,
            "Structural progression of the engineering object",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(text(right, pa_base_y - 0.2, "Undated object sequence", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # Left zone bracket (Cards 1 and 2: open loop).
    lz_l, lz_r = x1 + 1.0, x2 + cw - 1.0
    lz_cx = (lz_l + lz_r) / 2.0
    body.append(text(lz_cx, zone_lbl_y, "Open loop: human runs each step", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(
        path(
            f"M{lz_l:.2f},{zone_brk_y + zone_tick:.2f} L{lz_l:.2f},{zone_brk_y:.2f} "
            f"L{lz_r:.2f},{zone_brk_y:.2f} L{lz_r:.2f},{zone_brk_y + zone_tick:.2f}",
            stroke=GRAY_DARK,
            sw=0.90,
            dash="3.4,2.0",
        )
    )

    # Right zone bracket (Cards 3 and 4: closed loop).
    rz_l, rz_r = x3 + 1.0, x4 + cw - 1.0
    rz_cx = (rz_l + rz_r) / 2.0
    body.append(text(rz_cx, zone_lbl_y, "Closed loop: tool cycles in harness", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(
        path(
            f"M{rz_l:.2f},{zone_brk_y + zone_tick:.2f} L{rz_l:.2f},{zone_brk_y:.2f} "
            f"L{rz_r:.2f},{zone_brk_y:.2f} L{rz_r:.2f},{zone_brk_y + zone_tick:.2f}",
            stroke=INK,
            sw=1.15,
        )
    )

    # ── Vertical double discontinuity boundary line & header pill ────────────
    body.append(line(div_ink_x, pill_bot, div_ink_x, div_bot, stroke=INK, sw=1.20))
    body.append(line(div_acc_x, pill_bot, div_acc_x, div_bot, stroke=ACCENT, sw=1.55))
    body.append(line(div_ink_x - 2.6, div_bot, div_acc_x + 2.6, div_bot, stroke=INK, sw=1.00))
    body.append(rect(mid_x - pill_w / 2.0, pill_y, pill_w, pill_h, fill=ACCENT, stroke=INK, sw=1.15, rx=2.6))
    body.append(text(mid_x, pill_y + pill_h / 2.0 + 2.55, "Loop closes here", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    # ── Four progression stage cards ─────────────────────────────────────────
    for (num, title_lines, body_lines, loop_lines, kind), cx0, sw in zip(STAGES, card_xs, card_sws):
        ccx = cx0 + cw / 2.0
        if kind == "prior":
            body.append(rect(cx0, card_y, cw, card_h, fill=TINT, stroke="none", sw=0, rx=card_rx))
            body.append(top_rounded_bar(cx0, card_y, cw, hdr_h, card_rx, GRAY_LIGHT))
            body.append(line(cx0, hdr_bot, cx0 + cw, hdr_bot, stroke=GRAY_DARK, sw=0.85))
            body.append(rect(cx0, card_y, cw, card_h, fill="none", stroke=GRAY_DARK, sw=sw, rx=card_rx))
            title_fill = INK
            body_fill = INK
            loop_fill = GRAY_DARK
        elif kind == "autocomplete":
            body.append(rect(cx0, card_y, cw, card_h, fill=PAPER, stroke="none", sw=0, rx=card_rx))
            body.append(top_rounded_bar(cx0, card_y, cw, hdr_h, card_rx, TINT))
            body.append(line(cx0, hdr_bot, cx0 + cw, hdr_bot, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.0"))
            body.append(rect(cx0, card_y, cw, card_h, fill="none", stroke=GRAY_DARK, sw=sw, rx=card_rx, dash="4.0,2.4"))
            title_fill = INK
            body_fill = INK
            loop_fill = GRAY_DARK
        elif kind == "agent":
            body.append(rect(cx0, card_y, cw, card_h, fill=PAPER, stroke="none", sw=0, rx=card_rx))
            body.append(top_rounded_bar(cx0, card_y, cw, hdr_h, card_rx, ACCENT))
            body.append(line(cx0, hdr_bot, cx0 + cw, hdr_bot, stroke=INK, sw=1.00))
            body.append(rect(cx0, card_y, cw, card_h, fill="none", stroke=INK, sw=sw, rx=card_rx))
            title_fill = PAPER
            body_fill = INK
            loop_fill = INK
        else:  # fleet
            hatch_h = 5.4
            body.append(rect(cx0, card_y, cw, card_h, fill=PAPER, stroke="none", sw=0, rx=card_rx))
            body.append(top_rounded_bar(cx0, card_y, cw, hdr_h, card_rx, TINT))
            body.extend(hatch_rect_45(cx0 + 1.0, card_y + 0.5, cw - 2.0, hatch_h, perp_step=5.2, stroke=GRAY_DARK, sw=0.85, inset=0.4))
            body.append(line(cx0, card_y + hatch_h + 0.6, cx0 + cw, card_y + hatch_h + 0.6, stroke=GRAY_DARK, sw=0.85))
            body.append(line(cx0, hdr_bot, cx0 + cw, hdr_bot, stroke=ACCENT, sw=0.90, dash="5.0,2.0,1.4,2.0"))
            body.append(rect(cx0, card_y, cw, card_h, fill="none", stroke=ACCENT, sw=sw, rx=card_rx, dash="6.4,2.4,1.6,2.4"))
            title_fill = INK
            body_fill = INK
            loop_fill = INK

        # Perched stage numeral badge centered along top card edge (B&W-distinct per stage).
        badge_r = 6.2
        if kind == "prior":
            body.append(circle(ccx, card_y, badge_r, fill=TINT, stroke=GRAY_DARK, sw=0.95))
            num_fill = INK
        elif kind == "autocomplete":
            body.append(circle(ccx, card_y, badge_r, fill=PAPER, stroke=GRAY_DARK, sw=0.95, dash="2.4,1.5"))
            num_fill = INK
        elif kind == "agent":
            body.append(circle(ccx, card_y, badge_r, fill=INK, stroke=PAPER, sw=0.95))
            num_fill = PAPER
        else:
            body.append(circle(ccx, card_y, badge_r, fill=PAPER, stroke=ACCENT, sw=1.20))
            num_fill = INK
        body.append(text(ccx, card_y + 2.6, str(num), size=8.0, weight="bold", fill=num_fill, anchor="middle"))

        # Header title (optically centered below perched numeral badge).
        hdr_text_yc = (card_y + badge_r + hdr_bot) / 2.0 + (0.6 if kind == "fleet" else 0.0)
        body.extend(multiline_centered(ccx, hdr_text_yc, title_lines, size=8.2, leading=9.2, weight="bold", fill=title_fill))

        # Stage description.
        body.extend(multiline_centered(ccx, arrow_y, body_lines, size=8.0, leading=9.5, fill=body_fill))

        # Inset rule separating text from loop-mechanism glyph.
        body.append(line(cx0 + 5.0, body_bot, cx0 + cw - 5.0, body_bot, stroke=GRAY_LIGHT, sw=0.85))

        # Pure-vector loop-mechanism schematic and two-line gloss.
        body.extend(draw_stage_schematic(ccx, schem_cy, kind))
        body.extend(multiline_centered(ccx, loop_lbl_yc, loop_lines, size=8.0, leading=9.2, fill=loop_fill))

        # Aligned bottom status compartment across all four cards.
        if kind in ("prior", "autocomplete"):
            body.append(line(cx0 + 5.0, status_top, cx0 + cw - 5.0, status_top, stroke=GRAY_LIGHT, sw=0.85))
            body.append(text(ccx, (status_top + card_bot) / 2.0 + 2.4, "Human iterates", size=8.0, style="italic", fill=GRAY_DARK))
        elif kind == "agent":
            px, py, pw, ph = cx0 + 4.4, status_top + 1.8, cw - 8.8, 21.8
            body.append(rect(px, py, pw, ph, fill=TINT, stroke=INK, sw=0.90, rx=2.0))
            body.extend(multiline_centered(ccx, py + ph / 2.0, ("Harness-gated", "stop rule"), size=8.0, leading=9.0, fill=INK))
        else:
            px, py, pw, ph = cx0 + 3.8, status_top + 1.8, cw - 7.6, 21.8
            rail_w = 5.8
            body.append(rect(px, py, pw, ph, fill=PAPER, stroke="none", sw=0, rx=2.0))
            body.append(left_rounded_bar(px, py, rail_w, ph, 2.0, TINT))
            body.extend(hatch_rect_45(px, py, rail_w, ph, perp_step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.45))
            body.append(line(px + rail_w, py, px + rail_w, py + ph, stroke=INK, sw=0.85))
            body.append(rect(px, py, pw, ph, fill="none", stroke=INK, sw=0.90, rx=2.0, dash="3.0,1.7"))
            txt_cx = px + rail_w + (pw - rail_w) / 2.0
            body.extend(multiline_centered(txt_cx, py + ph / 2.0, ("Native path", "unqualified"), size=8.0, leading=9.0, weight="bold", fill=INK))

    # ── Inter-card progression arrows (outer border clearance >= 0.80 pt) ────
    clear = 0.80
    for idx, (col, sw_arr, head_l) in enumerate(((INK, 1.10, 5.2), (ACCENT, 1.35, 5.5), (INK, 1.10, 5.2))):
        left_outer = card_xs[idx] + cw + card_sws[idx] / 2.0
        right_outer = card_xs[idx + 1] - card_sws[idx + 1] / 2.0
        a_start = left_outer + clear
        a_tip = right_outer - clear
        if idx == 1:
            # Knockout halo clears the vertical double divider cleanly behind the crossing arrow.
            body.append(rect(div_ink_x - 2.3, arrow_y - 3.8, (div_acc_x - div_ink_x) + 4.8, 7.6, fill=PAPER, stroke="none", sw=0))
        body.extend(horiz_arrow(a_start, a_tip, arrow_y, color=col, sw=sw_arr, head_len=head_l, head_half=2.85))

    # Zone foot summaries below Panel A cards.
    body.append(text(lz_cx, zone_foot_y, "Output returned; loop stays with person", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(text(rz_cx, zone_foot_y, "Tool runs loop; person stays accountable", size=8.0, style="italic", fill=INK))

    # ── Panel separator ──────────────────────────────────────────────────────
    body.append(line(mx, panel_rule_y, right, panel_rule_y, stroke=GRAY_LIGHT, sw=0.95))

    # ── Panel B: independent verified publication-mark strip ─────────────────
    body.extend(draw_panel_badge(mx, pb_base_y, "B"))
    body.append(
        text(
            mx + 15.6,
            pb_base_y - 0.2,
            "Selected verified publication marks",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    ntls_w, ntls_h = 77.0, 13.0
    ntls_y = pb_base_y - 9.4
    body.append(rect(right - ntls_w, ntls_y, ntls_w, ntls_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=2.0, dash="3.0,1.8"))
    body.append(text(right - ntls_w / 2.0, ntls_y + ntls_h / 2.0 + 2.5, "Not to linear scale", size=8.0, fill=GRAY_DARK))

    body.append(
        text(
            mx,
            pb_sub_y,
            "Separate reference strip: not aligned with Panel A stages and not leverage measurements.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Verification cutoff hairline separating published works from the forthcoming 2027 edition.
    body.append(text(cutoff_x, cutoff_lbl_y, "As of Dec 11, 2026", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(line(cutoff_x, cutoff_lbl_y + 2.8, cutoff_x, axis_y + 9.2, stroke=GRAY_DARK, sw=0.85, dash="2.6,1.8"))

    # Horizontal timeline rail: solid up to Dec 11, 2026 cutoff, dashed rightward extension after.
    body.append(line(rail_left, axis_y - 4.0, rail_left, axis_y + 4.0, stroke=INK, sw=1.15))
    body.append(line(rail_left, axis_y, cutoff_x, axis_y, stroke=INK, sw=1.20))
    m4_cx = MARKS[3][0]
    m4_r = 4.35
    m4_sw = 1.20
    body.append(line(cutoff_x, axis_y, m4_cx - m4_r - m4_sw / 2.0 - 0.80, axis_y, stroke=GRAY_DARK, sw=1.10, dash="3.4,2.1"))
    ext_start = m4_cx + m4_r + m4_sw / 2.0 + 0.80
    body.extend(horiz_arrow(ext_start, rail_tip_x, axis_y, color=GRAY_DARK, sw=1.10, head_len=5.4, head_half=2.75, dash="3.4,2.1"))

    # Double-slash axis-break indicators between evenly spaced published marks.
    body.extend(draw_axis_break((MARKS[0][0] + MARKS[1][0]) / 2.0, axis_y))
    body.extend(draw_axis_break((MARKS[1][0] + MARKS[2][0]) / 2.0, axis_y))

    # Plot the four publication stem markers, dates, and bibliographic labels.
    for mcx, date_lbl, t_lines, is_italic, s_lines, mkind in MARKS:
        d_fill = GRAY_DARK if mkind == "forthcoming" else INK
        body.append(text(mcx, date_y, date_lbl, size=8.0, weight="bold", fill=d_fill, anchor="middle"))
        if mkind == "book":
            r_mark = 4.15
            body.append(line(mcx, axis_y + r_mark + 0.4, mcx, stem_bot, stroke=GRAY_DARK, sw=0.85))
            body.append(circle(mcx, axis_y, r_mark, fill=INK, stroke=INK, sw=0.90))
        elif mkind == "eval":
            half_d = 5.15
            body.append(line(mcx, axis_y + half_d + 0.5, mcx, stem_bot, stroke=GRAY_DARK, sw=0.85))
            body.append(diamond(mcx, axis_y, half_d, fill=ACCENT, stroke=INK, sw=0.95))
        else:
            body.append(line(mcx, axis_y + m4_r + 0.6, mcx, stem_bot, stroke=GRAY_DARK, sw=0.85, dash="2.2,1.5"))
            body.append(circle(mcx, axis_y, m4_r, fill=PAPER, stroke=INK, sw=m4_sw, dash="2.6,1.5"))

        row_y = mark_line1_y
        t_style = "italic" if is_italic else "normal"
        for line_s in t_lines:
            body.append(text(mcx, row_y, line_s, size=8.0, style=t_style, fill=INK, anchor="middle"))
            row_y += mark_lead
        for line_s in s_lines:
            body.append(text(mcx, row_y, line_s, size=8.0, fill=GRAY_DARK, anchor="middle"))
            row_y += mark_lead

    # ── Legend row & footer ──────────────────────────────────────────────────
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.85))

    # Item 1: loop boundary double vertical mark.
    l1 = mx + 2.0
    body.append(line(l1, leg_cy - 4.4, l1, leg_cy + 4.4, stroke=INK, sw=1.20))
    body.append(line(l1 + 3.4, leg_cy - 4.4, l1 + 3.4, leg_cy + 4.4, stroke=ACCENT, sw=1.55))
    body.append(text(l1 + 8.6, leg_cy + 2.55, "Loop boundary", size=8.0, fill=INK, anchor="start"))

    # Item 2: published book filled black circle.
    l2 = 100.5
    body.append(circle(l2, leg_cy, 3.5, fill=INK, stroke=INK, sw=0.90))
    body.append(text(l2 + 7.4, leg_cy + 2.55, "Published book", size=8.0, fill=INK, anchor="start"))

    # Item 3: evaluation update filled accent diamond.
    l3 = 191.5
    body.append(diamond(l3, leg_cy, 4.3, fill=ACCENT, stroke=INK, sw=0.90))
    body.append(text(l3 + 8.0, leg_cy + 2.55, "Evaluation update", size=8.0, fill=INK, anchor="start"))

    # Item 4: forthcoming book dashed hollow circle.
    l4 = 290.5
    body.append(circle(l4, leg_cy, 3.65, fill=PAPER, stroke=INK, sw=1.10, dash="2.4,1.4"))
    body.append(text(l4 + 7.6, leg_cy + 2.55, "Forthcoming book", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            mx,
            foot_y,
            "Stage order shows structure, not adoption pace. See the sources in the caption.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    xml = svg(w, h, body, FULL_TITLE, ALT)
    verify_copy(xml)
    return xml, w, h


def main() -> int:
    """Write fig-01-4 source SVG, outlined SVG, print PDF, and companion spec file."""
    dest = FIGURES / "ch01" / "fig-01-4-evolution-timeline"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    xml, w, h = build_svg()
    src.write_text(xml, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(full_title=FULL_TITLE, caption=CAPTION, alt=ALT, w=w, h=h, h_in=h / PT_PER_IN),
        encoding="utf-8",
    )
    print(f"ch01_evolution: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
