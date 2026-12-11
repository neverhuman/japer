"""Render the proposed vector wrap for the audited white-paper proof."""
from pathlib import Path

from reportlab.lib.colors import CMYKColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

BOOK = Path(__file__).resolve().parents[4]
OUT = BOOK / "build/production-audit"
PAGES = 538
BACK = 7.125 * 72
HEIGHT = 738
INK = CMYKColor(.87, .63, .48, .55)
PAPER = CMYKColor(.025, .025, .055, 0)
AMBER = CMYKColor(0, .36, .95, 0)
SLATE = CMYKColor(.30, .20, .19, 0)


def label(doc, x, y, value, size, font="Lato-Regular", color=PAPER):
    doc.setFillColor(color)
    doc.setFont(font, size)
    doc.drawString(x, y, value)


def line(doc, coords, color, weight):
    path = doc.beginPath()
    path.moveTo(*coords[0])
    for point in coords[1:]:
        path.lineTo(*point)
    doc.setLineWidth(weight)
    doc.setStrokeColor(color)
    doc.drawPath(path)


def render(out=OUT, pages=PAGES):
    out.mkdir(parents=True, exist_ok=True)
    spine = (pages + pages % 2) * 0.002252 * 72
    front = BACK + spine
    width = front + BACK
    for face in ("Lato-Regular", "Lato-Bold", "Lato-Heavy"):
        pdfmetrics.registerFont(TTFont(face, f"/usr/share/fonts/truetype/lato/{face}.ttf"))
    doc = Canvas(str(out / "cover-direction.pdf"), pagesize=(width, HEIGHT), invariant=1, initialFontName="Lato-Regular")
    doc.setTitle("The Last Commit | proposed cover")
    doc.setFillColor(INK)
    doc.rect(0, 0, width, HEIGHT, fill=1, stroke=0)
    x = front + 43
    label(doc, x, 626, "The Last", 85, "Lato-Heavy")
    label(doc, x-2, 535, "Commit", 116, "Lato-Heavy")
    label(doc, x+3, 464, "Agentic Engineering from the First Agent", 20)
    label(doc, x+3, 438, "to the Autonomous Fleet", 20)
    # Six paths diverge and rejoin at the release decision.
    doc.setLineJoin(1)
    doc.setLineCap(1)
    for index, offset in enumerate((92, 61, 31, -31, -61, -92)):
        a = front + 70 + (index % 3)*14
        b = front + 320 - (index % 3)*8
        line(doc, [(a-24,252), (a+abs(offset),252+offset),
                   (b,252+offset), (b+abs(offset),252)], SLATE, 1.65)
    line(doc, [(front+43,252),(front+425,252)], AMBER, 4)
    for xx in (front+43, front+425):
        doc.setFillColor(INK)
        doc.setStrokeColor(AMBER)
        doc.setLineWidth(4)
        doc.circle(xx,252,7,fill=1,stroke=1)
    label(doc, x, 68, "Jepson Taylor", 27, "Lato-Bold")
    label(doc, 52, 608, "The job turned green", 35, "Lato-Heavy")
    label(doc, 52, 568, "at 5:58.", 35, "Lato-Heavy", AMBER)
    label(doc, 52, 515, "The export arrived", 35, "Lato-Heavy")
    label(doc, 52, 475, "at 6:07.", 35, "Lato-Heavy", AMBER)
    for i, part in enumerate((
        "In the book’s constructed case, a customer needs an",
        "export by six. Which clock would you trust before",
        "letting an agent ship the next change?",
        "",
        "Follow that service from the first work order through",
        "release and rollback. Learn to write the acceptance",
        "check, decide who can stop a release, and count what",
        "it costs to find out whether a change worked.",
    )):
        label(doc, 53, 399-i*23, part, 16)
    doc.saveState()
    doc.translate(BACK+spine/2, HEIGHT-53)
    doc.rotate(-90)
    label(doc, 0,-8,"The Last Commit",27,"Lato-Heavy")
    label(doc, 486,-6,"Jepson Taylor",19)
    doc.restoreState()
    doc.save()


if __name__ == "__main__":
    render()
