"""Shared look for GGS print forms: fonts, colours and the MOU-style header/footer."""
import os
import subprocess
from pathlib import Path
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parents[2]
for _n, _q in [('Body', 'DejaVu Sans'), ('Bold', 'DejaVu Sans:bold'),
               ('SerifBold', 'DejaVu Serif:bold'), ('SerifItalic', 'DejaVu Serif:italic')]:
    pdfmetrics.registerFont(TTFont(_n, subprocess.check_output(['fc-match', '-f', '%{file}', _q], text=True).strip()))
W, H = landscape(A4) if os.environ.get('GGS_LANDSCAPE') else A4  # set before importing
M = 54
CW = W - 2 * M
INK = HexColor('#2B2329'); PINK = HexColor('#A51750'); DEEP = HexColor('#5B0C30'); GOLD = HexColor('#C09440')
MUTED = HexColor('#6F6570'); LINE = HexColor('#DCCBD3'); PALE = HexColor('#FBF3F7'); WHITE = HexColor('#FFFFFF')
LOGO = ImageReader(str(ROOT / 'public/nempo-feed/assets/ggs-beauty-logo.png'))
TOP = H - 96 - 24


def furniture(c, right_title, right_sub, footer_center, footer_right):
    c.setFillColor(DEEP); c.rect(0, H - 92, W, 92, fill=1, stroke=0)
    c.setFillColor(PINK); c.rect(0, H - 92, W * .72, 92, fill=1, stroke=0)
    c.setFillColor(GOLD); c.rect(0, H - 96, W, 4, fill=1, stroke=0)
    c.setFillColor(WHITE); c.circle(M + 38, H - 46, 36, fill=1, stroke=0)
    c.drawImage(LOGO, M + 5, H - 79, width=66, height=66, mask='auto')
    c.setFillColor(WHITE); c.setFont('SerifBold', 20); c.drawString(M + 100, H - 45, 'GGS Beauty')
    c.setFont('Body', 8.5); c.drawString(M + 101, H - 63, 'GGS GANTENG GEULIS STUDIO  •  BARBERSHOP & SALON')
    c.setFillColor(HexColor('#F3D48A')); c.setFont('Bold', 7.5); c.drawRightString(W - M, H - 46, right_title)
    c.setFillColor(WHITE); c.setFont('Body', 7.5); c.drawRightString(W - M, H - 60, right_sub)
    c.setFillColor(PALE); c.rect(0, 0, W, 52, fill=1, stroke=0)
    c.setFillColor(GOLD); c.rect(0, 51, W, 1.2, fill=1, stroke=0)
    c.setFillColor(PINK); c.rect(0, 0, W, 5, fill=1, stroke=0)
    c.setFont('SerifItalic', 9); c.drawString(M, 24, 'Grooming is Better')
    c.setFillColor(MUTED); c.setFont('Body', 7.5); c.drawCentredString(W / 2, 24, footer_center)
    c.setFillColor(DEEP); c.setFont('Bold', 8); c.drawRightString(W - M, 24, footer_right)


def title(c, y, text, sub):
    c.setFillColor(DEEP); c.setFont('SerifBold', 21); c.drawCentredString(W / 2, y - 20, text)
    c.setFillColor(PINK); c.setFont('Bold', 9); c.drawCentredString(W / 2, y - 37, sub)
    c.setStrokeColor(GOLD); c.setLineWidth(1); c.line(W / 2 - 54, y - 48, W / 2 + 54, y - 48)
    return y - 48


def info(c, x, y, label, w, prefix=None):
    """Label, colon and a fill-in line ending at x + w."""
    c.setFillColor(INK); c.setFont('Body', 10); c.drawString(x, y, label)
    lw = pdfmetrics.stringWidth(label, 'Body', 10)
    c.drawString(x + lw + 4, y, ':')
    sx = x + lw + 12
    if prefix:
        c.setFont('Bold', 10); c.drawString(sx, y, prefix); sx += pdfmetrics.stringWidth(prefix, 'Bold', 10) + 5
    c.setStrokeColor(LINE); c.setLineWidth(.7); c.line(sx, y - 3, x + w, y - 3)


def section(c, y, text):
    c.setFillColor(PINK); c.rect(M, y - 9, 3, 11, fill=1, stroke=0)
    c.setFont('Bold', 9.5); c.drawString(M + 9, y - 7, text.upper())
    return y - 26


def signatures(c, y, left, right):
    for x, (small, big) in [(M + CW * .22, left), (W - M - CW * .22, right)]:
        c.setFillColor(MUTED); c.setFont('Body', 8.5); c.drawCentredString(x, y, small)
        c.setFillColor(PINK); c.setFont('Bold', 10); c.drawCentredString(x, y - 14, big)
        c.setStrokeColor(LINE); c.setLineWidth(.7); c.line(x - 78, y - 66, x + 78, y - 66)
        c.setFillColor(MUTED); c.setFont('Body', 9)
        c.drawString(x - 74, y - 79, '('); c.drawRightString(x + 74, y - 79, ')')
    return y - 79
