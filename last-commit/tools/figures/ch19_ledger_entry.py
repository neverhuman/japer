#!/usr/bin/env python3
"""Draw Figure 19-4: One annotated accountability ledger entry.

Illustrative annotated record card for Chapter 19 (Section 19.8.1, cross-referenced
in Sections 19.8.2, 19.8.3, and 19.13.2): pure-vector, Amazon KDP monochrome-safe
structured schema diagram built on tools/figures/theme.py. Constructed illustrative
example only: all identifiers, timestamps, truncated SHA-256 prefixes, model-tier
labels, role strings, and key labels are synthetic; zero filesystem paths, zero raw
account handles, zero secrets, zero vendor or model names, and zero fleet counts
appear in the figure.

Layout at the 5.10 in (367.2 pt) printed text block (height 446.0 pt):
  - Title header ("One annotated accountability ledger entry"), bordered right-hand
    "Illustrative schema" badge, single-line italic subtitle, and solid ink divider.
  - Left column (x = 2.5 to 214.5 pt, w = 212.0 pt): solid ink-framed record card
    (y = 56.0 to 400.0 pt) with inverted accent title bar ("Ledger entry
    (illustrative schema)" plus vector seal emblem), tinted column header band
    ("# | Field key | Synthetic value"), B&W-redundant left vertical group rails,
    centered row numbers 1 to 10, and aligned key/value rows organized into five
    groups separated by heavy horizontal rules:
      A. Rows 1-2  (Stage and timeline join): entry_id, timestamp_utc,
         release_digest, revision.
      B. Rows 3-5  (Identity pair): actor_id, session_id, requested_model,
         served_model (noting "or: unknown").
      C. Rows 6-7  (Bounded grant): grant_id, scope (read:queue, append:ledger),
         grant_expires_utc.
      D. Row 8     (Privacy boundary, focal double-bordered cell): analytically
         clipped 45-degree diagonal hatching around an opaque white inset plate
         holding input_ref and sha256:3a7d... (raw text omitted).
      E. Rows 9-10 (Owner and signature, trust anchor): outcome (bordered block-icon
         status pill reading denied_action), receipt_ref, accountable_owner, and
         sig paired with a closed padlock glyph (signed: kms-key-2).
  - Right column (x = 218.0 to 364.7 pt): compact flush-top audit-lens header aligned
    with the card title bar, five right-facing editorial square brackets stopping
    2.8 pt clear of the card's outer border ink, five B&W-distinct lettered square
    badges (A through E), and horizontal sentence-case audit annotations.
  - Bottom rule, flush-aligned three-item monochrome-safe visual key, and single-line
    italic synthetic-data footer.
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
H = 446.0  # 6.19 in; fits comfortably on one 7 x 10 in page with caption (<= 545.0 pt)

SLUG = "fig-19-4-accountability-ledger-entry"
TITLE = "One annotated accountability ledger entry"

CAPTION = (
    "Figure 19-4. Illustrative schema of one annotated accountability ledger entry "
    "grouping timeline join, identity pair, bounded grant, omitted raw-input digest, "
    "accountable owner, and signature."
)

ALT = (
    "Annotated record card titled One annotated accountability ledger entry, tagged "
    "Illustrative schema, containing ten numbered key-value rows grouped into five "
    "audit blocks with bracketed explanations on the right. The card opens with a dark "
    "accent header bar reading Ledger entry, illustrative schema, followed by column "
    "headings for row number, field key, and synthetic value, and encodes each group "
    "with a distinct left interior bar pattern and lettered square badge A through E. "
    "Group A, rows 1 and 2, white background with a light gray left bar, lists entry_id "
    "evt-00419, timestamp_utc 2026-09-02T09:41:08Z, release_digest sha256:9f2c..., and "
    "revision rev-418b; bracket A is labeled Stage and timeline join: Binds release "
    "revision to exact runtime timestamp. Group B, rows 3 to 5, light tinted background "
    "with a dark gray left bar, lists actor_id svc-notifier-ro, session_id ses-8821, "
    "requested_model tier-small-a, and served_model observed: tier-small-a with an "
    "italic note or: unknown; bracket B is labeled Identity pair: Dedicated actor and "
    "session, no shared account, requested and served logged separately. Group C, rows "
    "6 and 7, white background with a horizontally ticked left bar, lists grant_id "
    "grt-771, scope read:queue, append:ledger, and grant_expires_utc "
    "2026-09-02T10:15:00Z; bracket C is labeled Bounded grant: Explicit scope and "
    "expiry, pause denied: not in scope. Group D, row 8, framed by double horizontal "
    "black borders and a solid black left bar, places an opaque white inset plate over "
    "a diagonally hatched tinted frame listing input_ref, noted digest only, with value "
    "sha256:3a7d... and italic raw text omitted; bracket D with an inverted black badge "
    "is labeled Privacy boundary: Digest only, avoids copying untrusted PII or raw "
    "text. Group E, rows 9 and 10, light tinted background with a double-edged solid "
    "accent left bar, lists outcome as a bordered white status pill with a prohibition "
    "icon reading denied_action, receipt_ref rcp-00419, accountable_owner "
    "role:nightly-oncall, and sig signed: kms-key-2 beside a closed padlock icon; "
    "bracket E with a rounded inverted ink-rimmed accent badge is labeled Owner and "
    "signature: Denied call receipt, on-call owner role, and signature verifiable "
    "outside worker. Along the bottom, a three-item legend decodes the hatched tinted "
    "swatch as digest only with raw text omitted, the bordered prohibition chip as "
    "out-of-scope action denied, and the closed padlock icon as signed outside worker. "
    "An italic footer states: "
    "Illustrative field layout with synthetic identifiers; not a live fleet record."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden characters"
assert "\u2014" not in ALT and "\u2014" not in CAPTION, "Em dash found in alt text or caption"

SPEC = """# Figure 19-4: {title}

- **Figure ID:** fig-19-4
- **Title:** {title}
- **Kind:** annotated structured record diagram (illustrative schema; `docs/04-format.md`, Figures)
- **Section:** 19.8 (`19.8.1`; cross-referenced in `19.8.2`, `19.8.3`, and `19.13.2`)
- **Purpose:** Show the exact fields an accountability ledger entry combines across lifecycle receipts, actor and model-pair identity bindings, bounded expiring grants, privacy-preserving payload hashing, and external cryptographic verification.
- **Data:** illustrative (generic anonymized schema grounded in spine Principle 10 and the provenance/verification context of `R-JY-16`, `X-21`, `L-Ch19-5`, and `B-07`; synthetic identifiers only; not a Lab W-17 artifact and not a live fleet or production record).
- **Elements:** Pure-vector annotated record diagram on an opaque white (`#FFFFFF`) backdrop at full printed text width (`367.2` pt / `5.10` in) by `446.0` pt height (`6.19` in, fitting comfortably on one `7 x 10` in page with its caption), rendered strictly in `Linux Biolinum O` (`8.0` pt to `10.8` pt), horizontal sentence-case text only, every non-zero stroke width at least `0.85` pt (clearing KDP's `0.75` pt floor with scaling margin), zero raster `<image>` tags, zero transparency, and zero em dashes:
  - *Header (`y = 0.0` to `36.5` pt):* Bold title `One annotated accountability ledger entry` (`10.8` pt), flush-right bordered pill tag `Illustrative schema` (`#F1F1EE` fill, `0.90` pt `#5E5E5E` border), single-line italic subtitle `Ten numbered rows grouped into five audit checks, using a digest in place of raw input text.` (`8.1` pt `#5E5E5E`), and full-width `1.10` pt solid `#1A1A1A` divider rule.
  - *Left record card (`x = 2.5` to `214.5` pt, width `212.0` pt, `y = 56.0` to `400.0` pt, `1.40` pt solid `#1A1A1A` outer frame):* Inverted `#16697A` title bar (`h = 24.0` pt) holding bold white `Ledger entry (illustrative schema)` and a white-stroked vector seal emblem; tinted column sub-header strip (`h = 17.0` pt) labeled `#`, `Field key`, and `Synthetic value`; a `5.0` pt interior left encoding rail using five monochrome-distinct patterns; a `16.5` pt index gutter numbering rows `1` through `10`; a light-gray (`#C9C9C6`, `0.85` pt) vertical divider between the key column and value column; and ten rows partitioned into five groups by `1.15` pt solid ink dividers (double borders around focal row 8):
    - *Group A (`y = 97.0` to `155.0` pt, white fill, light-gray rail):* Row 1 (`entry_id`: `evt-00419`; `timestamp_utc`: `2026-09-02T09:41:08Z`) and Row 2 (`release_digest`: `sha256:9f2c...`; `revision`: `rev-418b`).
    - *Group B (`y = 155.0` to `235.0` pt, tinted `#F1F1EE` fill, solid dark-gray rail):* Row 3 (`actor_id`: `svc-notifier-ro`; `session_id`: `ses-8821`), Row 4 (`requested_model`: `tier-small-a`), and Row 5 (`served_model`: `observed: tier-small-a`, italic sub-note `(or: unknown)`).
    - *Group C (`y = 235.0` to `286.0` pt, white fill, horizontally ticked rail):* Row 6 (`grant_id`: `grt-771`; `scope`: `read:queue, append:ledger`) and Row 7 (`grant_expires_utc`: `2026-09-02T10:15:00Z`).
    - *Group D (`y = 286.0` to `334.0` pt, focal privacy-boundary Row 8, double horizontal `#1A1A1A` borders top and bottom, solid black rail, white bordered row badge `8`):* `#F1F1EE` cell filled with analytically clipped 45-degree `#5E5E5E` diagonal hatching (`step = 5.2` pt, `sw = 0.85` pt) surrounding an opaque `#FFFFFF` inset plate (`0.90` pt ink border) displaying `input_ref` (italic sub-label `digest only`) paired with bold `sha256:3a7d...` and italic `(raw text omitted)`.
    - *Group E (`y = 334.0` to `400.0` pt, tinted `#F1F1EE` fill, double-edged `#16697A` accent rail separated from the `0.90` pt ink inner rule by a crisp white channel):* Row 9 (`outcome`: bordered `#FFFFFF` status pill with native-vector prohibition circle and bold `denied_action`; `receipt_ref`: `rcp-00419`) and Row 10 (`accountable_owner`: `role:nightly-oncall`; `sig`: `signed: kms-key-2` paired with a closed padlock glyph).
  - *Right annotation column (`x = 218.0` to `364.7` pt):* Eyebrow `Audit annotations` above a flush-top tinted framing card (`y = 56.0` to `80.0` pt, `3.2` pt `#1A1A1A` inner left stripe) labeled `Five checks (A to E)` / `Why each block is bound`, baseline-aligned sub-header `Group and audit role` at `y = 91.2` pt with a `0.85` pt divider rule matching the card sub-header, five right-facing editorial square brackets (`x = 218.0` to `232.0` pt, stopping `2.8` pt clear of the card outer border ink), five B&W-distinct `14.0 x 14.0` pt lettered badges (`A` white dark-gray border, `B` tinted ink border, `C` white dashed ink border, `D` sharp-cornered inverted solid black, `E` rounded inverted solid accent with `1.20` pt ink rim), and horizontal explanations: `Stage and timeline join` (`Binds release revision to exact runtime timestamp.`), `Identity pair` (`Dedicated actor and session; no shared account. Requested and served logged separately.`), `Bounded grant` (`Explicit scope and expiry. Pause denied: not in scope.`), `Privacy boundary` (`Digest only: avoids copying untrusted PII or raw text.`), and `Owner and signature` (`Denied call receipt, on-call owner role, and signature verifiable outside worker.`).
  - *Legend and footer (`y = 411.0` to `446.0` pt):* Full-width `0.85` pt light-gray divider above a flush-aligned three-item monochrome-safe visual key (`Digest only (raw text omitted)` with hatched tinted swatch, `Out-of-scope action denied` with bordered prohibition chip, `Signed outside worker` with closed padlock glyph), followed by the single-line italic footer `Illustrative field layout with synthetic identifiers; not a live fleet record.`
- **The one thing to see:** A third party can audit who acted, under what grant, why a forbidden call failed, and who answered, using a content digest instead of storing raw untrusted customer text.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch19_ledger_entry.py`. Do not redraw or relabel; change the generator.
"""

# Horizontal grid constants (pt)
ML = 2.5
MR = W - 2.5  # 364.7

CARD_X = ML
CARD_W = 212.0
CARD_R = CARD_X + CARD_W  # 214.5
CARD_OUTER_SW = 1.40

RAIL_W = 5.0
RAIL_R = CARD_X + RAIL_W  # 7.5
NUM_W = 16.5
NUM_R = RAIL_R + NUM_W  # 24.0
NUM_CX = RAIL_R + NUM_W * 0.5  # 15.75

X_KEY = 29.5
X_KVDIV = 106.5
X_VAL = 112.5

# Right bracket and annotation geometry (card right ink edge = 214.5 + 0.70 = 215.20)
BRK_TIP = 218.0   # 2.80 pt daylight clear of card outer border ink
BRK_SPINE = 225.0
BRK_END = 232.0   # 2.50 pt daylight clear of badge left border ink
BADGE_X = 235.0
BADGE_SZ = 14.0
ANNO_X = BADGE_X + BADGE_SZ + 4.5  # 253.5 (111.2 pt text column to MR = 364.7)

# Vertical grid constants (pt)
CARD_Y = 56.0
HDR_H = 24.0
SUB_Y = CARD_Y + HDR_H  # 80.0
SUB_H = 17.0
BODY_Y = SUB_Y + SUB_H  # 97.0

# Row boundaries (10 numbered rows in 5 groups)
Y_R1, H_R1 = 97.0, 29.0
Y_R2, H_R2 = 126.0, 29.0   # Group A ends at 155.0
Y_R3, H_R3 = 155.0, 29.0
Y_R4, H_R4 = 184.0, 22.0
Y_R5, H_R5 = 206.0, 29.0   # Group B ends at 235.0
Y_R6, H_R6 = 235.0, 29.0
Y_R7, H_R7 = 264.0, 22.0   # Group C ends at 286.0
Y_R8, H_R8 = 286.0, 48.0   # Group D ends at 334.0 (focal hatched privacy row)
Y_R9, H_R9 = 334.0, 34.0
Y_R10, H_R10 = 368.0, 32.0  # Group E ends at 400.0
CARD_B = Y_R10 + H_R10      # 400.0
CARD_H = CARD_B - CARD_Y    # 344.0


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a stroke-free opaque rectangle (no zero stroke-width attribute emitted)."""
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def fill_circle(cx: float, cy: float, r: float, fill: str) -> str:
    """Emit a stroke-free filled circle."""
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.2,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree vector hatch segments strictly inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.80, "Hatch violates KDP spacing or stroke minimum"
    out: list[str] = []
    inset = sw * 0.45
    ix, iy = x + inset, y + inset
    iw, ih = w - 2.0 * inset, h - 2.0 * inset
    if iw <= 0.8 or ih <= 0.8:
        return out
    c = step * 0.55
    while c < iw + ih:
        x1 = max(0.0, c - ih)
        y1 = c - x1
        x2 = min(iw, c)
        y2 = c - x2
        if ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 >= 1.2:
            out.append(line(ix + x1, iy + y1, ix + x2, iy + y2, stroke=stroke, sw=sw))
        c += step
    return out


def draw_padlock(cx: float, bottom_y: float, body_fill: str = ACCENT, rim: str = INK) -> list[str]:
    """Draw a compact monochrome-safe closed padlock with every stroke >= 0.85 pt."""
    bw, bh = 7.4, 5.4
    bx = cx - bw * 0.5
    by = bottom_y - bh
    sr = 2.2
    shackle = (
        f"M{cx - sr:.2f},{by + 0.3:.2f} "
        f"L{cx - sr:.2f},{by - 1.6:.2f} "
        f"A{sr:.2f},{sr:.2f} 0 0 1 {cx + sr:.2f},{by - 1.6:.2f} "
        f"L{cx + sr:.2f},{by + 0.3:.2f}"
    )
    return [
        path(shackle, stroke=rim, sw=0.95),
        rect(bx, by, bw, bh, fill=body_fill, stroke=rim, sw=0.85, rx=0.8),
        fill_circle(cx, by + bh * 0.50, 1.05, PAPER),
    ]


def draw_block_icon(cx: float, cy: float, r: float = 3.1, color: str = INK) -> list[str]:
    """Draw a crisp prohibition (circle-slash) vector glyph with stroke >= 0.90 pt."""
    d = r * 0.68
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{color}" stroke-width="0.90"/>',
        line(cx - d, cy - d, cx + d, cy + d, stroke=color, sw=0.90),
    ]


def draw_header_seal(cx: float, cy: float) -> list[str]:
    """Draw a quiet white-stroked verified-record shield glyph in the inverted header bar."""
    d = (
        f"M{cx:.2f},{cy - 6.0:.2f} "
        f"L{cx + 5.0:.2f},{cy - 3.9:.2f} "
        f"L{cx + 4.4:.2f},{cy + 1.4:.2f} "
        f"Q{cx + 3.4:.2f},{cy + 4.5:.2f} {cx:.2f},{cy + 6.1:.2f} "
        f"Q{cx - 3.4:.2f},{cy + 4.5:.2f} {cx - 4.4:.2f},{cy + 1.4:.2f} "
        f"L{cx - 5.0:.2f},{cy - 3.9:.2f} Z"
    )
    chk = f"M{cx - 2.3:.2f},{cy + 0.2:.2f} L{cx - 0.5:.2f},{cy + 2.1:.2f} L{cx + 2.6:.2f},{cy - 1.7:.2f}"
    return [
        path(d, stroke=PAPER, sw=0.95, fill="none"),
        path(chk, stroke=PAPER, sw=1.00, fill="none"),
    ]


def right_bracket(y_top: float, y_bot: float, stroke: str = GRAY_DARK, sw: float = 0.95) -> list[str]:
    """Draw a right-facing square grouping bracket from y_top to y_bot with centered stem."""
    y_mid = (y_top + y_bot) * 0.5
    body_d = (
        f"M{BRK_TIP:.2f},{y_top:.2f} "
        f"L{BRK_SPINE:.2f},{y_top:.2f} "
        f"L{BRK_SPINE:.2f},{y_bot:.2f} "
        f"L{BRK_TIP:.2f},{y_bot:.2f}"
    )
    return [
        path(body_d, stroke=stroke, sw=sw),
        line(BRK_SPINE, y_mid, BRK_END, y_mid, stroke=stroke, sw=sw),
    ]


def draw_badge(
    letter: str,
    y_mid: float,
    fill: str,
    stroke: str,
    fg: str,
    sw: float = 0.95,
    dash: str = "",
    rx: float = 1.4,
) -> list[str]:
    """Draw a B&W-distinct letter badge vertically centered at y_mid."""
    by = y_mid - BADGE_SZ * 0.5
    cx = BADGE_X + BADGE_SZ * 0.5
    return [
        rect(BADGE_X, by, BADGE_SZ, BADGE_SZ, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash),
        text(cx, y_mid + 2.8, letter, size=8.3, weight="bold", fill=fg, anchor="middle"),
    ]


def draw_annotation(
    y_mid: float,
    heading: str,
    lines: list[str],
    body_fill: str = GRAY_DARK,
) -> list[str]:
    """Draw a vertically centered bold heading plus concise horizontal description lines."""
    n_body = len(lines)
    lead_after_head = 11.4
    lead_body = 10.6
    cap_h = 5.6
    total_h = cap_h + lead_after_head + max(0, n_body - 1) * lead_body
    y_head = y_mid - total_h * 0.5 + cap_h
    out = [text(ANNO_X, y_head, heading, size=8.3, weight="bold", fill=INK, anchor="start")]
    y_cur = y_head + lead_after_head
    for ln in lines:
        out.append(text(ANNO_X, y_cur, ln, size=8.0, weight="normal", fill=body_fill, anchor="start"))
        y_cur += lead_body
    return out


def row_index(num: int, y_top: float, h: float) -> str:
    """Center a row index integer inside the left index gutter."""
    return text(NUM_CX, y_top + h * 0.5 + 2.7, str(num), size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle")


def kv_pair(y: float, key: str, val: str, key_x: float = X_KEY, val_weight: str = "normal", val_fill: str = INK) -> list[str]:
    """Emit one aligned field key and synthetic value line."""
    return [
        text(key_x, y, key, size=8.0, weight="bold", fill=INK, anchor="start"),
        text(X_VAL, y, val, size=8.0, weight=val_weight, fill=val_fill, anchor="start"),
    ]


def build_svg() -> str:
    """Assemble the complete SVG document string for Figure 19-4."""
    b: list[str] = []

    # 1. Opaque white canvas backdrop (no raster elements, no transparency)
    b.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # 2. Title header block
    b.append(text(ML, 15.0, TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))
    tag_w, tag_h = 80.0, 14.8
    tag_x, tag_y = MR - tag_w, 4.4
    b.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke=GRAY_DARK, sw=0.90, rx=1.8))
    b.append(text(tag_x + tag_w * 0.5, tag_y + 10.1, "Illustrative schema", size=8.0, weight="bold", fill=INK))
    b.append(
        text(
            ML,
            29.0,
            "Ten numbered rows grouped into five audit checks, using a digest in place of raw input text.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    b.append(line(ML, 36.5, MR, 36.5, stroke=INK, sw=1.10))

    # 3. Column eyebrow above card
    b.append(text(CARD_X, 50.2, "Append-oriented record", size=8.2, weight="bold", fill=INK, anchor="start"))
    b.append(text(CARD_R, 50.2, "10 numbered rows", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # 4. Card title bar and column sub-header strip
    b.append(fill_rect(CARD_X, CARD_Y, CARD_W, HDR_H, ACCENT))
    b.append(text(CARD_X + 9.5, CARD_Y + 15.0, "Ledger entry (illustrative schema)", size=8.8, weight="bold", fill=PAPER, anchor="start"))
    b.extend(draw_header_seal(CARD_R - 13.0, CARD_Y + HDR_H * 0.5))
    b.append(line(CARD_X, SUB_Y, CARD_R, SUB_Y, stroke=INK, sw=1.00))

    b.append(fill_rect(CARD_X, SUB_Y, CARD_W, SUB_H, TINT))
    b.append(text(NUM_CX, SUB_Y + 11.2, "#", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    b.append(text(X_KEY, SUB_Y + 11.2, "Field key", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    b.append(text(X_VAL, SUB_Y + 11.2, "Synthetic value", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))

    # 5. Group band fills and B&W-distinct interior left vertical rails
    # Group A (rows 1-2): white body, solid light-gray rail
    b.append(fill_rect(RAIL_R, Y_R1, CARD_R - RAIL_R, H_R1 + H_R2, PAPER))
    b.append(fill_rect(CARD_X, Y_R1, RAIL_W, H_R1 + H_R2, GRAY_LIGHT))

    # Group B (rows 3-5): tinted body, solid dark-gray rail
    b.append(fill_rect(RAIL_R, Y_R3, CARD_R - RAIL_R, H_R3 + H_R4 + H_R5, TINT))
    b.append(fill_rect(CARD_X, Y_R3, RAIL_W, H_R3 + H_R4 + H_R5, GRAY_DARK))

    # Group C (rows 6-7): white body, horizontally bar-ticked rail (evoking bounded expiry)
    c_h = H_R6 + H_R7
    b.append(fill_rect(RAIL_R, Y_R6, CARD_R - RAIL_R, c_h, PAPER))
    b.append(fill_rect(CARD_X, Y_R6, RAIL_W, c_h, PAPER))
    ty = Y_R6 + 4.5
    while ty <= Y_R6 + c_h - 3.5:
        b.append(line(CARD_X, ty, RAIL_R, ty, stroke=INK, sw=1.00))
        ty += 5.0

    # Group D (row 8, focal privacy boundary): solid black rail, hatched tinted cell, opaque white inset plate
    b.append(fill_rect(CARD_X, Y_R8, RAIL_W, H_R8, INK))
    b.append(fill_rect(RAIL_R, Y_R8, NUM_W, H_R8, TINT))
    hatch_y = Y_R8 + 2.6
    hatch_h = H_R8 - 5.2
    b.append(fill_rect(NUM_R, hatch_y, CARD_R - NUM_R, hatch_h, TINT))
    b.extend(clip_diag_hatch(NUM_R, hatch_y, CARD_R - NUM_R, hatch_h, step=5.2, stroke=GRAY_DARK, sw=0.85))

    # Group E (rows 9-10, owner and external signature): double-edged accent rail (B&W-distinct from Group B)
    e_h = H_R9 + H_R10
    b.append(fill_rect(RAIL_R, Y_R9, CARD_R - RAIL_R, e_h, TINT))
    b.append(fill_rect(CARD_X, Y_R9, RAIL_W, e_h, PAPER))
    b.append(fill_rect(CARD_X, Y_R9, 3.2, e_h, ACCENT))

    # 6. Internal vertical rules inside the card (rail divider begins at BODY_Y to keep '#' header unified)
    b.append(line(RAIL_R, BODY_Y, RAIL_R, CARD_B, stroke=INK, sw=0.90))
    b.append(line(NUM_R, SUB_Y, NUM_R, CARD_B, stroke=GRAY_DARK, sw=0.85))
    # Key/value divider pauses outside Row 8's hatched outer rim for crisp framing
    b.append(line(X_KVDIV, SUB_Y, X_KVDIV, Y_R8, stroke=GRAY_LIGHT, sw=0.85))
    b.append(line(X_KVDIV, Y_R9, X_KVDIV, CARD_B, stroke=GRAY_LIGHT, sw=0.85))

    # 7. Intra-group horizontal row rules (all >= 0.85 pt)
    for ry in (Y_R2, Y_R4, Y_R5, Y_R7, Y_R10):
        b.append(line(RAIL_R, ry, CARD_R, ry, stroke=GRAY_LIGHT, sw=0.85))

    # 8. Inter-group horizontal dividers (double border framing focal Row 8)
    b.append(line(CARD_X, BODY_Y, CARD_R, BODY_Y, stroke=INK, sw=1.10))
    b.append(line(CARD_X, Y_R3, CARD_R, Y_R3, stroke=INK, sw=1.15))
    b.append(line(CARD_X, Y_R6, CARD_R, Y_R6, stroke=INK, sw=1.15))

    # Double top border of Row 8 with opaque white channel
    b.append(fill_rect(CARD_X, Y_R8, CARD_W, 2.6, PAPER))
    b.append(line(CARD_X, Y_R8, CARD_R, Y_R8, stroke=INK, sw=1.15))
    b.append(line(CARD_X, Y_R8 + 2.6, CARD_R, Y_R8 + 2.6, stroke=INK, sw=0.85))

    # Double bottom border of Row 8 with opaque white channel
    b.append(fill_rect(CARD_X, Y_R9 - 2.6, CARD_W, 2.6, PAPER))
    b.append(line(CARD_X, Y_R9 - 2.6, CARD_R, Y_R9 - 2.6, stroke=INK, sw=0.85))
    b.append(line(CARD_X, Y_R9, CARD_R, Y_R9, stroke=INK, sw=1.15))

    # 9. Opaque inset white plate inside Row 8 (keeps glyphs crisp over diagonal hatch)
    plate_x = NUM_R + 5.0
    plate_w = (CARD_R - NUM_R) - 10.0  # 180.5 pt
    plate_y = Y_R8 + 8.6
    plate_h = H_R8 - 17.2              # 30.8 pt (leaves 6.0 pt hatched rim top and bottom)
    b.append(rect(plate_x, plate_y, plate_w, plate_h, fill=PAPER, stroke=INK, sw=0.90))
    b.append(line(X_KVDIV, plate_y, X_KVDIV, plate_y + plate_h, stroke=GRAY_LIGHT, sw=0.85))

    # Row 8 crisp white bordered index badge inside the gutter
    r8_cy = Y_R8 + H_R8 * 0.5
    b.append(rect(NUM_CX - 5.8, r8_cy - 6.0, 11.6, 12.0, fill=PAPER, stroke=INK, sw=0.85, rx=1.2))
    b.append(text(NUM_CX, r8_cy + 2.7, "8", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # 10. Row text content (rows 1 to 10)
    # Row 1
    b.append(row_index(1, Y_R1, H_R1))
    b.extend(kv_pair(Y_R1 + 11.5, "entry_id", "evt-00419"))
    b.extend(kv_pair(Y_R1 + 23.0, "timestamp_utc", "2026-09-02T09:41:08Z"))

    # Row 2
    b.append(row_index(2, Y_R2, H_R2))
    b.extend(kv_pair(Y_R2 + 11.5, "release_digest", "sha256:9f2c..."))
    b.extend(kv_pair(Y_R2 + 23.0, "revision", "rev-418b"))

    # Row 3
    b.append(row_index(3, Y_R3, H_R3))
    b.extend(kv_pair(Y_R3 + 11.5, "actor_id", "svc-notifier-ro"))
    b.extend(kv_pair(Y_R3 + 23.0, "session_id", "ses-8821"))

    # Row 4
    b.append(row_index(4, Y_R4, H_R4))
    b.extend(kv_pair(Y_R4 + 13.7, "requested_model", "tier-small-a"))

    # Row 5
    b.append(row_index(5, Y_R5, H_R5))
    b.extend(kv_pair(Y_R5 + 11.5, "served_model", "observed: tier-small-a"))
    b.append(text(X_VAL, Y_R5 + 23.0, "(or: unknown)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Row 6
    b.append(row_index(6, Y_R6, H_R6))
    b.extend(kv_pair(Y_R6 + 11.5, "grant_id", "grt-771"))
    b.extend(kv_pair(Y_R6 + 23.0, "scope", "read:queue, append:ledger"))

    # Row 7
    b.append(row_index(7, Y_R7, H_R7))
    b.extend(kv_pair(Y_R7 + 13.7, "grant_expires_utc", "2026-09-02T10:15:00Z"))

    # Row 8 (inside white inset plate)
    b.extend(kv_pair(plate_y + 12.2, "input_ref", "sha256:3a7d...", key_x=plate_x + 5.0, val_weight="bold"))
    b.append(text(plate_x + 5.0, plate_y + 23.8, "digest only", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    b.append(text(X_VAL, plate_y + 23.8, "(raw text omitted)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Row 9 (outcome highlighted inside a bordered prohibition-icon status pill)
    b.append(row_index(9, Y_R9, H_R9))
    b.append(text(X_KEY, Y_R9 + 13.4, "outcome", size=8.0, weight="bold", fill=INK, anchor="start"))
    pill_x, pill_y, pill_w, pill_h = X_VAL, Y_R9 + 4.1, 70.5, 13.4
    b.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=INK, sw=0.95, rx=1.8))
    b.extend(draw_block_icon(pill_x + 7.2, pill_y + pill_h * 0.5, r=3.0, color=INK))
    b.append(text(pill_x + 13.4, pill_y + 9.4, "denied_action", size=8.0, weight="bold", fill=INK, anchor="start"))
    b.extend(kv_pair(Y_R9 + 27.6, "receipt_ref", "rcp-00419"))

    # Row 10 (accountable owner and externally verified signature with padlock)
    b.append(row_index(10, Y_R10, H_R10))
    b.extend(kv_pair(Y_R10 + 12.2, "accountable_owner", "role:nightly-oncall"))
    b.extend(kv_pair(Y_R10 + 24.8, "sig", "signed: kms-key-2"))
    b.extend(draw_padlock(X_VAL + 68.5, Y_R10 + 25.4, body_fill=ACCENT, rim=INK))

    # Crisp outer card border drawn last so corner joins remain clean
    b.append(rect(CARD_X, CARD_Y, CARD_W, CARD_H, fill="none", stroke=INK, sw=CARD_OUTER_SW))

    # 11. Right column: flush-top framing card and sub-header rule aligned to card grid
    b.append(text(BADGE_X, 50.2, "Audit annotations", size=8.2, weight="bold", fill=INK, anchor="start"))
    lens_w = MR - BADGE_X  # 129.7 pt
    b.append(rect(BADGE_X, CARD_Y, lens_w, HDR_H, fill=TINT, stroke=GRAY_DARK, sw=0.90))
    b.append(fill_rect(BADGE_X, CARD_Y, 3.2, HDR_H, INK))
    b.append(text(BADGE_X + 8.5, CARD_Y + 9.8, "Five checks (A to E)", size=8.1, weight="bold", fill=INK, anchor="start"))
    b.append(text(BADGE_X + 8.5, CARD_Y + 19.0, "Why each block is bound", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    b.append(text(BADGE_X, SUB_Y + 11.2, "Group and audit role", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    b.append(line(BADGE_X, BODY_Y, MR, BODY_Y, stroke=GRAY_DARK, sw=0.85))

    # 12. Right-facing brackets, monochrome-distinct letter badges (A-E), and descriptions
    groups = [
        (
            "A",
            Y_R1,
            Y_R3,
            GRAY_DARK,
            0.95,
            PAPER,
            GRAY_DARK,
            INK,
            0.95,
            "",
            "Stage and timeline join",
            ["Binds release revision to", "exact runtime timestamp."],
            GRAY_DARK,
        ),
        (
            "B",
            Y_R3,
            Y_R6,
            GRAY_DARK,
            0.95,
            TINT,
            INK,
            INK,
            1.00,
            "",
            "Identity pair",
            ["Dedicated actor and session;", "no shared account. Requested", "and served logged separately."],
            GRAY_DARK,
        ),
        (
            "C",
            Y_R6,
            Y_R8,
            INK,
            0.95,
            PAPER,
            INK,
            INK,
            1.00,
            "2.6,1.6",
            "Bounded grant",
            ["Explicit scope and expiry.", "Pause denied: not in scope."],
            GRAY_DARK,
        ),
        (
            "D",
            Y_R8,
            Y_R9,
            INK,
            1.20,
            INK,
            INK,
            PAPER,
            1.00,
            "",
            "Privacy boundary",
            ["Digest only: avoids copying", "untrusted PII or raw text."],
            INK,
            0.0,
        ),
        (
            "E",
            Y_R9,
            CARD_B,
            ACCENT,
            1.25,
            ACCENT,
            INK,
            PAPER,
            1.20,
            "",
            "Owner and signature",
            ["Denied call receipt, on-call", "owner role, and signature", "verifiable outside worker."],
            GRAY_DARK,
            3.0,
        ),
    ]

    for row in groups:
        letter, y0, y1, b_col, b_sw, fill, rim, fg, rim_sw, dash, heading, desc_lines, desc_col = row[:13]
        badge_rx = row[13] if len(row) > 13 else 1.4
        y_mid = (y0 + y1) * 0.5
        b.extend(right_bracket(y0 + 4.5, y1 - 4.5, stroke=b_col, sw=b_sw))
        b.extend(draw_badge(letter, y_mid, fill=fill, stroke=rim, fg=fg, sw=rim_sw, dash=dash, rx=badge_rx))
        b.extend(draw_annotation(y_mid, heading, desc_lines, body_fill=desc_col))

    # 13. Quiet horizontal divider, flush-aligned three-item legend, and footer
    b.append(line(ML, 411.0, MR, 411.0, stroke=GRAY_LIGHT, sw=0.85))

    leg_cy = 422.8
    leg_base = leg_cy + 2.7

    # Legend item 1: hatched digest-only swatch (left-aligned at ML = 2.5)
    sw1_x, sw1_y, sw1_w, sw1_h = ML, leg_cy - 5.2, 16.0, 10.4
    b.append(fill_rect(sw1_x, sw1_y, sw1_w, sw1_h, TINT))
    b.extend(clip_diag_hatch(sw1_x, sw1_y, sw1_w, sw1_h, step=5.0, stroke=GRAY_DARK, sw=0.85))
    b.append(rect(sw1_x, sw1_y, sw1_w, sw1_h, fill="none", stroke=INK, sw=0.95))
    b.append(text(sw1_x + sw1_w + 4.5, leg_base, "Digest only (raw text omitted)", size=8.0, fill=INK, anchor="start"))

    # Legend item 2: bordered prohibition chip (evenly spaced across horizontal strip)
    sw2_x, sw2_y, sw2_w, sw2_h = 146.5, leg_cy - 5.2, 14.0, 10.4
    b.append(rect(sw2_x, sw2_y, sw2_w, sw2_h, fill=PAPER, stroke=INK, sw=0.95, rx=1.6))
    b.extend(draw_block_icon(sw2_x + sw2_w * 0.5, leg_cy, r=2.9, color=INK))
    b.append(text(sw2_x + sw2_w + 4.5, leg_base, "Out-of-scope action denied", size=8.0, fill=INK, anchor="start"))

    # Legend item 3: closed padlock glyph (aligned flush to MR = 364.7)
    sw3_label_w = 73.5
    sw3_text_x = MR - sw3_label_w
    b.extend(draw_padlock(sw3_text_x - 8.2, leg_cy + 4.8, body_fill=ACCENT, rim=INK))
    b.append(text(MR, leg_base, "Signed outside worker", size=8.0, fill=INK, anchor="end"))

    # Single-line italic footer
    b.append(
        text(
            ML,
            439.8,
            "Illustrative field layout with synthetic identifiers; not a live fleet record.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    doc = svg(W, H, b, TITLE, ALT)
    assert "\u2014" not in doc, "Unicode em dash (U+2014) emitted in SVG"
    assert "<image" not in doc, "Raster <image> element emitted in SVG"
    return doc


def main() -> int:
    """Generate fig-19-4 source SVG, outlined SVG, print PDF, and spec markdown."""
    out_dir = FIGURES / "ch19"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"
    src_svg.write_text(build_svg(), encoding="utf-8")
    finish(src_svg)
    spec_md.write_text(SPEC.format(title=TITLE, caption=CAPTION, alt=ALT), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
