#!/usr/bin/env python3
"""Draw Figure 13-4: Anatomy and curation states of a teachable episode.

Pure-vector, Amazon KDP monochrome-safe structured record and state-flow
diagram for Chapter 13 (Section 13.8, Traces: Making an Episode Teachable)
built on tools/figures/theme.py. Illustrative schema only: zero real execution
logs, personal data, credentials, host paths, account handles, vendor or model
names, or measured counts appear anywhere inside the figure.

Layout at the 5.10 in (367.2 pt) printed text block (height 412.0 pt):
  - Title header with single-line subtitle and subtle horizontal divider.
  - Three sentence-case stage eyebrows with aligned horizontal rules:
      1. Capture and join  |  2. Sanitize and gate  |  3. Curate for reuse
  - Stage 1 (left column, x = 2.5..141.5, w = 139.0 pt): solid black-framed
    packet titled "Teachable episode record" (inverted dark header) stacking
    six numbered fields:
      1. Contract and pinned inputs
      2. Release digest and identity (pill: "Joins Ch. 2 Fig. 2-4")
      3. Action trace
      4. Independent receipt
      5. Observation outcome
      6. Rights and privacy envelope (tinted foundation band, heavy top rule,
         solid ink left rail, inverted badge)
  - Stage 2 (center column, x = 164.0..250.0, w = 86.0 pt):
      - Upper focal checkpoint: "Rights and redaction gate" (double border in
        accent and ink, inverted accent header with white bordered "fail-closed"
        pill, three diamond-marked upstream checks, bottom strip reading
        "Runs before curation").
      - Downward dashed arrow crossing a paper knockout label ("Unknown rights /
        or unredacted PII") with >= 13 pt visible bare shaft on both sides.
      - Lower dead-end box: "Quarantine" (dashed black outer border, tinted
        body, diagonally hatched top header band knocked out by an opaque white
        bordered pill with vector X mark), blocking traces from all curation
        buckets until expiry or discard.
  - Stage 3 (right column, x = 275.5..364.7, w = 89.2 pt): three solid outgoing
    arrows from the cleared gate feeding three stacked curation buckets with
    distinct tonal framing and vector-drawn square corner badges:
      [+] Accepted (white body, tinted header, solid ink border)
      [-] Rejected (tinted body, light-gray header, solid dark-gray border)
      [~] Repaired (focal bucket: heavier 1.60 pt accent border, solid accent
          left rail, inverted accent badge, paired-diff divergence callout)
  - Single-row bottom legend decoding monochrome-safe encodings above a quiet
    footer line noting digest, retention TTL, and stop-use tag retention.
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 412.0  # comfortably <= 545.0 pt so figure + caption fit one 7 x 10 in page

TITLE = "Anatomy and curation states of a teachable episode"

CAPTION = (
    "Figure 13-4. Structure of a teachable episode routed through a rights "
    "gate into accepted, rejected, and repaired buckets."
)

ALT = (
    "A three-stage left-to-right structured record and state-flow diagram titled "
    "Anatomy and curation states of a teachable episode, labeled across the top "
    "as Stage 1 Capture and join, Stage 2 Sanitize and gate, and Stage 3 Curate "
    "for reuse. On the left, a tall black-bordered box with an inverted dark "
    "header titled Teachable episode record and subtitled Six joined fields, not "
    "a raw log stacks six numbered fields: 1, Contract and pinned inputs listing "
    "goal, repo revision, and context manifest; 2, Release digest and identity "
    "listing deployed artifact plus config digest, harness version, and model "
    "tier, with a bordered note reading Joins Ch. 2 Fig. 2-4; 3, Action trace "
    "listing ordered calls, requested versus observed, restarts, tokens, and "
    "time; 4, Independent receipt listing grader type, exit verdict, and oracle "
    "version; 5, Observation outcome listing window result, revert, or escaped "
    "defect; and 6, Rights and privacy envelope, emphasized with a shaded tint "
    "fill, solid black left rail, heavier top divider, and inverted black badge, "
    "listing license, data boundary, redaction receipt, retention TTL, and "
    "stop-use tag. A solid horizontal arrow labeled input carries the sealed "
    "record from Stage 1 into the upper center checkpoint titled Rights and "
    "redaction gate, framed with a double border and an inverted accent header "
    "carrying a bordered white pill labeled fail-closed. The gate lists three "
    "checks marked by solid diamonds: verify license and reuse scope referencing "
    "Band 6, redact secrets and PII to markers, and stamp retention TTL and "
    "stop-use tag, above a tinted bottom bar reading Runs before curation. From "
    "the bottom of the gate, a dashed downward arrow labeled Unknown rights or "
    "unredacted PII drops into a dead-end box with a dashed outline, shaded tint "
    "body, and diagonally hatched header holding an opaque white pill marked X "
    "Quarantine; its body reads Do not reuse, blocked from all curation buckets, "
    "expire or discard, with no outgoing path to Stage 3. From the right side of "
    "the gate, three solid arrows, with pass labeled above the top arrow, route "
    "cleared records into three stacked curation buckets on the right: top, "
    "Accepted on white fill with a square plus badge for runs that passed the "
    "oracle and a clean window, kept as a regression case or positive example; "
    "middle, Rejected on light shaded fill with a darker gray header and a "
    "square minus badge for runs that failed the oracle, were declined, or were "
    "reverted, kept as a negative boundary eval case; and bottom, Repaired, "
    "emphasized with a heavier accent border, solid accent left rail, and "
    "inverted square tilde badge for a failed first try later fixed and verified, "
    "keeping the failed attempt plus minimal verified fix, tagged Highest signal. "
    "A single-row legend at the bottom explains the double-bordered gate swatch, "
    "the hatched dashed quarantine swatch, and the thick left-rail focal repair "
    "swatch, above a footer line stating that cleared episodes keep their release "
    "digest, retention TTL, and stop-use tag keyed by digest."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden characters"

SPEC = """# Figure 13-4: {title}

- **Figure ID:** fig-13-4
- **Title:** {title}
- **Kind:** structured record and state-flow diagram (exhibit: a teachable episode; `docs/04-format.md`, Figures)
- **Section:** 13.8 (`s08-traces-making-an-episode-teachable.md`, placed after `13.8.3`)
- **Purpose:** Distinguish a raw execution log from a joined, rights-checked teachable episode and place the fail-closed rights and redaction gate upstream of curation (capture and join, sanitize and gate, curate for reuse or quarantine and discard).
- **Data:** illustrative (generic data-free schema from `records/ch13.plan-agy.md` lines 301-313, linking conceptually to the Chapter 2 Figure 2-4 deployed release digest join and the Chapter 9 Figure 9-5 single-worker execution trace; zero real logs, zero personal data, zero raw vendor or model names, zero ledger statistics, and zero Lab W-17 counts).
- **Elements:** Pure-vector diagram on an opaque white (`#FFFFFF`) backdrop at 367.2 pt width by 412.0 pt height (5.10 in by 5.72 in), rendered strictly in Linux Biolinum O (`8.0` pt to `10.2` pt) with every non-zero stroke width at least `0.85` pt (clearing the KDP `0.75` pt floor with scaling margin, per `records/ch13.plan-check-agy.md` L4) and zero em dashes in visible text. A title block and horizontal rule sit above three sentence-case stage eyebrows: `1. Capture and join`, `2. Sanitize and gate` (heavier accent underline with centered ink-rimmed diamond), and `3. Curate for reuse`. All three main columns span `y = 60.0` to `368.0` pt for flush top and bottom alignment:
  - *Stage 1 (left column, `x = 2.5` to `141.5` pt):* `Teachable episode record` framed in a `1.25` pt solid ink (`#1A1A1A`) border with an inverted solid ink header bar (`Six joined fields, not a raw log`) stacking six numbered horizontal bands separated by `0.85` pt dark-gray dividers: (1) `Contract and pinned inputs` (goal, repo revision, context manifest); (2) `Release digest and identity` (deployed artifact plus config digest, harness version, model tier, and bordered tinted tag `Joins Ch. 2 Fig. 2-4`); (3) `Action trace` (ordered calls, requested vs. observed, restarts, tokens, time); (4) `Independent receipt` (grader type, exit verdict, and oracle version); (5) `Observation outcome` (window result, revert, or escaped defect); and (6) `Rights and privacy envelope` (visually grounded foundation band with `#F1F1EE` tint fill, `3.8` pt solid ink left rail, `1.30` pt solid ink top divider, and inverted solid ink badge `6`, listing license, data boundary, redaction receipt, retention TTL, and stop-use tag).
  - *Stage 2 (center column, `x = 164.0` to `250.0` pt):* A `1.25` pt solid ink horizontal arrow (`13.55` pt visible bare shaft stopping `0.8` pt clear of ink edges, labeled `input` above) feeds the upper focal checkpoint `Rights and redaction gate` (`y = 60.0` to `236.0` pt), encoded doubly via a `1.55` pt solid accent (`#16697A`) outer frame, `2.9` pt white channel, `0.90` pt solid ink inner frame, and inverted solid accent header holding an opaque white ink-bordered `fail-closed` pill. Three rows marked by solid accent diamonds outlined in ink list `Verify license and reuse scope (Band 6)`, `Redact secrets and PII to markers`, and `Stamp retention TTL and stop-use tag`, above a tinted bottom strip reading `Runs before curation`. From its lower edge (`y = 236.0` pt), a `1.15` pt dashed ink downward arrow drops to `Quarantine` (`y = 294.0` to `368.0` pt), crossing an opaque white knockout label (`Unknown rights / or unredacted PII`) while keeping `13.5` pt of visible bare dashed shaft both above and below the halo. `Quarantine` uses a `1.20` pt dashed ink border, tinted fill, and a diagonally hatched top header band (step `5.0` pt, stroke `0.85` pt) knocked out by a white ink-bordered pill carrying a vector cross mark and `Quarantine`; its body reads `Do not reuse`, `Blocked from all curation buckets; expire or discard`, with zero outgoing arrows to Stage 3.
  - *Stage 3 (right column, `x = 275.5` to `364.7` pt):* Three `1.10` pt solid ink arrows leave the right edge of the gate (top labeled `pass` above; top and middle pure horizontal with `16.60` pt bare shafts; bottom orthogonal elbow with a `12.70` pt final horizontal bare shaft) into three stacked curation buckets carrying square corner badges drawn from native vector paths: `[+] Accepted` (white body, tinted header, `1.05` pt solid ink border; passed oracle and clean window; regression case or positive example), `[-] Rejected` (tinted body, `#C9C9C6` light-gray header, `1.05` pt solid dark-gray border; failed oracle, declined, or reverted; negative boundary eval case), and `[~] Repaired` (focal bucket: white body, `1.60` pt solid accent outer border, `4.0` pt solid accent left rail, inverted accent tilde badge rimmed in ink; failed first try, later fixed and verified; failed attempt plus minimal verified fix; bottom bordered badge with diamond glyph reading `Highest signal`).
  - *Legend and footer (`y = 376.5` to `412.0` pt):* Thin horizontal rule above a single-row three-item key decoding `Fail-closed upstream gate`, `Quarantined or blocked`, and `Paired repair (focal)`, followed by the italic footer line `Cleared episodes keep their release digest, retention TTL, and stop-use tag keyed by digest.`
- **The one thing to see:** The rights and redaction gate runs before curation, blocking unknown-rights or unredacted traces from entering accepted, rejected, or repaired sets.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch13_teachable_episode.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree vector hatch lines inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.80
    out: list[str] = []
    if w <= 0.5 or h <= 0.5:
        return out
    c = step * 0.55
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if abs(x2 - x1) >= 1.0 and abs(y2 - y1) >= 1.0:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a crisp filled polygon arrowhead with zero marker-scaling ambiguity."""
    d = " ".join(f"{'M' if i == 0 else 'L'}{px:.2f},{py:.2f}" for i, (px, py) in enumerate(pts)) + " Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def h_arrow_right(
    x1: float,
    x_tip: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.10,
    head_len: float = 6.0,
    head_half_w: float = 3.1,
    dash: str = "",
) -> list[str]:
    """Horizontal rightward arrow with guaranteed visible bare shaft >= 12.0 pt."""
    shaft_end = x_tip - head_len
    assert shaft_end - x1 >= 12.0, f"horizontal bare shaft too short: {shaft_end - x1:.2f} pt"
    return [
        line(x1, y, shaft_end + 0.6, y, stroke=stroke, sw=sw, dash=dash),
        filled_triangle(
            [(x_tip, y), (shaft_end, y - head_half_w), (shaft_end, y + head_half_w)],
            fill=stroke,
        ),
    ]


def v_arrow_down(
    x: float,
    y1: float,
    y_tip: float,
    stroke: str = INK,
    sw: float = 1.15,
    head_len: float = 6.0,
    head_half_w: float = 3.2,
    dash: str = "",
) -> list[str]:
    """Vertical downward arrow with guaranteed visible bare shaft >= 12.0 pt."""
    shaft_end = y_tip - head_len
    assert shaft_end - y1 >= 12.0, f"vertical bare shaft too short: {shaft_end - y1:.2f} pt"
    return [
        line(x, y1, x, shaft_end + 0.6, stroke=stroke, sw=sw, dash=dash),
        filled_triangle(
            [(x, y_tip), (x - head_half_w, shaft_end), (x + head_half_w, shaft_end)],
            fill=stroke,
        ),
    ]


def ortho_arrow_right(
    x1: float,
    y1: float,
    x_elbow: float,
    x_tip: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.10,
    head_len: float = 6.0,
    head_half_w: float = 3.1,
) -> list[str]:
    """Three-segment orthogonal arrow ending rightward with final bare shaft >= 12.0 pt."""
    shaft_end = x_tip - head_len
    assert shaft_end - x_elbow >= 12.0, f"final horizontal bare shaft too short: {shaft_end - x_elbow:.2f} pt"
    d = (
        f"M{x1:.2f},{y1:.2f} L{x_elbow:.2f},{y1:.2f} "
        f"L{x_elbow:.2f},{y2:.2f} L{shaft_end + 0.6:.2f},{y2:.2f}"
    )
    seg = f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="miter"/>'
    head = filled_triangle(
        [(x_tip, y2), (shaft_end, y2 - head_half_w), (shaft_end, y2 + head_half_w)],
        fill=stroke,
    )
    return [seg, head]


def diamond_marker(cx: float, cy: float, r: float = 3.1, fill: str = ACCENT, stroke: str = INK, sw: float = 0.85) -> str:
    """Solid diamond glyph outlined in ink for B&W-redundant accent bullets."""
    d = (
        f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw, fill=fill)


def num_badge(x: float, y: float, label: str, size: float = 12.0, inverted: bool = False) -> list[str]:
    """Small square numbered badge for the six episode record fields."""
    bg = INK if inverted else PAPER
    fg = PAPER if inverted else INK
    return [
        rect(x, y, size, size, fill=bg, stroke=INK, sw=0.90),
        text(x + size / 2.0, y + size * 0.74, label, size=8.0, weight="bold", fill=fg, anchor="middle"),
    ]


def symbol_badge(x: float, y: float, kind: str, size: float = 12.6) -> list[str]:
    """Square corner badge with crisp native-vector +, -, ~, or x mark."""
    cx = x + size / 2.0
    cy = y + size / 2.0
    if kind == "plus":
        out = [rect(x, y, size, size, fill=PAPER, stroke=INK, sw=0.95)]
        arm = 3.2
        out.append(line(cx - arm, cy, cx + arm, cy, stroke=INK, sw=1.30))
        out.append(line(cx, cy - arm, cx, cy + arm, stroke=INK, sw=1.30))
        return out
    if kind == "minus":
        out = [rect(x, y, size, size, fill=PAPER, stroke=INK, sw=0.95)]
        arm = 3.3
        out.append(line(cx - arm, cy, cx + arm, cy, stroke=INK, sw=1.35))
        return out
    if kind == "tilde":
        out = [rect(x, y, size, size, fill=ACCENT, stroke=INK, sw=0.95)]
        d = (
            f"M{cx - 3.6:.2f},{cy + 0.55:.2f} "
            f"C{cx - 2.1:.2f},{cy - 2.45:.2f} {cx - 0.6:.2f},{cy - 2.45:.2f} {cx:.2f},{cy:.2f} "
            f"C{cx + 0.6:.2f},{cy + 2.45:.2f} {cx + 2.1:.2f},{cy + 2.45:.2f} {cx + 3.6:.2f},{cy - 0.55:.2f}"
        )
        out.append(
            f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="1.35" stroke-linecap="round"/>'
        )
        return out
    if kind == "cross":
        out = [rect(x, y, size, size, fill=INK, stroke=INK, sw=0.85)]
        arm = size * 0.27
        out.append(line(cx - arm, cy - arm, cx + arm, cy + arm, stroke=PAPER, sw=1.20))
        out.append(line(cx - arm, cy + arm, cx + arm, cy - arm, stroke=PAPER, sw=1.20))
        return out
    raise ValueError(f"Unknown badge kind: {kind}")


def draw() -> str:
    body: list[str] = []

    # Opaque paper backdrop covering the entire canvas (KDP no-transparency rule).
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # --- Header: title, one-line subtitle, and rule ---
    ml = 2.5
    mr = W - 2.5  # 364.7 pt
    body.append(text(ml, 17.0, TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            ml,
            29.2,
            "Join six fields first, gate rights and PII fail-closed, then sort cleared episodes for reuse.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(ml, 35.8, mr, 35.8, stroke=GRAY_LIGHT, sw=0.85))

    # --- Three-column layout coordinates (sum = 367.2 pt) ---
    c1_x, c1_w = 2.5, 139.0  # 2.5..141.5 (Stage 1: Capture and join)
    c1_r = c1_x + c1_w
    c1_cx = c1_x + c1_w / 2.0

    c2_x, c2_w = 164.0, 86.0  # 164.0..250.0 (Stage 2: Sanitize and gate; gutter G1 = 22.5 pt)
    c2_r = c2_x + c2_w
    c2_cx = c2_x + c2_w / 2.0

    c3_x, c3_w = 275.5, 89.2  # 275.5..364.7 (Stage 3: Curate for reuse; gutter G2 = 25.5 pt)
    c3_r = c3_x + c3_w
    c3_cx = c3_x + c3_w / 2.0

    top_y = 60.0
    bot_y = 368.0

    # --- Stage eyebrows ---
    eye_bl = 46.6
    eye_rule_y = 53.0
    body.append(text(c1_cx, eye_bl, "1. Capture and join", size=8.0, weight="bold", fill=INK))
    body.append(line(c1_x, eye_rule_y, c1_r, eye_rule_y, stroke=GRAY_DARK, sw=0.90))

    body.append(text(c2_cx, eye_bl, "2. Sanitize and gate", size=8.0, weight="bold", fill=ACCENT))
    body.append(line(c2_x, eye_rule_y, c2_r, eye_rule_y, stroke=ACCENT, sw=1.40))
    body.append(diamond_marker(c2_cx, eye_rule_y, r=2.7, fill=ACCENT, stroke=INK, sw=0.85))

    body.append(text(c3_cx, eye_bl, "3. Curate for reuse", size=8.0, weight="bold", fill=INK))
    body.append(line(c3_x, eye_rule_y, c3_r, eye_rule_y, stroke=GRAY_DARK, sw=0.90))

    # =========================================================================
    # STAGE 1: Teachable episode record (6 joined bands)
    # =========================================================================
    rec_sw = 1.25
    hdr_h = 29.0
    body.append(rect(c1_x, top_y, c1_w, bot_y - top_y, fill=PAPER, stroke="none", sw=0))
    body.append(rect(c1_x, top_y, c1_w, hdr_h, fill=INK, stroke="none", sw=0))
    body.append(text(c1_cx, top_y + 12.4, "Teachable episode record", size=8.4, weight="bold", fill=PAPER))
    body.append(text(c1_cx, top_y + 23.0, "Six joined fields, not a raw log", size=8.0, style="italic", fill=PAPER))

    bands = [
        ("1", "Contract and pinned inputs", ["Goal, repo revision,", "context manifest"], None, 41.5),
        (
            "2",
            "Release digest and identity",
            ["Deployed artifact + config digest,", "harness version, model tier"],
            "Joins Ch. 2 Fig. 2-4",
            56.5,
        ),
        ("3", "Action trace", ["Ordered calls, requested vs.", "observed, restarts, tokens, time"], None, 41.5),
        ("4", "Independent receipt", ["Grader type, exit verdict,", "and oracle version"], None, 41.5),
        ("5", "Observation outcome", ["Window result, revert,", "or escaped defect"], None, 41.5),
        (
            "6",
            "Rights and privacy envelope",
            ["License, data boundary,", "redaction receipt, retention", "TTL, and stop-use tag"],
            None,
            56.5,
        ),
    ]

    cur_y = top_y + hdr_h
    for idx, (num, heading, lines_, tag, bh) in enumerate(bands):
        is_rights = num == "6"
        if is_rights:
            body.append(rect(c1_x, cur_y, c1_w, bh, fill=TINT, stroke="none", sw=0))
            rail_w = 3.8
            body.append(rect(c1_x + rec_sw / 2.0, cur_y, rail_w, bh, fill=INK, stroke="none", sw=0))
            body.append(line(c1_x, cur_y, c1_r, cur_y, stroke=INK, sw=1.30))
            pad_l = 7.6
        else:
            if idx > 0:
                body.append(line(c1_x, cur_y, c1_r, cur_y, stroke=GRAY_DARK, sw=0.85))
            pad_l = 6.0

        bx = c1_x + pad_l
        by = cur_y + 5.6
        body.extend(num_badge(bx, by, num, size=11.6, inverted=is_rights))
        body.append(text(bx + 15.2, by + 8.6, heading, size=8.0, weight="bold", fill=INK, anchor="start"))

        text_fill = INK if is_rights else GRAY_DARK
        ly = cur_y + 26.8
        for ln in lines_:
            body.append(text(bx, ly, ln, size=8.0, fill=text_fill, anchor="start"))
            ly += 9.8

        if tag:
            pill_y = cur_y + 39.8
            pill_h = 12.6
            pill_w = 72.0
            body.append(rect(bx, pill_y, pill_w, pill_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=1.5))
            body.append(
                text(bx + pill_w / 2.0, pill_y + 8.9, tag, size=8.0, style="italic", fill=INK, anchor="middle")
            )

        cur_y += bh

    assert abs(cur_y - bot_y) < 0.01, f"Stage 1 band sum mismatch: {cur_y} vs {bot_y}"
    body.append(rect(c1_x, top_y, c1_w, bot_y - top_y, fill="none", stroke=INK, sw=rec_sw))

    # =========================================================================
    # STAGE 2A: Upstream Rights and redaction gate (focal double-bordered box)
    # =========================================================================
    gate_y = top_y
    gate_h = 176.0
    gate_bot = gate_y + gate_h  # 236.0 pt
    gate_outer_sw = 1.55
    inset = 2.9
    gi_x = c2_x + inset
    gi_y = gate_y + inset
    gi_w = c2_w - 2.0 * inset  # 80.2 pt
    gi_h = gate_h - 2.0 * inset  # 170.2 pt
    gi_r = gi_x + gi_w

    body.append(rect(c2_x, gate_y, c2_w, gate_h, fill=PAPER, stroke=ACCENT, sw=gate_outer_sw))
    body.append(rect(gi_x, gi_y, gi_w, gi_h, fill=PAPER, stroke=INK, sw=0.90))

    # Inverted accent header with crisp white bordered pill
    gh_h = 41.2
    body.append(rect(gi_x, gi_y, gi_w, gh_h, fill=ACCENT, stroke="none", sw=0))
    body.append(text(c2_cx, gi_y + 11.4, "Rights and", size=8.3, weight="bold", fill=PAPER))
    body.append(text(c2_cx, gi_y + 21.1, "redaction gate", size=8.3, weight="bold", fill=PAPER))
    fp_w, fp_h = 50.0, 12.2
    fp_x = c2_cx - fp_w / 2.0
    fp_y = gi_y + 25.3
    body.append(rect(fp_x, fp_y, fp_w, fp_h, fill=PAPER, stroke=INK, sw=0.85, rx=1.8))
    body.append(text(c2_cx, fp_y + 8.7, "fail-closed", size=8.0, weight="bold", fill=INK))
    body.append(line(gi_x, gi_y + gh_h, gi_r, gi_y + gh_h, stroke=INK, sw=0.90))

    # Three gate check items marked by solid ink-rimmed accent diamonds
    checks = [
        (["Verify license", "and reuse scope"], "(Band 6)", 37.5),
        (["Redact secrets", "and PII to markers"], None, 34.0),
        (["Stamp retention", "TTL, stop-use tag"], None, 34.4),
    ]
    chk_y = gi_y + gh_h
    dm_x = gi_x + 7.2
    tx_x = gi_x + 13.4
    for idx, (clines, note, ch_h) in enumerate(checks):
        if idx > 0:
            body.append(line(gi_x + 4.5, chk_y, gi_r - 4.5, chk_y, stroke=GRAY_LIGHT, sw=0.85))
        first_bl = chk_y + 11.5 if note else chk_y + 14.3
        body.append(diamond_marker(dm_x, first_bl - 2.6, r=2.6, fill=ACCENT, stroke=INK, sw=0.85))
        for j, cl in enumerate(clines):
            body.append(text(tx_x, first_bl + j * 9.5, cl, size=8.0, fill=INK, anchor="start"))
        if note:
            body.append(text(tx_x, first_bl + len(clines) * 9.4, note, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
        chk_y += ch_h

    # Tinted footer bar inside the gate ("Runs before curation")
    gf_y = gi_y + gi_h - 23.1
    body.append(rect(gi_x, gf_y, gi_w, gi_y + gi_h - gf_y, fill=TINT, stroke="none", sw=0))
    body.append(line(gi_x, gf_y, gi_r, gf_y, stroke=INK, sw=0.85))
    body.append(text(c2_cx, gf_y + 9.6, "Runs before", size=8.0, style="italic", fill=INK))
    body.append(text(c2_cx, gf_y + 19.0, "curation", size=8.0, style="italic", fill=INK))

    # Re-stroke inner and outer gate borders cleanly on top of interior fills
    body.append(rect(gi_x, gi_y, gi_w, gi_h, fill="none", stroke=INK, sw=0.90))
    body.append(rect(c2_x, gate_y, c2_w, gate_h, fill="none", stroke=ACCENT, sw=gate_outer_sw))

    # =========================================================================
    # STAGE 2B: Quarantine / do not reuse (dead-end hatched/dashed box)
    # =========================================================================
    quar_y = 294.0
    quar_h = bot_y - quar_y  # 74.0 pt
    quar_sw = 1.20
    qh_h = 23.0

    body.append(rect(c2_x, quar_y, c2_w, quar_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(c2_x, quar_y, c2_w, qh_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(c2_x + 0.8, quar_y + 0.8, c2_w - 1.6, qh_h - 1.2, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(line(c2_x, quar_y + qh_h, c2_r, quar_y + qh_h, stroke=INK, sw=0.95))

    # Opaque knockout pill inside hatched quarantine header
    qp_w, qp_h = 65.0, 14.4
    qp_x = c2_cx - qp_w / 2.0
    qp_y = quar_y + (qh_h - qp_h) / 2.0
    body.append(rect(qp_x, qp_y, qp_w, qp_h, fill=PAPER, stroke=INK, sw=0.85))
    body.extend(symbol_badge(qp_x + 3.2, qp_y + 2.4, "cross", size=9.6))
    body.append(text(qp_x + 16.4, qp_y + 9.9, "Quarantine", size=8.1, weight="bold", fill=INK, anchor="start"))

    body.append(text(c2_cx, quar_y + 35.8, "Do not reuse", size=8.0, weight="bold", fill=INK))
    body.append(text(c2_cx, quar_y + 46.8, "Blocked from all", size=8.0, fill=INK))
    body.append(text(c2_cx, quar_y + 56.4, "curation buckets;", size=8.0, fill=INK))
    body.append(text(c2_cx, quar_y + 66.0, "expire or discard", size=8.0, fill=INK))

    body.append(rect(c2_x, quar_y, c2_w, quar_h, fill="none", stroke=INK, sw=quar_sw, dash="4.5,2.5"))

    # =========================================================================
    # STAGE 3: Three stacked curation buckets
    # =========================================================================
    bh_top = 21.5

    # --- Bucket 1: [+] Accepted ---
    b1_y, b1_h = top_y, 86.0
    b1_sw = 1.05
    body.append(rect(c3_x, b1_y, c3_w, b1_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(c3_x, b1_y, c3_w, bh_top, fill=TINT, stroke="none", sw=0))
    body.append(line(c3_x, b1_y + bh_top, c3_r, b1_y + bh_top, stroke=INK, sw=0.85))
    body.extend(symbol_badge(c3_x + 5.5, b1_y + 4.4, "plus", size=12.6))
    body.append(text(c3_x + 22.8, b1_y + 13.7, "Accepted", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(c3_x + 6.0, b1_y + 33.8, "Passed oracle and", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(c3_x + 6.0, b1_y + 43.3, "clean window", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(line(c3_x + 6.0, b1_y + 50.2, c3_r - 6.0, b1_y + 50.2, stroke=GRAY_DARK, sw=0.85, dash="2.4,2.0"))
    body.append(text(c3_x + 6.0, b1_y + 62.6, "Regression case or", size=8.0, fill=INK, anchor="start"))
    body.append(text(c3_x + 6.0, b1_y + 72.4, "positive example", size=8.0, fill=INK, anchor="start"))
    body.append(rect(c3_x, b1_y, c3_w, b1_h, fill="none", stroke=INK, sw=b1_sw))

    # --- Bucket 2: [-] Rejected ---
    b2_y, b2_h = 159.0, 86.0
    b2_sw = 1.05
    body.append(rect(c3_x, b2_y, c3_w, b2_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(c3_x, b2_y, c3_w, bh_top, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(line(c3_x, b2_y + bh_top, c3_r, b2_y + bh_top, stroke=GRAY_DARK, sw=0.85))
    body.extend(symbol_badge(c3_x + 5.5, b2_y + 4.4, "minus", size=12.6))
    body.append(text(c3_x + 22.8, b2_y + 13.7, "Rejected", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(c3_x + 6.0, b2_y + 33.8, "Failed oracle,", size=8.0, style="italic", fill=INK, anchor="start"))
    body.append(text(c3_x + 6.0, b2_y + 43.3, "declined, or reverted", size=8.0, style="italic", fill=INK, anchor="start"))
    body.append(line(c3_x + 6.0, b2_y + 50.2, c3_r - 6.0, b2_y + 50.2, stroke=GRAY_DARK, sw=0.85, dash="2.4,2.0"))
    body.append(text(c3_x + 6.0, b2_y + 62.6, "Negative boundary", size=8.0, fill=INK, anchor="start"))
    body.append(text(c3_x + 6.0, b2_y + 72.4, "eval case", size=8.0, fill=INK, anchor="start"))
    body.append(rect(c3_x, b2_y, c3_w, b2_h, fill="none", stroke=GRAY_DARK, sw=b2_sw))

    # --- Bucket 3: [~] Repaired (focal bucket with heavier border & left rail) ---
    b3_y, b3_h = 258.0, bot_y - 258.0  # 110.0 pt
    b3_sw = 1.60
    b3_rail_w = 4.0
    bh3_top = 22.2
    b3_tx = c3_x + 9.2
    body.append(rect(c3_x, b3_y, c3_w, b3_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(c3_x, b3_y, c3_w, bh3_top, fill=TINT, stroke="none", sw=0))
    body.append(rect(c3_x + b3_sw / 2.0, b3_y, b3_rail_w, b3_h, fill=ACCENT, stroke="none", sw=0))
    body.append(line(c3_x + b3_sw / 2.0 + b3_rail_w, b3_y + bh3_top, c3_r, b3_y + bh3_top, stroke=ACCENT, sw=0.95))
    body.extend(symbol_badge(b3_tx - 0.5, b3_y + 4.8, "tilde", size=12.6))
    body.append(text(b3_tx + 16.5, b3_y + 14.1, "Repaired", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(b3_tx, b3_y + 34.4, "Failed first try, later", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(b3_tx, b3_y + 44.0, "fixed and verified", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(line(b3_tx, b3_y + 50.8, c3_r - 5.8, b3_y + 50.8, stroke=ACCENT, sw=0.90))
    body.append(text(b3_tx, b3_y + 62.6, "Failed attempt plus", size=8.0, fill=INK, anchor="start"))
    body.append(text(b3_tx, b3_y + 72.4, "minimal verified fix", size=8.0, fill=INK, anchor="start"))
    # Highlight badge pill at bottom of Repaired bucket
    hp_y, hp_h = b3_y + 84.4, 15.6
    hp_w = (c3_r - 5.8) - b3_tx
    body.append(rect(b3_tx, hp_y, hp_w, hp_h, fill=TINT, stroke=ACCENT, sw=0.85, rx=1.8))
    body.append(diamond_marker(b3_tx + 9.2, hp_y + hp_h / 2.0, r=2.6, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(b3_tx + 15.6, hp_y + 10.6, "Highest signal", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(rect(c3_x, b3_y, c3_w, b3_h, fill="none", stroke=ACCENT, sw=b3_sw))

    # =========================================================================
    # ARROWS (all stop >= 0.8 pt clear of outer stroke ink edges; shafts >= 12 pt)
    # =========================================================================
    # 1. Stage 1 record packet -> Stage 2 gate
    g1_y = 148.0
    g1_x1 = c1_r + rec_sw / 2.0 + 0.80  # 142.93
    g1_x2 = c2_x - gate_outer_sw / 2.0 - 0.80  # 162.43 (bare shaft 13.50 pt)
    body.extend(h_arrow_right(g1_x1, g1_x2, g1_y, stroke=INK, sw=1.25))
    body.append(text((c1_r + c2_x) / 2.0, g1_y - 5.8, "input", size=8.0, style="italic", fill=GRAY_DARK))

    # 2. Stage 2 gate -> Quarantine (fail-closed dashed downward arrow + knockout halo)
    q_y1 = gate_bot + gate_outer_sw / 2.0 + 0.82  # 237.60
    q_y2 = quar_y - quar_sw / 2.0 - 0.80  # 292.60 (total bare shaft 49.00 pt)
    body.extend(v_arrow_down(c2_cx, q_y1, q_y2, stroke=INK, sw=1.15, dash="3.4,2.2"))
    # Opaque PAPER knockout halo leaves 13.5 pt visible dashed shaft above and below.
    ko_w, ko_h = 65.0, 22.0
    ko_x = c2_cx - ko_w / 2.0
    ko_y = 251.1
    assert ko_y - q_y1 >= 12.0, f"upper fail shaft too short: {ko_y - q_y1:.2f} pt"
    assert (q_y2 - 6.0) - (ko_y + ko_h) >= 12.0, f"lower fail shaft too short: {(q_y2 - 6.0) - (ko_y + ko_h):.2f} pt"
    body.append(rect(ko_x, ko_y, ko_w, ko_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(c2_cx, ko_y + 8.9, "Unknown rights", size=8.0, weight="bold", fill=INK))
    body.append(text(c2_cx, ko_y + 18.6, "or unredacted PII", size=8.0, fill=INK))

    # 3. Stage 2 gate -> Stage 3 curation buckets (three solid outgoing arrows)
    g2_x1 = c2_r + gate_outer_sw / 2.0 + 0.80  # 251.58
    g2_x2_std = c3_x - b1_sw / 2.0 - 0.80  # 274.18 (bare shaft 16.60 pt)
    g2_x2_rep = c3_x - b3_sw / 2.0 - 0.80  # 273.90

    a1_y = 115.0  # clears gate accent header bar and enters Accepted cleanly
    body.extend(h_arrow_right(g2_x1, g2_x2_std, a1_y, stroke=INK, sw=1.10))
    body.append(text((c2_r + c3_x) / 2.0, a1_y - 5.6, "pass", size=8.0, weight="bold", fill=ACCENT))

    a2_y = 190.0  # pure horizontal straight into Rejected
    body.extend(h_arrow_right(g2_x1, g2_x2_std, a2_y, stroke=INK, sw=1.10))

    a3_y_start = 204.5  # exits gate check chamber cleanly above footer strip
    a3_elbow_x = 255.20  # 4.0 pt clear of Quarantine right ink edge; final bare shaft 12.70 pt
    a3_y_end = b3_y + b3_h / 2.0  # 313.0
    body.extend(ortho_arrow_right(g2_x1, a3_y_start, a3_elbow_x, g2_x2_rep, a3_y_end, stroke=INK, sw=1.10))

    # =========================================================================
    # Bottom legend row and quiet footer note
    # =========================================================================
    body.append(line(ml, 377.0, mr, 377.0, stroke=GRAY_LIGHT, sw=0.85))

    sw_s = 10.6
    leg_y = 383.6
    leg_bl = leg_y + 8.1

    # Item 1: Double-bordered solid-header gate swatch
    l1_x = ml
    body.append(rect(l1_x, leg_y, sw_s, sw_s, fill=PAPER, stroke=ACCENT, sw=1.20))
    body.append(rect(l1_x + 2.0, leg_y + 2.0, sw_s - 4.0, 3.1, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(l1_x + 2.0, leg_y + 2.0, sw_s - 4.0, sw_s - 4.0, fill="none", stroke=INK, sw=0.85))
    body.append(text(l1_x + sw_s + 5.0, leg_bl, "Fail-closed upstream gate", size=8.0, fill=INK, anchor="start"))

    # Item 2: Hatched dashed quarantine swatch
    l2_x = 146.0
    body.append(rect(l2_x, leg_y, sw_s, sw_s, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(l2_x + 0.6, leg_y + 0.6, sw_s - 1.2, sw_s - 1.2, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(l2_x, leg_y, sw_s, sw_s, fill="none", stroke=INK, sw=0.95, dash="3.0,1.8"))
    body.append(text(l2_x + sw_s + 5.0, leg_bl, "Quarantined or blocked", size=8.0, fill=INK, anchor="start"))

    # Item 3: Thick left-rail accent repair swatch
    l3_x = 283.6
    body.append(rect(l3_x, leg_y, sw_s, sw_s, fill=PAPER, stroke="none", sw=0))
    body.append(rect(l3_x + 0.7, leg_y + 0.7, 3.0, sw_s - 1.4, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(l3_x, leg_y, sw_s, sw_s, fill="none", stroke=ACCENT, sw=1.35))
    body.append(text(l3_x + sw_s + 5.0, leg_bl, "Paired repair (focal)", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            ml,
            405.5,
            "Cleared episodes keep their release digest, retention TTL, and stop-use tag keyed by digest.",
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
    dest = FIGURES / "ch13" / "fig-13-4-teachable-episode"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch13_teachable_episode: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
