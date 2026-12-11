"""One visual theme for every figure in The Last Commit.

docs/04-format.md, Figures: vector; one typeface; black with two grays and one
accent; meaning never depends on color alone; sentence-case horizontal labels;
no shadows, gradients, clip art, logos or screenshots; bars start at zero;
intervals drawn when the source gives them; sample sizes on the chart; at most
5.5 inches wide; no text smaller than 8 points at that width.

Figures are authored as SVG with live text (the source of truth, checked in),
then converted with rsvg-convert into an outlined SVG for the HTML edition and
a PDF for the printed edition, so the typeface travels with the figure.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
FIGURES = ROOT / "figures"

FONT = "Linux Biolinum O"
INK = "#1A1A1A"  # black
GRAY_DARK = "#5E5E5E"  # gray one
GRAY_LIGHT = "#C9C9C6"  # gray two
PAPER = "#FFFFFF"
TINT = "#F1F1EE"  # a very light gray for bands (a tint of gray two)
ACCENT = "#16697A"  # the one accent

PT_PER_IN = 72.0
MAX_WIDTH_IN = 5.5
TEXT_WIDTH_IN = 5.1  # the printed text block; figures are drawn to this width
MIN_PT = 8.0


def text(x: float, y: float, s: str, size: float = 9, weight: str = "normal", fill: str = INK, anchor: str = "middle",
         style: str = "normal", extra: str = "") -> str:
    assert size >= MIN_PT, f"text below {MIN_PT} pt: {s!r}"
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
        f'font-style="{style}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>'
    )


def rect(x: float, y: float, w: float, h: float, fill: str = PAPER, stroke: str = INK, sw: float = 0.8, rx: float = 0,
         dash: str = "") -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def path(d: str, stroke: str = INK, sw: float = 0.8, dash: str = "", marker: str = "", fill: str = "none") -> str:
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    ms = f' marker-end="url(#{marker})"' if marker else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds}{ms}/>'


def line(x1: float, y1: float, x2: float, y2: float, stroke: str = INK, sw: float = 0.8, dash: str = "", marker: str = "") -> str:
    return path(f"M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}", stroke, sw, dash, marker)


def markers() -> str:
    def head(id_: str, color: str) -> str:
        return (
            f'<marker id="{id_}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0,1 L10,5 L0,9 z" fill="{color}"/></marker>'
        )

    return "<defs>" + head("arrow", INK) + head("arrow-gray", GRAY_DARK) + head("arrow-accent", ACCENT) + "</defs>"


def svg(width_pt: float, height_pt: float, body: list[str], title: str, desc: str) -> str:
    assert width_pt <= MAX_WIDTH_IN * PT_PER_IN + 0.5, "figure wider than 5.5 in"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width_pt:.1f}pt" height="{height_pt:.1f}pt" '
        f'viewBox="0 0 {width_pt:.1f} {height_pt:.1f}" role="img">'
        f"<title>{escape(title)}</title><desc>{escape(desc)}</desc>"
        + markers()
        + "".join(body)
        + "</svg>\n"
    )


def finish(src_svg: Path) -> None:
    """Write the PDF (print edition), then the outlined SVG (HTML edition) from that PDF.

    The SVG is outlined from the PDF with pdftocairo. Cairo's own SVG output (rsvg-convert -f svg)
    misplaces centered text: each label drifts right in proportion to its distance from the left
    edge (seen December 10, 2026 in Chrome and in rsvg). The PDF route places every glyph exactly.
    """
    rsvg, pdftocairo = shutil.which("rsvg-convert"), shutil.which("pdftocairo")
    if not rsvg or not pdftocairo:
        raise SystemExit("rsvg-convert and pdftocairo (poppler-utils) are required to build figures")
    out_svg = src_svg.with_name(src_svg.name.replace(".src.svg", ".svg"))
    out_pdf = src_svg.with_name(src_svg.name.replace(".src.svg", ".pdf"))
    # A fixed timestamp keeps the PDFs byte-stable, so an unchanged figure never shows up in a diff.
    env = {**os.environ, "SOURCE_DATE_EPOCH": os.environ.get("SOURCE_DATE_EPOCH", "1765411200")}
    subprocess.run([rsvg, "-f", "pdf", "-o", str(out_pdf), str(src_svg)], check=True, env=env)
    subprocess.run([pdftocairo, "-svg", str(out_pdf), str(out_svg)], check=True, env=env)
    carry_title(src_svg, out_svg)
    shrink_svg(out_svg)


def carry_title(src_svg: Path, out_svg: Path) -> None:
    """Copy the source's <title> and <desc> into the outlined SVG, which loses them, and mark it an image."""
    import re

    src = src_svg.read_text()
    meta = "".join(re.findall(r"<title>.*?</title>|<desc>.*?</desc>", src, flags=re.S))
    out = out_svg.read_text()
    out = re.sub(r"(<svg\b[^>]*?)>", lambda m: m.group(1) + ' role="img">' + meta, out, count=1)
    out_svg.write_text(out)


def shrink_svg(p: Path) -> None:
    """Round coordinates inside path data (d="...") to 0.01. Invisible on screen; fewer bytes.

    Only path data is touched. Transform matrices and positions keep full precision: rounding a
    scale such as 1.3333 to 1.3 moves every glyph in proportion to its distance from the origin.
    """
    import re

    def tidy(m: re.Match) -> str:
        d = re.sub(r"(-?\d+\.\d\d)\d+", r"\1", m.group(2))
        d = re.sub(r"(-?\d+)\.0+(?![\d])", r"\1", d)
        return m.group(1) + d + m.group(3)

    s = p.read_text()
    s = re.sub(r'(\sd=")([^"]*)(")', tidy, s)
    p.write_text(s)


def mpl_style() -> dict:
    """matplotlib rcParams for charts in this theme."""
    return {
        "font.family": FONT,
        "font.size": 9,
        "axes.edgecolor": INK,
        "axes.linewidth": 0.6,
        "axes.labelcolor": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": INK,
        "ytick.color": INK,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "svg.fonttype": "path",
        "figure.dpi": 72,
        "savefig.transparent": False,
        "savefig.facecolor": PAPER,
    }
