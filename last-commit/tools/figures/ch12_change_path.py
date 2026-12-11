#!/usr/bin/env python3
"""Draw Figure 12-4: Path of one change from admission through observation.

Signature exhibit, Part A (cross-paired with Table 12-3) for Section 12.8.3 of
*The Last Commit* (also referenced in Section 12.11.1), using tools/figures/theme.py.

Traces one generic change across Integration with Chapter 2's three identities:
  - Tier 1 (pre-release path): Admission, Exact-head gate, Merge, and Release
    build, each with a downward refuse exit stop and payload/owner arrow labels,
    underlain by Identity 1 (source revision R).
  - Binding checkpoint: built artifact (with hash) from Release build combines
    with pinned Configuration (with hash) at a double-bordered diamond gate for
    Human activation approval (named person), with its own refuse exit stop.
  - Tier 2 (live release path): Progressive rollout to Observation window
    (pending to validated once time and attribution are both complete), underlain
    by Identity 2 (bold double-ruled accent bar for deployed release digest D1,
    explicitly artifact plus config, not artifact hash alone) and dotted vertical
    ticks for Identity 3 (individual runs executing D1).
  - Rollback fork: dashed branch exiting rollout and observation on hold or
    incident (bypassing the merge queue) to re-activate prior good digest D0
    (rehearsed for another operator, no second merge), keeping prior emitted
    records for reconciliation.

Amazon KDP paperback compliance:
  - Width 367.2 pt exact (5.10 in printed text block); height 522.0 pt (<= 545.0 pt).
  - Opaque white PAPER backdrop rect; pure vector paths with zero raster images.
  - Linux Biolinum O typeface only; every text element >= 8.0 pt; horizontal labels.
  - Zero em dashes in visible figure text or metadata.
  - Every non-zero stroke-width >= 0.80 pt (clearing KDP's 0.75 pt floor).
  - Monochrome-safe redundant encoding (polarity, border weight, double rules,
    dash patterns, and clipped 45-degree diagonal hatching with step 5.0 pt).
  - Visible bare arrow shafts >= 12.0 pt, stopping 0.7 pt clear of box edges.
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

FIG_ID = "fig-12-4"
TITLE = "Path of one change from admission through observation, carried by one release digest"
CAPTION = (
    "Figure 12-4. Path of one change from admission to observation closure, "
    "showing revision identity, deployed release digest, refusal exits, and rollback."
)
ALT = (
    "Two-tier flow diagram tracing one change across Integration with its three "
    "identities drawn underneath. Tier 1, the pre-release path, moves left to right "
    "through four equal boxes: Admission, Exact-head gate, Merge, and Release build. "
    "Solid forward arrows between them carry payload and owner labels above each gap: "
    "contract and diff by forge, tested tree and witness by gate runner, and new head "
    "rev R by controller. Each of the four boxes has a short downward stub ending in "
    "a hollow circle stop labeled refuse. A light shaded bar labeled ID 1, Identity 1: "
    "source revision R, tracks code through build, spans beneath Tier 1. From the "
    "right side of Release build, a solid arrow labeled built artifact with hash by "
    "build pipeline routes down the right margin and left to the top of a centered "
    "double-bordered diamond labeled Human activation approval, named person. From "
    "the left, a shaded Configuration box sends a solid arrow labeled config hash by "
    "config store into the left vertex of the diamond. From the right vertex, a stub "
    "ending in a hollow circle stop reads refuse, not deployed. From the bottom of "
    "the diamond, a bold accent arrow labeled binds artifact plus config into D1, "
    "named approver to deployer, steps down and left into Tier 2, the live release "
    "path. Tier 2 moves left to right from Progressive rollout, covering small slice "
    "to wider fleet with fail-closed automatic holds, via a bold accent arrow labeled "
    "released D1 by deployer, into Observation window, which displays a dashed "
    "pending chip linked by an arrow to a filled validated chip above the note time "
    "and attribution complete. Beneath Tier 2 runs a bold double-ruled accent bar "
    "labeled ID 2, Identity 2: deployed release digest D1, artifact plus config, not "
    "artifact hash alone, with a pill reading digest of artifact plus config. Twelve "
    "dotted vertical ticks descend from that bar to a row labeled ID 3, Identity 3: "
    "individual runs executing D1, each log carries D1. A dashed branch exits downward "
    "from both Progressive rollout and Observation window across a collector labeled "
    "hold or incident, auto-hold or responder, descends along the right margin, and "
    "turns left with a label reading switch to D0, bypasses merge, into a dashed-border "
    "box with a diagonally hatched left bar labeled Re-activate prior good digest D0, "
    "rehearsed for another operator, no second merge, with the note Prior emitted "
    "records stay for reconciliation. A single-row legend at the bottom defines "
    "forward flow, refuse exit, rollback path, digest D1, and prior D0."
)

SPEC = """# Figure 12-4: {title}

- **Figure ID:** {fig_id} (Figure 12-4; Signature Exhibit, Part A, cross-paired with Table 12-3)
- **Title:** {title}
- **Kind:** Two-tier horizontal stage-and-identity flow diagram with refusal exits, human activation binding gate, and rollback fork
- **Section:** 12.8 (specifically 12.8.3, The Digest; also referenced in 12.11.1, Rollback as a Rehearsed Path, and cross-paired with Table 12-3 in 12.12.1)
- **Purpose:** Deliver Part A of the Chapter 12 signature exhibit: trace one change across Integration from admission and exact-head gating through immutable artifact build, human activation binding built artifact plus configuration into one deployed release digest (`D1`), progressive rollout, and bounded observation closure; enforce the three identities (`R`, `D1`, and individual runs executing `D1`, explicitly showing `D1` covers artifact plus configuration rather than the artifact hash alone); place a refuse stop at every pre-deployment step including activation; attach payload and actor/owner labels to every connecting arrow; and show rehearsed rollback to prior good digest `D0` with no second merge.
- **Data:** none (conceptual diagram matching `docs/02-spine.md`, `records/ch12.plan-agy.md`, and the Chapter 2 three-identity contract; strictly generic with no Lab labels, no W-17 identifiers, no repository names, and no ledger evidence rows; complements Section 12.8.3 build-once guidance under `L-82`).
- **Elements:** Pure-vector diagram on an opaque white backdrop sized at {width:.1f} pt wide by {height:.1f} pt tall ({width_in:.2f} in by {height_in:.2f} in, clearing the 545.0 pt ceiling so the exhibit and caption fit on one 7.00 x 10.00 in Amazon KDP page). Header band displaying the title, subtitle, and bordered `Signature, Part A` tag above a horizontal hairline rule. Tier 1 (`Pre-release path`, `x = 10.0..340.0 pt`): four equal boxes (`66.0 x 43.0 pt`, `GRAY_LIGHT` top stripe, `1.00 pt` ink outline) reading `Admission`, `Exact-head gate`, `Merge`, and `Release build`, joined by solid forward arrows (`20.6 pt` tip-to-tail, `14.6 pt` bare shafts stopping `0.7 pt` clear of borders) with payload and owner labels above each gap (`contract and diff` / `forge`, `tested tree and witness` / `gate runner`, `new head rev R` / `controller`) connected by `0.80 pt` vertical guide hairlines; each box carries a downward `13.1 pt` stub ending in a hollow white circle stop (`r = 3.2 pt`, `1.15 pt` ink ring) labeled `refuse`; underlain by a `22.0 pt` tinted single-bordered bar with a `GRAY_LIGHT` `ID 1` badge reading `Identity 1: source revision R (tracks code through build)`. Binding checkpoint: a continuous solid ink route exits the right edge of `Release build`, drops along the unobstructed right gutter (`x = 355.5 pt`), runs left beneath Tier 1 (`built artifact (hash)` above, `build pipeline` below, with a leftward directional chevron), and enters the top vertex of a centered double-bordered diamond (`rx = 67.0 pt`, `ry = 30.5 pt`, outer `1.45 pt` ink outline and uniformly inset `1.00 pt` accent outline) reading `Human / activation approval / (named person)`; a shaded `Configuration` box (`66.0 x 38.0 pt`, dark-gray left rail) feeds horizontally into the left vertex (`config hash` / `config store`, `36.6 pt` bare shaft); a horizontal stub leaves the right vertex (`24.0 pt` bare shaft) to a hollow circle stop labeled `refuse, not deployed`. Activation transition: a bold `1.60 pt` accent path leaves the diamond bottom vertex (labeled `binds artifact + config into D1` / `named approver to deployer`), steps left above Tier 2, and enters the top center of `Progressive rollout`. Tier 2 (`Live release path`, `x = 10.0..340.0 pt`): `Progressive rollout` (`136.0 x 45.0 pt`, `3.6 pt` accent top stripe with `0.80 pt` ink underline) connects via a bold `1.60 pt` accent arrow (`50.2 pt` bare shaft, `released D1` / `deployer`) to `Observation window` (`136.0 x 45.0 pt`), which holds a dashed tinted `pending` chip wired by a `13.6 pt` bare-shaft arrow to an inverted solid accent `validated` chip above `time + attribution complete`. Beneath Tier 2 sits a `28.5 pt` bold double-ruled bar (`1.40 pt` outer ink border, `1.25 pt` inset accent border, tinted interior, inverted solid accent `ID 2` badge) reading `Identity 2: deployed release digest D1` and `artifact plus config, not artifact hash alone`, balanced on the right by a crisp bordered pill reading `digest(artifact + config)`. Twelve dotted vertical ticks (`0.90 pt`, `1.1,2.2` dash, terminating in `1.15 pt` dots) descend beneath the `ID 2` bar to a dotted-bordered `ID 3` badge and label reading `Identity 3: individual runs executing D1 (each log carries D1)`. Rollback fork: bold dashed `1.20 pt` ink vertical stubs drop from the bottoms of `Progressive rollout` and `Observation window` into a shared horizontal dashed collector (`y = 377.0 pt`) carrying an opaque white knockout box reading `hold or incident` / `auto-hold or responder`, turn straight down the clean right gutter (`x = 355.5 pt`) without crossing `ID 2` or `ID 3`, and turn left (`72.4 pt` bare shaft, `switch to D0` above, `bypasses merge` below) into a `266.0 x 39.5 pt` rollback box framed in a bold `1.35 pt` dashed ink border with a pure-vector 45-degree diagonally hatched left rail (`8.0 pt` wide, `step = 5.0 pt`, `stroke-width = 0.80 pt`), reading `Re-activate prior good digest D0`, `rehearsed for another operator, no second merge`, and `Prior emitted records stay for reconciliation.` A single-row bottom legend above a hairline divider decodes `Forward flow`, `Refuse exit`, `Rollback path`, `Digest D1`, and `Prior D0`.
- **The one thing to see:** A revision tracks code up to build, whereas deployment activation binds artifact and configuration into one release digest (`D1`) that follows rollout, observation, and independent rollback to `D0`.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch12_change_path.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt exact (5.10 in)
H = 522.0  # <= 545.0 pt ceiling, leaving ample room for caption on 7 x 10 in page
GAP_CLEAR = 0.7  # exact standoff from box/diamond edges


def filled_poly(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a closed unstroked filled polygon path."""
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    rest = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    return f'<path d="{head} {rest} Z" fill="{fill}" stroke="none"/>'


def stroked_poly(pts: list[tuple[float, float]], fill: str, stroke: str, sw: float) -> str:
    """Emit a closed stroked polygon path."""
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    rest = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    return f'<path d="{head} {rest} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def arrow_h(
    x1: float,
    x2: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.15,
    dash: str = "",
    head_len: float = 6.0,
    head_w: float = 4.8,
) -> list[str]:
    """Horizontal arrow from x1 to exact tip x2 with explicit triangle head."""
    hw = head_w / 2.0
    bare = abs(x2 - x1) - head_len
    assert bare >= 12.0, f"horizontal arrow bare shaft too short: {bare:.2f} pt"
    if x2 > x1:
        bx = x2 - head_len
        sx = bx + (0.9 if not dash else 0.4)
        tri = [(bx, y - hw), (bx, y + hw), (x2, y)]
    else:
        bx = x2 + head_len
        sx = bx - (0.9 if not dash else 0.4)
        tri = [(bx, y - hw), (bx, y + hw), (x2, y)]
    return [line(x1, y, sx, y, stroke=stroke, sw=sw, dash=dash), filled_poly(tri, stroke)]


def refuse_stub_down(cx: float, y_box_bot: float, shaft_len: float = 13.0, r: float = 3.1) -> list[str]:
    """Downward refusal stub stopping in a hollow circle stop labeled refuse."""
    assert shaft_len >= 12.0, f"refuse stub too short: {shaft_len:.2f} pt"
    y1 = y_box_bot + GAP_CLEAR
    y2 = y1 + shaft_len
    cy = y2 + r
    return [
        line(cx, y1, cx, y2, stroke=GRAY_DARK, sw=0.90),
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.15"/>',
        text(cx, cy + r + 8.4, "refuse", size=8.0, fill=GRAY_DARK, anchor="middle"),
    ]


def refuse_stub_right(x_start: float, cy: float, shaft_len: float = 24.5, r: float = 3.1) -> list[str]:
    """Rightward refusal stub stopping in a hollow circle stop."""
    assert shaft_len >= 12.0, f"refuse stub too short: {shaft_len:.2f} pt"
    x1 = x_start + GAP_CLEAR
    x2 = x1 + shaft_len
    cx = x2 + r
    return [
        line(x1, cy, x2, cy, stroke=GRAY_DARK, sw=0.90),
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.15"/>',
        text(cx + r + 4.2, cy - 1.2, "refuse", size=8.0, weight="bold", fill=INK, anchor="start"),
        text(cx + r + 4.2, cy + 8.0, "not deployed", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"),
    ]


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = INK,
    sw: float = 0.80,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal vector hatch lines inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.80, "hatch must keep step >= 5.0 pt and sw >= 0.80 pt"
    out: list[str] = []
    c = step * 0.55
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if abs(x2 - x1) >= 0.9 and abs(y2 - y1) >= 0.9:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def diamond_pts(cx: float, cy: float, rx: float, ry: float) -> list[tuple[float, float]]:
    """Return clockwise top/right/bottom/left diamond vertices."""
    return [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]


def pre_stage_box(x: float, y: float, w: float, h: float, lines: list[tuple[str, str, str, float]]) -> list[str]:
    """Draw a Tier 1 pre-release stage box with a light-gray top band."""
    cx = x + w / 2.0
    stripe_h = 3.4
    out = [
        rect(x, y, w, h, fill=PAPER, stroke=INK, sw=1.00),
        rect(x + 0.5, y + 0.5, w - 1.0, stripe_h, fill=GRAY_LIGHT, stroke="none", sw=0),
        line(x, y + stripe_h + 0.5, x + w, y + stripe_h + 0.5, stroke=GRAY_DARK, sw=0.80),
    ]
    n = len(lines)
    # Center text block inside interior beneath the top band.
    top_inner = y + stripe_h + 0.5
    inner_h = (y + h) - top_inner
    leading = 9.8
    block_mid = top_inner + inner_h / 2.0
    first_bl = block_mid - (n - 1) * leading / 2.0 + 2.55
    for idx, (label, weight, fill, size) in enumerate(lines):
        out.append(text(cx, first_bl + idx * leading, label, size=size, weight=weight, fill=fill, anchor="middle"))
    return out


def draw() -> str:
    body: list[str] = []

    # ── Opaque white backdrop ──────────────────────────────────────────────────
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header band ────────────────────────────────────────────────────────────
    body.append(rect(6.0, 5.0, W - 12.0, 2.0, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            8.0,
            19.8,
            "Path of one change across Integration",
            size=9.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            8.0,
            30.2,
            "One release digest D1 links artifact, config, rollout, observation, and rollback",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    tag_w, tag_h = 74.0, 14.5
    tag_x, tag_y = W - 6.0 - tag_w, 9.6
    body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke=INK, sw=0.85))
    body.append(
        text(
            tag_x + tag_w / 2.0,
            tag_y + 9.8,
            "Signature, Part A",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(line(6.0, 35.8, W - 6.0, 35.8, stroke=GRAY_LIGHT, sw=0.80))

    # ── Shared horizontal grid ─────────────────────────────────────────────────
    x_left = 10.0
    x_right = 340.0  # leaves clean right gutter for vertical elbow routes at x_gutter
    tier_w = x_right - x_left  # 330.0 pt
    x_gutter = 355.5  # aligned spine for artifact handoff and rollback descent

    # ── Tier 1: Pre-release path (Identity 1) ──────────────────────────────────
    body.append(text(x_left, 48.0, "Tier 1: pre-release path", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(
        text(x_right, 48.0, "every step can refuse", size=8.0, style="italic", fill=GRAY_DARK, anchor="end")
    )

    gap_t1 = 22.0
    box_w1 = (tier_w - 3.0 * gap_t1) / 4.0  # 66.0 pt exact
    box_h1 = 43.0
    box_y1 = 80.5
    arrow_y1 = box_y1 + box_h1 / 2.0  # 102.0 pt

    tier1_specs = [
        [
            ("Admission", "bold", INK, 8.2),
            ("origin, rate,", "normal", GRAY_DARK, 8.0),
            ("contract link", "normal", GRAY_DARK, 8.0),
        ],
        [
            ("Exact-head", "bold", INK, 8.2),
            ("gate", "bold", INK, 8.2),
            ("target + diff", "normal", GRAY_DARK, 8.0),
        ],
        [
            ("Merge", "bold", INK, 8.2),
            ("ordered queue,", "normal", GRAY_DARK, 8.0),
            ("new head R", "normal", GRAY_DARK, 8.0),
        ],
        [
            ("Release build", "bold", INK, 8.2),
            ("build once,", "normal", GRAY_DARK, 8.0),
            ("sign artifact", "normal", GRAY_DARK, 8.0),
        ],
    ]

    tier1_arrows = [
        ("contract and diff", "forge"),
        ("tested tree and witness", "gate runner"),
        ("new head rev R", "controller"),
    ]

    for i, lines_spec in enumerate(tier1_specs):
        bx = x_left + i * (box_w1 + gap_t1)
        body.extend(pre_stage_box(bx, box_y1, box_w1, box_h1, lines_spec))
        body.extend(refuse_stub_down(bx + box_w1 / 2.0, box_y1 + box_h1, shaft_len=12.6, r=3.0))

        if i < 3:
            ax1 = bx + box_w1 + GAP_CLEAR
            ax2 = bx + box_w1 + gap_t1 - GAP_CLEAR
            gmid = (ax1 + ax2) / 2.0
            payload, owner = tier1_arrows[i]
            # Crisp guide line ties each overhead payload/owner pair directly to its arrow.
            body.append(line(gmid, 73.8, gmid, arrow_y1 - 2.2, stroke=GRAY_LIGHT, sw=0.80))
            body.extend(arrow_h(ax1, ax2, arrow_y1, stroke=INK, sw=1.15, head_len=5.8, head_w=4.6))
            body.append(text(gmid, 61.6, payload, size=8.0, fill=INK, anchor="middle"))
            body.append(text(gmid, 70.8, owner, size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Identity 1 rail (light shaded single-ruled bar + GRAY_LIGHT ID 1 badge)
    id1_y, id1_h = 158.0, 21.5
    badge_w = 27.0
    body.append(rect(x_left, id1_y, tier_w, id1_h, fill=TINT, stroke=GRAY_DARK, sw=0.95))
    body.append(rect(x_left, id1_y, badge_w, id1_h, fill=GRAY_LIGHT, stroke=GRAY_DARK, sw=0.95))
    body.append(text(x_left + badge_w / 2.0, id1_y + 13.5, "ID 1", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(
        text(
            x_left + badge_w + 9.0,
            id1_y + 13.5,
            "Identity 1: source revision R",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            x_left + badge_w + 116.5,
            id1_y + 13.5,
            "(tracks code from admission through build)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Binding checkpoint: built artifact + configuration -> approval diamond ─
    dia_cx = 187.0  # slight rightward balance widens config-arrow label clearance
    dia_cy = 249.0
    dia_rx = 67.0
    dia_ry = 30.5
    bus_y = 199.5

    body.append(text(x_left, 201.5, "Binding checkpoint", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))

    # Solid ink elbow from Release build right edge -> right gutter -> bus -> diamond top vertex.
    art_x_start = x_right + GAP_CLEAR  # 340.7 pt (14.8 pt horizontal stub to 355.5)
    art_y_tip = dia_cy - dia_ry - GAP_CLEAR  # 218.3 pt (19.3 pt drop from 199.0; 13.3 pt bare shaft)
    art_head = 6.0
    art_hw = 2.4
    assert (x_gutter - art_x_start) >= 12.0, "artifact horizontal exit segment too short"
    assert (art_y_tip - bus_y - art_head) >= 12.0, "artifact vertical arrival shaft too short"
    art_d = (
        f"M{art_x_start:.2f},{arrow_y1:.2f} "
        f"L{x_gutter:.2f},{arrow_y1:.2f} "
        f"L{x_gutter:.2f},{bus_y:.2f} "
        f"L{dia_cx:.2f},{bus_y:.2f} "
        f"L{dia_cx:.2f},{art_y_tip - art_head + 0.9:.2f}"
    )
    body.append(path(art_d, stroke=INK, sw=1.15))
    body.append(
        filled_poly(
            [
                (dia_cx - art_hw, art_y_tip - art_head),
                (dia_cx + art_hw, art_y_tip - art_head),
                (dia_cx, art_y_tip),
            ],
            INK,
        )
    )
    # Subtle leftward mid-bus direction chevron well clear of the label text.
    chev_x = 224.0
    body.append(
        filled_poly(
            [
                (chev_x + 4.8, bus_y - 2.2),
                (chev_x + 4.8, bus_y + 2.2),
                (chev_x, bus_y),
            ],
            INK,
        )
    )
    body.append(text(289.0, bus_y - 4.0, "built artifact (hash)", size=8.0, fill=INK, anchor="middle"))
    body.append(text(289.0, bus_y + 9.2, "build pipeline", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Configuration box entering diamond from the left (generous label clearance before slope)
    cfg_w, cfg_h = 66.0, 38.0
    cfg_x = x_left
    cfg_y = dia_cy - cfg_h / 2.0
    body.append(rect(cfg_x, cfg_y, cfg_w, cfg_h, fill=TINT, stroke=INK, sw=1.00))
    body.append(rect(cfg_x + 0.5, cfg_y + 0.5, 3.2, cfg_h - 1.0, fill=GRAY_DARK, stroke="none", sw=0))
    cfg_tcx = cfg_x + 3.2 + (cfg_w - 3.2) / 2.0
    body.append(text(cfg_tcx, dia_cy - 7.4, "Configuration", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(cfg_tcx, dia_cy + 2.5, "pinned config", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(cfg_tcx, dia_cy + 12.1, "and hash", size=8.0, fill=GRAY_DARK, anchor="middle"))

    cfg_ax1 = cfg_x + cfg_w + GAP_CLEAR  # 76.7
    cfg_ax2 = dia_cx - dia_rx - GAP_CLEAR  # 119.3 (42.6 pt total, 36.6 pt bare)
    body.extend(arrow_h(cfg_ax1, cfg_ax2, dia_cy, stroke=INK, sw=1.15, head_len=6.0, head_w=4.8))
    body.append(text(99.5, dia_cy - 6.0, "config hash", size=8.0, fill=INK, anchor="middle"))
    body.append(text(99.5, dia_cy + 10.6, "config store", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Double-bordered diamond checkpoint: uniform perpendicular inset of 3.0 pt
    inset = 3.0
    hyp = math.hypot(dia_rx, dia_ry)
    rx_in = dia_rx - inset * hyp / dia_ry
    ry_in = dia_ry - inset * hyp / dia_rx
    body.append(stroked_poly(diamond_pts(dia_cx, dia_cy, dia_rx, dia_ry), fill=PAPER, stroke=INK, sw=1.45))
    body.append(stroked_poly(diamond_pts(dia_cx, dia_cy, rx_in, ry_in), fill=PAPER, stroke=ACCENT, sw=1.00))
    body.append(text(dia_cx, dia_cy - 7.8, "Human", size=8.4, weight="bold", fill=INK, anchor="middle"))
    body.append(text(dia_cx, dia_cy + 2.2, "activation approval", size=8.4, weight="bold", fill=INK, anchor="middle"))
    body.append(text(dia_cx, dia_cy + 11.4, "(named person)", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Rightward refuse exit stub from activation diamond
    body.extend(refuse_stub_right(dia_cx + dia_rx, dia_cy, shaft_len=24.0, r=3.0))

    # ── Tier 2: Live release path (Identity 2 & Identity 3) ────────────────────
    box_w2 = 136.0
    box_h2 = 45.0
    gap_t2 = tier_w - 2.0 * box_w2  # 58.0 pt exact
    b5_x = x_left
    b5_cx = b5_x + box_w2 / 2.0  # 78.0 pt
    b6_x = b5_x + box_w2 + gap_t2  # 204.0 pt
    b6_cx = b6_x + box_w2 / 2.0  # 272.0 pt
    box_y2 = 315.5
    arrow_y2 = box_y2 + box_h2 / 2.0  # 338.0 pt

    # Bold accent transition arrow from diamond bottom vertex into Progressive rollout
    act_y_start = dia_cy + dia_ry + GAP_CLEAR  # 278.7 pt
    act_y_mid = 295.5
    act_y_tip = box_y2 - GAP_CLEAR  # 314.8 pt
    act_head = 6.4
    act_hw = 2.7
    assert (act_y_mid - act_y_start) >= 12.0, "activation vertical exit segment too short"
    assert (act_y_tip - act_y_mid - act_head) >= 12.0, "activation arrival shaft too short"
    act_d = (
        f"M{dia_cx:.2f},{act_y_start:.2f} "
        f"L{dia_cx:.2f},{act_y_mid:.2f} "
        f"L{b5_cx:.2f},{act_y_mid:.2f} "
        f"L{b5_cx:.2f},{act_y_tip - act_head + 1.0:.2f}"
    )
    body.append(path(act_d, stroke=ACCENT, sw=1.60))
    body.append(
        filled_poly(
            [
                (b5_cx - act_hw, act_y_tip - act_head),
                (b5_cx + act_hw, act_y_tip - act_head),
                (b5_cx, act_y_tip),
            ],
            ACCENT,
        )
    )
    body.append(text(x_left, act_y_mid - 5.2, "Tier 2: live release path", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(
        text(
            dia_cx + 8.0,
            act_y_mid - 1.2,
            "binds artifact + config into D1",
            size=8.0,
            weight="bold",
            fill=ACCENT,
            anchor="start",
        )
    )
    body.append(
        text(
            dia_cx + 8.0,
            act_y_mid + 8.4,
            "named approver to deployer",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Box 5: Progressive rollout
    stripe_h2 = 3.6
    body.append(rect(b5_x, box_y2, box_w2, box_h2, fill=PAPER, stroke=INK, sw=1.15))
    body.append(rect(b5_x + 0.55, box_y2 + 0.55, box_w2 - 1.1, stripe_h2, fill=ACCENT, stroke="none", sw=0))
    body.append(line(b5_x, box_y2 + stripe_h2 + 0.55, b5_x + box_w2, box_y2 + stripe_h2 + 0.55, stroke=INK, sw=0.80))
    body.append(text(b5_cx, box_y2 + 15.8, "Progressive rollout", size=8.5, weight="bold", fill=INK, anchor="middle"))
    body.append(text(b5_cx, box_y2 + 26.8, "small slice to wider fleet", size=8.0, fill=INK, anchor="middle"))
    body.append(text(b5_cx, box_y2 + 37.0, "fail-closed automatic holds", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Bold accent arrow: Progressive rollout -> Observation window
    t2_ax1 = b5_x + box_w2 + GAP_CLEAR  # 146.7
    t2_ax2 = b6_x - GAP_CLEAR  # 203.3 (56.6 pt total, 50.2 pt bare shaft)
    t2_mid = (t2_ax1 + t2_ax2) / 2.0  # 175.0
    body.extend(arrow_h(t2_ax1, t2_ax2, arrow_y2, stroke=ACCENT, sw=1.60, head_len=6.4, head_w=5.4))
    body.append(text(t2_mid, arrow_y2 - 5.4, "released D1", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(t2_mid, arrow_y2 + 10.6, "deployer", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Box 6: Observation window (with pending -> validated inline chips)
    body.append(rect(b6_x, box_y2, box_w2, box_h2, fill=PAPER, stroke=INK, sw=1.15))
    body.append(rect(b6_x + 0.55, box_y2 + 0.55, box_w2 - 1.1, stripe_h2, fill=ACCENT, stroke="none", sw=0))
    body.append(line(b6_x, box_y2 + stripe_h2 + 0.55, b6_x + box_w2, box_y2 + stripe_h2 + 0.55, stroke=INK, sw=0.80))
    body.append(text(b6_cx, box_y2 + 15.0, "Observation window", size=8.5, weight="bold", fill=INK, anchor="middle"))

    chip_y, chip_h = box_y2 + 19.2, 12.2
    chip_cy = chip_y + chip_h / 2.0
    p_w, v_w, c_gap = 38.0, 42.0, 20.0
    p_x = b6_cx - (p_w + c_gap + v_w) / 2.0  # 222.0
    v_x = p_x + p_w + c_gap  # 280.0
    body.append(rect(p_x, chip_y, p_w, chip_h, fill=TINT, stroke=GRAY_DARK, sw=0.80, dash="2.4,1.6"))
    body.append(text(p_x + p_w / 2.0, chip_y + 8.6, "pending", size=8.0, fill=INK, anchor="middle"))
    body.extend(arrow_h(p_x + p_w + GAP_CLEAR, v_x - GAP_CLEAR, chip_cy, stroke=INK, sw=0.90, head_len=5.0, head_w=4.0))
    body.append(rect(v_x, chip_y, v_w, chip_h, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(v_x + v_w / 2.0, chip_y + 8.6, "validated", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(b6_cx, box_y2 + 40.8, "time + attribution complete", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── Dashed rollback collector (exiting rollout and observation cleanly) ────
    rb_rail_y = 377.0
    rb_drop_start = box_y2 + box_h2 + GAP_CLEAR  # 361.2 pt (15.8 pt vertical drops)
    rb_dash = "4.2,2.4"
    assert (rb_rail_y - rb_drop_start) >= 12.0, "rollback drop stub too short"
    body.append(line(b5_cx, rb_drop_start, b5_cx, rb_rail_y, stroke=INK, sw=1.20, dash=rb_dash))
    body.append(line(b6_cx, rb_drop_start, b6_cx, rb_rail_y, stroke=INK, sw=1.20, dash=rb_dash))
    body.append(f'<circle cx="{b6_cx:.2f}" cy="{rb_rail_y:.2f}" r="2.0" fill="{INK}" stroke="none"/>')

    # Identity 2 scope bar (bold double-ruled accent bar + inverted ID 2 badge + digest pill)
    id2_y, id2_h = 396.5, 28.5
    body.append(rect(x_left, id2_y, tier_w, id2_h, fill=PAPER, stroke=INK, sw=1.40))
    body.append(rect(x_left + 2.6, id2_y + 2.6, tier_w - 5.2, id2_h - 5.2, fill=TINT, stroke=ACCENT, sw=1.25))
    body.append(rect(x_left + 2.6, id2_y + 2.6, badge_w - 2.6, id2_h - 5.2, fill=ACCENT, stroke="none", sw=0))
    body.append(line(x_left + badge_w, id2_y + 2.6, x_left + badge_w, id2_y + id2_h - 2.6, stroke=INK, sw=0.85))
    body.append(
        text(
            x_left + 2.6 + (badge_w - 2.6) / 2.0,
            id2_y + id2_h / 2.0 + 2.7,
            "ID 2",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    id2_tx = x_left + badge_w + 9.0
    body.append(
        text(
            id2_tx,
            id2_y + 12.3,
            "Identity 2: deployed release digest D1",
            size=8.3,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            id2_tx,
            id2_y + 22.3,
            "artifact plus config, not artifact hash alone",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    pill_w, pill_h = 96.0, 15.0
    pill_x = x_right - 7.0 - pill_w
    pill_y = id2_y + (id2_h - pill_h) / 2.0
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=ACCENT, sw=0.90))
    body.append(
        text(
            pill_x + pill_w / 2.0,
            pill_y + 10.1,
            "digest(artifact + config)",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )

    # Identity 3 dotted vertical ticks descending beneath Identity 2
    tick_y1 = id2_y + id2_h + GAP_CLEAR  # 425.7
    tick_y2 = 437.8
    n_ticks = 12
    tx_start, tx_end = x_left + 16.0, x_right - 16.0
    for k in range(n_ticks):
        tx = tx_start + k * (tx_end - tx_start) / (n_ticks - 1)
        body.append(line(tx, tick_y1, tx, tick_y2, stroke=INK, sw=0.90, dash="1.1,2.2"))
        body.append(f'<circle cx="{tx:.2f}" cy="{tick_y2 + 0.9:.2f}" r="1.15" fill="{GRAY_DARK}" stroke="none"/>')

    id3_y, id3_h = 442.2, 13.8
    body.append(rect(x_left, id3_y, badge_w, id3_h, fill=PAPER, stroke=INK, sw=0.85, dash="1.6,1.6"))
    body.append(text(x_left + badge_w / 2.0, id3_y + 9.6, "ID 3", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(id2_tx, id3_y + 9.6, "Identity 3:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            id2_tx + 39.8,
            id3_y + 9.6,
            "individual runs executing D1 (each log carries D1)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Rollback destination box and right-gutter dashed bypass arrow ──────────
    rb_box_x = x_left
    rb_box_w = 266.0
    rb_box_y = 462.5
    rb_box_h = 39.5
    rb_cy = rb_box_y + rb_box_h / 2.0  # 482.25 pt
    rb_tip_x = rb_box_x + rb_box_w + GAP_CLEAR  # 276.7 pt (78.8 pt horizontal run, 72.4 pt bare)
    rb_head = 6.4
    rb_hw = 2.7
    assert (x_gutter - rb_tip_x - rb_head) >= 12.0, "rollback arrival shaft too short"

    rb_path_d = (
        f"M{b5_cx:.2f},{rb_rail_y:.2f} "
        f"L{x_gutter:.2f},{rb_rail_y:.2f} "
        f"L{x_gutter:.2f},{rb_cy:.2f} "
        f"L{rb_tip_x + rb_head - 0.4:.2f},{rb_cy:.2f}"
    )
    body.append(path(rb_path_d, stroke=INK, sw=1.20, dash=rb_dash))
    body.append(
        filled_poly(
            [
                (rb_tip_x + rb_head, rb_cy - rb_hw),
                (rb_tip_x + rb_head, rb_cy + rb_hw),
                (rb_tip_x, rb_cy),
            ],
            INK,
        )
    )

    # Opaque PAPER knockout halo behind the hold/incident label crossing the dashed collector
    ko_w, ko_h = 84.0, 20.5
    ko_cx = t2_mid  # 175.0 pt (centered cleanly between x = 78.0 and x = 272.0)
    ko_y = rb_rail_y - 10.2
    body.append(rect(ko_cx - ko_w / 2.0, ko_y, ko_w, ko_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(ko_cx, rb_rail_y - 1.5, "hold or incident", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(
        text(
            ko_cx,
            rb_rail_y + 7.9,
            "auto-hold or responder",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    rb_lbl_x = (rb_tip_x + x_gutter) / 2.0 + 1.0
    body.append(text(rb_lbl_x, rb_cy - 5.2, "switch to D0", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rb_lbl_x, rb_cy + 10.2, "bypasses merge", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Rollback box: bold dashed border + analytically clipped 45-degree hatched left rail
    hatch_w = 8.0
    body.append(rect(rb_box_x, rb_box_y, rb_box_w, rb_box_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(rb_box_x, rb_box_y, hatch_w, rb_box_h, step=5.0, stroke=INK, sw=0.80))
    body.append(line(rb_box_x + hatch_w, rb_box_y, rb_box_x + hatch_w, rb_box_y + rb_box_h, stroke=INK, sw=0.90))
    body.append(rect(rb_box_x, rb_box_y, rb_box_w, rb_box_h, fill="none", stroke=INK, sw=1.35, dash="5.0,2.5"))
    rb_tx = rb_box_x + hatch_w + 8.5
    body.append(
        text(
            rb_tx,
            rb_box_y + 12.6,
            "Re-activate prior good digest D0",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            rb_tx,
            rb_box_y + 22.8,
            "rehearsed for another operator, no second merge",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            rb_tx,
            rb_box_y + 32.8,
            "Prior emitted records stay for reconciliation.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Bottom single-row monochrome-safe legend ───────────────────────────────
    body.append(line(6.0, 507.2, W - 6.0, 507.2, stroke=GRAY_LIGHT, sw=0.80))
    ly = 515.0
    lbl_y = ly + 2.6

    # 1. Forward flow (evenly spaced across x = 10.0 .. 357.2)
    lx = 10.0
    body.extend(arrow_h(lx, lx + 17.5, ly, stroke=INK, sw=1.15, head_len=5.0, head_w=4.0))
    body.append(text(lx + 21.0, lbl_y, "Forward flow", size=8.0, fill=INK, anchor="start"))

    # 2. Refuse exit
    lx = 92.2
    body.append(line(lx, ly, lx + 12.2, ly, stroke=GRAY_DARK, sw=0.90))
    body.append(f'<circle cx="{lx + 15.0:.2f}" cy="{ly:.2f}" r="2.8" fill="{PAPER}" stroke="{INK}" stroke-width="1.10"/>')
    body.append(text(lx + 21.2, lbl_y, "Refuse exit", size=8.0, fill=INK, anchor="start"))

    # 3. Rollback path
    lx = 166.8
    body.extend(arrow_h(lx, lx + 17.5, ly, stroke=INK, sw=1.20, dash="3.4,2.0", head_len=5.0, head_w=4.0))
    body.append(text(lx + 21.0, lbl_y, "Rollback path", size=8.0, fill=INK, anchor="start"))

    # 4. Digest D1 (double-ruled accent swatch)
    lx = 250.4
    body.append(rect(lx, ly - 4.0, 12.0, 8.0, fill=PAPER, stroke=INK, sw=1.05))
    body.append(rect(lx + 2.1, ly - 1.9, 7.8, 3.8, fill=ACCENT, stroke="none", sw=0))
    body.append(text(lx + 15.5, lbl_y, "Digest D1", size=8.0, fill=INK, anchor="start"))

    # 5. Prior D0 (hatched dashed swatch)
    lx = 315.8
    body.append(rect(lx, ly - 4.0, 10.5, 8.0, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx, ly - 4.0, 10.5, 8.0, step=5.0, stroke=INK, sw=0.80))
    body.append(rect(lx, ly - 4.0, 10.5, 8.0, fill="none", stroke=INK, sw=0.90, dash="2.8,1.5"))
    body.append(text(lx + 14.0, lbl_y, "Prior D0", size=8.0, fill=INK, anchor="start"))

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch12" / "fig-12-4-change-path-digest"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(
            fig_id=FIG_ID,
            title=TITLE,
            alt=ALT,
            caption=CAPTION,
            width=W,
            height=H,
            width_in=W / PT_PER_IN,
            height_in=H / PT_PER_IN,
        ),
        encoding="utf-8",
    )
    print(f"ch12_change_path: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
