"""Builds the printable GGS daily income register (pemasukan), A4 landscape.
Usage (from this folder): python build_pemasukan.py <out.pdf>"""
import os
import sys
os.environ['GGS_LANDSCAPE'] = '1'
from reportlab.pdfgen import canvas
from ggs_doc import *  # noqa: F401,F403

ROWS, ROW_H, HEAD_H, TOT_H = 13, 19, 24, 22
COLS = [('No.', 24), ('Pelanggan', 80), ('No. WA', 80), ('Layanan', 95), ('Karyawan', 66), ('Harga (Rp)', 64),
        ('Diskon (Rp)', 54), ('Metode Bayar', 124), ('Jumlah Bayar', 72), ('Keterangan', 75)]
PAY = 7  # index of the payment-method column
SX = M + sum(w for _, w in COLS[:PAY])
assert abs(sum(w for _, w in COLS) - CW) < 1

c = canvas.Canvas(sys.argv[1], pagesize=(W, H))
c.setTitle('GGS — Daftar Pemasukan'); c.setAuthor('GGS Ganteng Geulis Studio')
furniture(c, 'PEMASUKAN', 'Catatan Pendapatan Harian',
          'Paraf Pemilik: ________     Paraf Pencatat: ________', 'Lembar ke: ______')
y = title(c, TOP, 'DAFTAR PEMASUKAN', 'PENDAPATAN HARIAN  •  GGS GANTENG GEULIS STUDIO') - 26
half = CW / 2 - 12
info(c, M, y, 'Hari / Tanggal', half); info(c, M + CW / 2 + 12, y, 'Cabang', half)
y -= 20

top = y
c.setFillColor(PINK); c.roundRect(M, y - HEAD_H, CW, HEAD_H, 4, fill=1, stroke=0); c.rect(M, y - HEAD_H, CW, 6, fill=1, stroke=0)
x = M; c.setFillColor(WHITE); c.setFont('Bold', 7.8)
for label, w in COLS:
    c.drawCentredString(x + w / 2, y - 15.5, label); x += w
y -= HEAD_H
for r in range(ROWS):
    if r % 2:
        c.setFillColor(PALE); c.rect(M, y - ROW_H, CW, ROW_H, fill=1, stroke=0)
    c.setFillColor(MUTED); c.setFont('Body', 8.5); c.drawCentredString(M + COLS[0][1] / 2, y - ROW_H / 2 - 3, str(r + 1))
    cy = y - ROW_H / 2
    for bx, lab in ((SX + 7, 'Tunai'), (SX + 42, 'Transfer'), (SX + 88, 'QRIS')):
        c.setStrokeColor(PINK); c.setLineWidth(.7); c.rect(bx, cy - 3.5, 7, 7, fill=0, stroke=1)
        c.setFillColor(MUTED); c.setFont('Body', 7); c.drawString(bx + 9.5, cy - 2.5, lab)
    y -= ROW_H
rows_bottom = y
lx = M + sum(w for _, w in COLS[:PAY + 1])
c.setFillColor(PALE); c.rect(M, y - TOT_H, CW, TOT_H, fill=1, stroke=0)
c.setFillColor(DEEP); c.setFont('Bold', 10); c.drawRightString(lx - 10, y - 15, 'TOTAL PEMASUKAN')
bottom = y - TOT_H
c.setStrokeColor(LINE); c.setLineWidth(.6)
for r in range(1, ROWS):
    c.line(M, top - HEAD_H - r * ROW_H, W - M, top - HEAD_H - r * ROW_H)
x = M
for i, (_, w) in enumerate(COLS[:-1]):
    x += w; c.line(x, top - HEAD_H, x, bottom if i in (PAY, PAY + 1) else rows_bottom)
c.setStrokeColor(PINK); c.setLineWidth(.9)
c.line(M, rows_bottom, W - M, rows_bottom); c.line(M, bottom, W - M, bottom)
c.line(M, top - HEAD_H, M, bottom); c.line(W - M, top - HEAD_H, W - M, bottom)
y = bottom - 13
c.setFillColor(MUTED); c.setFont('Body', 8)
c.drawString(M, y, 'Jumlah Bayar = Harga − Diskon. Isi Diskon 0 bila tanpa diskon; tulis alasan diskon/promo atau catatan lain di Keterangan.')
print('lowest y', round(y), '(footer top 52)')
assert y > 62
c.showPage(); c.save()
