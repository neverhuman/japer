#!/usr/bin/env python3
"""Build Amazon KDP 7.00 x 10.00 in full-wrap paperback cover & eBook front cover.

Generates print-ready full-wrap PDF (embedded vector typography + >=300 DPI
seamlessly feathered focal artwork) and standalone eBook front cover PNG for
any of the three curated cover concepts (`a`, `b`, `c`) and any interior page
count (default 538 pp white paper, spine 1.2116 in, wrap 15.4616 x 10.2500 in).

Usage:
    python3 tools/build_cover.py --concept a --pages 538
    python3 tools/build_cover.py --all-concepts --pages 538
"""
from __future__ import annotations

import argparse
from edition import EDITION
import base64
import io
import math
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
COVER_DIR = ROOT / "cover"
ART_DIR = COVER_DIR / "art"

PT_PER_IN = 72.0
TRIM_W_IN = 7.00
TRIM_H_IN = 10.00
BLEED_IN = 0.125
WHITE_PAPER_IN_PER_PAGE = 0.002252

FONT_SANS = "Linux Biolinum O"
FONT_SERIF = "EB Garamond"

BOOK_TITLE_TOP = "THE LAST"
BOOK_TITLE_BOT = "COMMIT"
BOOK_SUBTITLE_1 = "Agentic Engineering from the"
BOOK_SUBTITLE_2 = "First Agent to the Autonomous Fleet"
BOOK_AUTHOR = "JEPSON TAYLOR"
BOOK_EYEBROW = "AGENTIC ENGINEERING · VERIFICATION FIRST"

CONCEPTS = {
    "a": {
        "name": "The Twin Commit (Obsidian Architectural Monograph)",
        "art_file": "concept-a-obsidian-monograph.png",
        "bg": "#131A20",
        "bg_rgb": (19, 26, 32),
        "back_bg": "#10161C",
        "spine_bg": "#0D1318",
        "title_fg": "#F5F2EB",
        "sub_fg": "#C9D4DC",
        "eyebrow_fg": "#C48349",
        "accent": "#1E7F94",
        "copper": "#C48349",
        "rule": "#2C4250",
        "body_fg": "#DFE5EA",
        "muted_fg": "#94A6B4",
        "card_bg": "#172028",
        "card_stroke": "#293C49",
        "art_crop_top": 0.14,
        "art_crop_bot": 0.89,
        "art_w_in": 5.65,
        "art_y_in": 3.45,
        "dark": True,
    },
    "b": {
        "name": "Two Honest Clocks (Fine-Art Technical Engraving)",
        "art_file": "concept-b-twin-clocks.png",
        "bg": "#F7F4EC",
        "bg_rgb": (247, 244, 236),
        "back_bg": "#F3EFE5",
        "spine_bg": "#13222A",
        "title_fg": "#14191F",
        "sub_fg": "#3B4650",
        "eyebrow_fg": "#16697A",
        "accent": "#16697A",
        "copper": "#A86A34",
        "rule": "#C8C2B4",
        "body_fg": "#232A30",
        "muted_fg": "#57626B",
        "card_bg": "#FAF8F2",
        "card_stroke": "#CFC8B8",
        "art_crop_top": 0.21,
        "art_crop_bot": 0.86,
        "art_w_in": 5.85,
        "art_y_in": 3.50,
        "dark": False,
    },
    "c": {
        "name": "The Orchestrated Fleet (Archival Swiss Bauhaus)",
        "art_file": "concept-c-ivory-bauhaus.png",
        "bg": "#F6F5EF",
        "bg_rgb": (246, 245, 239),
        "back_bg": "#F1EFE7",
        "spine_bg": "#16697A",
        "title_fg": "#14191F",
        "sub_fg": "#3A444D",
        "eyebrow_fg": "#B85D3B",
        "accent": "#16697A",
        "copper": "#B85D3B",
        "rule": "#CCC8BC",
        "body_fg": "#222930",
        "muted_fg": "#55606A",
        "card_bg": "#FAF9F4",
        "card_stroke": "#D0CCC0",
        "art_crop_top": 0.30,
        "art_crop_bot": 0.87,
        "art_w_in": 5.30,
        "art_y_in": 3.75,
        "dark": False,
    },
}


def prepare_art_data_uri(art_path: Path, cfg: dict) -> tuple[str, float]:
    """Crop focal band, upscale cleanly to >=320 DPI print target, feather edges into exact bg."""
    im = Image.open(art_path).convert("RGB")
    w, h = im.size
    y0 = int(h * cfg["art_crop_top"])
    y1 = int(h * cfg["art_crop_bot"])
    crop = im.crop((0, y0, w, y1))

    # Target >= 320 DPI at printed width (e.g. 5.7 in * 330 = ~1880 px wide)
    target_w = max(1850, int(cfg["art_w_in"] * 330))
    scale = target_w / crop.width
    target_h = int(round(crop.height * scale))
    up = crop.resize((target_w, target_h), Image.Resampling.LANCZOS)
    up = up.filter(ImageFilter.UnsharpMask(radius=1.1, percent=65, threshold=2))

    # Smooth elliptical/rectangular edge feather into exact solid background RGB
    rgba = up.convert("RGBA")
    mask = Image.new("L", (target_w, target_h), 255)
    px = mask.load()
    fx = int(target_w * 0.08)
    fy = int(target_h * 0.10)
    for y in range(target_h):
        wy = 1.0
        if y < fy:
            wy = y / float(fy)
        elif y > target_h - 1 - fy:
            wy = (target_h - 1 - y) / float(fy)
        for x in range(target_w):
            wx = 1.0
            if x < fx:
                wx = x / float(fx)
            elif x > target_w - 1 - fx:
                wx = (target_w - 1 - x) / float(fx)
            a = min(wx, wy)
            # Smoothstep feather
            if a < 1.0:
                a = a * a * (3.0 - 2.0 * a)
            px[x, y] = int(round(a * 255))

    bg_im = Image.new("RGBA", (target_w, target_h), cfg["bg_rgb"] + (255,))
    comp = Image.composite(rgba, bg_im, mask).convert("RGB")

    buf = io.BytesIO()
    comp.save(buf, format="PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    aspect = target_h / float(target_w)
    return f"data:image/png;base64,{b64}", aspect


def svg_text(
    x: float,
    y: float,
    content: str,
    *,
    size: float,
    fill: str,
    family: str = FONT_SANS,
    weight: str = "normal",
    style: str = "normal",
    anchor: str = "start",
    letter_spacing: float = 0.0,
) -> str:
    ls = f' letter-spacing="{letter_spacing:.2f}"' if letter_spacing else ""
    st = f' font-style="{style}"' if style != "normal" else ""
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{escape(family)}" '
        f'font-size="{size:.2f}" font-weight="{weight}"{st}{ls} '
        f'fill="{fill}" text-anchor="{anchor}">{escape(content)}</text>'
    )


def render_front_panel(
    ox: float,
    oy: float,
    trim_w: float,
    trim_h: float,
    bleed: float,
    cfg: dict,
    art_uri: str,
    art_aspect: float,
    *,
    include_bleed_left: bool = False,
) -> list[str]:
    """Render front cover typography + artwork anchored at trim origin (ox, oy)."""
    el: list[str] = []
    cx = ox + trim_w / 2.0
    left_safe = ox + 0.52 * PT_PER_IN
    right_safe = ox + trim_w - 0.52 * PT_PER_IN

    # Background filling trim + outer bleeds
    bx0 = ox - (bleed if include_bleed_left else 0.0)
    bw = trim_w + bleed + (bleed if include_bleed_left else 0.0)
    el.append(f'<rect x="{bx0:.2f}" y="{oy - bleed:.2f}" width="{bw:.2f}" height="{trim_h + 2*bleed:.2f}" fill="{cfg["bg"]}"/>')

    # Refined architectural top bar (deep teal + copper hairline)
    el.append(f'<rect x="{bx0:.2f}" y="{oy - bleed:.2f}" width="{bw:.2f}" height="{bleed + 9.0:.2f}" fill="{cfg["accent"]}"/>')
    el.append(f'<rect x="{bx0:.2f}" y="{oy + 9.0:.2f}" width="{bw:.2f}" height="2.2" fill="{cfg["copper"]}"/>')

    # Focal artwork positioned seamlessly in middle band
    aw = cfg["art_w_in"] * PT_PER_IN
    ah = aw * art_aspect
    ax = cx - aw / 2.0
    ay = oy + cfg["art_y_in"] * PT_PER_IN
    el.append(
        f'<image x="{ax:.2f}" y="{ay:.2f}" width="{aw:.2f}" height="{ah:.2f}" '
        f'preserveAspectRatio="xMidYMid meet" href="{art_uri}"/>'
    )

    # Subtle Swiss framing ticks in corners (inside safe zone)
    tick = 11.0
    t_top = oy + 0.44 * PT_PER_IN
    t_bot = oy + trim_h - 0.44 * PT_PER_IN
    for (tx, ty, dx, dy) in [
        (left_safe, t_top, tick, tick),
        (right_safe, t_top, -tick, tick),
        (left_safe, t_bot, tick, -tick),
        (right_safe, t_bot, -tick, -tick),
    ]:
        el.append(
            f'<path d="M{tx + dx:.2f},{ty:.2f} L{tx:.2f},{ty:.2f} L{tx:.2f},{ty + dy:.2f}" '
            f'fill="none" stroke="{cfg["rule"]}" stroke-width="1.15"/>'
        )

    # Eyebrow kicker
    el.append(
        svg_text(
            cx,
            oy + 0.78 * PT_PER_IN,
            BOOK_EYEBROW,
            size=9.5,
            fill=cfg["eyebrow_fg"],
            family=FONT_SANS,
            weight="bold",
            anchor="middle",
            letter_spacing=0.6,
        )
    )

    # Hairline rule under eyebrow
    el.append(
        f'<line x1="{cx - 118:.2f}" y1="{oy + 0.90 * PT_PER_IN:.2f}" '
        f'x2="{cx + 118:.2f}" y2="{oy + 0.90 * PT_PER_IN:.2f}" '
        f'stroke="{cfg["rule"]}" stroke-width="1.0"/>'
    )

    # Monumental two-line display title
    el.append(
        svg_text(
            cx,
            oy + 1.62 * PT_PER_IN,
            BOOK_TITLE_TOP,
            size=56.0,
            fill=cfg["title_fg"],
            family=FONT_SANS,
            weight="bold",
            anchor="middle",
            letter_spacing=0.7,
        )
    )
    el.append(
        svg_text(
            cx,
            oy + 2.38 * PT_PER_IN,
            BOOK_TITLE_BOT,
            size=60.0,
            fill=cfg["title_fg"],
            family=FONT_SANS,
            weight="bold",
            anchor="middle",
            letter_spacing=0.8,
        )
    )

    # Copper accent diamond divider beneath title
    dy = oy + 2.60 * PT_PER_IN
    el.append(f'<line x1="{cx - 96:.2f}" y1="{dy:.2f}" x2="{cx - 10:.2f}" y2="{dy:.2f}" stroke="{cfg["accent"]}" stroke-width="1.4"/>')
    el.append(f'<polygon points="{cx:.2f},{dy-4.2:.2f} {cx+4.2:.2f},{dy:.2f} {cx:.2f},{dy+4.2:.2f} {cx-4.2:.2f},{dy:.2f}" fill="{cfg["copper"]}"/>')
    el.append(f'<line x1="{cx + 10:.2f}" y1="{dy:.2f}" x2="{cx + 96:.2f}" y2="{dy:.2f}" stroke="{cfg["accent"]}" stroke-width="1.4"/>')

    # Crisp subtitle in serif italic/regular
    el.append(
        svg_text(
            cx,
            oy + 2.94 * PT_PER_IN,
            BOOK_SUBTITLE_1,
            size=16.5,
            fill=cfg["sub_fg"],
            family=FONT_SERIF,
            anchor="middle",
            letter_spacing=0.4,
        )
    )
    el.append(
        svg_text(
            cx,
            oy + 3.21 * PT_PER_IN,
            BOOK_SUBTITLE_2,
            size=16.5,
            fill=cfg["sub_fg"],
            family=FONT_SERIF,
            anchor="middle",
            letter_spacing=0.4,
        )
    )

    # Bottom author lockup inside safe zone
    el.append(
        f'<line x1="{left_safe + 44:.2f}" y1="{oy + trim_h - 1.06 * PT_PER_IN:.2f}" '
        f'x2="{right_safe - 44:.2f}" y2="{oy + trim_h - 1.06 * PT_PER_IN:.2f}" '
        f'stroke="{cfg["rule"]}" stroke-width="0.95"/>'
    )
    el.append(
        svg_text(
            cx,
            oy + trim_h - 0.68 * PT_PER_IN,
            BOOK_AUTHOR,
            size=17.5,
            fill=cfg["title_fg"],
            family=FONT_SANS,
            weight="bold",
            anchor="middle",
            letter_spacing=0.7,
        )
    )
    return el


def render_spine(sx: float, oy: float, spine_w: float, trim_h: float, bleed: float, cfg: dict) -> list[str]:
    """Render KDP spine typography safely centered inside spine width."""
    el: list[str] = []
    scx = sx + spine_w / 2.0
    spine_fg = "#F5F2EB"
    spine_sub = "#C48349" if cfg["dark"] or cfg["spine_bg"] != "#16697A" else "#F2E2CE"

    el.append(f'<rect x="{sx:.2f}" y="{oy - bleed:.2f}" width="{spine_w:.2f}" height="{trim_h + 2*bleed:.2f}" fill="{cfg["spine_bg"]}"/>')
    el.append(f'<rect x="{sx:.2f}" y="{oy - bleed:.2f}" width="{spine_w:.2f}" height="{bleed + 9.0:.2f}" fill="{cfg["accent"]}"/>')
    el.append(f'<rect x="{sx:.2f}" y="{oy + 9.0:.2f}" width="{spine_w:.2f}" height="2.2" fill="{cfg["copper"]}"/>')

    # Subtle fold hairline guides (decorative edge rules)
    el.append(f'<line x1="{sx:.2f}" y1="{oy - bleed:.2f}" x2="{sx:.2f}" y2="{oy + trim_h + bleed:.2f}" stroke="{cfg["rule"]}" stroke-width="0.6" opacity="0.5"/>')
    el.append(f'<line x1="{sx + spine_w:.2f}" y1="{oy - bleed:.2f}" x2="{sx + spine_w:.2f}" y2="{oy + trim_h + bleed:.2f}" stroke="{cfg["rule"]}" stroke-width="0.6" opacity="0.5"/>')

    # Top emblem mark on spine (geometric diamond-ring)
    ey = oy + 0.82 * PT_PER_IN
    el.append(f'<circle cx="{scx:.2f}" cy="{ey:.2f}" r="11.5" fill="none" stroke="{spine_sub}" stroke-width="1.35"/>')
    el.append(f'<polygon points="{scx:.2f},{ey-6:.2f} {scx+6:.2f},{ey:.2f} {scx:.2f},{ey+6:.2f} {scx-6:.2f},{ey:.2f}" fill="none" stroke="{spine_fg}" stroke-width="1.2"/>')

    # Vertical rotated title (reads top-to-bottom per US/KDP bookshop convention)
    ty = oy + 3.65 * PT_PER_IN
    el.append(
        f'<g transform="translate({scx:.2f},{ty:.2f}) rotate(90)">'
        f'<text x="0" y="6.5" font-family="{FONT_SANS}" font-size="21.0" font-weight="bold" '
        f'letter-spacing="2.6" fill="{spine_fg}" text-anchor="middle">THE LAST COMMIT</text>'
        f'</g>'
    )

    # Small separator dot on spine
    el.append(f'<circle cx="{scx:.2f}" cy="{oy + 6.45 * PT_PER_IN:.2f}" r="2.8" fill="{spine_sub}"/>')

    # Vertical rotated author name
    ay = oy + 7.90 * PT_PER_IN
    el.append(
        f'<g transform="translate({scx:.2f},{ay:.2f}) rotate(90)">'
        f'<text x="0" y="4.8" font-family="{FONT_SANS}" font-size="13.5" font-weight="bold" '
        f'letter-spacing="2.4" fill="{spine_sub}" text-anchor="middle">JEPSON TAYLOR</text>'
        f'</g>'
    )
    return el


def render_back_panel(ox: float, oy: float, trim_w: float, trim_h: float, bleed: float, cfg: dict) -> list[str]:
    """Render back cover with O'Reilly-caliber pitch, 4-part roadmap, W-17 lab box, and KDP barcode zone."""
    el: list[str] = []
    # Background with top, bottom, and left outer bleed
    el.append(f'<rect x="{ox - bleed:.2f}" y="{oy - bleed:.2f}" width="{trim_w + bleed:.2f}" height="{trim_h + 2*bleed:.2f}" fill="{cfg["back_bg"]}"/>')
    el.append(f'<rect x="{ox - bleed:.2f}" y="{oy - bleed:.2f}" width="{trim_w + bleed:.2f}" height="{bleed + 9.0:.2f}" fill="{cfg["accent"]}"/>')
    el.append(f'<rect x="{ox - bleed:.2f}" y="{oy + 9.0:.2f}" width="{trim_w + bleed:.2f}" height="2.2" fill="{cfg["copper"]}"/>')

    lx = ox + 0.62 * PT_PER_IN
    rx = ox + trim_w - 0.62 * PT_PER_IN
    cw = rx - lx

    # Category tag top-left
    el.append(
        svg_text(
            lx,
            oy + 0.68 * PT_PER_IN,
            "AGENTIC ENGINEERING / CONTROL SYSTEMS FOR SOFTWARE",
            size=8.6,
            fill=cfg["eyebrow_fg"],
            family=FONT_SANS,
            weight="bold",
            letter_spacing=0.45,
        )
    )

    # Headline hook
    el.append(
        svg_text(
            lx,
            oy + 1.18 * PT_PER_IN,
            "The job finished. The file was late.",
            size=20.0,
            fill=cfg["title_fg"],
            family=FONT_SANS,
            weight="bold",
        )
    )
    el.append(
        svg_text(
            lx,
            oy + 1.48 * PT_PER_IN,
            "Build the controls that catch the difference.",
            size=14.5,
            fill=cfg["accent"] if not cfg["dark"] else "#6CC5D8",
            family=FONT_SANS,
            weight="bold",
        )
    )
    el.append(f'<line x1="{lx:.2f}" y1="{oy + 1.66 * PT_PER_IN:.2f}" x2="{rx:.2f}" y2="{oy + 1.66 * PT_PER_IN:.2f}" stroke="{cfg["rule"]}" stroke-width="1.0"/>')

    # Back-cover narrative pitch (cleanly wrapped for 5.76 in text width)
    p1 = [
        "When autonomous coding agents can draft a thousand lines before coffee, typing stops",
        "being the bottleneck. A nightly export job turns green at 05:58 while the customer's",
        "file arrives seven minutes past the 06:00 contractual cutoff. Both clocks tell the truth;",
        "only one measures whether engineering kept its promise.",
    ]
    p2 = [
        "The Last Commit is a durable engineering handbook for architects, staff engineers, and",
        "technical leaders building reliable software with coding agents. Anchored on one stance,",
        "verification first, where autonomy stops where independent checks stop, it traces the",
        "complete lifecycle from a canonical codebase to an accountable autonomous fleet.",
    ]
    y = oy + 1.98 * PT_PER_IN
    for ln in p1:
        el.append(svg_text(lx, y, ln, size=11.0, fill=cfg["body_fg"], family=FONT_SERIF))
        y += 15.2
    y += 8.0
    for ln in p2:
        el.append(svg_text(lx, y, ln, size=11.0, fill=cfg["body_fg"], family=FONT_SERIF))
        y += 15.2

    # 4-Part Roadmap Box
    y += 12.0
    box_y = y
    box_h = 2.65 * PT_PER_IN
    el.append(
        f'<rect x="{lx:.2f}" y="{box_y:.2f}" width="{cw:.2f}" height="{box_h:.2f}" '
        f'fill="{cfg["card_bg"]}" stroke="{cfg["card_stroke"]}" stroke-width="1.0" rx="3.0"/>'
    )
    el.append(f'<rect x="{lx:.2f}" y="{box_y:.2f}" width="3.8" height="{box_h:.2f}" fill="{cfg["accent"]}"/>')
    el.append(
        svg_text(
            lx + 14.0,
            box_y + 20.5,
            "INSIDE THE FOUR-PART ARCHITECTURE",
            size=9.2,
            fill=cfg["eyebrow_fg"],
            family=FONT_SANS,
            weight="bold",
            letter_spacing=0.5,
        )
    )

    parts = [
        ("PART I  ·  THE ENGINEERING PROBLEM", "Two meanings of commit, the six-stage lifecycle, leverage accounting, and architecture."),
        ("PART II  ·  BUILDING THE SOFTWARE FACTORY", "Canonical repositories, signed contracts, workplans, harnesses, verification, merge queues, and tuning."),
        ("PART III  ·  IMPROVING THE FACTORY", "Software search loops, inspectable discovery campaigns, first-artifact synthesis, and voice control."),
        ("PART IV  ·  AUTHORITY AND OWNERSHIP", "External containment, accountable humans, Dynamic IP regeneration drills, and the initial commit."),
    ]
    py = box_y + 42.0
    for ptitle, pdesc in parts:
        el.append(svg_text(lx + 14.0, py, ptitle, size=9.2, fill=cfg["title_fg"], family=FONT_SANS, weight="bold", letter_spacing=0.6))
        el.append(svg_text(lx + 14.0, py + 13.0, pdesc, size=9.6, fill=cfg["muted_fg"], family=FONT_SERIF))
        py += 36.5

    # Executable Companion Lab & Pre-Registered Benchmarks Strip
    ly = box_y + box_h + 16.0
    lh = 0.96 * PT_PER_IN
    el.append(
        f'<rect x="{lx:.2f}" y="{ly:.2f}" width="{cw:.2f}" height="{lh:.2f}" '
        f'fill="{cfg["card_bg"]}" stroke="{cfg["card_stroke"]}" stroke-width="1.0" rx="3.0"/>'
    )
    el.append(f'<rect x="{lx:.2f}" y="{ly:.2f}" width="3.8" height="{lh:.2f}" fill="{cfg["copper"]}"/>')
    el.append(
        svg_text(
            lx + 14.0,
            ly + 19.0,
            "EXECUTABLE COMPANION LAB & OPEN BENCHMARKS",
            size=8.8,
            fill=cfg["title_fg"],
            family=FONT_SANS,
            weight="bold",
            letter_spacing=0.5,
        )
    )
    el.append(
        svg_text(
            lx + 14.0,
            ly + 35.0,
            "Run the W-17 export lab. Break the plan, replay the missed warning and inspect the receipt.",
            size=9.5,
            fill=cfg["body_fg"],
            family=FONT_SERIF,
        )
    )
    el.append(
        svg_text(
            lx + 14.0,
            ly + 48.5,
            "Then compare a cache win, a tie and a faulty evaluator against the same budget.",
            size=9.5,
            fill=cfg["body_fg"],
            family=FONT_SERIF,
        )
    )

    # Bottom row: Author Bio (left) + KDP-compliant 2.00 x 1.20 in white ISBN Barcode box (right)
    bar_w = 2.00 * PT_PER_IN
    bar_h = 1.20 * PT_PER_IN
    bar_x = ox + trim_w - 0.55 * PT_PER_IN - bar_w
    bar_y = oy + trim_h - 0.55 * PT_PER_IN - bar_h

    # Author note on left of barcode
    bio_y = bar_y + 12.0
    el.append(svg_text(lx, bio_y, f"ABOUT THE AUTHOR    /    {EDITION}", size=8.6, fill=cfg["eyebrow_fg"], family=FONT_SANS, weight="bold", letter_spacing=0.5))
    bio_lines = [
        "Jepson Taylor is an engineer and systems builder",
        "focused on autonomous coding fleets and Dynamic IP.",
        "Earlier, he worked in process control and fault",
        "detection on a 20,000-wafer-per-month Micron fab.",
    ]
    for i, bl in enumerate(bio_lines):
        el.append(svg_text(lx, bio_y + 16.0 + i * 13.5, bl, size=9.6, fill=cfg["muted_fg"], family=FONT_SERIF))

    # KDP-compliant blank opaque white ISBN barcode box (>= 0.25 in inside trim; KDP auto-places barcode)
    el.append(f'<rect x="{bar_x:.2f}" y="{bar_y:.2f}" width="{bar_w:.2f}" height="{bar_h:.2f}" fill="#FFFFFF" stroke="{cfg["rule"]}" stroke-width="0.60"/>')
    return el


def build_front_svg(concept_key: str) -> str:
    cfg = CONCEPTS[concept_key]
    art_uri, art_aspect = prepare_art_data_uri(ART_DIR / cfg["art_file"], cfg)
    w = TRIM_W_IN * PT_PER_IN
    h = TRIM_H_IN * PT_PER_IN
    body = render_front_panel(0.0, 0.0, w, h, 0.0, cfg, art_uri, art_aspect, include_bleed_left=False)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}pt" height="{h:.2f}pt" '
        f'viewBox="0 0 {w:.2f} {h:.2f}">\n' + "\n".join(body) + "\n</svg>\n"
    )


def build_full_wrap_svg(concept_key: str, pages: int) -> tuple[str, float, float, float]:
    cfg = CONCEPTS[concept_key]
    art_uri, art_aspect = prepare_art_data_uri(ART_DIR / cfg["art_file"], cfg)
    spine_in = pages * WHITE_PAPER_IN_PER_PAGE
    wrap_w_in = 2.0 * BLEED_IN + 2.0 * TRIM_W_IN + spine_in
    wrap_h_in = 2.0 * BLEED_IN + TRIM_H_IN

    w_pt = wrap_w_in * PT_PER_IN
    h_pt = wrap_h_in * PT_PER_IN
    bleed_pt = BLEED_IN * PT_PER_IN
    trim_w_pt = TRIM_W_IN * PT_PER_IN
    trim_h_pt = TRIM_H_IN * PT_PER_IN
    spine_pt = spine_in * PT_PER_IN

    back_ox = bleed_pt
    spine_ox = bleed_pt + trim_w_pt
    front_ox = spine_ox + spine_pt

    body: list[str] = []
    body.extend(render_back_panel(back_ox, bleed_pt, trim_w_pt, trim_h_pt, bleed_pt, cfg))
    body.extend(render_spine(spine_ox, bleed_pt, spine_pt, trim_h_pt, bleed_pt, cfg))
    body.extend(render_front_panel(front_ox, bleed_pt, trim_w_pt, trim_h_pt, bleed_pt, cfg, art_uri, art_aspect, include_bleed_left=False))

    svg_doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_pt:.3f}pt" height="{h_pt:.3f}pt" '
        f'viewBox="0 0 {w_pt:.3f} {h_pt:.3f}">\n' + "\n".join(body) + "\n</svg>\n"
    )
    return svg_doc, wrap_w_in, wrap_h_in, spine_in


def build_back_svg(concept_key: str) -> str:
    """Build standalone 7.00 x 10.00 in (no-bleed) back-cover SVG for digital Full-Edition PDF."""
    cfg = CONCEPTS[concept_key]
    w_pt = TRIM_W_IN * PT_PER_IN
    h_pt = TRIM_H_IN * PT_PER_IN
    body = render_back_panel(0.0, 0.0, w_pt, h_pt, 0.0, cfg)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_pt:.2f}pt" height="{h_pt:.2f}pt" '
        f'viewBox="0 0 {w_pt:.2f} {h_pt:.2f}">\n' + "\n".join(body) + "\n</svg>\n"
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--concept", choices=sorted(CONCEPTS.keys()), default="a")
    ap.add_argument("--pages", type=int, default=517)
    ap.add_argument("--all-concepts", action="store_true")
    ap.add_argument("--panels", action="store_true", help="Also emit standalone 7x10 front-7x10.pdf and back-7x10.pdf for digital full-book PDF")
    ap.add_argument("--brain-dir", type=Path, default=None)
    args = ap.parse_args()

    concepts_dir = COVER_DIR / "concepts"
    concepts_dir.mkdir(parents=True, exist_ok=True)

    targets = sorted(CONCEPTS.keys()) if args.all_concepts else [args.concept]
    for ck in targets:
        f_svg_path = concepts_dir / f"concept-{ck}-front.svg"
        f_png_path = concepts_dir / f"concept-{ck}-front.png"
        f_svg_path.write_text(build_front_svg(ck), encoding="utf-8")
        subprocess.run(
            ["rsvg-convert", "-w", "1400", "-f", "png", "-o", str(f_png_path), str(f_svg_path)],
            check=True,
        )
        # Keep only compact PNG in git; remove huge base64 SVG intermediate from concepts/
        f_svg_path.unlink()
        print(f"wrote {f_png_path.relative_to(ROOT)}")
        if args.brain_dir:
            dest_b = args.brain_dir / f"cover-concept-{ck}-front.png"
            dest_b.write_bytes(f_png_path.read_bytes())

    # Build flagship full-wrap KDP PDF + preview PNG + 1600x2560 Amazon eBook front cover
    wrap_svg, wrap_w_in, wrap_h_in, spine_in = build_full_wrap_svg(args.concept, args.pages)
    tmp_wrap_svg = COVER_DIR / f".tmp-wrap-{args.concept}.svg"
    wrap_pdf = COVER_DIR / f"kdp-7x10-{args.pages}pp-white-cover.pdf"
    tmp_wrap_svg.write_text(wrap_svg, encoding="utf-8")
    try:
        subprocess.run(
            ["rsvg-convert", "--format=pdf", "--dpi-x=300", "--dpi-y=300", "-o", str(wrap_pdf), str(tmp_wrap_svg)],
            check=True,
        )
    finally:
        tmp_wrap_svg.unlink(missing_ok=True)

    # Render full-wrap preview PNG (for visual inspection & walkthrough)
    preview_png = COVER_DIR / f"kdp-7x10-{args.pages}pp-white-cover-preview.png"
    subprocess.run(
        ["pdftoppm", "-png", "-r", "150", "-singlefile", str(wrap_pdf), str(preview_png.with_suffix(""))],
        check=True,
    )

    # Build 1600x2560 Amazon eBook / listing front cover PNG (1:1.6 standard eBook aspect)
    front_svg_ebook = COVER_DIR / ".tmp-ebook-front.svg"
    ebook_png = COVER_DIR / "ebook-front-1600x2560.png"
    front_svg_ebook.write_text(build_front_svg(args.concept), encoding="utf-8")
    try:
        raw_front_png = COVER_DIR / ".tmp-ebook-raw.png"
        subprocess.run(
            ["rsvg-convert", "-w", "1600", "-f", "png", "-o", str(raw_front_png), str(front_svg_ebook)],
            check=True,
        )
        # Pad top/bottom seamlessly with exact bg color from 1600x2286 -> exact 1600x2560 KDP eBook ratio
        im = Image.open(raw_front_png).convert("RGB")
        cfg = CONCEPTS[args.concept]
        canvas = Image.new("RGB", (1600, 2560), cfg["bg_rgb"])
        canvas.paste(im, (0, (2560 - im.height) // 2))
        canvas.save(ebook_png, format="PNG", optimize=True)
        raw_front_png.unlink(missing_ok=True)
    finally:
        front_svg_ebook.unlink(missing_ok=True)

    if args.panels:
        for panel_name, svg_content in (
            ("front-7x10", build_front_svg(args.concept)),
            ("back-7x10", build_back_svg(args.concept)),
        ):
            tmp_svg = COVER_DIR / f".tmp-{panel_name}.svg"
            out_pdf = COVER_DIR / f"{panel_name}.pdf"
            tmp_svg.write_text(svg_content, encoding="utf-8")
            try:
                subprocess.run(
                    ["rsvg-convert", "--format=pdf", "--dpi-x=300", "--dpi-y=300", "-o", str(out_pdf), str(tmp_svg)],
                    check=True,
                )
            finally:
                tmp_svg.unlink(missing_ok=True)
            print(f"wrote {out_pdf.relative_to(ROOT)}")

    if args.brain_dir:
        (args.brain_dir / "cover-kdp-full-wrap-preview.png").write_bytes(preview_png.read_bytes())
        (args.brain_dir / "cover-ebook-front.png").write_bytes(ebook_png.read_bytes())

    print(
        f"KDP Full-Wrap Cover (concept={args.concept}, {args.pages} pp): "
        f"{wrap_w_in:.4f} x {wrap_h_in:.4f} in (spine {spine_in:.4f} in) -> {wrap_pdf.relative_to(ROOT)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
