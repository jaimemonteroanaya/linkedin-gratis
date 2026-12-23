#!/usr/bin/env python3
"""Build a LinkedIn carousel (4:5 PDF, one slide per page) from a JSON file.

Usage: python3 carousel_pdf.py slides.json carousel.pdf

{
  "footer": "Your Name",
  "accent": "#0A66C2",
  "slides": [
    {"title": "Cover promise", "body": ["Optional subtitle"]},
    {"title": "One idea", "body": ["Short line", "Short line"]},
    {"title": "Call to action", "body": ["Why act"]}
  ]
}
The first slide is drawn as the cover and the last one on the accent colour.
"""
import json
import os
import sys

from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

W, H, M = 1080, 1350, 96
DEJAVU = "/usr/share/fonts/truetype/dejavu/"


def load_fonts():
    regular, bold = DEJAVU + "DejaVuSans.ttf", DEJAVU + "DejaVuSans-Bold.ttf"
    if os.path.exists(regular) and os.path.exists(bold):
        pdfmetrics.registerFont(TTFont("Body", regular))
        pdfmetrics.registerFont(TTFont("Head", bold))
        return "Head", "Body"
    return "Helvetica-Bold", "Helvetica"


def fit(title, body, head, text, title_size, number):
    """Shrink both sizes together until the slide fits."""
    width, room = W - 2 * M, H - 2 * M - 120
    body_size = 46
    while title_size >= 48 and body_size >= 30:
        t_lines = simpleSplit(title, head, title_size, width)
        b_blocks = [simpleSplit(line, text, body_size, width) for line in body]
        height = len(t_lines) * title_size * 1.15
        if b_blocks:
            height += 56 + sum(len(b) * body_size * 1.35 + 22 for b in b_blocks)
        widest = max(
            [pdfmetrics.stringWidth(l, head, title_size) for l in t_lines]
            + [pdfmetrics.stringWidth(l, text, body_size) for b in b_blocks for l in b]
            + [0]
        )
        if height <= room and widest <= width:
            return t_lines, b_blocks, title_size, body_size, height
        title_size -= 4
        body_size -= 2
    sys.exit(f"Slide {number} has too much text. Shorten it or split it.")


def main(src, dst):
    with open(src, encoding="utf-8") as fh:
        data = json.load(fh)
    slides = data.get("slides") or []
    if not slides:
        sys.exit("No slides in the JSON file.")
    accent = HexColor(data.get("accent", "#0A66C2"))
    ink = HexColor("#16181D")
    footer = data.get("footer", "")
    head, text = load_fonts()
    pdf = canvas.Canvas(dst, pagesize=(W, H))
    total = len(slides)
    for i, slide in enumerate(slides, 1):
        cover, last = i == 1, i == total and total > 1
        pdf.setFillColor(accent if last else white)
        pdf.rect(0, 0, W, H, stroke=0, fill=1)
        colour = white if last else ink
        t_lines, b_blocks, t_size, b_size, height = fit(
            slide.get("title", ""), slide.get("body") or [], head, text,
            104 if cover else 76, i)
        y = (H + height) / 2
        if not last:
            pdf.setFillColor(accent)
            pdf.rect(M, min(y + 40, H - M), 140, 14, stroke=0, fill=1)
        pdf.setFillColor(colour)
        pdf.setFont(head, t_size)
        for line in t_lines:
            y -= t_size * 1.15
            pdf.drawString(M, y, line)
        if b_blocks:
            y -= 56
            pdf.setFont(text, b_size)
            for block in b_blocks:
                for line in block:
                    y -= b_size * 1.35
                    pdf.drawString(M, y, line)
                y -= 22
        pdf.setFont(text, 28)
        pdf.drawString(M, 56, footer)
        pdf.drawRightString(W - M, 56, f"{i}/{total}")
        pdf.showPage()
    pdf.save()
    print(f"{dst}: {total} slides")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
