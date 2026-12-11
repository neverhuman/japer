#!/usr/bin/env python3
"""Draw Figure 19-1: The agent threat model on one page.

Chapter 19 signature exhibit (section 19.1, end of 19.1.1; referenced across
19.1.2 and 19.1.3) for *The Last Commit*, rendered as pure vector art via
tools/figures/theme.py:

- Top inbound band ("Inbound triggers: what can reach the agent"): three equal
  cards spanning untrusted external triggers tagged [U] (dashed GRAY_DARK
  border, TINT fill: Inbound hooks, Dependency updates) and an authoritative
  control path tagged [C] (solid ACCENT border, heavy INK top strip, inverted
  white-on-ACCENT badge, PAPER fill: Guard or stop signal), routing downward
  into the Agent boundary with bare vertical shafts well above 12 pt.
- Three-column horizontal trust-boundary core (aligned flush top and bottom):
  1. Left column ("1. What it can read"): one trusted source tagged [T]
     (PAPER fill, thick solid INK border, solid INK left rail, inverted black
     [T] badge: Operator policy) separated by a horizontal divider rule from
     four untrusted data-ingress cards tagged [U] (TINT fill, dashed GRAY_DARK
     border, open dashed [U] badge: Task ticket, Repo files and deps, Web pages
     and docs, Customer data fields). Solid INK ([T]) and dashed GRAY_DARK ([U])
     arrows cross the trust boundary rightward with >= 12 pt bare shafts.
  2. Center column ("2. Agent boundary"): focal double-bordered container (TINT
     fill, 1.60 pt solid ACCENT outer frame, inset 0.85 pt solid INK double
     border, inverted white-on-ACCENT title strip) enclosing a dotted-border
     Model box ("Shared context", [T] + [U] convergence pills, and a diagonally
     hatched warning inset reading "Confused deputy: Untrusted text merges in
     context"), a downward solid arrow labeled "tool call" (>= 12 pt bare
     shaft), and a solid-bordered Harness box routing every call to boundary
     gates G1 to G4. The right exit edge forms a thick 2.40 pt solid ACCENT
     vertical control-plane gate wall crowned by a horizontal bordered label
     ("Control plane check") and mounting four diamond boundary gates G1 to G4.
  3. Right column ("3. What it can reach"): three gated tool-sink cards (PAPER
     fill, solid INK border, solid ACCENT left rail) reached via solid ACCENT
     arrows (>= 12 pt bare shafts) exiting G1 to G3 (G1 Repo write or PR,
     G2 Network and packages, G3 External APIs and sinks), plus one denied/
     isolated target (TINT fill, 1.20 pt solid INK border, analytically clipped
     diagonal hatch left rail at step 5.0 pt / sw 0.80 pt: G4 Secrets and host)
     behind an inverted solid INK diamond G4 and a dashed INK line terminated
     with a bold vertical deny stop-bar labeled "deny".
- Exfiltration and direct-edit channel between the core and bottom band:
  - Right-margin dash-dot GRAY_DARK collector bracket tapping only gated sinks
    G1, G2, and G3 (skipping denied G4), routing downward and left (>= 12 pt
    bare final horizontal shaft) into a dash-dot hatched box summarizing the
    exfiltration paths ("[E] Exfiltration: net, API, or PR text").
  - Vertical dashed INK downward line from the Agent boundary stopped by a bold
    horizontal deny bar above the asset strip ("Direct asset edit blocked").
- Bottom band ("4. New assets to protect"): full-width TINT box with a 21%-gray
  GRAY_LIGHT header strip and four equal horizontal cells: Prompts and policy,
  Logs and traces, Model weights, and Protected oracles (write-blocked, with a
  PAPER fill and diagonally hatched lower rail).
- Bottom two-row B&W-safe legend (every legend arrow has a >= 12 pt visible bare
  shaft) and a concise conceptual footer note (zero em dashes, zero ledger IDs,
  zero live paths, credentials, handles, vendor names, or fleet metrics).

Print specifications: exact 367.2 pt (5.10 in) printed text width, height
474.0 pt (<= 545.0 pt so figure and caption fit one 7 x 10 in KDP page),
opaque PAPER backdrop, Linux Biolinum O only (>= 8.0 pt), every non-zero
stroke >= 0.80 pt (clearing KDP's 0.75 pt floor), zero raster images, and
B&W-safe redundant encodings throughout.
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

FIG_ID = "fig-19-1"
SLUG = "fig-19-1-agent-threat-model"
TITLE = "The agent threat model on one page"
SUBTITLE = (
    "Trust boundaries, untrusted ingress, tool sinks, exfiltration paths, "
    "and four protected assets."
)
CAPTION = (
    "Figure 19-1. One-page agent threat model showing inputs, inbound triggers, "
    "reachable tool sinks, exfiltration paths, four protected assets, and the "
    "control gate at each boundary."
)
ALT = (
    "Three-column trust-boundary diagram titled The agent threat model on one "
    "page, flanked by an inbound trigger row above, an exfiltration and write-"
    "block channel below, a four-cell asset band, and a two-row monochrome-safe "
    "legend. Along the top, three cards show what can reach the agent: two "
    "shaded dashed cards tagged U for Inbound hooks and Dependency updates, "
    "whose dashed arrows enter the top of the center column, and one solid "
    "accent-bordered white card tagged C with a dark top bar and inverted badge "
    "for Guard or stop signal, whose solid arrow also enters the top. The left "
    "column, headed 1. What it can read, shows one solid white card tagged T "
    "with a heavy black left rail and inverted black badge for Operator policy, "
    "sending a solid black arrow rightward, separated by a horizontal divider "
    "from four shaded dashed cards tagged U for Task ticket, Repo files and "
    "deps, Web pages and docs, and Customer data fields, each sending a dashed "
    "gray arrow rightward. The center column, enclosed in a shaded double-"
    "bordered frame headed 2. Agent boundary on an inverted accent bar, holds a "
    "dotted-border Model box showing shared context where T and U merge, with a "
    "diagonally hatched warning inset labeled Confused deputy, untrusted text "
    "merges in context. A solid downward arrow labeled tool call leads to a "
    "solid Harness box that routes every call to gates G1 to G4. The right wall "
    "of the center box is a thick vertical accent line crowned by a horizontal "
    "bordered badge reading Control plane check and bearing four diamond gates. "
    "G1, G2, and G3 are white accent-bordered diamonds sending solid arrows "
    "rightward into column 3, headed 3. What it can reach, containing three "
    "white solid cards with accent left rails: Repo write or PR governed by a "
    "scoped token with PR text exit risk, Network and packages governed by an "
    "allowlist and lockfile with overt egress risk, and External APIs and sinks "
    "governed by read-only access or approval with webhook or post exit risk. "
    "G4 is an inverted black diamond emitting a dashed line labeled deny that "
    "stops at a heavy vertical deny bar before a shaded card with a diagonally "
    "hatched left rail reading Secrets and host, denied or isolated, no ambient "
    "keys. A dash-dot collector bracket along the right edge connects only G1, "
    "G2, and G3 downward and left into a dash-dot hatched box labeled E "
    "Exfiltration: net, API, or PR text, G1 to G3. Below the left edge of the center "
    "column, a dashed downward line ends at a heavy horizontal stop bar above "
    "the asset strip, labeled Direct asset edit blocked. The full-width bottom "
    "band, headed 4. New assets to protect with a note to keep them outside the "
    "worker write path, divides into four equal cells: Prompts and policy, Logs "
    "and traces, Model weights, and a white bottom-hatched cell for Protected "
    "oracles marked write-blocked. A two-row legend at the foot decodes the T, "
    "U, and C tags, gate diamonds G1 to G4, and the gated call, untrusted flow, "
    "denied or blocked, and exfiltration line styles."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)
assert "\u2014" not in TITLE and "\u2014" not in SUBTITLE
assert "\u2014" not in CAPTION and "\u2014" not in ALT

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt exact (5.10 in printed text block)
H = 474.0  # <= 545.0 pt so figure + caption fit one 7 x 10 in KDP page

DASH_UNTRUSTED = "3.8,2.3"
DASH_BLOCKED = "3.2,2.1"
DASH_DOTTED = "1.4,2.1"
DASH_EXFIL = "5.4,2.1,1.3,2.1"
DASH_DIVIDER = "2.5,2.5"

HEAD_LEN = 5.3
HEAD_W = 4.9

SPEC = """# Figure 19-1: {title}

- **Figure ID:** {fig_id} (Figure 19-1)
- **Title:** {title}
- **Kind:** one-page system trust-boundary diagram, Chapter 19 signature exhibit (docs/04-format.md, Figures)
- **Section:** 19.1 (`s01-the-threat-model-changed.md`, end of 19.1.1; cross-referenced across 19.1.2 and 19.1.3)
- **Purpose:** Map what an agent can read, what can reach it, where trusted policy and untrusted text merge inside the model context, what tool sinks it can reach, how overt and legitimate-channel exfiltration paths depart, the four new assets to protect, and the enforcement control at every boundary crossing.
- **Data:** none (conceptual architecture diagram with zero empirical claims or system-specific counts; specified in `records/ch19.plan-agy.md`, lines 72-79; chapter conceptual grounding draws on the book spine Security undercurrent and confused-deputy boundary framing, `L-Ch19-1`).
- **Elements:** Pure-vector trust-boundary diagram on an opaque white `PAPER` backdrop sized at 367.2 pt wide by {height:.1f} pt tall (5.10 in by {height_in:.2f} in), set exclusively in horizontal Linux Biolinum O at 8.0 pt to 9.5 pt with every non-zero stroke at least 0.85 pt in source (0.848 pt after Cairo PDF-to-SVG projection) and zero em dashes in visible text. A top header displays the bold title, one-line subtitle, and a `GRAY_LIGHT` divider rule. Above the core sits the inbound trigger band (`Inbound triggers: what can reach the agent`) containing three equal 102.0 pt cards: two `TINT`-filled dashed `GRAY_DARK` cards tagged `[U]` (`Inbound hooks` / `Webhooks, CI events` and `Dependency updates` / `New versions, feeds`) and one `PAPER`-filled `ACCENT`-bordered card with a heavy `INK` top strip and inverted white-on-`ACCENT` `[C]` badge (`Guard or stop signal` / `External kill switch`); two dashed elbow/straight arrows and one solid `ACCENT` elbow arrow descend into the top of the `Agent boundary` frame at `x = 135.0`, `157.0`, and `179.0` pt (vertical final bare shafts of 22.5 pt, 30.7 pt, and 22.5 pt, stopping at least 0.85 pt clear of outer ink strokes). The main three-column horizontal core aligns flush from `y = 116.0` to `y = 316.0` pt: (1) Left column (`1. What it can read`, 94.0 pt wide) places trusted `Operator policy` (`PAPER` fill, 1.30 pt solid `INK` border, 3.2 pt solid `INK` left rail, inverted white-on-`INK` `[T]` tag) above a dashed divider rule and four untrusted ingress cards (`TINT` fill, 0.95 pt dashed `GRAY_DARK` border, open dashed `[U]` tag: `Task ticket`, `Repo files and deps`, `Web pages and docs`, and `Customer data fields`), crossing a 21.0 pt left gutter via horizontal arrows with 12.6 to 12.7 pt visible bare shafts (solid 1.25 pt `INK` for `[T]`; dashed 1.00 pt `GRAY_DARK` for `[U]`). (2) Center column (`2. Agent boundary`, 103.0 pt wide) uses a `TINT`-filled double-bordered frame (1.60 pt solid `ACCENT` outer stroke, inset 0.85 pt solid `INK` inner line, inverted white-on-`ACCENT` banner) holding a dotted-border `PAPER` `Model` inset (`Shared context`, inline `[T]` `+` `[U]` convergence pills, and a top-hatched warning inset reading `Confused deputy` / `Untrusted text` / `merges in context`, hatch step 5.0 pt and stroke 0.85 pt), a solid downward arrow (`13.9 pt` bare shaft) labeled `tool call`, and a solid-bordered `Harness` inset with a `GRAY_LIGHT` bar (`Runtime wrapper`, `Routes every call`, `to gates G1 to G4`). Its right exit wall is a 2.40 pt solid `ACCENT` vertical control-plane gate line crowned by a 58.0 pt horizontal bordered badge (`Control plane` / `check`) and mounting four round-joined diamond gates centered on the wall (`G1`, `G2`, `G3` in `PAPER` with 1.30 pt `ACCENT` stroke and bold `INK` labels; `G4` inverted solid `INK` with bold white text). (3) Right column (`3. What it can reach`, 100.0 pt wide) aligns four 44.0 pt tool-sink cards with `G1` to `G4`: `Repo write or PR` (`Scoped token`; `Exit: PR text`), `Network and packages` (`Allowlist, lockfile`; `Exit: overt egress`), and `External APIs and sinks` (`Read-only or approval`; `Exit: webhook or post`), each in `PAPER` with a 1.00 pt solid `INK` border and 3.0 pt solid `ACCENT` left rail fed by a solid 1.15 pt `ACCENT` arrow (`13.1 pt` bare shaft); and `Secrets and host` (`Denied or isolated`; `No ambient keys`) in `TINT` with a 1.20 pt solid `INK` border and a 4.8 pt analytically clipped diagonal hatch left rail (step 5.0 pt, stroke 0.85 pt), guarded by a dashed 1.05 pt `INK` line labeled `deny` that halts at a 2.00 pt vertical solid `INK` stop-bar (`16.3 pt` bare shaft) clear of the box edge. In the middle channel below the core, a dash-dot `GRAY_DARK` right-margin collector bracket taps only gated sinks `G1`, `G2`, and `G3` (omitting denied `G4`) with small departure dots, descends down `x = 360.8` pt, and turns left via a 18.1 pt bare-shaft arrow into a dash-dot left-hatched box reading `[E] Exfiltration: net, API, or PR text (G1-G3)`; to its left, a vertical dashed `INK` arrow drops from the `Agent boundary` floor to a horizontal 2.00 pt `INK` stop-bar above the asset strip, labeled `Direct asset edit blocked` (`42.9 pt` bare shaft). The full-width bottom band (`4. New assets to protect`, right note `Keep outside worker write path`, `GRAY_LIGHT` header bar, 1.10 pt solid `INK` border) contains four equal 90.0 pt cells: `Prompts and policy` (`System rules, grants`), `Logs and traces` (`Append-only audit`), `Model weights` (`Integrity-verified`), and `Protected oracles` (`(write-blocked)`, set on `PAPER` with a bottom diagonally hatched bar). Beneath a thin divider sits a two-row monochrome-safe legend whose line samples each have bare shafts of 14.0 to 15.6 pt, closing with a one-line conceptual scope footer.
- **The one thing to see:** Trusted policy and untrusted text converge inside the same model context, so security depends on boundary gates `G1` to `G4` rather than on text filtering alone.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch19_threat_model.py`. Do not redraw or relabel; change the generator.
"""


def backdrop(w: float, h: float) -> str:
    """Emit an opaque PAPER background rectangle with zero stroke."""
    return f'<rect x="0.00" y="0.00" width="{w:.2f}" height="{h:.2f}" fill="{PAPER}" stroke="none"/>'


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector arrowhead with stroke='none'."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def filled_dot(cx: float, cy: float, r: float, fill: str) -> str:
    """Emit a small filled circular connector tap with stroke='none'."""
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'


def diamond(
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    fill: str = PAPER,
    stroke: str = ACCENT,
    sw: float = 1.30,
) -> str:
    """Emit a round-joined boundary-gate diamond centered at (cx, cy)."""
    d = (
        f"M{cx:.2f},{cy - ry:.2f} "
        f"L{cx + rx:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + ry:.2f} "
        f"L{cx - rx:.2f},{cy:.2f} Z"
    )
    return (
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" stroke-linejoin="round"/>'
    )


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = INK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal hatch segments inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.80, "hatch must stay >= 5.0 pt spacing and >= 0.80 pt stroke"
    out: list[str] = []
    if w <= 0.5 or h <= 0.5:
        return out
    c = step * 0.50
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 >= 1.1:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def arrow_right(
    x1: float,
    x2: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.15,
    dash: str = "",
    head_len: float = HEAD_LEN,
    head_w: float = HEAD_W,
) -> list[str]:
    """Draw a rightward horizontal arrow with visible bare shaft >= 12.0 pt."""
    bare = (x2 - x1) - head_len
    assert bare >= 12.0, f"rightward arrow bare shaft below 12 pt: {bare:.2f}"
    base_x = x2 - head_len
    hw = head_w / 2.0
    tuck = 0.8 if not dash else 0.0
    return [
        line(x1, y, base_x + tuck, y, stroke=stroke, sw=sw, dash=dash),
        filled_triangle([(base_x, y - hw), (base_x, y + hw), (x2, y)], stroke),
    ]


def arrow_left(
    x1: float,
    x2: float,
    y: float,
    stroke: str = GRAY_DARK,
    sw: float = 1.10,
    dash: str = "",
    head_len: float = HEAD_LEN,
    head_w: float = HEAD_W,
) -> list[str]:
    """Draw a leftward horizontal arrow from x1 down to x2 with bare shaft >= 12.0 pt."""
    bare = (x1 - x2) - head_len
    assert bare >= 12.0, f"leftward arrow bare shaft below 12 pt: {bare:.2f}"
    base_x = x2 + head_len
    hw = head_w / 2.0
    tuck = 0.8 if not dash else 0.0
    return [
        line(x1, y, base_x - tuck, y, stroke=stroke, sw=sw, dash=dash),
        filled_triangle([(base_x, y - hw), (base_x, y + hw), (x2, y)], stroke),
    ]


def arrow_down(
    x: float,
    y1: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.10,
    dash: str = "",
    head_len: float = HEAD_LEN,
    head_w: float = HEAD_W,
) -> list[str]:
    """Draw a downward vertical arrow from y1 to y2 with bare shaft >= 12.0 pt."""
    bare = (y2 - y1) - head_len
    assert bare >= 12.0, f"downward arrow bare shaft below 12 pt: {bare:.2f}"
    base_y = y2 - head_len
    hw = head_w / 2.0
    tuck = 0.8 if not dash else 0.0
    return [
        line(x, y1, x, base_y + tuck, stroke=stroke, sw=sw, dash=dash),
        filled_triangle([(x - hw, base_y), (x + hw, base_y), (x, y2)], stroke),
    ]


def blocked_right(
    x1: float,
    x_bar: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.05,
    bar_sw: float = 2.00,
    bar_half: float = 5.0,
    dash: str = DASH_BLOCKED,
) -> list[str]:
    """Draw a rightward dashed line halted by a heavy vertical deny stop-bar."""
    bare = (x_bar - bar_sw / 2.0) - x1
    assert bare >= 12.0, f"blocked rightward shaft below 12 pt: {bare:.2f}"
    return [
        line(x1, y, x_bar - bar_sw / 2.0, y, stroke=stroke, sw=sw, dash=dash),
        line(x_bar, y - bar_half, x_bar, y + bar_half, stroke=stroke, sw=bar_sw),
    ]


def blocked_down(
    x: float,
    y1: float,
    y_bar: float,
    stroke: str = INK,
    sw: float = 1.05,
    bar_sw: float = 2.00,
    bar_half: float = 5.4,
    dash: str = DASH_BLOCKED,
) -> list[str]:
    """Draw a downward dashed line halted by a heavy horizontal deny stop-bar."""
    bare = (y_bar - bar_sw / 2.0) - y1
    assert bare >= 12.0, f"blocked downward shaft below 12 pt: {bare:.2f}"
    return [
        line(x, y1, x, y_bar - bar_sw / 2.0, stroke=stroke, sw=sw, dash=dash),
        line(x - bar_half, y_bar, x + bar_half, y_bar, stroke=stroke, sw=bar_sw),
    ]


def tag_badge(
    x_right: float,
    y_top: float,
    label: str,
    kind: str,
    w: float = 15.0,
    h: float = 11.2,
) -> list[str]:
    """Draw a compact monochrome-distinct tag badge right-aligned to x_right."""
    x = x_right - w
    cx = x + w / 2.0
    y_bl = y_top + 8.3
    if kind == "T":
        box = rect(x, y_top, w, h, fill=INK, stroke=INK, sw=0.85, rx=1.0)
        fg = PAPER
    elif kind == "U":
        box = rect(x, y_top, w, h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=1.0, dash="2.2,1.5")
        fg = INK
    elif kind == "C":
        box = rect(x, y_top, w, h, fill=ACCENT, stroke=INK, sw=0.85, rx=1.0)
        fg = PAPER
    elif kind == "E":
        box = rect(x, y_top, w, h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=1.0, dash="3.2,1.3,1.0,1.3")
        fg = INK
    else:
        raise ValueError(f"unknown tag kind: {kind!r}")
    return [box, text(cx, y_bl, label, size=8.0, weight="bold", fill=fg, anchor="middle")]


def elbow_down(
    x_start: float,
    y_start: float,
    y_bend: float,
    x_end: float,
    y_end: float,
    stroke: str,
    sw: float,
    dash: str = "",
) -> list[str]:
    """Draw an orthogonal down-across-down path ending with a downward arrow."""
    final_bare = (y_end - y_bend) - HEAD_LEN
    assert final_bare >= 12.0, f"elbow final vertical bare shaft below 12 pt: {final_bare:.2f}"
    base_y = y_end - HEAD_LEN
    tuck = 0.8 if not dash else 0.0
    hw = HEAD_W / 2.0
    d = (
        f"M{x_start:.2f},{y_start:.2f} "
        f"L{x_start:.2f},{y_bend:.2f} "
        f"L{x_end:.2f},{y_bend:.2f} "
        f"L{x_end:.2f},{base_y + tuck:.2f}"
    )
    return [
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        + (f'stroke-dasharray="{dash}" ' if dash else "")
        + 'stroke-linejoin="miter"/>',
        filled_triangle([(x_end - hw, base_y), (x_end + hw, base_y), (x_end, y_end)], stroke),
    ]


def draw() -> str:
    body: list[str] = []

    # Opaque PAPER backdrop required for clean KDP print and HTML rendering.
    body.append(backdrop(W, H))

    # Shared horizontal layout coordinates (W = 367.2 pt exact).
    mx = 3.6
    right_edge = W - mx  # 363.6 pt

    # Column 1: What it can read
    lx = mx              # 3.6 pt
    lw = 94.0            # 94.0 pt wide
    lr = lx + lw         # 97.6 pt

    # Left gutter: 97.6 .. 118.6 (21.0 pt wide; arrows have 12.7 pt bare shaft)
    # Column 2: Agent boundary
    cx_l = 118.6
    gate_x = 221.6       # Right wall = thick vertical control-plane gate line
    cw = gate_x - cx_l   # 103.0 pt wide

    # Diamond boundary gates centered on gate_x = 221.6
    drx = 9.0
    dry = 9.0
    d_sw = 1.30
    d_outer_r = gate_x + drx + d_sw / 2.0  # 231.25 pt (stroke-linejoin="round")

    # Column 3: What it can reach (leaves right lane 351.9..363.6 for exfil collector)
    rx_l = 251.9
    rw = 100.0
    rx_r = rx_l + rw     # 351.9 pt
    exfil_x = 360.8      # Vertical dash-dot exfiltration collector trunk

    # Shared vertical anchors
    y_top_cards = 50.0
    h_top_cards = 27.0
    y_top_bot = y_top_cards + h_top_cards  # 77.0 pt
    y_bend = 86.5

    y_core_top = 116.0
    y_core_bot = 316.0
    h_core = y_core_bot - y_core_top       # 200.0 pt

    y_asset_top = 364.0
    y_asset_bot = 418.0
    h_asset = y_asset_bot - y_asset_top    # 54.0 pt

    # ── Band 0: Header block ─────────────────────────────────────────────────────
    body.append(text(mx, 14.2, TITLE, size=9.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 25.3, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 31.4, right_edge, 31.4, stroke=GRAY_LIGHT, sw=0.85))

    # ── Band 1: Inbound triggers (What can reach it) ─────────────────────────────
    body.append(
        text(
            W / 2.0,
            44.2,
            "Inbound triggers: what can reach the agent",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    top_w = 102.0
    top_gap = 7.0
    top_x0 = (W - (3.0 * top_w + 2.0 * top_gap)) / 2.0  # 23.6 pt
    top_cards = [
        ("Inbound hooks", "Webhooks, CI events", "U", 0.95),
        ("Dependency updates", "New versions, feeds", "U", 0.95),
        ("Guard or stop signal", "External kill switch", "C", 1.20),
    ]
    for idx, (heading, sub, kind, sw) in enumerate(top_cards):
        tx = top_x0 + idx * (top_w + top_gap)
        if kind == "U":
            body.append(
                rect(
                    tx,
                    y_top_cards,
                    top_w,
                    h_top_cards,
                    fill=TINT,
                    stroke=GRAY_DARK,
                    sw=sw,
                    rx=1.5,
                    dash=DASH_UNTRUSTED,
                )
            )
            body.append(text(tx + 5.2, y_top_cards + 11.4, heading, size=8.0, weight="bold", fill=INK, anchor="start"))
            body.append(text(tx + 5.2, y_top_cards + 22.0, sub, size=8.0, fill=GRAY_DARK, anchor="start"))
            body.extend(tag_badge(tx + top_w - 3.6, y_top_cards + 13.6, "U", "U", w=12.6, h=10.6))
        else:
            body.append(
                rect(
                    tx,
                    y_top_cards,
                    top_w,
                    h_top_cards,
                    fill=PAPER,
                    stroke=ACCENT,
                    sw=sw,
                    rx=0,
                )
            )
            # Heavy top INK accent strip paired with solid ACCENT border for B&W distinction.
            body.append(f'<rect x="{tx + 0.6:.2f}" y="{y_top_cards + 0.6:.2f}" width="{top_w - 1.2:.2f}" height="2.40" fill="{INK}" stroke="none"/>')
            body.append(text(tx + 5.2, y_top_cards + 12.2, heading, size=8.0, weight="bold", fill=INK, anchor="start"))
            body.append(text(tx + 5.2, y_top_cards + 22.4, sub, size=8.0, fill=GRAY_DARK, anchor="start"))
            body.extend(tag_badge(tx + top_w - 3.6, y_top_cards + 13.8, "C", "C", w=12.6, h=10.6))

    # Downward arrows from inbound triggers into Agent boundary top outer ink (116.0 - 0.80 = 115.20).
    y_top_arr_end = y_core_top - 0.80 - 0.90  # 114.30 pt (0.90 pt clear)
    body.extend(
        elbow_down(
            x_start=98.0,
            y_start=y_top_bot + 0.48 + 0.87,  # 78.35 pt (0.87 pt clear)
            y_bend=y_bend,
            x_end=135.0,
            y_end=y_top_arr_end,
            stroke=GRAY_DARK,
            sw=1.00,
            dash=DASH_UNTRUSTED,
        )
    )
    body.extend(
        arrow_down(
            x=157.0,
            y1=y_top_bot + 0.48 + 0.87,
            y2=y_top_arr_end,
            stroke=GRAY_DARK,
            sw=1.00,
            dash=DASH_UNTRUSTED,
        )
    )
    body.extend(
        elbow_down(
            x_start=258.0,
            y_start=y_top_bot + 0.60 + 0.85,  # 78.45 pt (0.85 pt clear)
            y_bend=y_bend,
            x_end=179.0,
            y_end=y_top_arr_end,
            stroke=ACCENT,
            sw=1.25,
        )
    )

    # ── Column kickers ───────────────────────────────────────────────────────────
    body.append(text(lx, 109.2, "1. What it can read", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(rx_l, 109.2, "3. What it can reach", size=8.2, weight="bold", fill=INK, anchor="start"))

    # Horizontal badge crowning the thick vertical control-plane gate line (no rotated text).
    cp_w = 58.0
    cp_h = 21.0
    cp_x = 189.2  # 189.2 .. 247.2 pt (10.2 pt clear of x=179 arrow, 4.7 pt clear of col 3)
    cp_y = 91.5
    body.append(rect(cp_x, cp_y, cp_w, cp_h, fill=PAPER, stroke=ACCENT, sw=1.35, rx=1.5))
    body.append(text(cp_x + cp_w / 2.0, cp_y + 9.2, "Control plane", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(cp_x + cp_w / 2.0, cp_y + 18.0, "check", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # ── Column 1: What it can read (Trusted [T] + four Untrusted [U] cards) ──────
    # Trusted card: Operator policy
    t_h = 33.0
    t_sw = 1.30
    body.append(rect(lx, y_core_top, lw, t_h, fill=PAPER, stroke=INK, sw=t_sw, rx=0))
    body.append(f'<rect x="{lx + 0.65:.2f}" y="{y_core_top + 0.65:.2f}" width="3.20" height="{t_h - 1.30:.2f}" fill="{INK}" stroke="none"/>')
    body.append(text(lx + 7.2, y_core_top + 12.2, "Operator policy", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(lx + 7.2, y_core_top + 25.0, "Rules, grant", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.extend(tag_badge(lr - 3.6, y_core_top + 17.4, "T", "T", w=12.6, h=11.0))

    # Solid INK arrow exiting trusted policy across left gutter.
    arr_l_x1_t = lr + t_sw / 2.0 + 0.85          # 99.10 pt (0.85 pt clear)
    arr_l_x2 = cx_l - 0.80 - 0.85                # 116.95 pt (0.85 pt clear of 1.60 pt outer border)
    body.extend(arrow_right(arr_l_x1_t, arr_l_x2, y_core_top + t_h / 2.0, stroke=INK, sw=1.25))

    # Trust-level split indicator between [T] and [U].
    y_split = 155.8
    body.append(line(lx, y_split, lr, y_split, stroke=GRAY_DARK, sw=0.85, dash=DASH_DIVIDER))
    body.append(
        text(
            lx + lw / 2.0,
            165.4,
            "Untrusted data ingress",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    u_cards = [
        ("Task ticket", "Issues, comments"),
        ("Repo files and deps", "Code, readmes"),
        ("Web pages and docs", "Fetched manuals"),
        ("Customer data fields", "Records, labels"),
    ]
    u_y0 = 170.0
    u_h = 32.0
    u_gap = 6.0  # 170 + 4*32 + 3*6 = 316.0 pt exact
    u_sw = 0.95
    arr_l_x1_u = lr + u_sw / 2.0 + 0.88          # 98.95 pt (0.88 pt clear)
    for idx, (heading, sub) in enumerate(u_cards):
        uy = u_y0 + idx * (u_h + u_gap)
        body.append(
            rect(
                lx,
                uy,
                lw,
                u_h,
                fill=TINT,
                stroke=GRAY_DARK,
                sw=u_sw,
                rx=1.4,
                dash=DASH_UNTRUSTED,
            )
        )
        body.append(text(lx + 4.8, uy + 12.2, heading, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(lx + 4.8, uy + 24.8, sub, size=8.0, fill=GRAY_DARK, anchor="start"))
        body.extend(tag_badge(lr - 3.6, uy + 17.0, "U", "U", w=12.6, h=10.8))
        body.extend(arrow_right(arr_l_x1_u, arr_l_x2, uy + u_h / 2.0, stroke=GRAY_DARK, sw=1.00, dash=DASH_UNTRUSTED))

    # ── Column 2: Agent boundary (focal double-bordered container) ───────────────
    body.append(rect(cx_l, y_core_top, cw, h_core, fill=TINT, stroke=ACCENT, sw=1.60))
    inset = 3.2
    in_x = cx_l + inset
    in_y = y_core_top + inset
    in_w = cw - 2.0 * inset
    in_h = h_core - 2.0 * inset
    body.append(rect(in_x, in_y, in_w, in_h, fill="none", stroke=INK, sw=0.85))

    # Inverted ACCENT title strip inside the double border.
    hdr_h = 15.8
    body.append(f'<rect x="{in_x:.2f}" y="{in_y:.2f}" width="{in_w:.2f}" height="{hdr_h:.2f}" fill="{ACCENT}" stroke="none"/>')
    body.append(line(in_x, in_y + hdr_h, in_x + in_w, in_y + hdr_h, stroke=INK, sw=0.85))
    body.append(
        text(
            166.6,
            in_y + 10.6,
            "2. Agent boundary",
            size=8.1,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # Inner column centered left of the protruding diamond gate tips (221.6 - 9.0 - 0.65 = 211.95).
    box_x = 125.6
    box_w = 82.0  # right edge 207.6 pt (4.35 pt clear of diamond outer left tips)
    box_cx = box_x + box_w / 2.0  # 166.6 pt

    # Dotted-border Model card (advisory; NOT a security boundary).
    m_y = 143.0
    m_h = 90.0
    body.append(rect(box_x, m_y, box_w, m_h, fill=PAPER, stroke=INK, sw=1.00, rx=1.4, dash=DASH_DOTTED))
    body.append(text(box_cx, m_y + 11.8, "Model", size=8.3, weight="bold", fill=INK, anchor="middle"))
    body.append(text(box_cx, m_y + 21.8, "Shared context", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Visual convergence chip row: [T] + [U]
    chip_y = m_y + 26.8
    body.extend(tag_badge(box_cx - 6.0, chip_y, "T", "T", w=14.0, h=11.0))
    body.append(text(box_cx, chip_y + 8.6, "+", size=8.5, weight="bold", fill=INK, anchor="middle"))
    body.extend(tag_badge(box_cx + 20.0, chip_y, "U", "U", w=14.0, h=11.0))

    # Diagonally hatched warning inset: Confused-deputy merge point.
    warn_x = box_x + 3.8
    warn_w = box_w - 7.6  # 74.4 pt
    warn_y = m_y + 42.6
    warn_h = 42.6
    hatch_h = 5.0
    body.append(rect(warn_x, warn_y, warn_w, warn_h, fill=TINT, stroke=INK, sw=0.95))
    body.append(f'<rect x="{warn_x + 0.45:.2f}" y="{warn_y + 0.45:.2f}" width="{warn_w - 0.90:.2f}" height="{hatch_h:.2f}" fill="{PAPER}" stroke="none"/>')
    body.extend(clip_diag_hatch(warn_x + 0.45, warn_y + 0.45, warn_w - 0.90, hatch_h, step=5.0, stroke=INK, sw=0.85))
    body.append(line(warn_x, warn_y + hatch_h + 0.45, warn_x + warn_w, warn_y + hatch_h + 0.45, stroke=INK, sw=0.85))
    body.append(text(box_cx, warn_y + 15.8, "Confused deputy", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(box_cx, warn_y + 26.4, "Untrusted text", size=8.0, fill=INK, anchor="middle"))
    body.append(text(box_cx, warn_y + 36.4, "merges in context", size=8.0, fill=INK, anchor="middle"))

    # Downward solid arrow from Model to Harness (gap = 22.0 pt, bare shaft = 13.8 pt).
    h_y = 255.0
    h_h = 52.0
    body.extend(arrow_down(box_cx, m_y + m_h + 1.40, h_y - 1.40, stroke=INK, sw=1.10))
    body.append(text(box_cx + 4.8, m_y + m_h + 13.4, "tool call", size=8.0, style="italic", fill=INK, anchor="start"))

    # Solid-bordered Harness card.
    body.append(rect(box_x, h_y, box_w, h_h, fill=PAPER, stroke=INK, sw=1.05, rx=0))
    hh_bar = 14.5
    body.append(f'<rect x="{box_x + 0.52:.2f}" y="{h_y + 0.52:.2f}" width="{box_w - 1.04:.2f}" height="{hh_bar:.2f}" fill="{GRAY_LIGHT}" stroke="none"/>')
    body.append(line(box_x, h_y + hh_bar + 0.52, box_x + box_w, h_y + hh_bar + 0.52, stroke=INK, sw=0.85))
    body.append(text(box_cx, h_y + 10.6, "Harness", size=8.1, weight="bold", fill=INK, anchor="middle"))
    body.append(text(box_cx, h_y + 25.8, "Runtime wrapper", size=8.0, fill=INK, anchor="middle"))
    body.append(text(box_cx, h_y + 36.2, "Routes every call", size=8.0, fill=INK, anchor="middle"))
    body.append(text(box_cx, h_y + 46.6, "to gates G1 to G4", size=8.0, fill=INK, anchor="middle"))

    # Heavy vertical control-plane gate wall along x = gate_x, anchored up to the badge bottom.
    body.append(line(gate_x, cp_y + cp_h + 0.65, gate_x, y_core_bot + 0.80, stroke=ACCENT, sw=2.40))

    # ── Column 3: What it can reach + Diamond boundary gates G1 to G4 ────────────
    sinks = [
        ("G1", "Repo write or PR", "Scoped token", "Exit: PR text", False),
        ("G2", "Network and packages", "Allowlist, lockfile", "Exit: overt egress", False),
        ("G3", "External APIs and sinks", "Read-only or approval", "Exit: webhook or post", False),
        ("G4", "Secrets and host", "Denied or isolated", "No ambient keys", True),
    ]
    s_h = 44.0
    s_gap = 8.0  # 116 + 4*44 + 3*8 = 316.0 pt exact
    exfil_tap_ys: list[float] = []

    for idx, (gid, heading, control, note, denied) in enumerate(sinks):
        sy = y_core_top + idx * (s_h + s_gap)
        scy = sy + s_h / 2.0
        if not denied:
            s_sw = 1.00
            body.append(rect(rx_l, sy, rw, s_h, fill=PAPER, stroke=INK, sw=s_sw, rx=0))
            body.append(f'<rect x="{rx_l + 0.50:.2f}" y="{sy + 0.50:.2f}" width="3.00" height="{s_h - 1.00:.2f}" fill="{ACCENT}" stroke="none"/>')
            body.append(text(rx_l + 6.4, sy + 13.8, heading, size=8.0, weight="bold", fill=INK, anchor="start"))
            body.append(text(rx_l + 6.4, sy + 25.0, control, size=8.0, fill=INK, anchor="start"))
            body.append(text(rx_l + 6.4, sy + 36.2, note, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

            # White ACCENT-bordered diamond gate mounted on gate_x.
            body.append(diamond(gate_x, scy, drx, dry, fill=PAPER, stroke=ACCENT, sw=d_sw))
            body.append(text(gate_x, scy + 2.8, gid, size=8.0, weight="bold", fill=INK, anchor="middle"))

            # Rightward gated-call arrow (bare shaft = 13.05 pt, clear >= 0.85 pt each side).
            body.extend(arrow_right(d_outer_r + 0.85, rx_l - s_sw / 2.0 - 0.95, scy, stroke=ACCENT, sw=1.15))
            exfil_tap_ys.append(scy)
        else:
            s_sw = 1.20
            rail_w = 4.8
            body.append(rect(rx_l, sy, rw, s_h, fill=TINT, stroke=INK, sw=s_sw, rx=0))
            body.append(f'<rect x="{rx_l + 0.60:.2f}" y="{sy + 0.60:.2f}" width="{rail_w:.2f}" height="{s_h - 1.20:.2f}" fill="{PAPER}" stroke="none"/>')
            body.extend(clip_diag_hatch(rx_l + 0.60, sy + 0.60, rail_w, s_h - 1.20, step=5.0, stroke=INK, sw=0.85))
            body.append(line(rx_l + 0.60 + rail_w, sy, rx_l + 0.60 + rail_w, sy + s_h, stroke=INK, sw=0.85))
            body.append(text(rx_l + 8.4, sy + 13.8, heading, size=8.0, weight="bold", fill=INK, anchor="start"))
            body.append(text(rx_l + 8.4, sy + 25.0, control, size=8.0, fill=INK, anchor="start"))
            body.append(text(rx_l + 8.4, sy + 36.2, note, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

            # Inverted solid INK diamond gate G4 for hard-denied boundary.
            body.append(diamond(gate_x, scy, drx, dry, fill=INK, stroke=INK, sw=d_sw))
            body.append(text(gate_x, scy + 2.8, gid, size=8.0, weight="bold", fill=PAPER, anchor="middle"))

            # Dashed line halting at a heavy vertical deny stop-bar clear of Secrets and host.
            x_bar = rx_l - s_sw / 2.0 - 1.85  # 249.45 pt (bar outer right 250.45, 0.85 pt clear of 251.30)
            body.extend(blocked_right(d_outer_r + 0.90, x_bar, scy, stroke=INK, sw=1.05, bar_sw=2.00, bar_half=5.0))
            body.append(text(240.0, scy - 7.6, "deny", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # ── Middle channel: Exfiltration collector (G1-G3 only) & write-block bar ────
    ex_box_x = 160.0
    ex_box_w = 176.0  # right edge 336.0 pt
    ex_box_y = 326.5
    ex_box_h = 22.0
    ex_cy = ex_box_y + ex_box_h / 2.0  # 337.5 pt

    # Collector taps join right outer border of G1, G2, and G3 (skipping denied G4).
    tap_x1 = rx_r + 0.50 + 0.85  # 353.25 pt (0.85 pt clear of right card border)
    for ty in exfil_tap_ys:
        body.append(filled_dot(tap_x1 + 0.9, ty, 1.45, GRAY_DARK))
        body.append(line(tap_x1 + 1.4, ty, exfil_x, ty, stroke=GRAY_DARK, sw=1.10, dash="2.8,1.8"))

    # Continuous vertical dash-dot trunk feeding leftward arrow into exfiltration box.
    body.append(line(exfil_x, exfil_tap_ys[0], exfil_x, ex_cy, stroke=GRAY_DARK, sw=1.10, dash=DASH_EXFIL))
    ex_sw = 1.10
    body.extend(arrow_left(exfil_x, ex_box_x + ex_box_w + ex_sw / 2.0 + 0.85, ex_cy, stroke=GRAY_DARK, sw=1.10, dash=DASH_EXFIL))

    # Exfiltration path banner box (dash-dot border + hatched left rail + [E] tag).
    ex_rail = 4.6
    body.append(rect(ex_box_x, ex_box_y, ex_box_w, ex_box_h, fill=PAPER, stroke=GRAY_DARK, sw=ex_sw, rx=0, dash=DASH_EXFIL))
    body.extend(clip_diag_hatch(ex_box_x + 0.55, ex_box_y + 0.55, ex_rail, ex_box_h - 1.10, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(line(ex_box_x + 0.55 + ex_rail, ex_box_y, ex_box_x + 0.55 + ex_rail, ex_box_y + ex_box_h, stroke=GRAY_DARK, sw=0.85))
    body.extend(tag_badge(ex_box_x + ex_rail + 16.8, ex_box_y + 5.6, "E", "E", w=12.6, h=10.8))
    body.append(
        text(
            ex_box_x + ex_rail + 20.6,
            ex_cy + 2.8,
            "Exfiltration: net, API, or PR text (G1\u2013G3)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Vertical dashed line from Agent boundary floor blocked above New assets to protect.
    blk_x = 138.0
    blk_y1 = y_core_bot + 0.80 + 0.90     # 317.70 pt (0.90 pt clear)
    blk_ybar = y_asset_top - 0.55 - 1.85  # 361.60 pt (0.85 pt clear from bar outer bottom 362.60 to 363.45)
    body.extend(blocked_down(blk_x, blk_y1, blk_ybar, stroke=INK, sw=1.05, bar_sw=2.00, bar_half=5.4))
    body.append(text(blk_x - 6.8, 336.0, "Direct asset edit", size=8.0, style="italic", fill=INK, anchor="end"))
    body.append(text(blk_x - 6.8, 346.2, "blocked", size=8.0, style="italic", fill=INK, anchor="end"))

    # ── Band 3: New assets to protect (4 equal horizontal cells) ─────────────────
    band_w = right_edge - mx  # 360.0 pt (4 x 90.0 pt exact)
    body.append(rect(mx, y_asset_top, band_w, h_asset, fill=TINT, stroke=INK, sw=1.10))
    ah_h = 16.2
    body.append(f'<rect x="{mx + 0.55:.2f}" y="{y_asset_top + 0.55:.2f}" width="{band_w - 1.10:.2f}" height="{ah_h:.2f}" fill="{GRAY_LIGHT}" stroke="none"/>')
    body.append(line(mx, y_asset_top + ah_h + 0.55, right_edge, y_asset_top + ah_h + 0.55, stroke=INK, sw=0.85))
    body.append(text(mx + 5.6, y_asset_top + 11.4, "4. New assets to protect", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(right_edge - 5.6, y_asset_top + 11.4, "Keep outside worker write path", size=8.0, style="italic", fill=INK, anchor="end"))

    cell_y = y_asset_top + ah_h + 0.55  # 380.75 pt
    cell_h = y_asset_bot - cell_y       # 37.25 pt
    cell_w = band_w / 4.0               # 90.0 pt exact
    assets = [
        ("Prompts and policy", "System rules, grants", False),
        ("Logs and traces", "Append-only audit", False),
        ("Model weights", "Integrity-verified", False),
        ("Protected oracles", "(write-blocked)", True),
    ]
    for idx, (title_a, desc_a, write_blocked) in enumerate(assets):
        ax = mx + idx * cell_w
        acx = ax + cell_w / 2.0
        if write_blocked:
            body.append(f'<rect x="{ax + 0.42:.2f}" y="{cell_y + 0.42:.2f}" width="{cell_w - 0.97:.2f}" height="{cell_h - 0.97:.2f}" fill="{PAPER}" stroke="none"/>')
            bh = 4.6
            by = y_asset_bot - 0.55 - bh
            body.extend(clip_diag_hatch(ax + 0.42, by, cell_w - 0.97, bh, step=5.0, stroke=INK, sw=0.85))
            body.append(line(ax, by, ax + cell_w, by, stroke=INK, sw=0.85))
            body.append(text(acx, cell_y + 13.6, title_a, size=8.0, weight="bold", fill=INK, anchor="middle"))
            body.append(text(acx, cell_y + 24.4, desc_a, size=8.0, fill=INK, anchor="middle"))
        else:
            body.append(text(acx, cell_y + 15.2, title_a, size=8.0, weight="bold", fill=INK, anchor="middle"))
            body.append(text(acx, cell_y + 26.4, desc_a, size=8.0, fill=GRAY_DARK, anchor="middle"))
        if idx > 0:
            body.append(line(ax, cell_y, ax, y_asset_bot, stroke=INK, sw=0.85))

    # ── Band 4: Two-row B&W-safe legend and conceptual scope footer ──────────────
    body.append(line(mx, 426.0, right_edge, 426.0, stroke=GRAY_LIGHT, sw=0.85))

    # Legend Row 1: node / tag encodings spaced cleanly across the 360.0 pt measure.
    ly1 = 438.4
    body.extend(tag_badge(mx + 12.6, ly1 - 8.2, "T", "T", w=12.6, h=10.4))
    body.append(text(mx + 16.0, ly1, "Trusted input", size=8.0, fill=INK, anchor="start"))

    lx2 = 81.0
    body.extend(tag_badge(lx2 + 12.6, ly1 - 8.2, "U", "U", w=12.6, h=10.4))
    body.append(text(lx2 + 16.0, ly1, "Untrusted data", size=8.0, fill=INK, anchor="start"))

    lx3 = 162.5
    body.extend(tag_badge(lx3 + 12.6, ly1 - 8.2, "C", "C", w=12.6, h=10.4))
    body.append(text(lx3 + 16.0, ly1, "Control signal", size=8.0, fill=INK, anchor="start"))

    lx4 = 242.5
    body.append(diamond(lx4 + 5.0, ly1 - 2.9, 5.0, 5.0, fill=PAPER, stroke=ACCENT, sw=1.15))
    body.append(text(lx4 + 13.0, ly1, "G1\u2013G3 gate", size=8.0, fill=INK, anchor="start"))

    lx5 = 315.5
    body.append(diamond(lx5 + 5.0, ly1 - 2.9, 5.0, 5.0, fill=INK, stroke=INK, sw=1.15))
    body.append(text(lx5 + 13.0, ly1, "G4 denied", size=8.0, fill=INK, anchor="start"))

    # Legend Row 2: edge / flow encodings (every bare shaft >= 14.0 pt).
    ly2 = 453.2
    ym2 = ly2 - 2.7
    body.extend(arrow_right(mx, mx + 19.3, ym2, stroke=ACCENT, sw=1.15))
    body.append(text(mx + 22.8, ly2, "Gated call", size=8.0, fill=INK, anchor="start"))

    rx2 = 81.0
    body.extend(arrow_right(rx2, rx2 + 19.3, ym2, stroke=GRAY_DARK, sw=1.00, dash=DASH_UNTRUSTED))
    body.append(text(rx2 + 22.8, ly2, "Untrusted flow", size=8.0, fill=INK, anchor="start"))

    rx3 = 175.0
    body.extend(blocked_right(rx3, rx3 + 16.5, ym2, stroke=INK, sw=1.05, bar_sw=1.90, bar_half=4.0))
    body.append(text(rx3 + 21.0, ly2, "Denied / blocked", size=8.0, fill=INK, anchor="start"))

    rx4 = 272.0
    body.extend(arrow_right(rx4, rx4 + 19.3, ym2, stroke=GRAY_DARK, sw=1.10, dash=DASH_EXFIL))
    body.append(text(rx4 + 22.8, ly2, "Exfiltration path [E]", size=8.0, fill=INK, anchor="start"))

    # Single-line conceptual scope footer (zero em dashes, zero ledger IDs).
    body.append(
        text(
            mx,
            467.8,
            "Conceptual architecture model; applies to any agent holding tool credentials. No live system is shown.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "em dash found in rendered SVG source"
    return out


def main() -> int:
    out_dir = FIGURES / "ch19"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    src_svg.write_text(draw(), encoding="utf-8")
    finish(src_svg)
    spec_md.write_text(
        SPEC.format(
            fig_id=FIG_ID,
            title=TITLE,
            height=H,
            height_in=H / PT_PER_IN,
            caption=CAPTION,
            alt=ALT,
        ),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
