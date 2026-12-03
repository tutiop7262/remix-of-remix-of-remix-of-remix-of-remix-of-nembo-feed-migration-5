"""Builds the printable GGS profit-sharing sheet (A4). Usage: python scripts/mou-ggs/build_bagi_hasil.py <out.pdf>
Header/footer mirror build_mou.py so both documents look like one set."""
import subprocess, sys
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parents[2]
for name, q in [('Body', 'DejaVu Sans'), ('Bold', 'DejaVu Sans:bold'),
                ('SerifBold', 'DejaVu Serif:bold'), ('SerifItalic', 'DejaVu Serif:italic')]:
    pdfmetrics.registerFont(TTFont(name, subprocess.check_output(['fc-match', '-f', '%{file}', q], text=True).strip()))
W, H = A4
M = 54
CW = W - 2 * M
INK = HexColor('#2B2329'); PINK = HexColor('#A51750'); DEEP = HexColor('#5B0C30'); GOLD = HexColor('#C09440')
MUTED = HexColor('#6F6570'); LINE = HexColor('#DCCBD3'); PALE = HexColor('#FBF3F7'); WHITE = HexColor('#FFFFFF')
LOGO = ImageReader(str(ROOT / 'public/nempo-feed/assets/ggs-beauty-logo.png'))
ROWS = 15
ROW_H = 22.5
COLS = [('No.', 28), ('Layanan', 221), ('Harga (Rp)', 90), ('Persen', 54), ('Dapatnya (Rp)', 94)]
assert sum(w for _, w in COLS) == CW - .28 or abs(sum(w for _, w in COLS) - CW) < 1, (sum(w for _, w in COLS), CW)

c = canvas.Canvas(sys.argv[1], pagesize=A4)
c.setTitle('GGS — Lembar Pembagian Hasil'); c.setAuthor('GGS Ganteng Geulis Studio')

# header (same as MOU)
c.setFillColor(DEEP); c.rect(0, H - 92, W, 92, fill=1, stroke=0)
c.setFillColor(PINK); c.rect(0, H - 92, W * .72, 92, fill=1, stroke=0)
c.setFillColor(GOLD); c.rect(0, H - 96, W, 4, fill=1, stroke=0)
c.setFillColor(WHITE); c.circle(M + 38, H - 46, 36, fill=1, stroke=0)
c.drawImage(LOGO, M + 5, H - 79, width=66, height=66, mask='auto')
c.setFillColor(WHITE); c.setFont('SerifBold', 20); c.drawString(M + 100, H - 45, 'GGS Beauty')
c.setFont('Body', 8.5); c.drawString(M + 101, H - 63, 'GGS GANTENG GEULIS STUDIO  •  BARBERSHOP & SALON')
c.setFillColor(HexColor('#F3D48A')); c.setFont('Bold', 7.5); c.drawRightString(W - M, H - 46, 'PEMBAGIAN HASIL')
c.setFillColor(WHITE); c.setFont('Body', 7.5); c.drawRightString(W - M, H - 60, 'Lembar Isian')
# footer (same as MOU)
c.setFillColor(PALE); c.rect(0, 0, W, 52, fill=1, stroke=0)
c.setFillColor(GOLD); c.rect(0, 51, W, 1.2, fill=1, stroke=0)
c.setFillColor(PINK); c.rect(0, 0, W, 5, fill=1, stroke=0)
c.setFont('SerifItalic', 9); c.drawString(M, 24, 'Grooming is Better')
c.setFillColor(MUTED); c.setFont('Body', 7.5)
c.drawCentredString(W / 2, 24, 'Paraf Pemilik: ________     Paraf Karyawan: ________')
c.setFillColor(DEEP); c.setFont('Bold', 8); c.drawRightString(W - M, 24, 'Lembar ke: ______')

# title
y = H - 96 - 24
c.setFillColor(DEEP); c.setFont('SerifBold', 21); c.drawCentredString(W / 2, y - 20, 'LEMBAR PEMBAGIAN HASIL')
c.setFillColor(PINK); c.setFont('Bold', 9); c.drawCentredString(W / 2, y - 37, 'GGS GANTENG GEULIS STUDIO')
c.setStrokeColor(GOLD); c.setLineWidth(1); c.line(W / 2 - 54, y - 48, W / 2 + 54, y - 48)
y -= 48 + 26

# info fields, two columns
def info(x, yy, label, w):
    c.setFillColor(INK); c.setFont('Body', 10); c.drawString(x, yy, label)
    lw = pdfmetrics.stringWidth(label, 'Body', 10)
    c.drawString(x + lw + 4, yy, ':')
    c.setStrokeColor(LINE); c.setLineWidth(.7); c.line(x + lw + 12, yy - 3, x + w, yy - 3)
half = CW / 2 - 12
info(M, y, 'Nama Karyawan', half); info(M + CW / 2 + 12, y, 'Jabatan', half)
y -= 24
info(M, y, 'Tanggal / Periode', half); info(M + CW / 2 + 12, y, 'Cabang', half)
y -= 22

# table
HEAD_H = 26
top = y
c.setFillColor(PINK); c.roundRect(M, y - HEAD_H, CW, HEAD_H, 4, fill=1, stroke=0)
c.rect(M, y - HEAD_H, CW, 6, fill=1, stroke=0)  # square off the bottom corners
x = M
c.setFillColor(WHITE); c.setFont('Bold', 8.8)
for label, w in COLS:
    c.drawCentredString(x + w / 2, y - 16.5, label); x += w
y -= HEAD_H
for r in range(ROWS):
    if r % 2:
        c.setFillColor(PALE); c.rect(M, y - ROW_H, CW, ROW_H, fill=1, stroke=0)
    c.setFillColor(MUTED); c.setFont('Body', 8.5); c.drawCentredString(M + COLS[0][1] / 2, y - ROW_H / 2 - 3, str(r + 1))
    # faint "%" hint at the right of the percent cell
    px = M + sum(w for _, w in COLS[:4])
    c.setFillColor(HexColor('#B9AEB6')); c.drawRightString(px - 6, y - ROW_H / 2 - 3, '%')
    y -= ROW_H
# total row
TOT_H = 26
lx = M + sum(w for _, w in COLS[:2])
c.setFillColor(PALE); c.rect(M, y - TOT_H, CW, TOT_H, fill=1, stroke=0)
c.setFillColor(DEEP); c.setFont('Bold', 10); c.drawRightString(lx - 10, y - 17, 'TOTAL')
bottom = y - TOT_H
# grid
c.setStrokeColor(LINE); c.setLineWidth(.6)
yy = top - HEAD_H
for r in range(ROWS + 1):
    c.line(M, yy, W - M, yy); yy -= ROW_H if r < ROWS else 0
x = M
for i, (_, w) in enumerate(COLS[:-1]):
    x += w
    c.line(x, top - HEAD_H, x, bottom if i >= 1 else y)
c.setStrokeColor(PINK); c.setLineWidth(.9)
c.line(M, bottom, W - M, bottom); c.line(M, top - HEAD_H, M, bottom); c.line(W - M, top - HEAD_H, W - M, bottom)
c.line(M, y, W - M, y)
y = bottom - 12
c.setFillColor(MUTED); c.setFont('Body', 8)
c.drawString(M, y - 4, 'Cara hitung:  Dapatnya = Harga × Persen.')
y -= 30

# signatures
lxc, rxc = M + CW * .22, W - M - CW * .22
for xx, a, b in [(lxc, 'PEMILIK USAHA', 'Mengetahui'), (rxc, 'KARYAWAN', 'Menerima')]:
    c.setFillColor(MUTED); c.setFont('Body', 8.5); c.drawCentredString(xx, y, b)
    c.setFillColor(PINK); c.setFont('Bold', 10); c.drawCentredString(xx, y - 14, a)
    c.setStrokeColor(LINE); c.setLineWidth(.7); c.line(xx - 78, y - 70, xx + 78, y - 70)
    c.setFillColor(MUTED); c.setFont('Body', 9)
    c.drawString(xx - 74, y - 83, '('); c.drawRightString(xx + 74, y - 83, ')')
print('lowest y', y - 83, 'footer top 52')
c.showPage(); c.save()
