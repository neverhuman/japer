#!/usr/bin/env python3
"""Draw Figure 18-6: One interrupted turn of the six-lane record joined to a running release digest.

Chapter 18 (Section 18.9.2, Joining a Conversation to a Release) pure-vector
structured log schema and provenance-join diagram built strictly with
tools/figures/theme.py:
  - exact 5.10 in (367.2 pt) printed text width, height 518.0 pt (<= 545.0 pt)
  - opaque PAPER backdrop (stroke="none", sw=0)
  - Linux Biolinum O only, every text element >= 8.0 pt
  - every drawn non-zero stroke >= 0.85 pt (clears KDP 0.75 pt floor and 0.80 pt gate)
  - zero em dashes (U+2014), zero raster <image> elements, zero SVG <pattern> tags
  - monochrome-safe redundant encodings (solid tint + top ink stripe vs. analytically
    clipped diagonal hatching + dashed border, inverted headers, double border, left
    anchor stripe, solid ink-rimmed diamond, heavy dashed vertical barge-in cut)
  - every arrow stops >= 0.7 pt clear of outer stroke edges with visible bare shaft >= 12 pt
  - illustrative generic read-only turn (lane names verbatim from the reference runtime
    record listed in the caption and spec Data line; not a measured trace)

    python3 tools/figures/ch18_six_lane.py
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
    rect,
    svg,
    text,
)

FIG_ID = "fig-18-6"
SLUG = "fig-18-6-six-lane-record"
TITLE = "One interrupted turn of the six-lane record joined to a running release digest"
DISPLAY_TITLE = "One interrupted turn of the six-lane record"
DISPLAY_SUBTITLE = "Single-writer append-only log joined to the deployed release digest"

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
H = 518.0  # 7.19 in (<= 545.0 pt; fits one 7 x 10 in KDP page with caption)

CAPTION = (
    "Figure 18-6. Illustrative interrupted turn across the six lanes of a "
    "single-writer hash-chained conversation record, joined to the digest of "
    "the deployed release (lane names from R-VX-07)."
)

ALT = (
    "A pure-vector structured timeline and provenance-join diagram titled "
    "One interrupted turn of the six-lane record, with an inverted black "
    "ILLUSTRATIVE badge at the top right and subtitle Single-writer append-only "
    "log joined to the deployed release digest. The main upper panel, framed in "
    "solid black with an inverted black header reading Six-lane append-only log "
    "and a white single writer pill, starts with a tinted hash-chain strip. "
    "Inside that strip, a dashed prior hash pill labeled h0 connects left to "
    "right through solid black horizontal arrows across five solid pills labeled "
    "h1, h2, h3, h4, and h5, above a dashed separator and italic note stating "
    "Hash chain (from prior h0): tamper-evident order only, not speaker identity "
    "or acoustic truth. Directly beneath h1 through h5 stand five chronological "
    "entry columns headed e1 Request, e2 Plan, e3 Reply (split at cut), e4 "
    "Barge-in, and e5 Action, spanning six horizontal lane rows labeled in a "
    "tinted left column from top to bottom: heard, known, thought, did, said, "
    "and meta. Between the column headers and the heard row sits an earlier to "
    "later timeline band with a highlighted teal black-bordered banner reading "
    "Hard interrupt (barge-in) centered over column e3; a black downward pointer "
    "and a bold vertical dashed teal line drop from that banner through every "
    "lane row down to the bottom of meta, cleanly bisecting column e3. Entry e1 "
    "records Generic spoken status request in heard and Consent flag: local-only "
    "in meta. Entry e2 records Read-only policy scope fetched in known and Draft "
    "concise read-back in thought. Entry e3 splits the tall said lane across the "
    "vertical barge-in line into two distinct side-by-side sub-boxes: on the left, "
    "a light tinted solid-bordered box with a thick solid black top stripe reads "
    "Spoken text: delivered; on the right, a diagonally hatched white dashed-bordered "
    "box with a white inner text plate reads Unspoken text: canceled at hard cut. "
    "An italic white-knockout label playout cut marks the vertical line beneath "
    "both sub-boxes. Entry e4 records Narrowing spoken interrupt in heard and "
    "Interrupt event; redaction pointer slot in meta. Entry e5 highlights action "
    "provenance using solid teal borders and thick teal left anchor stripes: its "
    "did card, tagged with a small solid teal ink-rimmed diamond, reads Gated "
    "read-only call; zero writes, and links straight down across the empty said "
    "cell via a vertical dashed teal arrow labeled same entry to its meta card "
    "reading release_digest identity key. Below the upper log frame, an open "
    "white channel carries the italic note Two timelines joined by digest (not "
    "raw audio) on the left and a bold vertical double-ended teal join arrow "
    "directly beneath column e5, labeled Shared identity key, links did to "
    "running release. That arrow connects into a full-width double-bordered "
    "tinted bottom band with a teal inner border, a thick teal left stripe, and "
    "a solid teal ink-rimmed diamond reading Engineering history: deployed "
    "release digest, Built artifact + configuration (never artifact digest alone), "
    "with a white teal-bordered key box aligned beneath column e5 reading "
    "artifact + config. A single-row legend near the bottom pairs swatches for "
    "Spoken (delivered), Unspoken (canceled), Barge-in cut, and Action and "
    "release join. An italic footer reads Illustrative generic read-only turn "
    "(not a measured trace). See the sources in the caption."
)

SPEC = """# Figure 18-6: {title}

- **Figure ID:** {fig_id} (Figure 18-6)
- **Title:** {title}
- **Kind:** Structured log schema and provenance-join diagram (pure-vector timeline matrix joined to a release-identity band)
- **Section:** 18.9 The Causal Record (18.9.2 Joining a Conversation to a Release)
- **Purpose:** Make concrete how the six hash-chained lanes (`heard`, `known`, `thought`, `did`, `said`, `meta`) reconstruct an interrupted spoken request, preserve the split between delivered spoken output and canceled unspoken text across a hard interrupt, and link the dispatched action to the deployed release digest.
- **Data:** `illustrative` (the six lane names `heard`, `known`, `thought`, `did`, `said`, and `meta` are verbatim from `R-VX-07`, `ISR` single-writer causal conversation record; all five entry payloads represent a generic illustrative read-only status query rather than a measured trace or the constructed lab box case; zero fabricated latencies, timestamps, counts, or raw payloads).
- **Elements:** Opaque white `367.2 x 518.0 pt` backdrop (`stroke="none"`, `sw = 0`); top header with `10.0 pt` bold title `One interrupted turn of the six-lane record`, inverted black `ILLUSTRATIVE` pill badge (`68.0 x 14.2 pt`, `8.0 pt` bold white label), `8.0 pt` muted subtitle `Single-writer append-only log joined to the deployed release digest`, and a `1.00 pt` solid ink rule. **Upper log block (`357.2 x 376.0 pt`, `1.20 pt` solid ink frame):** inverted black title strip reading `Six-lane append-only log` with white `single writer` pill; tinted hash-chain strip linking a dashed prior head pill `h0` left to right via five solid black horizontal arrows (`1.00 pt` stroke, explicit filled arrowheads stopping `0.80 pt` clear of pill outer strokes, bare visible shafts `16.0` to `50.2 pt >= 12.0 pt`) through solid pills `h1`, `h2`, `h3`, `h4`, and `h5`, separated by a `0.85 pt` dashed dark-gray rule from the italic boundary note `Hash chain (from prior h0): tamper-evident order only, not speaker identity or acoustic truth.`; column header strip aligning `Lane` beside five chronological columns `e1 Request` (`48.5 pt`), `e2 Plan` (`48.5 pt`), `e3 Reply (split at cut)` (`104.0 pt`), `e4 Barge-in` (`53.0 pt`), and `e5 Action` (`63.0 pt`); slim timeline cue strip (`earlier` to `later`) holding a centered teal black-bordered `Hard interrupt (barge-in)` flag (`97.4 x 13.2 pt`) with a downward solid black notch launching a crisp vertical dashed teal barge-in rule (`1.80 pt`, dash `5.0,2.8`) centered at `x = 194.2 pt` from `heard` down to a horizontal stop tick at the base of `meta` (crossing zero text cards). Six horizontal lane rows with tinted `40.2 pt` bold label gutter (`heard`, `known`, `thought`, `did`, `said`, `meta`) separated by `0.85 pt` light-gray rules: `e1` populates `heard` (`Generic spoken status request`) and `meta` (`Consent flag: local-only`); `e2` populates `known` (`Read-only policy scope fetched`) and `thought` (`Draft concise read-back`); `e3` splits the focal `77.0 pt` `said` row directly across the vertical barge-in cut into two `46.2 x 57.6 pt` side-by-side sub-boxes, solid tinted left sub-box (`1.15 pt` solid ink border, `5.0 pt` solid ink top stripe: `Spoken text: delivered`) beside diagonally hatched white right sub-box (`1.00 pt` dashed ink border, analytically clipped pure-vector `GRAY_DARK` hatch lines at `step = 5.4 pt`, `sw = 0.85 pt` visible above and below an opaque white knockout plate: `Unspoken text: canceled at hard cut`), with a white-knockout italic label `playout cut` centered below both sub-boxes on the vertical rule; `e4` populates `heard` (`Narrowing spoken interrupt`) and `meta` (`Interrupt event; redaction pointer slot`); `e5` encodes action-to-release provenance redundantly via `1.15 pt` solid teal borders and `3.2 pt` solid teal left anchor stripes on `did` (also tagged with a solid teal ink-rimmed diamond: `Gated read-only call; zero writes`) and `meta` (`release_digest identity key`), linked vertically across the empty `e5` `said` cell by a dashed `1.15 pt` teal arrow (`same entry` white knockout plate centered along the shaft; bare shafts `32.2 pt` above the plate and `32.2 pt` below it before the arrowhead tip). **Join channel (`32.0 pt` open white band):** italic scope reminder `Two timelines joined by digest (not raw audio)` on the left, paired directly beneath `e5` (`x = 330.7 pt`) with a bold solid vertical double-ended teal join arrow (`1.80 pt` stroke, explicit `6.0 pt` arrowheads stopping `0.80 pt` clear of the upper log frame and lower band outer strokes, bare visible shaft `17.2 pt >= 12.0 pt`) labeled to its left `Shared identity key` / `links did to running release`. **Bottom provenance band (`357.2 x 39.0 pt`, double-bordered `1.30 pt` solid ink exterior, `2.6 pt` channel, `1.05 pt` solid teal interior, `TINT` fill, `5.2 pt` solid teal left anchor stripe, solid teal ink-rimmed diamond):** bold `8.5 pt` heading `Engineering history: deployed release digest`, `8.0 pt` subline `Built artifact + configuration (never artifact digest alone)`, and a white teal-bordered key box aligned beneath `e5` reading `artifact + config`. Centered single-row bottom legend matching all four monochrome-safe cues (`Spoken (delivered)`, `Unspoken (canceled)`, `Barge-in cut`, `Action and release join`), followed by italic footer `Illustrative generic read-only turn (not a measured trace). See the sources in the caption.` All visible labels use horizontal sentence-case `Linux Biolinum O` (`8.0` to `10.0 pt`), zero ledger IDs, zero em dashes, and every non-zero stroke is `>= 0.85 pt`.
- **The one thing to see:** Reconstructing why a voice agent acted requires both the split between spoken and unspoken text inside the hash-chained log and the join from `did` through `meta` to the deployed release digest (built artifact plus configuration).
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch18_six_lane.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, "Em dashes are forbidden"


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.4,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.60,
    min_len: float = 1.4,
) -> list[str]:
    """Emit analytically clipped pure-vector diagonal hatch segments inside (x, y, w, h).

    Explicit line segments avoid SVG <pattern> tags that some PDF engines rasterize.
    slope=1 runs bottom-left to top-right (/); slope=-1 runs top-left to bottom-right (\\).
    """
    assert step >= 5.0, f"Hatch step below 5.0 pt: {step}"
    assert sw >= 0.80, f"Hatch stroke below 0.80 pt: {sw}"
    ix, iy = x + inset, y + inset
    iw, ih = w - 2.0 * inset, h - 2.0 * inset
    if iw <= 1.0 or ih <= 1.0:
        return []
    out: list[str] = []
    if slope == 1:
        c = step * 0.5
        while c < iw + ih:
            x1 = max(0.0, c - ih)
            y1 = c - x1
            x2 = min(iw, c)
            y2 = c - x2
            if math.hypot(x2 - x1, y2 - y1) >= min_len:
                out.append(line(ix + x1, iy + y1, ix + x2, iy + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -ih + step * 0.5
        while c < iw:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(iw, c + ih)
            y2 = x2 - c
            if math.hypot(x2 - x1, y2 - y1) >= min_len:
                out.append(line(ix + x1, iy + y1, ix + x2, iy + y2, stroke=stroke, sw=sw))
            c += step
    return out


def diamond(cx: float, cy: float, r: float, fill: str = ACCENT, stroke: str = INK, sw: float = 0.85) -> str:
    """Return a crisp upright diamond polygon marker with ink rim."""
    pts = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return f'<path d="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def arrow_right(
    x_start: float,
    x_tip: float,
    y: float,
    color: str = INK,
    sw: float = 1.00,
    head_len: float = 6.0,
    head_half_w: float = 2.65,
    dash: str = "",
) -> tuple[list[str], float]:
    """Horizontal right-pointing arrow with explicit filled triangle (zero refX drift)."""
    bare = (x_tip - x_start) - head_len
    assert bare >= 12.0, f"Horizontal arrow bare shaft too short: {bare:.2f} pt"
    shaft_end = x_tip - head_len + 1.0  # bury flat line cap cleanly inside triangle base
    head = (
        f'<path d="M{x_tip - head_len:.2f},{y - head_half_w:.2f} '
        f'L{x_tip:.2f},{y:.2f} '
        f'L{x_tip - head_len:.2f},{y + head_half_w:.2f} Z" fill="{color}" stroke="none"/>'
    )
    return [line(x_start, y, shaft_end, y, stroke=color, sw=sw, dash=dash), head], bare


def arrow_down(
    x: float,
    y_start: float,
    y_tip: float,
    color: str = ACCENT,
    sw: float = 1.15,
    head_len: float = 6.0,
    head_half_w: float = 2.8,
    dash: str = "",
) -> tuple[list[str], float]:
    """Vertical downward arrow with explicit filled triangle."""
    bare = (y_tip - y_start) - head_len
    assert bare >= 12.0, f"Vertical arrow bare shaft too short: {bare:.2f} pt"
    shaft_end = y_tip - head_len + 1.0
    head = (
        f'<path d="M{x - head_half_w:.2f},{y_tip - head_len:.2f} '
        f'L{x:.2f},{y_tip:.2f} '
        f'L{x + head_half_w:.2f},{y_tip - head_len:.2f} Z" fill="{color}" stroke="none"/>'
    )
    return [line(x, y_start, x, shaft_end, stroke=color, sw=sw, dash=dash), head], bare


def arrow_vertical_both(
    x: float,
    y_top_tip: float,
    y_bot_tip: float,
    color: str = ACCENT,
    sw: float = 1.80,
    head_len: float = 6.0,
    head_half_w: float = 3.25,
) -> tuple[list[str], float]:
    """Vertical double-ended arrow with explicit filled top and bottom triangles."""
    bare = (y_bot_tip - y_top_tip) - 2.0 * head_len
    assert bare >= 12.0, f"Double vertical arrow bare shaft too short: {bare:.2f} pt"
    shaft_y1 = y_top_tip + head_len - 1.0
    shaft_y2 = y_bot_tip - head_len + 1.0
    top_head = (
        f'<path d="M{x - head_half_w:.2f},{y_top_tip + head_len:.2f} '
        f'L{x:.2f},{y_top_tip:.2f} '
        f'L{x + head_half_w:.2f},{y_top_tip + head_len:.2f} Z" fill="{color}" stroke="none"/>'
    )
    bot_head = (
        f'<path d="M{x - head_half_w:.2f},{y_bot_tip - head_len:.2f} '
        f'L{x:.2f},{y_bot_tip:.2f} '
        f'L{x + head_half_w:.2f},{y_bot_tip - head_len:.2f} Z" fill="{color}" stroke="none"/>'
    )
    return [line(x, shaft_y1, x, shaft_y2, stroke=color, sw=sw), top_head, bot_head], bare


def stacked_lines(
    cx: float,
    y_mid: float,
    lines: list[tuple[str, str, str, str]],
    size: float = 8.0,
    leading: float = 9.0,
) -> list[str]:
    """Center a block of (label, weight, style, fill) lines vertically around y_mid."""
    n = len(lines)
    # Optical midpoint accounting for Linux Biolinum O cap height and descenders at 8.0 pt
    cap_offset = size * 0.275
    first_base = y_mid - 0.5 * (n - 1) * leading + cap_offset
    out: list[str] = []
    for idx, (label, weight, style, fill) in enumerate(lines):
        out.append(text(cx, first_base + idx * leading, label, size=size, weight=weight, style=style, fill=fill, anchor="middle"))
    return out


def entry_card(
    col_x: float,
    col_w: float,
    row_y: float,
    row_h: float,
    lines: list[tuple[str, str, str, str]],
    pad_x: float = 2.2,
    card_h: float | None = None,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 0.90,
    left_stripe: tuple[float, str] | None = None,
    leading: float = 9.0,
    top_right_diamond: bool = False,
) -> tuple[list[str], tuple[float, float, float, float]]:
    """Draw a compact bordered card centered inside a matrix cell and return its bbox."""
    x = col_x + pad_x
    w = col_w - 2.0 * pad_x
    h = card_h if card_h is not None else (row_h - 4.4)
    y = row_y + 0.5 * (row_h - h)
    out = [rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=1.4)]
    text_cx = x + 0.5 * w
    if left_stripe is not None:
        stripe_w, stripe_color = left_stripe
        inset = sw * 0.5
        out.append(
            rect(
                x + inset,
                y + inset + 0.25,
                stripe_w,
                h - 2.0 * inset - 0.50,
                fill=stripe_color,
                stroke="none",
                sw=0,
            )
        )
        text_cx = x + inset + stripe_w + 0.5 * (w - 2.0 * inset - stripe_w)
    if top_right_diamond:
        out.append(diamond(x + w - 5.4, y + 5.4, r=2.7, fill=ACCENT, stroke=INK, sw=0.85))
    out.extend(stacked_lines(text_cx, y + 0.5 * h, lines, size=8.0, leading=leading))
    return out, (x, y, w, h)


def draw() -> tuple[str, dict[str, float]]:
    mx = 5.0
    right = W - mx  # 362.2 pt
    content_w = right - mx  # 357.2 pt
    body: list[str] = []
    min_bare_shaft = float("inf")

    # ------------------------------------------------------------------
    # Opaque white backdrop (KDP print compliance; zero stroke)
    # ------------------------------------------------------------------
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ------------------------------------------------------------------
    # Band 1: Header (title, inverted ILLUSTRATIVE badge, subtitle, rule)
    # ------------------------------------------------------------------
    body.append(text(mx, 14.4, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))

    badge_w, badge_h = 68.0, 14.2
    badge_x, badge_y = right - badge_w, 4.4
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.90))
    body.append(text(badge_x + badge_w / 2.0, badge_y + 9.7, "ILLUSTRATIVE", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    body.append(text(mx, 26.4, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 31.8, right, 31.8, stroke=INK, sw=1.00))

    # ------------------------------------------------------------------
    # Column definitions inside upper log frame (exact sum = 357.2 pt)
    # ------------------------------------------------------------------
    lane_w = 40.2
    col_specs = [
        ("e1", "Request", 48.5),
        ("e2", "Plan", 48.5),
        ("e3", "Reply (split at cut)", 104.0),
        ("e4", "Barge-in", 53.0),
        ("e5", "Action", 63.0),
    ]
    assert abs(lane_w + sum(c[2] for c in col_specs) - content_w) < 1e-6

    lane_x = mx
    lane_cx = lane_x + lane_w / 2.0  # 25.10 pt
    cols: dict[str, tuple[float, float, float]] = {}
    cur_x = lane_x + lane_w
    for key, _sub, cw in col_specs:
        cols[key] = (cur_x, cw, cur_x + cw / 2.0)
        cur_x += cw
    assert abs(cur_x - right) < 1e-6

    x_cut = cols["e3"][2]  # 196.20 pt (bisects e3 cleanly)

    # ------------------------------------------------------------------
    # Row y-coordinates inside upper log block
    # ------------------------------------------------------------------
    log_y = 37.4
    title_h = 17.0
    hash_y = log_y + title_h  # 54.4
    hash_h = 33.0
    colhdr_y = hash_y + hash_h  # 87.4
    colhdr_h = 22.0
    time_y = colhdr_y + colhdr_h  # 109.4
    time_h = 17.0
    grid_y = time_y + time_h  # 126.4

    lane_defs = [
        ("heard", 44.0),
        ("known", 43.0),
        ("thought", 35.0),
        ("did", 44.0),
        ("said", 77.0),
        ("meta", 44.0),
    ]
    rows: dict[str, tuple[float, float]] = {}
    cur_y = grid_y
    for lname, lh in lane_defs:
        rows[lname] = (cur_y, lh)
        cur_y += lh
    log_bot = cur_y  # 413.4
    log_h = log_bot - log_y  # 376.0
    log_outer_sw = 1.20

    # Background fills inside log block (outer ink frame is stroked last for razor corners)
    body.append(rect(mx, log_y, content_w, log_h, fill=PAPER, stroke="none", sw=0))

    # Band 2a: Inverted black title bar + white 'single writer' pill
    body.append(rect(mx, log_y, content_w, title_h, fill=INK, stroke="none", sw=0))
    body.append(text(mx + 6.5, log_y + 11.4, "Six-lane append-only log", size=8.5, weight="bold", fill=PAPER, anchor="start"))

    sw_pill_w, sw_pill_h = 56.0, 11.8
    sw_pill_x = right - 4.5 - sw_pill_w
    sw_pill_y = log_y + (title_h - sw_pill_h) / 2.0
    body.append(rect(sw_pill_x, sw_pill_y, sw_pill_w, sw_pill_h, fill=PAPER, stroke=INK, sw=0.85, rx=1.4))
    body.append(text(sw_pill_x + sw_pill_w / 2.0, sw_pill_y + 8.3, "single writer", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Band 2b: Hash-chain strip (h0 -> h1 -> h2 -> h3 -> h4 -> h5 + dashed scope note)
    body.append(rect(mx, hash_y, content_w, hash_h, fill=TINT, stroke="none", sw=0))
    pill_w, pill_h = 20.0, 13.0
    pill_y = hash_y + 3.6
    pill_cy = pill_y + pill_h / 2.0

    hash_nodes = [
        ("h0", lane_cx, True, 0.85),
        ("h1", cols["e1"][2], False, 0.95),
        ("h2", cols["e2"][2], False, 0.95),
        ("h3", cols["e3"][2], False, 0.95),
        ("h4", cols["e4"][2], False, 0.95),
        ("h5", cols["e5"][2], False, 0.95),
    ]
    for hlabel, hcx, is_prior, hsw in hash_nodes:
        hx = hcx - pill_w / 2.0
        body.append(
            rect(
                hx,
                pill_y,
                pill_w,
                pill_h,
                fill=PAPER,
                stroke=GRAY_DARK if is_prior else INK,
                sw=hsw,
                rx=2.0,
                dash="2.4,1.7" if is_prior else "",
            )
        )
        body.append(
            text(
                hcx,
                pill_cy + 2.55,
                hlabel,
                size=8.0,
                weight="bold",
                fill=GRAY_DARK if is_prior else INK,
                anchor="middle",
            )
        )

    clearance = 0.80
    for (_, cx_a, _, sw_a), (_, cx_b, _, sw_b) in zip(hash_nodes, hash_nodes[1:]):
        x_start = cx_a + pill_w / 2.0 + sw_a / 2.0 + clearance
        x_tip = cx_b - pill_w / 2.0 - sw_b / 2.0 - clearance
        elems, bare = arrow_right(x_start, x_tip, pill_cy, color=INK, sw=1.00, head_len=5.8, head_half_w=2.55)
        body.extend(elems)
        min_bare_shaft = min(min_bare_shaft, bare)

    dash_rule_y = hash_y + 20.0
    body.append(line(mx + 5.0, dash_rule_y, right - 5.0, dash_rule_y, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.2"))
    body.append(
        text(
            mx + content_w / 2.0,
            hash_y + 29.3,
            "Hash chain (from prior h0): tamper-evident order only, not speaker identity or acoustic truth.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    body.append(line(mx, colhdr_y, right, colhdr_y, stroke=INK, sw=0.95))

    # Tinted left gutter spanning column header label through meta row
    body.append(rect(lane_x, grid_y, lane_w, log_bot - grid_y, fill=TINT, stroke="none", sw=0))
    body.append(rect(lane_x, colhdr_y, lane_w, colhdr_h + time_h, fill=TINT, stroke="none", sw=0))

    # Subtle column dividers running from column header to bottom of meta
    for key, _sub, _cw in col_specs[1:]:
        cx_edge = cols[key][0]
        body.append(line(cx_edge, colhdr_y, cx_edge, log_bot, stroke=GRAY_LIGHT, sw=0.85))
    # Solid rule separating Lane gutter from entry columns
    body.append(line(lane_x + lane_w, colhdr_y, lane_x + lane_w, log_bot, stroke=INK, sw=0.95))

    # Band 2c: Column headers
    body.append(text(lane_cx, colhdr_y + colhdr_h / 2.0 + 2.6, "Lane", size=8.0, weight="bold", fill=INK, anchor="middle"))
    for key, sub, _cw in col_specs:
        _, _, cx = cols[key]
        body.append(text(cx, colhdr_y + 9.2, key, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(cx, colhdr_y + 18.2, sub, size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(line(mx, time_y, right, time_y, stroke=INK, sw=1.00))

    # Band 2d: Slim time-direction row carrying the Hard interrupt (barge-in) badge
    body.append(text(lane_cx, time_y + time_h / 2.0 + 2.4, "time", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(cols["e1"][0] + 4.5, time_y + time_h / 2.0 + 2.4, "earlier", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(right - 4.5, time_y + time_h / 2.0 + 2.4, "later", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))
    body.append(line(mx, grid_y, right, grid_y, stroke=GRAY_DARK, sw=0.85))

    # Horizontal rules separating the six lanes + lane names in the tinted gutter
    for idx, (lname, lh) in enumerate(lane_defs):
        ry, _ = rows[lname]
        if idx > 0:
            body.append(line(mx, ry, right, ry, stroke=GRAY_LIGHT, sw=0.85))
        body.append(text(lane_cx, ry + lh / 2.0 + 2.55, lname, size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Crisp vertical barge-in cut rule bisecting column e3 across all six lanes
    flag_w, flag_h = 97.4, 13.2
    flag_x = x_cut - flag_w / 2.0
    flag_y = time_y + 1.8
    notch_tip_y = grid_y + 4.0
    body.append(line(x_cut, notch_tip_y, x_cut, log_bot - 1.2, stroke=ACCENT, sw=1.80, dash="5.0,2.8"))
    # Bottom anchor cap tick marking termination at the end of meta
    body.append(line(x_cut - 4.0, log_bot - 1.8, x_cut + 4.0, log_bot - 1.8, stroke=INK, sw=1.20))

    # Flag pill + downward pointer triangle drawn crisp over top grid border
    body.append(rect(flag_x, flag_y, flag_w, flag_h, fill=ACCENT, stroke=INK, sw=0.90, rx=1.4))
    body.append(text(x_cut, flag_y + 9.0, "Hard interrupt (barge-in)", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    notch_y0 = flag_y + flag_h + 0.1
    body.append(
        f'<path d="M{x_cut - 4.2:.2f},{notch_y0:.2f} L{x_cut + 4.2:.2f},{notch_y0:.2f} '
        f'L{x_cut:.2f},{notch_tip_y:.2f} Z" fill="{INK}" stroke="none"/>'
    )

    # ------------------------------------------------------------------
    # Populated lane entry cards (e1 through e5)
    # ------------------------------------------------------------------
    # e1: heard + meta
    c_e1_heard, _ = entry_card(
        cols["e1"][0],
        cols["e1"][1],
        rows["heard"][0],
        rows["heard"][1],
        [
            ("Generic", "normal", "normal", INK),
            ("spoken", "normal", "normal", INK),
            ("status", "normal", "normal", INK),
            ("request", "normal", "normal", INK),
        ],
        card_h=39.2,
        leading=8.8,
    )
    body.extend(c_e1_heard)

    c_e1_meta, _ = entry_card(
        cols["e1"][0],
        cols["e1"][1],
        rows["meta"][0],
        rows["meta"][1],
        [
            ("Consent", "bold", "normal", INK),
            ("flag:", "bold", "normal", INK),
            ("local-only", "normal", "normal", INK),
        ],
        card_h=32.0,
        leading=9.0,
    )
    body.extend(c_e1_meta)

    # e2: known + thought
    c_e2_known, _ = entry_card(
        cols["e2"][0],
        cols["e2"][1],
        rows["known"][0],
        rows["known"][1],
        [
            ("Read-only", "normal", "normal", INK),
            ("policy", "normal", "normal", INK),
            ("scope", "normal", "normal", INK),
            ("fetched", "normal", "normal", INK),
        ],
        card_h=38.6,
        leading=8.7,
    )
    body.extend(c_e2_known)

    c_e2_thought, _ = entry_card(
        cols["e2"][0],
        cols["e2"][1],
        rows["thought"][0],
        rows["thought"][1],
        [
            ("Draft", "normal", "normal", INK),
            ("concise", "normal", "normal", INK),
            ("read-back", "normal", "normal", INK),
        ],
        card_h=30.2,
        leading=8.8,
    )
    body.extend(c_e2_thought)

    # e3: said — focal split into solid tinted Spoken text vs. hatched dashed Unspoken text
    said_y, said_h = rows["said"]
    sub_y = said_y + 4.0
    sub_h = 57.6
    sub_w = 46.2
    e3_x, e3_w, _ = cols["e3"]
    left_sub_x = e3_x + 2.9  # 145.1 .. 191.3 (2.9 pt clear of x_cut = 194.2)
    right_sub_x = x_cut + 2.9  # 197.1 .. 243.3 (2.9 pt clear of 246.2)
    assert abs((left_sub_x + sub_w) - (x_cut - 2.9)) < 1e-6
    assert abs((right_sub_x + sub_w) - (e3_x + e3_w - 2.9)) < 1e-6

    # Left sub-box: Spoken text (solid tint + thick solid black top anchor stripe + solid ink frame)
    body.append(rect(left_sub_x, sub_y, sub_w, sub_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(left_sub_x, sub_y, sub_w, 5.4, fill=INK, stroke="none", sw=0))
    body.append(rect(left_sub_x, sub_y, sub_w, sub_h, fill="none", stroke=INK, sw=1.15))
    body.extend(
        stacked_lines(
            left_sub_x + sub_w / 2.0,
            sub_y + 5.4 + (sub_h - 5.4) / 2.0,
            [
                ("Spoken", "bold", "normal", INK),
                ("text:", "bold", "normal", INK),
                ("delivered", "normal", "normal", INK),
            ],
            size=8.0,
            leading=9.6,
        )
    )

    # Right sub-box: Unspoken text (pure-vector diagonal hatch + dashed ink border + opaque knockout plate)
    body.append(rect(right_sub_x, sub_y, sub_w, sub_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(right_sub_x, sub_y, sub_w, sub_h, step=5.4, slope=1, stroke=GRAY_DARK, sw=0.85, inset=0.65))
    body.append(rect(right_sub_x, sub_y, sub_w, sub_h, fill="none", stroke=INK, sw=1.00, dash="3.4,2.0"))

    # Knockout plate leaving >= 9.0 pt crisp diagonal hatch visible at top and bottom
    ko_pad_x = 1.9
    ko_h = 38.6
    ko_x = right_sub_x + ko_pad_x
    ko_w = sub_w - 2.0 * ko_pad_x
    ko_y = sub_y + (sub_h - ko_h) / 2.0
    body.append(rect(ko_x, ko_y, ko_w, ko_h, fill=PAPER, stroke="none", sw=0))
    body.extend(
        stacked_lines(
            right_sub_x + sub_w / 2.0,
            ko_y + ko_h / 2.0,
            [
                ("Unspoken", "bold", "normal", INK),
                ("text:", "bold", "normal", INK),
                ("canceled", "normal", "normal", INK),
                ("at hard cut", "normal", "normal", INK),
            ],
            size=8.0,
            leading=8.8,
        )
    )

    # White-knockout playout cursor caption centered on x_cut beneath the two sub-boxes
    pc_y = sub_y + sub_h + 7.8
    pc_ko_w, pc_ko_h = 43.0, 10.6
    body.append(rect(x_cut - pc_ko_w / 2.0, pc_y - 5.3, pc_ko_w, pc_ko_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(x_cut, pc_y + 2.4, "playout cut", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # e4: heard + meta
    c_e4_heard, _ = entry_card(
        cols["e4"][0],
        cols["e4"][1],
        rows["heard"][0],
        rows["heard"][1],
        [
            ("Narrowing", "normal", "normal", INK),
            ("spoken", "normal", "normal", INK),
            ("interrupt", "normal", "normal", INK),
        ],
        card_h=32.0,
        leading=9.0,
    )
    body.extend(c_e4_heard)

    c_e4_meta, _ = entry_card(
        cols["e4"][0],
        cols["e4"][1],
        rows["meta"][0],
        rows["meta"][1],
        [
            ("Interrupt", "normal", "normal", INK),
            ("event;", "normal", "normal", INK),
            ("redaction", "normal", "normal", INK),
            ("pointer slot", "normal", "normal", INK),
        ],
        card_h=39.2,
        leading=8.8,
    )
    body.extend(c_e4_meta)

    # e5: did + meta (accent-framed provenance focal cards with left anchor stripe + diamond)
    e5_sw = 1.15
    c_e5_did, (_, did_y, _, did_h) = entry_card(
        cols["e5"][0],
        cols["e5"][1],
        rows["did"][0],
        rows["did"][1],
        [
            ("Gated", "bold", "normal", INK),
            ("read-only", "normal", "normal", INK),
            ("call; zero", "normal", "normal", INK),
            ("writes", "normal", "normal", INK),
        ],
        card_h=39.2,
        stroke=ACCENT,
        sw=e5_sw,
        left_stripe=(3.2, ACCENT),
        leading=8.8,
        top_right_diamond=True,
    )
    body.extend(c_e5_did)

    c_e5_meta, (_, meta_y, _, _meta_h) = entry_card(
        cols["e5"][0],
        cols["e5"][1],
        rows["meta"][0],
        rows["meta"][1],
        [
            ("release_digest", "normal", "normal", INK),
            ("identity key", "normal", "italic", GRAY_DARK),
        ],
        card_h=34.0,
        stroke=ACCENT,
        sw=e5_sw,
        left_stripe=(3.2, ACCENT),
        leading=10.2,
    )
    body.extend(c_e5_meta)

    # Internal dashed provenance link connecting e5:did down through empty e5:said to e5:meta
    e5_cx = cols["e5"][2]  # 330.70 pt
    link_y1 = did_y + did_h + e5_sw / 2.0 + clearance
    link_y2 = meta_y - e5_sw / 2.0 - clearance
    link_elems, link_bare = arrow_down(e5_cx, link_y1, link_y2, color=ACCENT, sw=1.15, head_len=5.8, head_half_w=2.7, dash="3.4,2.1")
    body.extend(link_elems)
    se_cy = (link_y1 + link_y2 - 5.8) / 2.0
    se_w, se_h = 42.0, 11.4
    # Confirm unobstructed bare segment lengths above and below the knockout label
    assert (se_cy - se_h / 2.0) - link_y1 >= 12.0
    assert (link_y2 - 5.8) - (se_cy + se_h / 2.0) >= 12.0
    min_bare_shaft = min(min_bare_shaft, link_bare)
    body.append(rect(e5_cx - se_w / 2.0, se_cy - se_h / 2.0, se_w, se_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(e5_cx, se_cy + 2.45, "same entry", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Crisp outer solid ink border around entire upper log block
    body.append(rect(mx, log_y, content_w, log_h, fill="none", stroke=INK, sw=log_outer_sw))

    # ------------------------------------------------------------------
    # Band 3: Open white join channel (two separate timelines joined by key)
    # ------------------------------------------------------------------
    eng_y = 445.4
    eng_h = 39.0
    eng_outer_sw = 1.30
    chan_mid_y = (log_bot + eng_y) / 2.0  # 429.4

    body.append(
        text(
            mx + 2.0,
            chan_mid_y + 2.5,
            "Two timelines joined by digest (not raw audio)",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    join_y1 = log_bot + log_outer_sw / 2.0 + clearance
    join_y2 = eng_y - eng_outer_sw / 2.0 - clearance
    join_elems, join_bare = arrow_vertical_both(e5_cx, join_y1, join_y2, color=ACCENT, sw=1.80, head_len=6.0, head_half_w=3.25)
    body.extend(join_elems)
    min_bare_shaft = min(min_bare_shaft, join_bare)

    body.append(text(e5_cx - 8.5, chan_mid_y - 1.9, "Shared identity key", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.append(text(e5_cx - 8.5, chan_mid_y + 7.7, "links did to running release", size=8.0, fill=GRAY_DARK, anchor="end"))

    # ------------------------------------------------------------------
    # Band 4: Bottom double-bordered Engineering history band
    # ------------------------------------------------------------------
    body.append(rect(mx, eng_y, content_w, eng_h, fill=TINT, stroke=INK, sw=eng_outer_sw))
    inner_off = 2.6
    in_x = mx + inner_off
    in_y = eng_y + inner_off
    in_w = content_w - 2.0 * inner_off
    in_h = eng_h - 2.0 * inner_off
    body.append(rect(in_x, in_y, in_w, in_h, fill=TINT, stroke=ACCENT, sw=1.05))
    body.append(rect(in_x + 0.5, in_y + 0.5, 4.8, in_h - 1.0, fill=ACCENT, stroke="none", sw=0))

    body.append(diamond(in_x + 14.0, eng_y + 14.2, r=3.6, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(
        text(
            in_x + 21.8,
            eng_y + 16.9,
            "Engineering history: deployed release digest",
            size=8.5,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            in_x + 21.8,
            eng_y + 28.8,
            "Built artifact + configuration (never artifact digest alone)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Anchored release-digest key box aligned directly beneath column e5
    key_w, key_h = 52.0, 23.8
    key_x = e5_cx - key_w / 2.0  # 304.7 .. 356.7 (inside inner_right = 359.6)
    key_y = eng_y + (eng_h - key_h) / 2.0
    body.append(rect(key_x, key_y, key_w, key_h, fill=PAPER, stroke=ACCENT, sw=1.05, rx=1.4))
    body.extend(
        stacked_lines(
            e5_cx,
            key_y + key_h / 2.0,
            [
                ("artifact", "bold", "normal", INK),
                ("+ config", "bold", "normal", INK),
            ],
            size=8.0,
            leading=9.4,
        )
    )

    # ------------------------------------------------------------------
    # Band 5: Single-row monochrome-safe legend + italic source footer
    # ------------------------------------------------------------------
    leg_y = 496.8
    leg_base = leg_y + 2.55
    sw_w, sw_h = 13.0, 9.0

    # Balanced horizontal placement across mx=5.0 .. right=362.2 (357.2 pt)
    x_l1 = 13.5
    body.append(rect(x_l1, leg_y - sw_h / 2.0, sw_w, sw_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(x_l1, leg_y - sw_h / 2.0, sw_w, 2.6, fill=INK, stroke="none", sw=0))
    body.append(rect(x_l1, leg_y - sw_h / 2.0, sw_w, sw_h, fill="none", stroke=INK, sw=0.95))
    body.append(text(x_l1 + sw_w + 4.2, leg_base, "Spoken (delivered)", size=8.0, fill=INK, anchor="start"))

    x_l2 = 105.5
    body.append(rect(x_l2, leg_y - sw_h / 2.0, sw_w, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(x_l2, leg_y - sw_h / 2.0, sw_w, sw_h, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85, inset=0.55))
    body.append(rect(x_l2, leg_y - sw_h / 2.0, sw_w, sw_h, fill="none", stroke=INK, sw=0.90, dash="2.8,1.6"))
    body.append(text(x_l2 + sw_w + 4.2, leg_base, "Unspoken (canceled)", size=8.0, fill=INK, anchor="start"))

    x_l3 = 205.5
    body.append(line(x_l3 + 3.2, leg_y - 3.0, x_l3 + 3.2, leg_y + 5.2, stroke=ACCENT, sw=1.80, dash="2.8,1.8"))
    body.append(
        f'<path d="M{x_l3 + 0.3:.2f},{leg_y - 5.2:.2f} L{x_l3 + 6.1:.2f},{leg_y - 5.2:.2f} '
        f'L{x_l3 + 3.2:.2f},{leg_y - 1.9:.2f} Z" fill="{INK}" stroke="none"/>'
    )
    body.append(text(x_l3 + 9.5, leg_base, "Barge-in cut", size=8.0, fill=INK, anchor="start"))

    x_l4 = 270.0
    body.append(diamond(x_l4 + 3.8, leg_y, r=3.5, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(x_l4 + 10.6, leg_base, "Action and release join", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            mx,
            512.4,
            "Illustrative generic read-only turn (not a measured trace). See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    doc = svg(W, H, body, TITLE, ALT)
    return doc, {"width_pt": W, "height_pt": H, "min_bare_shaft_pt": round(min_bare_shaft, 2)}


def self_check(src_text: str) -> None:
    """Guard geometry, font, stroke, em-dash, raster, and ledger-ID invariants."""
    assert "\u2014" not in src_text, "Found Unicode em dash in source SVG"
    assert "<image" not in src_text.lower(), "Found raster <image> element in source SVG"
    assert "<pattern" not in src_text.lower(), "Found SVG <pattern> element in source SVG"
    fonts = [float(v) for v in re.findall(r'font-size="([0-9.]+)"', src_text)]
    assert fonts and min(fonts) >= 8.0, f"Font below 8.0 pt: {min(fonts) if fonts else None}"
    strokes = [float(v) for v in re.findall(r'stroke-width="([0-9.]+)"', src_text) if float(v) > 0]
    assert strokes and min(strokes) >= 0.85, f"Stroke below 0.85 pt: {min(strokes) if strokes else None}"
    visible_text = " ".join(re.findall(r"<text\b[^>]*>(.*?)</text>", src_text, flags=re.S))
    assert not re.search(r"\b(?:R|X|L)-[A-Z0-9-]+\b", visible_text), "Ledger ID leaked into visible SVG text"


def main() -> int:
    out_dir = FIGURES / "ch18"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    doc, _metrics = draw()
    self_check(doc)
    src_svg.write_text(doc, encoding="utf-8")
    finish(src_svg)
    spec_md.write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
