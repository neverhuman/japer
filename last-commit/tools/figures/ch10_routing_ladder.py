#!/usr/bin/env python3
"""Draw Figure 10-3: The routing ladder.

Chapter 10 (Section 10.5 Start Cheap: The Routing Ladder) pure-vector
architectural flow diagram built strictly with tools/figures/theme.py:
- Starts from a Frozen Cohort Roster fixed before dispatch.
- Screens every arriving order at an explicit Path Owned & In Scope gate:
  unowned or unsafe paths are declined immediately to a human owner (and logged,
  never dropped silently).
- Admitted orders enter at Tier 1 (cheapest capable tier) and face Objective Gate 1.
- Promotion to Tier 2 (mid tier) and Tier 3 (top tier, justified in writing)
  happens ONLY on an objective gate failure carrying a concrete failure receipt.
- Passing any tier gate advances the artifact to Verification & Release; hitting
  the budget cap or failing Tier 3 triggers a Truthful Stop to a human owner.
- Every branch and every attempt logs into one append-only Cohort Ledger along
  the bottom (Order ID, requested vs. served tier, failing receipt, spend,
  final disposition).

Pure vector, Linux Biolinum O only (labels >= 8.1-8.8 pt, strictly >= 8.0 pt),
every non-zero stroke >= 0.85 pt, zero em dashes, zero rasters, zero opacity.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch10_routing_ladder.py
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
    path,
    rect,
    svg,
    text,
)

MIDDOT = "\u00b7"

FIG_ID = "fig-10-3"
SLUG = "fig-10-3-routing-ladder"

TITLE = "The routing ladder: start cheap, escalate only on objective gate failure"
DISPLAY_TITLE = "The routing ladder"
BADGE = "ROUTING ARCHITECTURE"
SUBTITLE = f"Start every frozen-cohort order at Tier 1  {MIDDOT}  promote only on an objective gate failure"

CAPTION = (
    "Figure 10-3. The routing ladder: every admitted order in a frozen cohort starts "
    "at the cheapest capable tier, escalates only on an objective gate failure with "
    "its receipt, declines unowned or unsafe paths immediately to a human owner, and "
    "logs every attempt into the cohort ledger."
)

ALT = (
    "Architectural flow diagram titled The routing ladder with a top-right badge reading "
    "ROUTING ARCHITECTURE and a subtitle stating to start every frozen-cohort order at "
    "Tier 1 and promote only on an objective gate failure. At the top left, a Frozen cohort "
    "roster box feeds right into an intake decision box asking whether the path is owned "
    "and in scope. If no, a dashed branch goes right to a Declined to human owner box "
    "marking unowned or unsafe paths logged before dispatch. If yes, a solid arrow enters "
    "the three-rung routing ladder on the left: Tier 1 Cheapest capable tier (default entry, "
    "accented), Tier 2 Mid tier (receives failing receipt), and Tier 3 Top tier (justified "
    "in writing). Each tier feeds right into its own solid teal Objective gate box marked "
    "with a white checkmark. A passing gate sends a solid arrow right into a shared "
    "Verification and release rail. A failing gate sends a dashed downward arrow carrying "
    "the objective failure receipt to the next tier, and a Tier 3 failure or budget cap "
    "triggers a Truthful stop box returning full trace to a human owner. Along the bottom, "
    "a full-width append-only Cohort ledger strip collects dashed telemetry arrows from "
    "declined orders, all three tiers, truthful stops, and passing gates, recording order "
    "ID, requested versus served tier, failing receipt, tokens and spend, and final disposition."
)

SPEC = """# Figure 10-3: {title}

- **Figure ID:** {fig_id} (Figure 10-3)
- **Title:** {title}
- **Kind:** Architectural decision-and-escalation flow diagram (Chapter 10 schematic)
- **Section:** 10.5 Start Cheap: The Routing Ladder (paired with 10.8 Defining a Cohort Before You Route)
- **Purpose:** Teach the operational routing rule in one visual scan: start every admitted order from a frozen cohort at Tier 1 (cheapest capable tier), promote to Tier 2 or Tier 3 exclusively upon an objective gate failure carrying its receipt, decline unowned or unsafe paths immediately to a human owner, and record every attempt in an append-only cohort ledger.
- **Data:** Schematic routing architecture (teaching diagram; makes no empirical claim).
- **Elements:** Opaque white `367.2 x 448.0 pt` backdrop (`5.10 x 6.22 in`); header with `10.8 pt` bold title `The routing ladder`, dark top-right pill `ROUTING ARCHITECTURE`, `8.3 pt` subtitle, and `1.00 pt` ink rule. Row 0 intake strip: `Frozen cohort roster` (tinted box, fixed before dispatch) feeding right into `Scope & owner gate` (`Path owned & in scope?`), branching `No` right into `Declined -> Human owner` (hatched left rail, logged pre-dispatch) and `Yes` downward into Tier 1. Main ladder (left-to-center): three escalating horizontal rungs (`Tier 1: Cheapest capable` with accent left rail, `Tier 2: Mid-tier worker` tinted, `Tier 3: Top tier (written rule)` heavy-bordered white), each wired right into its own monochrome-safe teal `Objective gate` box with crisp white checkmark; each gate sends `Pass` right into a vertical `Verification & release` collector column and `Fail + receipt` via dashed downward arrow to the next tier; failing Gate 3 or exceeding budget triggers `Truthful stop -> Human owner`. Bottom full-width `Append-only cohort ledger` band receiving dashed log drop lines from all outcomes (`Order ID · req/served tier · gate receipt · spend · disposition`). Footer clarifies schematic status. Every label is horizontal `Linux Biolinum O` at `>= 8.0 pt` (secondary labels `8.1-8.6 pt`), every non-zero stroke `>= 0.85 pt`, zero rasters, zero opacity.
- **The one thing to see:** Cheap-first routing is governed by objective gates and explicit declines, never hunches, and every path (passed, escalated, declined, or stopped) lands in the same frozen-cohort ledger.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch10_routing_ladder.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT
assert "{" not in ALT and "}" not in ALT
for _nm, _val in (("TITLE", TITLE), ("DISPLAY_TITLE", DISPLAY_TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_nm}"


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def checkmark(cx: float, cy: float, size: float = 7.0, stroke: str = PAPER, sw: float = 1.4) -> str:
    x1, y1 = cx - 0.44 * size, cy + 0.04 * size
    x2, y2 = cx - 0.12 * size, cy + 0.36 * size
    x3, y3 = cx + 0.46 * size, cy - 0.34 * size
    d = f"M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} L{x3:.2f},{y3:.2f}"
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def clip_diag_hatch(
    x: float, y: float, w: float, h: float,
    step: float = 5.4, stroke: str = GRAY_DARK, sw: float = 0.85,
) -> list[str]:
    out: list[str] = []
    c = step * 0.5
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if math.hypot(x2 - x1, y2 - y1) >= 1.2:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def person_icon(cx: float, cy: float, scale: float = 0.90, fill: str = INK) -> list[str]:
    r = 2.6 * scale
    head_y = cy - 3.2 * scale
    top_y = cy + 0.2 * scale
    bot_y = cy + 5.6 * scale
    hw = 5.4 * scale
    d = f"M{cx - hw:.2f},{bot_y:.2f} A{hw:.2f},{bot_y - top_y:.2f} 0 0,1 {cx + hw:.2f},{bot_y:.2f} Z"
    return [
        f'<circle cx="{cx:.2f}" cy="{head_y:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>',
        f'<path d="{d}" fill="{fill}" stroke="none"/>',
    ]


def draw() -> str:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt
    H = 448.0
    mx = 6.0
    right = W - mx  # 361.2 pt
    cw = right - mx  # 355.2 pt

    body: list[str] = [fill_rect(0.0, 0.0, W, H, PAPER)]

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 17.5, DISPLAY_TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))
    bw, bh = 122.0, 15.6
    body.append(rect(right - bw, 5.0, bw, bh, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    body.append(text(right - bw / 2.0, 15.8, BADGE, size=8.1, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx, 31.2, SUBTITLE, size=8.3, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 38.4, right, 38.4, stroke=INK, sw=1.00))

    # ── Row 0: Frozen cohort intake & Scope/Owner gate ───────────────────────
    y0, h0 = 48.0, 39.0
    b1_x, b1_w = mx, 106.0
    body.append(rect(b1_x, y0, b1_w, h0, fill=TINT, stroke=INK, sw=1.05, rx=2.0))
    body.append(text(b1_x + b1_w / 2.0, y0 + 14.2, "Frozen cohort roster", size=8.5, weight="bold", fill=INK))
    body.append(text(b1_x + b1_w / 2.0, y0 + 25.8, "Orders + contracts fixed", size=8.1, fill=GRAY_DARK))
    body.append(text(b1_x + b1_w / 2.0, y0 + 35.0, "before first dispatch", size=8.1, fill=GRAY_DARK))

    b2_x, b2_w = 128.0, 100.0
    body.append(line(b1_x + b1_w + 1.0, y0 + h0 / 2.0, b2_x - 2.0, y0 + h0 / 2.0, stroke=INK, sw=1.10, marker="arrow"))

    body.append(rect(b2_x, y0, b2_w, h0, fill=PAPER, stroke=INK, sw=1.15, rx=2.0))
    body.append(fill_rect(b2_x + 0.6, y0 + 0.6, b2_w - 1.2, 13.2, TINT))
    body.append(line(b2_x, y0 + 13.8, b2_x + b2_w, y0 + 13.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(b2_x + b2_w / 2.0, y0 + 10.2, "Intake & safety gate", size=8.1, weight="bold", fill=INK))
    body.append(text(b2_x + b2_w / 2.0, y0 + 24.8, "Path owned &", size=8.3, fill=INK))
    body.append(text(b2_x + b2_w / 2.0, y0 + 35.0, "in scope?", size=8.3, weight="bold", fill=INK))

    b3_x, b3_w = 252.0, right - 252.0  # 109.2 pt
    body.append(line(b2_x + b2_w + 1.0, y0 + h0 / 2.0, b3_x - 2.0, y0 + h0 / 2.0, stroke=GRAY_DARK, sw=1.05, dash="3.0,2.0", marker="arrow-gray"))
    body.append(text((b2_x + b2_w + b3_x) / 2.0, y0 + h0 / 2.0 - 4.4, "No", size=8.2, weight="bold", fill=GRAY_DARK))

    body.append(rect(b3_x, y0, b3_w, h0, fill=PAPER, stroke=INK, sw=1.05, rx=2.0, dash="3.2,2.0"))
    body.extend(clip_diag_hatch(b3_x + 0.5, y0 + 0.5, 6.2, h0 - 1.0, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(line(b3_x + 6.7, y0, b3_x + 6.7, y0 + h0, stroke=GRAY_DARK, sw=0.85))
    body.extend(person_icon(b3_x + 17.5, y0 + 13.2, scale=0.82))
    body.append(text(b3_x + 26.5, y0 + 16.0, "Declined", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(b3_x + 11.5, y0 + 27.2, "To human owner", size=8.1, fill=INK, anchor="start"))
    body.append(text(b3_x + 11.5, y0 + 36.2, "(unowned / unsafe)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # ── Geometry for 3 Tiers, Objective Gates, Verification Rail, Declined Log Lane ─
    tier_x, tier_w, tier_h = mx, 146.0, 46.0
    gate_x, gate_w, gate_h = 172.0, 72.0, 34.0
    rel_x, rel_w = 270.0, 76.0  # ends at 346.0, leaving clean 15.2 pt right lane (x=354.5) for Declined -> Ledger!

    y_t1 = 110.0
    y_t2 = 180.0
    y_t3 = 250.0

    # Yes arrow from Scope gate bottom down to Tier 1 top
    x_yes_src = b2_x + b2_w / 2.0  # 178.0
    x_yes_dst = tier_x + 73.0      # 79.0
    y_elbow = 97.5
    body.append(
        path(
            f"M{x_yes_src:.2f},{y0 + h0:.2f} L{x_yes_src:.2f},{y_elbow:.2f} "
            f"L{x_yes_dst:.2f},{y_elbow:.2f} L{x_yes_dst:.2f},{y_t1 - 1.5:.2f}",
            stroke=INK, sw=1.15, marker="arrow",
        )
    )
    body.append(fill_rect(99.0, y_elbow - 6.2, 64.0, 11.4, PAPER))
    body.append(text(131.0, y_elbow + 2.6, "Yes: admitted", size=8.2, weight="bold", fill=ACCENT))

    # Shared Verification & Release collector column
    rel_y0 = y_t1 + 4.0
    rel_y1 = y_t3 + tier_h - 4.0
    rel_h = rel_y1 - rel_y0
    body.append(rect(rel_x, rel_y0, rel_w, rel_h, fill=TINT, stroke=INK, sw=1.05, rx=2.0))
    body.append(fill_rect(rel_x + 0.6, rel_y0 + 0.6, rel_w - 1.2, 22.0, ACCENT))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 14.4, "Verification", size=8.5, weight="bold", fill=PAPER))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 42.0, "& release", size=8.5, weight="bold", fill=INK))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 54.0, "queue", size=8.5, weight="bold", fill=INK))
    body.append(line(rel_x + 9.0, rel_y0 + 66.0, rel_x + rel_w - 9.0, rel_y0 + 66.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 82.0, "Independent", size=8.1, fill=GRAY_DARK))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 93.5, "check +", size=8.1, fill=GRAY_DARK))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 105.0, "14-day", size=8.1, fill=GRAY_DARK))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 116.5, "observation", size=8.1, fill=GRAY_DARK))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 128.0, "window", size=8.1, fill=GRAY_DARK))
    body.append(text(rel_x + rel_w / 2.0, rel_y0 + 147.0, "(Ch. 11–12)", size=8.1, style="italic", fill=GRAY_DARK))

    # Three Tiers + Objective Gates
    tiers = [
        (
            y_t1,
            "Tier 1: Cheapest capable",
            "Default start for every order",
            "Lowest cost/lane · bounded grant",
            "Gate 1",
            TINT,
            ACCENT,
            True,
        ),
        (
            y_t2,
            "Tier 2: Mid-tier worker",
            "Only after Gate 1 failure",
            "Gets failing receipt + clean diff",
            "Gate 2",
            PAPER,
            GRAY_DARK,
            False,
        ),
        (
            y_t3,
            "Tier 3: Top tier (written)",
            "Only after Gate 2 fail or rule",
            "Written justification required",
            "Gate 3",
            PAPER,
            INK,
            False,
        ),
    ]

    for idx, (ty, t_title, t_sub1, t_sub2, g_lbl, fill_col, rail_col, is_default) in enumerate(tiers):
        cy = ty + tier_h / 2.0
        body.append(rect(tier_x, ty, tier_w, tier_h, fill=fill_col, stroke=INK, sw=1.10 if is_default else 0.95, rx=2.0))
        body.append(fill_rect(tier_x + 0.5, ty + 0.5, 4.0, tier_h - 1.0, rail_col))
        body.append(text(tier_x + 9.5, ty + 14.6, t_title, size=8.5, weight="bold", fill=INK, anchor="start"))
        body.append(text(tier_x + 9.5, ty + 27.0, t_sub1, size=8.2, fill=INK, anchor="start"))
        body.append(text(tier_x + 9.5, ty + 38.4, t_sub2, size=8.1, fill=GRAY_DARK, anchor="start"))

        gy = cy - gate_h / 2.0
        body.append(line(tier_x + tier_w + 0.8, cy, gate_x - 2.0, cy, stroke=INK, sw=1.10, marker="arrow"))

        body.append(rect(gate_x, gy, gate_w, gate_h, fill=ACCENT, stroke=INK, sw=1.20, rx=2.0))
        body.append(checkmark(gate_x + 12.0, cy, size=7.2, stroke=PAPER, sw=1.45))
        body.append(text(gate_x + 21.0, cy - 1.8, "Objective", size=8.2, weight="bold", fill=PAPER, anchor="start"))
        body.append(text(gate_x + 21.0, cy + 9.0, g_lbl, size=8.3, weight="bold", fill=PAPER, anchor="start"))

        body.append(line(gate_x + gate_w + 1.0, cy, rel_x - 2.0, cy, stroke=INK, sw=1.10, marker="arrow"))
        body.append(text((gate_x + gate_w + rel_x) / 2.0, cy - 4.4, "Pass", size=8.1, weight="bold", fill=ACCENT))

        gx_mid = gate_x + gate_w / 2.0
        if idx < 2:
            next_ty = tiers[idx + 1][0]
            y_drop = ty + tier_h + 10.5
            x_drop_dst = tier_x + 73.0
            body.append(
                path(
                    f"M{gx_mid:.2f},{gy + gate_h:.2f} L{gx_mid:.2f},{y_drop:.2f} "
                    f"L{x_drop_dst:.2f},{y_drop:.2f} L{x_drop_dst:.2f},{next_ty - 1.5:.2f}",
                    stroke=INK, sw=1.05, dash="3.4,2.0", marker="arrow",
                )
            )
            body.append(fill_rect(96.0, y_drop - 6.0, 96.0, 11.2, PAPER))
            body.append(text(144.0, y_drop + 2.6, "Objective fail + receipt", size=8.1, weight="bold", fill=INK))

    # ── Truthful stop box beneath Gate 3 ─────────────────────────────────────
    st_y, st_h = 318.0, 34.0
    st_x, st_w = 104.0, 152.0
    gx_mid = gate_x + gate_w / 2.0
    body.append(line(gx_mid, y_t3 + tier_h / 2.0 + gate_h / 2.0 + 0.8, gx_mid, st_y - 1.5, stroke=INK, sw=1.10, dash="3.2,2.0", marker="arrow"))
    body.append(fill_rect(gx_mid - 42.0, 298.5, 84.0, 11.0, PAPER))
    body.append(text(gx_mid, 307.0, "Fail / budget cap", size=8.1, weight="bold", fill=INK))

    body.append(rect(st_x, st_y, st_w, st_h, fill=PAPER, stroke=INK, sw=1.20, rx=2.0))
    body.append(fill_rect(st_x + 0.6, st_y + 0.6, 4.0, st_h - 1.2, INK))
    body.extend(person_icon(st_x + 17.5, st_y + 17.0, scale=0.88))
    body.append(text(st_x + 28.0, st_y + 13.8, "Truthful stop to owner", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(st_x + 28.0, st_y + 25.4, "Halt with trace; no silent retry", size=8.1, fill=GRAY_DARK, anchor="start"))

    # ── Append-only Cohort Ledger along bottom ───────────────────────────────
    led_y, led_h = 376.0, 42.0
    body.append(rect(mx, led_y, cw, led_h, fill=TINT, stroke=INK, sw=1.20, rx=2.0))
    body.append(fill_rect(mx + 0.6, led_y + 0.6, cw - 1.2, 16.5, INK))
    body.append(
        text(
            mx + 8.0,
            led_y + 11.8,
            "Append-only cohort ledger  (every attempt and disposition logged)",
            size=8.4,
            weight="bold",
            fill=PAPER,
            anchor="start",
        )
    )
    body.append(
        text(
            mx + 8.0,
            led_y + 30.0,
            f"Order ID  {MIDDOT}  req vs. served tier  {MIDDOT}  gate receipt  {MIDDOT}  tokens & spend  {MIDDOT}  disposition",
            size=8.2,
            fill=INK,
            anchor="start",
        )
    )

    # Dashed telemetry drop-lines into Cohort Ledger from ALL four channels
    # 1. Tiers (left)
    body.append(line(tier_x + 32.0, y_t3 + tier_h + 0.8, tier_x + 32.0, led_y - 2.0, stroke=GRAY_DARK, sw=0.95, dash="2.6,2.0", marker="arrow-gray"))
    body.append(text(tier_x + 37.5, 333.0, "All tier", size=8.1, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(tier_x + 37.5, 343.5, "attempts", size=8.1, style="italic", fill=GRAY_DARK, anchor="start"))
    # 2. Truthful stop
    body.append(line(st_x + st_w / 2.0, st_y + st_h + 0.8, st_x + st_w / 2.0, led_y - 2.0, stroke=GRAY_DARK, sw=0.95, dash="2.6,2.0", marker="arrow-gray"))
    # 3. Verification & release queue
    body.append(line(rel_x + rel_w / 2.0, rel_y1 + 0.8, rel_x + rel_w / 2.0, led_y - 2.0, stroke=GRAY_DARK, sw=0.95, dash="2.6,2.0", marker="arrow-gray"))
    # 4. Declined box -> right outer telemetry lane straight down into Cohort Ledger
    x_dec_log = 354.5
    body.append(line(x_dec_log, y0 + h0 + 0.8, x_dec_log, led_y - 2.0, stroke=GRAY_DARK, sw=0.95, dash="2.6,2.0", marker="arrow-gray"))
    body.append(fill_rect(342.0, 93.0, 20.0, 11.0, PAPER))
    body.append(text(354.5, 101.2, "log", size=8.0, style="italic", fill=GRAY_DARK))

    # ── Footer ───────────────────────────────────────────────────────────────
    body.append(line(mx, 425.0, right, 425.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            438.0,
            "Schematic routing policy (Ch. 10). Never escalate on hunches; every promotion requires a gate receipt.",
            size=8.1,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def validate_svg_source(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert "opacity=" not in src_text.lower(), "Transparency forbidden for KDP print"
    for m in re.finditer(r'font-family="([^"]+)"', src_text):
        assert m.group(1) == FONT, f"Non-Biolinum font found: {m.group(1)}"
    for m in re.finditer(r'font-size="([0-9.]+)"', src_text):
        fs = float(m.group(1))
        assert fs >= MIN_PT, f"Font size below {MIN_PT} pt: {fs}"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', src_text):
        sw = float(m.group(1))
        assert sw == 0.0 or sw >= 0.85, f"Non-zero stroke-width below 0.85 pt: {sw}"


def main() -> int:
    dest = FIGURES / "ch10" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    validate_svg_source(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch10_routing_ladder: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
