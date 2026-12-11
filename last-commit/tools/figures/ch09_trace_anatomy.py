#!/usr/bin/env python3
"""Draw Figure 9-5: Anatomy of one execution trace showing recorded and redacted fields.

Pure-vector, monochrome-safe structural record schema for Chapter 9 (Section 9.10.2,
What to Record and What to Redact) using tools/figures/theme.py. Data-free and
illustrative only: zero host names, filesystem paths, credentials, account handles,
vendor or model names, or dataset counts appear anywhere inside the figure.

Layout at the 5.10 in (367.2 pt) printed text block:
  - Left column ("Kept in the shareable trace", solid dark inverted header, solid
    black outer frame): four stacked numbered blocks:
      1. Run header (with separate side-by-side slots for Requested provider and
         Observed provider, storing unknown if unobserved)
      2. World and budget record
      3. Action and hook timeline
      4. Dual stop record (double-bordered focal block with solid accent left rail,
         inverted accent header, and separate side-by-side slots for Worker stop
         and Independent check, plus handoff note link when not accepted)
  - Center gutter (22.0 pt): three pure horizontal arrows (14.6 pt bare shafts,
    stopping 0.7 pt clear of column edges) mapping fields in Blocks 1 and 3 to their
    write-time redaction classes without crossing lines.
  - Right sidebar ("Redacted at write time", hatched header with opaque knockout
    label pill, tinted body, dashed black border): three hatched-rail cards ordered
    top-to-bottom to align directly with their source rows:
      - One-time per-run grants -> grant ID only (revoked)
      - Secrets and API tokens -> REDACTED:secret
      - Untrusted text bodies -> REDACTED:text + bytes + hash
    followed beneath the sidebar by a bottom note stating that replacement markers
    record event sequence without exposing payloads.
  - Bottom key row decoding the three monochrome-safe visual encodings.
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

TITLE = "Anatomy of one execution trace showing recorded and redacted fields"

CAPTION = (
    "Figure 9-5. Fields retained in one execution trace beside three payload "
    "classes redacted when logged."
)

ALT = (
    "Two-column structured record diagram titled Anatomy of one execution trace. "
    "The wider left column, headed by a dark inverted bar labeled Kept in the "
    "shareable trace with an append-only tag, is framed with a solid black border "
    "and stacks four numbered blocks. Block 1, Run header, lists work order ID and "
    "attempt number, issuing authority grant ID badged ID only, UTC start and end "
    "timestamps, and two separate side-by-side boxes: Requested provider marked "
    "with an open circle and dashed border for caller-supplied input, beside "
    "Observed provider marked with a solid diamond, left bar, and solid accent "
    "border storing unknown if unobserved. Block 2, World and budget record, lists "
    "the context manifest SHA-256 digest, baseline commit and visible-test list, "
    "and a window-cut log with dropped items and turn index. Block 3, Action and "
    "hook timeline, contains four rows: tool call with ordered name, scoped target, "
    "and exit status; hook verdict with deterministic allow or refuse and rule ID; "
    "failure tail with last failing command and bounded output tail; and uncertain "
    "effects with receipt IDs marked pending or reconciled. Block 4, Dual stop "
    "record, stands out inside a double border with a solid accent left rail and "
    "inverted accent header tagged separate slots; it places two side-by-side boxes "
    "for Worker stop, marked with an open circle and dashed border holding the "
    "declared stop or helper exit code, beside Independent check, marked with a "
    "solid diamond, left bar, and solid accent border holding the command, revision, "
    "and exit verdict, above a row for a handoff note link when not accepted. Three "
    "horizontal arrows cross the center gutter without crossing each other from "
    "Blocks 1 and 3 to a narrower right sidebar shaded light gray, framed with a "
    "dashed border, and topped by a diagonally hatched header carrying an opaque "
    "white label box reading Redacted at write time. From top to bottom, three "
    "cards with diagonally hatched left rails map payload classes to bordered marker "
    "pills: aligned with the grant row in Block 1, One-time per-run grants become "
    "grant ID only (revoked); opposite Block 2 a muted note explains that Block 2 "
    "keeps digests, commit IDs, lists, and cut indices with no raw payloads; aligned "
    "with the tool call row in Block 3, Secrets and API tokens from auth headers and "
    "tool inputs become REDACTED:secret; and aligned with the failure tail row in "
    "Block 3, Untrusted text bodies become REDACTED:text plus bytes plus hash. A "
    "note beneath the sidebar titled Sequence preserved states that replacement "
    "markers record event sequence without exposing payloads, scrubbed before logs "
    "are written or replicated. A bottom legend defines the open circle with dashed "
    "outline as caller or worker input, the solid diamond as observed or independent "
    "record, and the diagonally hatched square as redacted at write time."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden characters"

SPEC = """# Figure 9-5: {title}

- **Figure ID:** fig-09-5
- **Title:** {title}
- **Kind:** diagram, structured record anatomy diagram (docs/04-format.md, Figures)
- **Section:** 9.10.2 (What to Record and What to Redact, `s10-observing-one-agent.md`)
- **Purpose:** Give engineers a single-page structural layout of what an auditable single-worker execution trace keeps beside the three payload classes redacted as events are written.
- **Data:** none; generic data-free structural record schema with symbolic placeholder tokens only (zero host names, filesystem paths, credentials, account handles, vendor or model names, or measured counts). Matches `records/ch09.plan-agy.md` Section 4.1 (`fig-09-5`) and aligns the separate requested-vs.-observed provider identity slot with the `s10-observing-one-agent.md` contract (`R-AD-22`).
- **Elements:** Opaque white backdrop at full 5.10 in (367.2 pt) printed text width and 498.0 pt height, holding a bold horizontal title and one-line subtitle above two aligned vertical columns separated by a 22.0 pt gutter, with a compact single-row legend at bottom. The wider left column (3.0 to 215.0 pt; header bar filled solid ink `#1A1A1A` with bold inverted white label `Kept in the shareable trace` and white black-bordered pill `append-only`; framed by a 1.20 pt solid ink border) stacks four numbered horizontal blocks. Block 1 (`1. Run header`, light tint `#F1F1EE` title strip) lists `Work order ID and attempt number`, `Issuing authority grant ID` (with dashed inline pill `ID only`), `UTC start and end timestamps`, and two separate side-by-side 95.5 pt sub-boxes: `Requested provider` (`caller-supplied name`, dashed gray border, open-circle marker) beside `Observed provider` (`unknown if unobserved`, 1.20 pt solid accent `#16697A` border, left accent bar, solid-diamond marker outlined in ink). Block 2 (`2. World and budget record`) lists `Context manifest SHA-256 digest`, `Baseline commit and visible-test list`, and `Window-cut log (dropped items and turn index)`. Block 3 (`3. Action and hook timeline`) stacks four two-line rows: `Tool call` (ordered name, scoped target, and exit status), `Hook verdict` (deterministic allow or refuse, with rule ID), `Failure tail` (last failing command and bounded output tail), and `Uncertain effects` (receipt IDs marked pending or reconciled). Block 4 (`4. Dual stop record`) is visually elevated as the focal block via a double border (1.45 pt solid ink exterior, 2.8 pt channel, 1.05 pt solid accent interior), a 4.5 pt solid accent left rail, and an inverted solid accent header strip holding a white square badge `4`, bold white heading, and white black-bordered tag `separate slots`; inside sit two separate side-by-side 92.5 pt cards, `Worker stop` (`Declared stop or helper exit code`, dashed gray border, open-circle marker) beside `Independent check` (`Command, revision, and exit verdict`, 1.25 pt solid accent border, left accent bar, solid-diamond marker outlined in ink), above a full-width row `Handoff note link (when not accepted)`. Three pure horizontal arrows (0.95 pt solid ink, 14.6 pt visible bare shafts, stopping 0.7 pt clear of both column borders, zero crossings) cross the 22.0 pt gutter directly from Row 1b, Row 3a, and Row 3c to the right sidebar (237.0 to 364.2 pt). The sidebar carries a 1.05 pt dashed ink border, light tint `#F1F1EE` fill, and a diagonally hatched header band (step 5.0 pt, stroke 0.80 pt) knocked out by an opaque white black-bordered pill reading `Redacted at write time`, followed by the italic lead `Swapped as events are logged:`. Three white black-bordered redaction cards with 4.5 pt diagonally hatched left rails (step 5.0 pt, stroke 0.80 pt) align vertically with their source rows: (1) `One-time per-run grants` (`Block 1`) mapped to `grant ID only (revoked)`; (2) `Secrets and API tokens` (`Blocks 1 and 3: auth and args`) mapped to `REDACTED:secret`; and (3) `Untrusted text bodies` (`Block 3: external reads and tails`) mapped to `REDACTED:text` / `+ bytes + hash`. Opposite Block 2, a quiet unboxed note states `Block 2: no raw payloads` (`Digests, commit IDs, test lists, and cut indices only.`). Directly beneath the dashed sidebar, aligned with the bottom of Block 4 between solid gray rules, a callout titled `Sequence preserved` reads `Replacement markers record event sequence without exposing payloads. Scrubbed before logs are written or replicated.` A single-row bottom legend pairs a dashed open-circle swatch (`Caller or worker input`), a solid accent diamond swatch (`Observed or independent record`), and a diagonally hatched swatch (`Redacted at write time`).
- **The one thing to see:** Worker stop and independent check occupy separate slots, requested and observed provider identities stay separate, and sensitive payloads are swapped for markers at write time without erasing sequence.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch09_trace_anatomy.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.80,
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
        if abs(x2 - x1) >= 0.9 and abs(y2 - y1) >= 0.9:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a crisp filled polygon arrowhead (zero marker-scaling ambiguity)."""
    d = " ".join(f"{'M' if i == 0 else 'L'}{px:.2f},{py:.2f}" for i, (px, py) in enumerate(pts)) + " Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def h_arrow_right(
    x1: float,
    x2: float,
    y: float,
    stroke: str = INK,
    sw: float = 0.95,
    head_len: float = 6.0,
    head_w: float = 5.0,
) -> list[str]:
    """Draw a horizontal right-pointing arrow from x1 to tip x2 with >= 12 pt bare shaft."""
    base_x = x2 - head_len
    bare = base_x - x1
    assert bare >= 12.0, f"horizontal arrow bare shaft too short: {bare:.2f} pt"
    hw = head_w / 2.0
    return [
        line(x1, y, base_x + 0.7, y, stroke=stroke, sw=sw),
        filled_triangle([(base_x, y - hw), (base_x, y + hw), (x2, y)], stroke),
    ]


def marker_claim(cx: float, cy: float, r: float = 2.75) -> str:
    """Open white circle marking caller-supplied or worker-declared values."""
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{PAPER}" stroke="{GRAY_DARK}" stroke-width="0.95"/>'
    )


def marker_verified(cx: float, cy: float, r: float = 3.15) -> str:
    """Solid accent diamond framed in ink marking observed or independent records."""
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return f'<path d="{d}" fill="{ACCENT}" stroke="{INK}" stroke-width="0.90"/>'


def bullet_dot(cx: float, cy: float, r: float = 1.45, fill: str = INK) -> str:
    """Small unstroked circular list bullet."""
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'


def block_header(
    x: float,
    y: float,
    w: float,
    h: float,
    num: str,
    label: str,
    fill: str = TINT,
    text_fill: str = INK,
    badge_fill: str = INK,
    badge_text: str = PAPER,
    badge_stroke: str = "none",
    badge_sw: float = 0.0,
) -> list[str]:
    """Draw a numbered section header bar inside the left trace column."""
    out = [rect(x, y, w, h, fill=fill, stroke="none", sw=0)]
    bs = 11.2
    bx = x + 6.5
    by = y + (h - bs) / 2.0
    out.append(rect(bx, by, bs, bs, fill=badge_fill, stroke=badge_stroke, sw=badge_sw, rx=1.2))
    out.append(text(bx + bs / 2.0, by + 8.35, num, size=8.0, weight="bold", fill=badge_text, anchor="middle"))
    out.append(text(bx + bs + 5.2, y + h * 0.675, label, size=8.5, weight="bold", fill=text_fill, anchor="start"))
    return out


def redaction_card(
    x: float,
    y: float,
    w: float,
    h: float,
    origin: str,
    cls_name: str,
    marker_lines: list[str],
) -> list[str]:
    """Draw a write-time redaction card with hatched left rail and bordered marker pill."""
    rail_w = 4.6
    pad_l = 5.4
    pad_r = 5.0
    tx = x + rail_w + pad_l
    inner_w = w - rail_w - pad_l - pad_r
    out: list[str] = []

    # Card surface and diagonally hatched left rail
    out.append(rect(x, y, w, h, fill=PAPER, stroke="none", sw=0))
    out.append(rect(x, y, rail_w, h, fill=TINT, stroke="none", sw=0))
    out.extend(clip_diag_hatch(x, y, rail_w, h, step=5.0, stroke=INK, sw=0.80))
    out.append(line(x + rail_w, y, x + rail_w, y + h, stroke=INK, sw=0.80))

    # Origin line and payload class title
    out.append(text(tx, y + 11.2, origin, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    out.append(text(tx, y + 22.4, cls_name, size=8.0, weight="bold", fill=INK, anchor="start"))

    # Bordered replacement marker pill
    pill_h = 15.2 if len(marker_lines) == 1 else 24.4
    pill_y = y + 28.0
    out.append(rect(tx, pill_y, inner_w, pill_h, fill=TINT, stroke=INK, sw=0.85, rx=1.8))
    pill_cx = tx + inner_w / 2.0
    if len(marker_lines) == 1:
        out.append(text(pill_cx, pill_y + 10.25, marker_lines[0], size=8.0, fill=INK, anchor="middle"))
    else:
        out.append(text(pill_cx, pill_y + 9.9, marker_lines[0], size=8.0, fill=INK, anchor="middle"))
        out.append(text(pill_cx, pill_y + 19.6, marker_lines[1], size=8.0, fill=INK, anchor="middle"))

    # Crisp outer card border drawn last for razor-sharp corners
    out.append(rect(x, y, w, h, fill="none", stroke=INK, sw=0.85))
    return out


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 498.0  # <= 545.0 pt ceiling, leaving generous room for caption on 7 x 10 in page

    # Symmetric outer frame geometry
    lx = 3.0
    lw = 212.0
    lr = lx + lw  # 215.0 pt

    gutter = 22.0
    rx = lr + gutter  # 237.0 pt
    rr = W - 3.0      # 364.2 pt
    rw = rr - rx      # 127.2 pt
    rcx = rx + rw / 2.0

    # Left column interior text anchors
    pad_x = 7.0
    bx_dot = lx + 9.8
    tx = lx + 15.0

    # Vertical column header band
    y_hdr = 31.5
    h_hdr = 22.0
    y_b1 = y_hdr + h_hdr  # 53.5 pt

    # Block 1: Run header
    h_bh = 16.8
    y_1a = y_b1 + h_bh   # 70.3
    y_1b = y_1a + 18.0   # 88.3
    y_1c = y_1b + 20.5   # 108.8  (mid = 98.55 -> Arrow 1)
    y_1d = y_1c + 18.0   # 126.8
    y_b2 = y_1d + 44.2   # 171.0

    # Block 2: World and budget record
    y_2a = y_b2 + h_bh   # 187.8
    y_2b = y_2a + 18.0   # 205.8
    y_2c = y_2b + 18.0   # 223.8
    y_b3 = y_2c + 18.2   # 242.0

    # Block 3: Action and hook timeline
    y_3a = y_b3 + h_bh   # 258.8
    y_3b = y_3a + 30.2   # 289.0  (mid = 273.9 -> Arrow 2)
    y_3c = y_3b + 30.0   # 319.0
    y_3d = y_3c + 31.5   # 350.5  (mid = 334.75 -> Arrow 3)
    y_b3_bot = y_3d + 29.0  # 379.5

    # Block 4: Dual stop record (double-bordered focal section flush under Block 3)
    y_b4 = y_b3_bot      # 379.5
    dbl = 2.8
    y_b4_in = y_b4 + dbl  # 382.3
    h_b4_hdr = 18.2
    y_b4_slots_top = y_b4_in + h_b4_hdr + 6.0  # 406.5
    h_slot = 40.5
    y_b4_slots_bot = y_b4_slots_top + h_slot   # 447.0
    y_b4_hand = y_b4_slots_bot + 5.8           # 452.8
    y_b4_in_bot = y_b4_hand + 17.4             # 470.2
    y_bot = y_b4_in_bot + dbl                  # 473.0

    body: list[str] = []

    # Clean opaque paper backdrop (no stroke)
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Figure title and subtitle (zero em dashes, zero ledger IDs) ────────────
    body.append(text(lx, 13.8, "Anatomy of one execution trace", size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            lx,
            24.2,
            "Structural record schema: kept trace fields beside payload classes redacted at write time.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ══════════════════════════════════════════════════════════════════════════
    # LEFT COLUMN: KEPT IN THE SHAREABLE TRACE
    # ══════════════════════════════════════════════════════════════════════════
    body.append(rect(lx, y_hdr, lw, y_b3_bot - y_hdr, fill=PAPER, stroke="none", sw=0))

    # Header bar: solid dark ink polarity with inverted bold white text + pill
    body.append(rect(lx, y_hdr, lw, h_hdr, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            lx + 7.5,
            y_hdr + 14.2,
            "Kept in the shareable trace",
            size=8.7,
            weight="bold",
            fill=PAPER,
            anchor="start",
        )
    )
    ao_w = 50.0
    ao_h = 13.4
    ao_x = lr - 6.0 - ao_w
    ao_y = y_hdr + (h_hdr - ao_h) / 2.0
    body.append(rect(ao_x, ao_y, ao_w, ao_h, fill=PAPER, stroke=INK, sw=0.80, rx=1.6))
    body.append(text(ao_x + ao_w / 2.0, ao_y + 9.0, "append-only", size=8.0, fill=INK, anchor="middle"))

    # ── Block 1: Run header ────────────────────────────────────────────────────
    body.extend(block_header(lx, y_b1, lw, h_bh, "1", "Run header"))
    body.append(line(lx, y_1a, lr, y_1a, stroke=GRAY_DARK, sw=0.80))

    # Row 1a
    body.append(bullet_dot(bx_dot, y_1a + 9.0))
    body.append(text(tx, y_1a + 11.7, "Work order ID and attempt number", size=8.0, fill=INK, anchor="start"))
    body.append(line(lx + pad_x, y_1b, lr - pad_x, y_1b, stroke=GRAY_LIGHT, sw=0.80))

    # Row 1b (maps right to One-time per-run grants)
    y_arr1 = (y_1b + y_1c) / 2.0
    body.append(bullet_dot(bx_dot, y_arr1))
    body.append(text(tx, y_arr1 + 2.75, "Issuing authority grant ID", size=8.0, fill=INK, anchor="start"))
    id_w = 34.0
    id_h = 12.8
    id_x = lr - pad_x - id_w
    id_y = y_arr1 - id_h / 2.0
    body.append(rect(id_x, id_y, id_w, id_h, fill=TINT, stroke=GRAY_DARK, sw=0.80, rx=1.5, dash="2.4,1.6"))
    body.append(text(id_x + id_w / 2.0, id_y + 8.75, "ID only", size=8.0, fill=INK, anchor="middle"))
    body.append(line(lx + pad_x, y_1c, lr - pad_x, y_1c, stroke=GRAY_LIGHT, sw=0.80))

    # Row 1c
    body.append(bullet_dot(bx_dot, y_1c + 9.0))
    body.append(text(tx, y_1c + 11.7, "UTC start and end timestamps", size=8.0, fill=INK, anchor="start"))
    body.append(line(lx + pad_x, y_1d, lr - pad_x, y_1d, stroke=GRAY_LIGHT, sw=0.80))

    # Row 1d: Separate side-by-side provider identity slots
    prov_gap = 7.0
    prov_w = (lw - 2.0 * pad_x - prov_gap) / 2.0  # 95.5 pt each
    prov_h = 32.8
    prov_y = y_1d + (y_b2 - y_1d - prov_h) / 2.0
    px_req = lx + pad_x
    px_obs = px_req + prov_w + prov_gap

    # Requested provider (caller input: dashed border, open circle)
    body.append(rect(px_req, prov_y, prov_w, prov_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=0, dash="3.2,2.0"))
    body.append(marker_claim(px_req + 7.2, prov_y + 10.6, r=2.65))
    body.append(text(px_req + 13.0, prov_y + 13.3, "Requested provider", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(px_req + 6.8, prov_y + 25.0, "caller-supplied name", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Observed provider (independent telemetry: accent bar, solid border, diamond)
    obs_bar = 2.8
    body.append(rect(px_obs, prov_y, prov_w, prov_h, fill=PAPER, stroke="none", sw=0, rx=0))
    body.append(rect(px_obs, prov_y, obs_bar, prov_h, fill=ACCENT, stroke="none", sw=0, rx=0))
    body.append(rect(px_obs, prov_y, prov_w, prov_h, fill="none", stroke=ACCENT, sw=1.20, rx=0))
    body.append(marker_verified(px_obs + 8.8, prov_y + 10.6, r=3.0))
    body.append(text(px_obs + 14.6, prov_y + 13.3, "Observed provider", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(px_obs + 6.8, prov_y + 25.0, "unknown if unobserved", size=8.0, fill=INK, anchor="start"))

    body.append(line(lx, y_b2, lr, y_b2, stroke=INK, sw=1.00))

    # ── Block 2: World and budget record ───────────────────────────────────────
    body.extend(block_header(lx, y_b2, lw, h_bh, "2", "World and budget record"))
    body.append(line(lx, y_2a, lr, y_2a, stroke=GRAY_DARK, sw=0.80))

    b2_rows = [
        (y_2a, y_2b, "Context manifest SHA-256 digest"),
        (y_2b, y_2c, "Baseline commit and visible-test list"),
        (y_2c, y_b3, "Window-cut log (dropped items and turn index)"),
    ]
    for idx, (rt, rb, label) in enumerate(b2_rows):
        ym = (rt + rb) / 2.0
        body.append(bullet_dot(bx_dot, ym))
        body.append(text(tx, ym + 2.75, label, size=8.0, fill=INK, anchor="start"))
        if idx < len(b2_rows) - 1:
            body.append(line(lx + pad_x, rb, lr - pad_x, rb, stroke=GRAY_LIGHT, sw=0.80))

    body.append(line(lx, y_b3, lr, y_b3, stroke=INK, sw=1.00))

    # ── Block 3: Action and hook timeline ──────────────────────────────────────
    body.extend(block_header(lx, y_b3, lw, h_bh, "3", "Action and hook timeline"))
    body.append(line(lx, y_3a, lr, y_3a, stroke=GRAY_DARK, sw=0.80))

    b3_rows = [
        (y_3a, y_3b, "Tool call:", "ordered name, scoped target,", "and exit status"),
        (y_3b, y_3c, "Hook verdict:", "deterministic allow or", "refuse, with rule ID"),
        (y_3c, y_3d, "Failure tail:", "last failing command and", "bounded output tail"),
        (y_3d, y_b3_bot, "Uncertain effects:", "receipt IDs marked", "pending or reconciled"),
    ]
    for idx, (rt, rb, lead, rest1, line2) in enumerate(b3_rows):
        y_l1 = rt + 11.7 + (0.6 if (rb - rt) > 30.5 else 0.0)
        y_l2 = y_l1 + 10.6
        body.append(bullet_dot(bx_dot, y_l1 - 2.6))
        body.append(
            f'<text x="{tx:.2f}" y="{y_l1:.2f}" font-family="Linux Biolinum O" font-size="8.0" '
            f'font-weight="normal" font-style="normal" fill="{INK}" text-anchor="start">'
            f'<tspan font-weight="bold">{lead}</tspan> {rest1}</text>'
        )
        body.append(text(tx, y_l2, line2, size=8.0, fill=INK, anchor="start"))
        if idx < len(b3_rows) - 1:
            body.append(line(lx + pad_x, rb, lr - pad_x, rb, stroke=GRAY_LIGHT, sw=0.80))

    # Outer solid frame around header + Blocks 1 through 3
    body.append(rect(lx, y_hdr, lw, y_b3_bot - y_hdr, fill="none", stroke=INK, sw=1.20))

    # ── Block 4: Dual stop record (double-bordered accent-railed focal frame) ──
    b4_in_x = lx + dbl
    b4_in_w = lw - 2.0 * dbl
    b4_in_h = y_b4_in_bot - y_b4_in
    b4_rail = 4.4

    # White backing inside double channel and interior
    body.append(rect(lx, y_b4, lw, y_bot - y_b4, fill=PAPER, stroke="none", sw=0))
    # Solid accent left rail beneath inverted header bar
    body.append(rect(b4_in_x, y_b4_in, b4_rail, b4_in_h, fill=ACCENT, stroke="none", sw=0))
    # Inverted accent header bar (contrast ratio > 6:1 in color and grayscale)
    body.extend(
        block_header(
            b4_in_x,
            y_b4_in,
            b4_in_w,
            h_b4_hdr,
            "4",
            "Dual stop record",
            fill=ACCENT,
            text_fill=PAPER,
            badge_fill=PAPER,
            badge_text=INK,
            badge_stroke=INK,
            badge_sw=0.80,
        )
    )
    ss_w = 54.0
    ss_h = 12.6
    ss_x = b4_in_x + b4_in_w - 5.2 - ss_w
    ss_y = y_b4_in + (h_b4_hdr - ss_h) / 2.0
    body.append(rect(ss_x, ss_y, ss_w, ss_h, fill=PAPER, stroke=INK, sw=0.80, rx=1.5))
    body.append(text(ss_x + ss_w / 2.0, ss_y + 8.65, "separate slots", size=8.0, fill=INK, anchor="middle"))
    body.append(line(b4_in_x, y_b4_in + h_b4_hdr, b4_in_x + b4_in_w, y_b4_in + h_b4_hdr, stroke=INK, sw=0.90))

    # Side-by-side separate stop slots inside Block 4
    s_pad_l = 5.4
    s_pad_r = 5.2
    s_gap = 5.8
    s_x_left = b4_in_x + b4_rail + s_pad_l
    s_avail = (b4_in_x + b4_in_w - s_pad_r) - s_x_left  # 191.4 pt
    s_w = (s_avail - s_gap) / 2.0  # 92.8 pt each
    s_x_right = s_x_left + s_w + s_gap

    # Slot A: Worker stop (declared claim: dashed border, open circle)
    body.append(rect(s_x_left, y_b4_slots_top, s_w, h_slot, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=0, dash="3.2,2.0"))
    body.append(marker_claim(s_x_left + 7.2, y_b4_slots_top + 10.6, r=2.65))
    body.append(text(s_x_left + 13.0, y_b4_slots_top + 13.2, "Worker stop", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(s_x_left + 6.6, y_b4_slots_top + 24.4, "Declared stop or", size=8.0, fill=INK, anchor="start"))
    body.append(text(s_x_left + 6.6, y_b4_slots_top + 34.4, "helper exit code", size=8.0, fill=INK, anchor="start"))

    # Slot B: Independent check (authoritative check: accent bar, solid border, diamond)
    chk_bar = 2.8
    body.append(rect(s_x_right, y_b4_slots_top, s_w, h_slot, fill=PAPER, stroke="none", sw=0, rx=0))
    body.append(rect(s_x_right, y_b4_slots_top, chk_bar, h_slot, fill=ACCENT, stroke="none", sw=0, rx=0))
    body.append(rect(s_x_right, y_b4_slots_top, s_w, h_slot, fill="none", stroke=ACCENT, sw=1.25, rx=0))
    body.append(marker_verified(s_x_right + 8.6, y_b4_slots_top + 10.6, r=3.0))
    body.append(text(s_x_right + 14.3, y_b4_slots_top + 13.2, "Independent check", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(s_x_right + 6.6, y_b4_slots_top + 24.4, "Command, revision,", size=8.0, fill=INK, anchor="start"))
    body.append(text(s_x_right + 6.6, y_b4_slots_top + 34.4, "and exit verdict", size=8.0, fill=INK, anchor="start"))

    # Handoff note link row at bottom of Block 4
    body.append(line(s_x_left, y_b4_hand, s_x_right + s_w, y_b4_hand, stroke=GRAY_LIGHT, sw=0.80))
    y_hm = (y_b4_hand + y_b4_in_bot) / 2.0
    body.append(bullet_dot(s_x_left + 2.8, y_hm))
    body.append(text(s_x_left + 8.0, y_hm + 2.75, "Handoff note link (when not accepted)", size=8.0, fill=INK, anchor="start"))

    # Inner accent border + outer bold ink border forming crisp double frame
    body.append(rect(b4_in_x, y_b4_in, b4_in_w, b4_in_h, fill="none", stroke=ACCENT, sw=1.05))
    body.append(rect(lx, y_b4, lw, y_bot - y_b4, fill="none", stroke=INK, sw=1.45))

    # ══════════════════════════════════════════════════════════════════════════
    # RIGHT SIDEBAR: REDACTED AT WRITE TIME
    # ══════════════════════════════════════════════════════════════════════════
    sb_h = y_b3_bot - y_hdr
    body.append(rect(rx, y_hdr, rw, sb_h, fill=TINT, stroke="none", sw=0))

    # Diagonally hatched header band knocked out with crisp opaque white label pill
    body.extend(clip_diag_hatch(rx, y_hdr, rw, h_hdr, step=5.0, stroke=GRAY_DARK, sw=0.80))
    rh_w = 103.0
    rh_h = 14.8
    rh_x = rcx - rh_w / 2.0
    rh_y = y_hdr + (h_hdr - rh_h) / 2.0
    body.append(rect(rh_x, rh_y, rh_w, rh_h, fill=PAPER, stroke=INK, sw=0.85, rx=1.4))
    body.append(text(rcx, rh_y + 10.1, "Redacted at write time", size=8.5, weight="bold", fill=INK, anchor="middle"))
    body.append(line(rx, y_b1, rr, y_b1, stroke=INK, sw=0.90, dash="4.2,2.6"))

    # Sub-header cue directly beneath hatched band
    body.append(text(rcx, y_b1 + 11.8, "Swapped as events are logged:", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Three aligned redaction cards (zero crossing arrows from Blocks 1 and 3)
    cpad = 5.2
    cx = rx + cpad
    cw = rw - 2.0 * cpad  # 116.8 pt

    # Card 1: One-time per-run grants (centered precisely on Row 1b, y_arr1 = 98.55)
    c1_h = 49.4
    c1_y = y_arr1 - c1_h / 2.0  # 73.85..123.25
    body.extend(
        redaction_card(
            cx,
            c1_y,
            cw,
            c1_h,
            "From Block 1",
            "One-time per-run grants",
            ["grant ID only (revoked)"],
        )
    )

    # Subtle alignment cue centered beside Block 2 (explains why no arrow leaves Block 2)
    b2_ny1 = y_b2 + 9.0
    b2_ny2 = y_b3 - 15.0
    body.append(line(rx + 12.0, b2_ny1, rr - 12.0, b2_ny1, stroke=GRAY_LIGHT, sw=0.80))
    body.append(text(rcx, b2_ny1 + 12.2, "Block 2: no raw payloads", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(rcx, b2_ny1 + 23.4, "Digests, commit IDs, test", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(rcx, b2_ny1 + 33.4, "lists, and cut indices only.", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(line(rx + 12.0, b2_ny2, rr - 12.0, b2_ny2, stroke=GRAY_LIGHT, sw=0.80))

    # Card 2: Secrets and API tokens (centered precisely on Row 3a, y_arr2 = 273.9)
    y_arr2 = (y_3a + y_3b) / 2.0
    c2_h = 49.4
    c2_y = y_arr2 - c2_h / 2.0  # 249.2..298.6
    body.extend(
        redaction_card(
            cx,
            c2_y,
            cw,
            c2_h,
            "Blocks 1 and 3: auth, args",
            "Secrets and API tokens",
            ["REDACTED:secret"],
        )
    )

    # Card 3: Untrusted text bodies (aligned with Row 3c, y_arr3 = 337.2)
    c3_h = 58.8
    c3_y = 307.8  # 307.8..366.6 (9.2 pt clear below Card 2, 12.9 pt above sidebar bottom)
    y_arr3 = c3_y + c3_h / 2.0  # 337.2 (squarely inside Row 3c: 319.0..350.5)
    body.extend(
        redaction_card(
            cx,
            c3_y,
            cw,
            c3_h,
            "Block 3: reads and tails",
            "Untrusted text bodies",
            ["REDACTED:text", "+ bytes + hash"],
        )
    )

    # Outer dashed frame on the redaction sidebar
    body.append(rect(rx, y_hdr, rw, sb_h, fill="none", stroke=INK, sw=1.05, dash="4.2,2.6"))

    # Descriptive note beneath right sidebar (flush with bottom of Block 4)
    note_top = y_b4 + 4.5
    body.append(line(rx, note_top, rr, note_top, stroke=GRAY_DARK, sw=0.95))
    body.append(text(rx + 2.0, note_top + 14.2, "Sequence preserved", size=8.2, weight="bold", fill=INK, anchor="start"))
    note_lines = [
        ("Replacement markers record", 27.0),
        ("event sequence without", 37.2),
        ("exposing payloads.", 47.4),
        ("Scrubbed before logs are", 61.6),
        ("written or replicated.", 71.8),
    ]
    for s_line, dy in note_lines:
        body.append(text(rx + 2.0, note_top + dy, s_line, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(rx, y_bot, rr, y_bot, stroke=GRAY_DARK, sw=0.95))

    # ══════════════════════════════════════════════════════════════════════════
    # CENTER GUTTER: PURE HORIZONTAL REDACTION ARROWS (0.7 pt clear of edges)
    # ══════════════════════════════════════════════════════════════════════════
    ax1 = lr + 0.7  # 215.7 pt
    ax2 = rx - 0.7  # 236.3 pt (length 20.6 pt; bare shaft 14.6 pt >= 12.0 pt)
    for ay in (y_arr1, y_arr2, y_arr3):
        body.extend(h_arrow_right(ax1, ax2, ay, stroke=INK, sw=0.95, head_len=6.0, head_w=5.0))

    # ══════════════════════════════════════════════════════════════════════════
    # COMPACT BOTTOM LEGEND (monochrome-safe visual encoding key)
    # ══════════════════════════════════════════════════════════════════════════
    leg_cy = y_bot + 14.8
    leg_bl = leg_cy + 2.75
    sw_s = 9.4

    # Item 1: Dashed box + open circle -> Caller or worker input
    l1_x = 12.5
    body.append(rect(l1_x, leg_cy - sw_s / 2.0, sw_s, sw_s, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=0, dash="2.4,1.5"))
    body.append(marker_claim(l1_x + sw_s / 2.0, leg_cy, r=2.25))
    body.append(text(l1_x + sw_s + 4.8, leg_bl, "Caller or worker input", size=8.0, fill=INK, anchor="start"))

    # Item 2: Solid accent diamond framed in ink -> Observed or independent record
    l2_x = 125.0
    body.append(marker_verified(l2_x + 4.0, leg_cy, r=3.75))
    body.append(text(l2_x + 12.0, leg_bl, "Observed or independent record", size=8.0, fill=INK, anchor="start"))

    # Item 3: Hatched swatch -> Redacted at write time
    l3_x = 269.5
    l3_y = leg_cy - sw_s / 2.0
    body.append(rect(l3_x, l3_y, sw_s, sw_s, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(l3_x, l3_y, sw_s, sw_s, step=5.0, stroke=INK, sw=0.80))
    body.append(rect(l3_x, l3_y, sw_s, sw_s, fill="none", stroke=INK, sw=0.85))
    body.append(text(l3_x + sw_s + 4.8, leg_bl, "Redacted at write time", size=8.0, fill=INK, anchor="start"))

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Em dash found inside SVG source"
    return out


def main() -> int:
    dest = FIGURES / "ch09" / "fig-09-5-trace-anatomy"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch09_trace_anatomy: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
