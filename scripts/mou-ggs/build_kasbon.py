"""Builds the printable GGS kasbon (employee cash-advance) register, A4: one sheet, many employees and dates.
Usage (from this folder): python build_kasbon.py <out.pdf>"""
import sys
from reportlab.pdfgen import canvas
from ggs_doc import *  # noqa: F401,F403

ROWS, ROW_H, HEAD_H, TOT_H = 18, 21, 26, 24
COLS = [('No.', 24), ('Tanggal', 70), ('Nama Karyawan', 140), ('Jumlah Kasbon (Rp)', 110), ('Status Bayar', 85), ('Paraf', 58)]
SX = M + sum(w for _, w in COLS[:4])
assert abs(sum(w for _, w in COLS) - CW) < 1

c = canvas.Canvas(sys.argv[1], pagesize=A4)
c.setTitle('GGS — Daftar Kasbon Karyawan'); c.setAuthor('GGS Ganteng Geulis Studio')
furniture(c, 'KASBON KARYAWAN', 'Daftar Peminjaman Uang',
          'Paraf Pemilik: ________     Paraf Pencatat: ________', 'Lembar ke: ______')
y = title(c, TOP, 'DAFTAR KASBON KARYAWAN', 'PEMINJAMAN UANG  •  GGS GANTENG GEULIS STUDIO') - 26
half = CW / 2 - 12
info(c, M, y, 'Bulan / Periode', half); info(c, M + CW / 2 + 12, y, 'Cabang', half)
y -= 20

top = y
c.setFillColor(PINK); c.roundRect(M, y - HEAD_H, CW, HEAD_H, 4, fill=1, stroke=0); c.rect(M, y - HEAD_H, CW, 6, fill=1, stroke=0)
x = M; c.setFillColor(WHITE); c.setFont('Bold', 8.6)
for label, w in COLS:
    c.drawCentredString(x + w / 2, y - 16.5, label); x += w
y -= HEAD_H
for r in range(ROWS):
    if r % 2:
        c.setFillColor(PALE); c.rect(M, y - ROW_H, CW, ROW_H, fill=1, stroke=0)
    c.setFillColor(MUTED); c.setFont('Body', 8.5); c.drawCentredString(M + COLS[0][1] / 2, y - ROW_H / 2 - 3, str(r + 1))
    cy = y - ROW_H / 2
    for bx, lab in ((SX + 7, 'Lunas'), (SX + 46, 'Belum')):
        c.setStrokeColor(PINK); c.setLineWidth(.7); c.rect(bx, cy - 3.5, 7, 7, fill=0, stroke=1)
        c.setFillColor(MUTED); c.setFont('Body', 7); c.drawString(bx + 9.5, cy - 2.5, lab)
    y -= ROW_H
rows_bottom = y
lx = M + sum(w for _, w in COLS[:3])
c.setFillColor(PALE); c.rect(M, y - TOT_H, CW, TOT_H, fill=1, stroke=0)
c.setFillColor(DEEP); c.setFont('Bold', 10); c.drawRightString(lx - 10, y - 16, 'TOTAL')
bottom = y - TOT_H
c.setStrokeColor(LINE); c.setLineWidth(.6)
for r in range(1, ROWS):
    c.line(M, top - HEAD_H - r * ROW_H, W - M, top - HEAD_H - r * ROW_H)
x = M
for i, (_, w) in enumerate(COLS[:-1]):
    x += w; c.line(x, top - HEAD_H, x, bottom if i in (2, 3) else rows_bottom)
c.setStrokeColor(PINK); c.setLineWidth(.9)
c.line(M, rows_bottom, W - M, rows_bottom); c.line(M, bottom, W - M, bottom)
c.line(M, top - HEAD_H, M, bottom); c.line(W - M, top - HEAD_H, W - M, bottom)
y = bottom - 13
c.setFillColor(MUTED); c.setFont('Body', 8)
c.drawString(M, y, 'Karyawan membubuhkan paraf saat menerima uang. Centang Status Bayar: Lunas / Belum.')
y -= 26
end = signatures(c, y, ('Mengetahui', 'PEMILIK USAHA'), ('Dicatat oleh', 'ADMIN'))
print('lowest y', round(end), '(footer top 52)')
assert end > 62
c.showPage(); c.save()
