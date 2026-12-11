#!/usr/bin/env python3
"""Draw Figure 9-4: Single-worker recovery state machine with reconciliation.

Deterministic finite-state machine for Section 9.9.3 (Effects Whose Outcome Is
Unknown), using the shared visual theme in tools/figures/theme.py:

  - Top row (normal execution path): start -> Queued -> Running (active grant)
    -> Stopped (exit logged) -> Independent check, branching right to two
    double-bordered terminal states: Accepted and Failed (handoff written).
  - Bottom row (interruption and recovery path): downward dashed transition
    (crash, timeout, or cancel) from Running to Interrupted (grant revoked),
    a crossed-out dashed gray arc (no blind retry) barring direct return to
    Running, a mandatory solid transition left into the chamfered gate state
    Reconcile uncertain receipts, a solid return path to Queued once receipts
    are settled (handoff note and fresh grant, same or replacement worker), and
    a dotted path beneath Interrupted to the double-bordered hold state Blocked
    (owner review) when an outcome remains unresolved.

Designed for the 5.10 in (367.2 pt) printed text block and Amazon KDP black-ink
paperback print: pure vector (zero raster images), opaque white PAPER backdrop,
horizontal Linux Biolinum O labels at >= 8.0 pt, every non-zero stroke >= 0.85
pt (clearing the 0.75 pt floor with margin), visible bare arrow shafts >= 12.0
pt stopping clear of state borders, PAPER knockout halos on labels crossing
lines or dividers, zero em dashes in visible text, and redundant monochrome-safe
encodings across every node class and transition line.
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

TITLE = "Single-worker recovery state machine with unknown-outcome reconciliation"

CAPTION = (
    "Figure 9-4. Single-worker execution states, routing interrupted runs through "
    "receipt reconciliation before any new attempt."
)

ALT = (
    "State-transition diagram arranged in two horizontal lanes separated by a light "
    "dashed divider. On the top lane, labeled Normal execution path, a solid start "
    "circle drops an arrow into Queued, and solid arrows proceed left to right from "
    "Queued to Running with active grant, Stopped with exit logged, and Independent "
    "check. Independent check splits right into two double-bordered terminal states: "
    "Accepted on a branch labeled pass, marked with a heavy black double border and "
    "a small checkmark, and Failed with handoff written on a branch labeled fail, "
    "marked with a dark gray double border and a small stop square. On the bottom "
    "lane, labeled Interruption and recovery path, a dashed arrow labeled crash, "
    "timeout, or cancel exits the bottom of Running and enters Interrupted with grant "
    "revoked, framed with a dashed border. A dashed gray curved arc from Interrupted "
    "back up to Running is crossed out by a bold black X and labeled no blind retry. "
    "From Interrupted, a solid arrow points left into a chamfered, filled focal box "
    "with bold white inverted text reading Reconcile uncertain receipts, mandatory "
    "gate. Two transitions exit that gate: a solid arrow runs left and up to Queued, "
    "labeled receipts settled, handoff note and fresh grant, same or replacement "
    "worker; a dotted arrow drops beneath Interrupted and runs right into a "
    "double-bordered shaded hold state aligned beneath Failed, outlined with double "
    "dotted black borders and a pause mark, labeled Blocked with owner review, on a "
    "path labeled outcome unresolved. A horizontal legend identifies normal or "
    "settled, interrupt, unresolved, and barred transitions plus double-bordered "
    "terminal or hold states, and a bottom note states that the rollback path from "
    "Failed or Blocked preserves previously accepted commits and artifacts."
)

SPEC = """# Figure 9-4: {title}

- **Figure ID:** fig-09-4
- **Title:** {title}
- **Kind:** state-transition diagram (deterministic finite-state machine; docs/04-format.md, Figures)
- **Section:** 9.9.3 (Effects Whose Outcome Is Unknown, `s09-recovery.md`)
- **Purpose:** depict long-horizon recovery as an explicit state machine requiring grant revocation, external receipt reconciliation, and handoff before any retry executes
- **Data:** none; generic reference design (relates to GAP-04, B-03, and R-AD-16; makes no claim that Admiralty passes blocker B-03)
- **Elements:** opaque white backdrop sized to the 5.10 in (367.2 pt) printed text block and {height:.1f} pt height, organized into two horizontal lanes separated by a light dashed rule (0.85 pt). Upper lane (Normal execution path): filled black start dot above Queued with downward solid entry arrow; four single-bordered rounded rectangles linked left to right by solid arrows (bare shafts >= 12.0 pt, stopping >= 0.9 pt clear of nominal box edges): Queued, Running (subtitle active grant, 1.25 pt border), Stopped (subtitle exit logged), and Independent check. A right-angle fork splits right from Independent check along a pass branch to Accepted (1.50 pt outer / 0.85 pt inner solid black double border with small vector checkmark) and a fail branch to Failed (subtitle handoff written, 1.00 pt outer / 0.85 pt inner solid dark gray double border with small stop square). Lower lane (Interruption and recovery path): dashed black orthogonal arrow labeled crash, timeout, or cancel on a white knockout pill from the bottom of Running into Interrupted (subtitle grant revoked, 1.10 pt dashed black border); dashed dark gray cubic arc arching from the top of Interrupted back to the bottom of Running, slashed at its crest by a bold black X (1.90 pt strokes over a white disc halo) and labeled no blind retry on a white knockout pill; bold solid arrow (1.20 pt) moving left from Interrupted into the chamfered octagonal gate state Reconcile uncertain receipts (subtitle mandatory gate, teal accent fill, white bold inverted text, 1.60 pt solid black border). Two transitions leave Reconcile uncertain receipts with zero edge crossings: (1) a solid return arrow (1.20 pt) exiting left and running vertically up into Queued, annotated receipts settled: handoff note and fresh grant, same or replacement worker over a white knockout halo clearing the lane divider; (2) a dotted black orthogonal arrow (1.05 pt) dropping beneath Interrupted and turning up into the hold state Blocked (subtitle owner review, light gray tint fill, 1.10 pt outer / 0.85 pt inner dotted black double border with small vector pause bars), aligned in the right exit column beneath Accepted and Failed, labeled outcome unresolved on a white knockout pill. Below a 0.85 pt horizontal rule sit a single-row legend decoding normal or settled, interrupt, unresolved, barred arrows, and double-bordered terminal or hold states, followed by a single-line footer noting that the rollback path from Failed or Blocked preserves previously accepted commits and artifacts.
- **The one thing to see:** The mandatory Reconcile uncertain receipts gate (and crossed-out direct retry shortcut) separating an interrupted run from any subsequent execution attempt.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch09_recovery_fsm.py`. Do not redraw or relabel; change the generator.
"""

# Arrow geometry constants matching theme.markers():
# viewBox="0 0 10 10", refX="9", refY="5", markerWidth="7", markerUnits="userSpaceOnUse"
# -> tip sits 0.7 pt ahead of path endpoint; triangle base sits 6.3 pt behind endpoint.
TIP_AHEAD = 0.7
TAIL_CLEAR = 0.9
TIP_CLEAR = 0.9


def halo_rect(x: float, y: float, w: float, h: float, rx: float = 2.0) -> str:
    """Opaque PAPER knockout pill behind labels crossing paths or dividers."""
    return rect(x, y, w, h, fill=PAPER, stroke="none", sw=0, rx=rx)


def rounded_state(
    x: float,
    y: float,
    w: float,
    h: float,
    title_lines: list[str],
    subtitle: str = "",
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 0.95,
    dash: str = "",
    rx: float = 5.0,
) -> list[str]:
    """Single-bordered rounded rectangle state node."""
    cx = x + w / 2.0
    cy = y + h / 2.0
    out = [rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash)]
    if subtitle:
        out.append(text(cx, cy - 2.6, title_lines[0], size=8.5, weight="bold", fill=INK))
        out.append(text(cx, cy + 8.4, subtitle, size=8.0, fill=GRAY_DARK))
    elif len(title_lines) == 1:
        out.append(text(cx, cy + 2.9, title_lines[0], size=8.5, weight="bold", fill=INK))
    else:
        lead = 10.2
        y_top = cy - (len(title_lines) - 1) * lead / 2.0 + 2.7
        for idx, line_s in enumerate(title_lines):
            out.append(text(cx, y_top + idx * lead, line_s, size=8.5, weight="bold", fill=INK))
    return out


def double_state(
    x: float,
    y: float,
    w: float,
    h: float,
    stroke: str,
    outer_sw: float,
    inner_sw: float = 0.85,
    inset: float = 2.7,
    fill: str = PAPER,
    dash: str = "",
    rx: float = 5.0,
) -> list[str]:
    """Double-bordered rounded rectangle for terminal and hold states."""
    inner_rx = max(2.2, rx - inset + 0.5)
    return [
        rect(x, y, w, h, fill=fill, stroke=stroke, sw=outer_sw, rx=rx, dash=dash),
        rect(
            x + inset,
            y + inset,
            w - 2.0 * inset,
            h - 2.0 * inset,
            fill=fill,
            stroke=stroke,
            sw=inner_sw,
            rx=inner_rx,
            dash=dash,
        ),
    ]


def chamfer_polygon(x: float, y: float, w: float, h: float, c: float) -> str:
    """SVG path for an octagonally chamfered box."""
    pts = [
        (x + c, y),
        (x + w - c, y),
        (x + w, y + c),
        (x + w, y + h - c),
        (x + w - c, y + h),
        (x + c, y + h),
        (x, y + h - c),
        (x, y + c),
    ]
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    tail = " ".join(f"L{px:.2f},{py:.2f}" for px, py in pts[1:])
    return f"{head} {tail} Z"


def icon_check(x: float, cy: float, stroke: str = INK) -> str:
    """Small pure-vector checkmark centered vertically at cy (width 5.4 pt)."""
    d = f"M{x:.2f},{cy + 0.3:.2f} L{x + 1.9:.2f},{cy + 2.3:.2f} L{x + 5.4:.2f},{cy - 2.2:.2f}"
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="1.15" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def icon_stop(x: float, cy: float, fill: str = GRAY_DARK) -> str:
    """Small pure-vector stop square centered vertically at cy (width 4.0 pt)."""
    return rect(x, cy - 2.0, 4.0, 4.0, fill=fill, stroke="none", sw=0, rx=0.5)


def icon_pause(x: float, cy: float, fill: str = INK) -> list[str]:
    """Small pure-vector pause bars centered vertically at cy (width 4.2 pt)."""
    return [
        rect(x, cy - 2.5, 1.45, 5.0, fill=fill, stroke="none", sw=0, rx=0.2),
        rect(x + 2.75, cy - 2.5, 1.45, 5.0, fill=fill, stroke="none", sw=0, rx=0.2),
    ]


FIG_HEIGHT_PT = 322.0


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = FIG_HEIGHT_PT  # <= 545.0 pt ceiling, fits comfortably on 7 x 10 in page with caption

    body: list[str] = [
        rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0),
    ]

    # ── Shared horizontal column grid ─────────────────────────────────────────
    mx = 3.4
    rx_edge = W - mx  # 363.8 pt

    # Top-row boxes (every inter-box gap is 21.2 pt -> 12.4 pt visible bare shaft).
    gap = 21.2
    qx, qw = mx, 43.0                    # 3.4 .. 46.4 (cx = 24.9)
    rnx, rnw = qx + qw + gap, 52.0       # 67.6 .. 119.6 (cx = 93.6)
    stx, stw = rnx + rnw + gap, 49.0     # 140.8 .. 189.8 (cx = 165.3)
    icx, icw = stx + stw + gap, 60.0     # 211.0 .. 271.0 (cx = 241.0)
    term_w = 67.2
    term_x = rx_edge - term_w            # 296.6 .. 363.8 (cx = 330.2); fork gap = 25.6 pt

    # Top-row vertical coordinates.
    row1_h = 42.0
    row1_y = 59.0
    row1_mid = row1_y + row1_h / 2.0     # 80.0
    row1_bot = row1_y + row1_h           # 101.0

    acc_y, acc_h = 36.0, 36.0            # 36.0 .. 72.0 (mid = 54.0)
    acc_mid = acc_y + acc_h / 2.0
    fail_y, fail_h = 86.0, 40.0          # 86.0 .. 126.0 (mid = 106.0)
    fail_mid = fail_y + fail_h / 2.0

    # Bottom-row vertical coordinates and horizontal layout.
    row2_mid = 221.0
    rec_x, rec_w, rec_h = 56.0, 104.0, 46.0   # 56.0 .. 160.0, y = 198.0 .. 244.0
    rec_y = row2_mid - rec_h / 2.0
    rec_bot = rec_y + rec_h

    int_x, int_w, int_h = 190.0, 81.0, 42.0   # 190.0 .. 271.0, y = 200.0 .. 242.0
    int_y = row2_mid - int_h / 2.0
    int_bot = int_y + int_h

    blk_x, blk_w, blk_h = term_x, term_w, 42.0  # 296.6 .. 363.8, aligned with terminals
    blk_y = row2_mid - blk_h / 2.0
    blk_bot = blk_y + blk_h

    y_divider = 144.0

    # ── Lane labels and subtle horizontal zone divider ────────────────────────
    body.append(
        text(mx, 15.0, "Normal execution path", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start")
    )
    body.append(
        line(mx, y_divider, rx_edge, y_divider, stroke=GRAY_LIGHT, sw=0.85, dash="3.0 3.0")
    )
    body.append(
        text(
            rx_edge,
            y_divider + 12.2,
            "Interruption and recovery path",
            size=8.0,
            weight="bold",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # ── Start state and entry arrow into Queued ───────────────────────────────
    start_cx = qx + qw / 2.0  # 24.9
    start_cy = 31.0
    start_r = 3.8
    body.append(
        f'<circle cx="{start_cx:.2f}" cy="{start_cy:.2f}" r="{start_r:.2f}" fill="{INK}" stroke="none"/>'
    )
    body.append(text(start_cx + 7.2, start_cy + 2.6, "start", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(
        line(
            start_cx,
            start_cy + start_r + TAIL_CLEAR,
            start_cx,
            row1_y - TIP_CLEAR - TIP_AHEAD,
            stroke=INK,
            sw=1.0,
            marker="arrow",
        )
    )

    # ── Top-row forward arrows (normal path) ──────────────────────────────────
    for x_left_end, x_right_start in [
        (qx + qw, rnx),
        (rnx + rnw, stx),
        (stx + stw, icx),
    ]:
        body.append(
            line(
                x_left_end + TAIL_CLEAR,
                row1_mid,
                x_right_start - TIP_CLEAR - TIP_AHEAD,
                row1_mid,
                stroke=INK,
                sw=1.0,
                marker="arrow",
            )
        )

    # Fork from Independent check right into Accepted (pass) and Failed (fail).
    x_fork = 276.4
    x_term_end = term_x - TIP_CLEAR - TIP_AHEAD  # 295.0 (bare horiz arm = 12.3 pt)
    body.append(line(icx + icw + TAIL_CLEAR, row1_mid, x_fork, row1_mid, stroke=INK, sw=1.0))
    body.append(
        path(
            f"M{x_fork:.2f},{row1_mid:.2f} L{x_fork:.2f},{acc_mid:.2f} L{x_term_end:.2f},{acc_mid:.2f}",
            stroke=INK,
            sw=1.0,
            marker="arrow",
        )
    )
    body.append(
        path(
            f"M{x_fork:.2f},{row1_mid:.2f} L{x_fork:.2f},{fail_mid:.2f} L{x_term_end:.2f},{fail_mid:.2f}",
            stroke=GRAY_DARK,
            sw=1.0,
            marker="arrow-gray",
        )
    )
    body.append(halo_rect(277.6, acc_mid - 11.4, 17.6, 9.6, rx=1.5))
    body.append(text(286.4, acc_mid - 4.2, "pass", size=8.0, style="italic", fill=INK))
    body.append(halo_rect(278.9, fail_mid - 11.4, 14.8, 9.6, rx=1.5))
    body.append(text(286.3, fail_mid - 4.2, "fail", size=8.0, style="italic", fill=GRAY_DARK))

    # ── Interruption and recovery transitions ─────────────────────────────────
    # 1. Downward dashed arrow: Running -> Interrupted (crash, timeout, or cancel).
    x_drop = 96.0
    x_int_in = 209.0
    y_drop_h = 171.0
    r_turn = 5.0
    d_interrupt = (
        f"M{x_drop:.2f},{row1_bot + TAIL_CLEAR:.2f} "
        f"L{x_drop:.2f},{y_drop_h - r_turn:.2f} "
        f"Q{x_drop:.2f},{y_drop_h:.2f} {x_drop + r_turn:.2f},{y_drop_h:.2f} "
        f"L{x_int_in - r_turn:.2f},{y_drop_h:.2f} "
        f"Q{x_int_in:.2f},{y_drop_h:.2f} {x_int_in:.2f},{y_drop_h + r_turn:.2f} "
        f"L{x_int_in:.2f},{int_y - TIP_CLEAR - TIP_AHEAD:.2f}"
    )
    body.append(path(d_interrupt, stroke=INK, sw=1.0, dash="4.2 2.5", marker="arrow"))
    lbl_int_cx = (x_drop + x_int_in) / 2.0  # 152.5
    lbl_int_w = 82.8
    body.append(halo_rect(lbl_int_cx - lbl_int_w / 2.0, y_drop_h - 6.6, lbl_int_w, 12.2, rx=2.0))
    body.append(text(lbl_int_cx, y_drop_h + 2.4, "crash, timeout, or cancel", size=8.0, style="italic", fill=INK))

    # 2. Barred shortcut arc: Interrupted -> Running (crossed out by bold ink X).
    p0x, p0y = 238.0, int_y - TAIL_CLEAR           # (238.0, 199.1)
    c1x, c1y = 238.0, 120.0
    c2x, c2y = 112.0, 126.0
    p3x, p3y = 112.0, row1_bot + TIP_CLEAR + TIP_AHEAD + 0.1  # (112.0, 102.7), tip at 102.0
    d_barred = f"M{p0x:.2f},{p0y:.2f} C{c1x:.2f},{c1y:.2f} {c2x:.2f},{c2y:.2f} {p3x:.2f},{p3y:.2f}"
    body.append(path(d_barred, stroke=GRAY_DARK, sw=0.90, dash="3.0 1.9", marker="arrow-gray"))

    # Cubic Bezier point at t = 0.50: 0.125*P0 + 0.375*C1 + 0.375*C2 + 0.125*P3.
    t = 0.50
    b0, b1, b2, b3 = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3
    xc = b0 * p0x + b1 * c1x + b2 * c2x + b3 * p3x  # 175.0
    yc = b0 * p0y + b1 * c1y + b2 * c2y + b3 * p3y  # 129.98
    xs = 4.9
    body.append(f'<circle cx="{xc:.2f}" cy="{yc:.2f}" r="7.20" fill="{PAPER}" stroke="none"/>')
    body.append(
        f'<path d="M{xc - xs:.2f},{yc - xs:.2f} L{xc + xs:.2f},{yc + xs:.2f} '
        f'M{xc + xs:.2f},{yc - xs:.2f} L{xc - xs:.2f},{yc + xs:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="1.90" stroke-linecap="round"/>'
    )
    nbr_w = 56.0
    body.append(halo_rect(xc - nbr_w / 2.0, yc - 20.6, nbr_w, 11.4, rx=2.0))
    body.append(text(xc, yc - 12.2, "no blind retry", size=8.0, weight="bold", style="italic", fill=INK))

    # 3. Mandatory transition left: Interrupted -> Reconcile uncertain receipts.
    # Reconcile outer stroke is 1.6 pt (+0.8 pt outside nominal edges).
    rec_right_clear = 1.5
    body.append(
        line(
            int_x - TAIL_CLEAR - 0.1,
            row2_mid,
            rec_x + rec_w + rec_right_clear + TIP_AHEAD,
            row2_mid,
            stroke=INK,
            sw=1.20,
            marker="arrow",
        )
    )

    # 4. Return path (settled): Reconcile uncertain receipts -> Queued.
    x_ret = 14.2
    d_return = (
        f"M{rec_x - rec_right_clear:.2f},{row2_mid:.2f} "
        f"L{x_ret + r_turn:.2f},{row2_mid:.2f} "
        f"Q{x_ret:.2f},{row2_mid:.2f} {x_ret:.2f},{row2_mid - r_turn:.2f} "
        f"L{x_ret:.2f},{row1_bot + TIP_CLEAR + TIP_AHEAD:.2f}"
    )
    body.append(path(d_return, stroke=INK, sw=1.20, marker="arrow"))

    ret_lx = x_ret + 5.2  # 19.4 pt (unbroken upward arrow spine sits 5.2 pt to the left)
    body.append(halo_rect(ret_lx - 2.4, 123.5, 72.2, 53.0, rx=2.0))
    body.append(text(ret_lx, 132.4, "receipts settled:", size=8.0, weight="bold", style="italic", fill=INK, anchor="start"))
    body.append(text(ret_lx, 141.9, "handoff note and", size=8.0, style="italic", fill=INK, anchor="start"))
    body.append(text(ret_lx, 151.4, "fresh grant", size=8.0, style="italic", fill=INK, anchor="start"))
    body.append(text(ret_lx, 162.8, "same or", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(ret_lx, 172.1, "replacement worker", size=8.0, fill=GRAY_DARK, anchor="start"))

    # 5. Unresolved path (dotted): Reconcile uncertain receipts -> Blocked.
    x_rec_cx = rec_x + rec_w / 2.0    # 108.0
    x_blk_cx = blk_x + blk_w / 2.0    # 330.2
    y_unres = 272.5
    d_unresolved = (
        f"M{x_rec_cx:.2f},{rec_bot + rec_right_clear:.2f} "
        f"L{x_rec_cx:.2f},{y_unres - r_turn:.2f} "
        f"Q{x_rec_cx:.2f},{y_unres:.2f} {x_rec_cx + r_turn:.2f},{y_unres:.2f} "
        f"L{x_blk_cx - r_turn:.2f},{y_unres:.2f} "
        f"Q{x_blk_cx:.2f},{y_unres:.2f} {x_blk_cx:.2f},{y_unres - r_turn:.2f} "
        f"L{x_blk_cx:.2f},{blk_bot + TIP_CLEAR + TIP_AHEAD:.2f}"
    )
    body.append(path(d_unresolved, stroke=INK, sw=1.05, dash="1.2 2.4", marker="arrow"))
    unres_cx = (x_rec_cx + x_blk_cx) / 2.0  # 219.1
    unres_w = 70.6
    body.append(halo_rect(unres_cx - unres_w / 2.0, y_unres - 6.6, unres_w, 12.2, rx=2.0))
    body.append(text(unres_cx, y_unres + 2.4, "outcome unresolved", size=8.0, style="italic", fill=INK))

    # ── Top-row state nodes ───────────────────────────────────────────────────
    body.extend(rounded_state(qx, row1_y, qw, row1_h, ["Queued"], sw=0.95))
    body.extend(rounded_state(rnx, row1_y, rnw, row1_h, ["Running"], subtitle="active grant", sw=1.25))
    body.extend(rounded_state(stx, row1_y, stw, row1_h, ["Stopped"], subtitle="exit logged", sw=0.95))
    body.extend(rounded_state(icx, row1_y, icw, row1_h, ["Independent", "check"], sw=0.95))

    # Terminal state: Accepted (1.50 pt outer solid black double border + checkmark).
    body.extend(double_state(term_x, acc_y, term_w, acc_h, stroke=INK, outer_sw=1.50, inner_sw=0.85, inset=2.8))
    acc_cx = term_x + term_w / 2.0
    acc_group_w = 5.4 + 2.8 + 35.6
    acc_ix = acc_cx - acc_group_w / 2.0
    body.append(icon_check(acc_ix, acc_mid + 0.1, stroke=INK))
    body.append(text(acc_ix + 8.2, acc_mid + 2.9, "Accepted", size=8.5, weight="bold", fill=INK, anchor="start"))

    # Terminal state: Failed (1.00 pt outer solid dark gray double border + stop square).
    body.extend(double_state(term_x, fail_y, term_w, fail_h, stroke=GRAY_DARK, outer_sw=1.00, inner_sw=0.85, inset=2.6))
    fail_cx = term_x + term_w / 2.0
    fail_group_w = 4.0 + 2.8 + 23.7
    fail_ix = fail_cx - fail_group_w / 2.0
    body.append(icon_stop(fail_ix, fail_mid - 5.2, fill=GRAY_DARK))
    body.append(text(fail_ix + 6.8, fail_mid - 2.6, "Failed", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(fail_cx, fail_mid + 8.4, "handoff written", size=8.0, fill=GRAY_DARK))

    # ── Bottom-row state nodes ────────────────────────────────────────────────
    # Focal gate state: chamfered accent octagon with inverted white bold text.
    body.append(
        f'<path d="{chamfer_polygon(rec_x, rec_y, rec_w, rec_h, 8.5)}" '
        f'fill="{ACCENT}" stroke="{INK}" stroke-width="1.60" stroke-linejoin="miter"/>'
    )
    body.append(text(x_rec_cx, rec_y + 15.8, "Reconcile uncertain", size=8.5, weight="bold", fill=PAPER))
    body.append(text(x_rec_cx, rec_y + 25.8, "receipts", size=8.5, weight="bold", fill=PAPER))
    body.append(text(x_rec_cx, rec_y + 36.8, "mandatory gate", size=8.0, fill=PAPER))

    # Interrupted state: dashed black single border.
    body.extend(
        rounded_state(
            int_x,
            int_y,
            int_w,
            int_h,
            ["Interrupted"],
            subtitle="grant revoked",
            fill=PAPER,
            stroke=INK,
            sw=1.10,
            dash="4.2 2.4",
        )
    )

    # Hold state: Blocked (tint fill + double dotted black border + pause bars).
    body.extend(
        double_state(
            blk_x,
            blk_y,
            blk_w,
            blk_h,
            stroke=INK,
            outer_sw=1.10,
            inner_sw=0.85,
            inset=2.7,
            fill=TINT,
            dash="1.2 2.3",
        )
    )
    blk_group_w = 4.2 + 2.8 + 31.4
    blk_ix = x_blk_cx - blk_group_w / 2.0
    body.extend(icon_pause(blk_ix, row2_mid - 5.2, fill=INK))
    body.append(text(blk_ix + 7.0, row2_mid - 2.6, "Blocked", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(x_blk_cx, row2_mid + 8.4, "owner review", size=8.0, fill=GRAY_DARK))

    # ── Single-row legend strip (every arrow swatch has >= 12.7 pt bare shaft) ─
    y_leg_rule = 286.5
    body.append(line(mx, y_leg_rule, rx_edge, y_leg_rule, stroke=GRAY_LIGHT, sw=0.85))

    y_leg = 297.2
    y_leg_txt = y_leg + 2.6
    sw_len = 19.2  # 19.2 - 6.3 marker base = 12.9 pt bare shaft
    lx = mx

    def leg_arrow(x: float, label: str, label_w: float, stroke: str = INK, sw: float = 1.0,
                  dash: str = "", marker: str = "arrow", barred: bool = False) -> float:
        body.append(line(x, y_leg, x + sw_len, y_leg, stroke=stroke, sw=sw, dash=dash, marker=marker))
        if barred:
            bx = x + 6.4
            body.append(f'<circle cx="{bx:.2f}" cy="{y_leg:.2f}" r="3.20" fill="{PAPER}" stroke="none"/>')
            body.append(
                f'<path d="M{bx - 2.4:.2f},{y_leg - 2.4:.2f} L{bx + 2.4:.2f},{y_leg + 2.4:.2f} '
                f'M{bx + 2.4:.2f},{y_leg - 2.4:.2f} L{bx - 2.4:.2f},{y_leg + 2.4:.2f}" '
                f'fill="none" stroke="{INK}" stroke-width="1.35" stroke-linecap="round"/>'
            )
        body.append(text(x + sw_len + 3.4, y_leg_txt, label, size=8.0, fill=INK, anchor="start"))
        return x + sw_len + 3.4 + label_w

    item_gap = 10.6
    lx = leg_arrow(lx, "Normal or settled", 57.6, stroke=INK, sw=1.05) + item_gap
    lx = leg_arrow(lx, "Interrupt", 29.9, stroke=INK, sw=1.0, dash="4.2 2.5") + item_gap
    lx = leg_arrow(lx, "Unresolved", 37.1, stroke=INK, sw=1.05, dash="1.2 2.4") + item_gap
    lx = leg_arrow(lx, "Barred", 22.3, stroke=GRAY_DARK, sw=0.90, dash="3.0 1.9", marker="arrow-gray", barred=True) + item_gap

    # Double-border swatch for terminal / hold states (right edge neatly aligned with rx_edge).
    db_w, db_h = 12.2, 8.6
    body.extend(double_state(lx, y_leg - db_h / 2.0, db_w, db_h, stroke=INK, outer_sw=1.10, inner_sw=0.85, inset=2.1, rx=2.0))
    body.append(text(lx + db_w + 3.4, y_leg_txt, "Terminal or hold", size=8.0, fill=INK, anchor="start"))

    # ── Single-line footer note ───────────────────────────────────────────────
    body.append(
        text(
            mx,
            313.8,
            "Rollback path from Failed or Blocked preserves previously accepted commits and artifacts.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch09" / "fig-09-4-recovery-state-machine"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT, height=FIG_HEIGHT_PT),
        encoding="utf-8",
    )
    print(f"ch09_recovery_fsm: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
