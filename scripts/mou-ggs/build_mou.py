"""Builds the GGS MOU A4 PDF. Usage: python scripts/mou-ggs/build_mou.py <out.pdf>
Wording lives in the CONTENT section; amounts and terms follow the owner's sample."""
import io, json, os, subprocess, sys
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parents[2]
OUT = sys.argv[1]
for name, q in [('Body', 'DejaVu Sans'), ('Bold', 'DejaVu Sans:bold'),
                ('SerifBold', 'DejaVu Serif:bold'), ('SerifItalic', 'DejaVu Serif:italic')]:
    pdfmetrics.registerFont(TTFont(name, subprocess.check_output(['fc-match', '-f', '%{file}', q], text=True).strip()))

W, H = A4
M = 54
CW = W - 2 * M
INK = HexColor('#2B2329'); PINK = HexColor('#A51750'); DEEP = HexColor('#5B0C30'); GOLD = HexColor('#C09440')
MUTED = HexColor('#6F6570'); LINE = HexColor('#DCCBD3'); PALE = HexColor('#FBF3F7'); WHITE = HexColor('#FFFFFF')
TOP = H - 96 - 24
BOTTOM = 52 + 22
BODY = ParagraphStyle('b', fontName='Body', fontSize=10, leading=16, textColor=INK, alignment=4)
LOGO = ImageReader(str(ROOT / 'public/nempo-feed/assets/ggs-beauty-logo.png'))
P1, P2 = 'PIHAK PERTAMA', 'PIHAK KEDUA'
OWNER = 'Imel Arga Wijaya'
EMP = json.loads(os.environ.get('GGS_EMP', '{}'))  # optional employee identity for Pihak Kedua


# ---------- drawing helpers: each takes (c, y) and returns the new y ----------
def para(c, y, text, x=M, w=None, gap=8):
    p = Paragraph(text, BODY)
    _, h = p.wrap(w or (W - M - x), 900)
    p.drawOn(c, x, y - h)
    return y - h - gap


def heading(c, y, n, title):
    c.setFillColor(PALE); c.roundRect(M, y - 26, CW, 26, 4, fill=1, stroke=0)
    c.setFillColor(PINK); c.roundRect(M, y - 26, 60, 26, 4, fill=1, stroke=0)
    c.setFillColor(WHITE); c.setFont('Bold', 8.5); c.drawCentredString(M + 30, y - 16.2, f'PASAL {n}')
    c.setFillColor(INK); c.setFont('Bold', 11.5); c.drawString(M + 74, y - 17.2, title)
    return y - 26 - 12


def item(c, y, marker, text, indent=0, gap=6):
    x = M + 6 + indent
    c.setFillColor(PINK); c.setFont('Bold', 10); c.drawString(x, y - 11.6, marker)
    return para(c, y, text, x=x + 20, gap=gap)


def rows(c, y, pairs, x=M + 46, colon=96):
    for label, value in pairs:
        c.setFillColor(INK); c.setFont('Body', 10); c.drawString(x, y - 11.6, label)
        c.drawString(x + colon, y - 11.6, ':')
        c.setFont('Bold', 10); c.drawString(x + colon + 10, y - 11.6, value)
        y -= 17
    return y - 3


def field(c, y, label, lines=1, value=None):
    c.setFillColor(INK); c.setFont('Body', 10); c.drawString(M + 10, y - 13, label)
    c.drawString(M + 84, y - 13, ':')
    vals = value if isinstance(value, list) else [value]
    for i in range(lines):
        if i < len(vals) and vals[i]:
            c.setFont('Bold', 10); c.drawString(M + 96, y - 13, vals[i])
        else:
            c.setStrokeColor(LINE); c.setLineWidth(.7); c.line(M + 96, y - 16, W - M, y - 16)
        y -= 20
    return y


def party(c, y, name, role):
    c.setFont('Bold', 10); c.setFillColor(PINK); c.drawString(M, y - 11, name)
    w = pdfmetrics.stringWidth(name, 'Bold', 10)
    c.setFillColor(INK); c.drawString(M + w + 5, y - 11, f'— {role}')
    return y - 19


# ---------- CONTENT ----------
def b_title(c, y):
    c.setFillColor(DEEP); c.setFont('SerifBold', 21); c.drawCentredString(W / 2, y - 20, 'PERJANJIAN KERJA')
    c.setFillColor(PINK); c.setFont('Bold', 9)
    c.drawCentredString(W / 2, y - 37, 'KARYAWAN BARBERSHOP & SALON')
    c.drawCentredString(W / 2, y - 50, 'GGS GANTENG GEULIS STUDIO')
    c.setStrokeColor(GOLD); c.setLineWidth(1); c.line(W / 2 - 54, y - 61, W / 2 + 54, y - 61)
    return y - 61


def b_parties(c, y):
    y = para(c, y, 'Pada hari ini, Selasa, tanggal 1 bulan Desember tahun 2026, '
                   'yang bertanda tangan di bawah ini:', gap=12)
    y = party(c, y, P1, 'Pemilik Usaha')
    y = field(c, y, 'Nama', value=OWNER)
    y = field(c, y, 'Nama Usaha', value='GGS Ganteng Geulis Studio')
    y = field(c, y, 'Alamat', lines=2, value='Jl. Cimanuk No.309, Garut')
    y -= 8
    y = party(c, y, P2, 'Karyawan GGS Beauty')
    y = field(c, y, 'Nama', value=EMP.get('nama'))
    y = field(c, y, 'Jabatan', value=EMP.get('jabatan'))
    y = field(c, y, 'No. KTP', value=EMP.get('nik'))
    y = field(c, y, 'Alamat', lines=2, value=EMP.get('alamat', []))
    y -= 8
    return para(c, y, f'{P1} dan {P2} sepakat mengadakan perjanjian kerja dengan ketentuan sebagai berikut:', gap=0)


def pasal(n, title, body):
    def draw(c, y):
        y = heading(c, y, n, title)
        return body(c, y)
    return draw


def numbered(*texts):
    def body(c, y):
        for i, t in enumerate(texts, 1):
            y = item(c, y, f'{i}.', t)
        return y + 6
    return body


def p5(c, y):
    y = item(c, y, '1.', 'Penghasilan Karyawan menggunakan sistem bagi hasil, sedangkan penghasilan Admin menggunakan sistem gaji.')
    y = item(c, y, '2.', 'Pembagian hasil ditetapkan sebagai berikut:', gap=3)
    y = rows(c, y, [('Pemilik Usaha', '__________ %'), ('Karyawan', '__________ %')])
    y = item(c, y, '3.', 'Pembagian hasil dilakukan secara terbuka dan jelas.')
    y = item(c, y, '4.', 'Ketentuan gaji Admin adalah sebagai berikut:', gap=3)
    y = rows(c, y, [('Gaji pokok', 'Rp ____________________'), ('Uang insentif', 'Rp ____________________'),
                    ('Uang makan', 'Rp ______________ per hari (masuk kerja)')])
    return y + 3


def p6(c, y):
    y = para(c, y, f'{P2} dilarang:', gap=5)
    return numbered('Melakukan tindakan yang merugikan usaha.',
                    'Mengalihkan atau membawa pelanggan tanpa izin.',
                    'Melanggar etika dan aturan kerja (SOP).')(c, y)


def p7(c, y):
    y = item(c, y, '1.', 'Setiap pelanggaran terhadap perjanjian ini dikenai sanksi.')
    y = item(c, y, '2.', 'Sanksi dapat berupa:', gap=3)
    for m, t in [('a.', 'teguran;'), ('b.', 'pemotongan bagi hasil;'), ('c.', 'denda;'), ('d.', 'pemberhentian kerja.')]:
        y = item(c, y, m, t, indent=20, gap=2)
    return y + 2


def p9(c, y):
    y = para(c, y, 'Perjanjian ini dibuat oleh kedua belah pihak tanpa paksaan dari pihak mana pun, dalam rangkap 2 (dua) '
                   'yang mempunyai kekuatan hukum yang sama, dan berlaku sejak ditandatangani.', gap=16)
    y = para(c, y, 'Tempat, tanggal : Garut, 1 Desember 2026', gap=22)
    lx, rx = M + CW * .22, W - M - CW * .22
    for x, a, b in [(lx, P1, 'Pemilik Usaha'), (rx, P2, 'Karyawan GGS Beauty')]:
        c.setFillColor(PINK); c.setFont('Bold', 10); c.drawCentredString(x, y - 10, a)
        c.setFillColor(MUTED); c.setFont('Body', 8.5); c.drawCentredString(x, y - 24, b)
    c.setStrokeColor(GOLD); c.setLineWidth(.6); c.setDash(2, 2)
    c.rect(rx - 62, y - 92, 50, 42, fill=0, stroke=1); c.setDash()
    c.setFillColor(MUTED); c.setFont('Body', 7); c.drawCentredString(rx - 37, y - 73, 'Meterai')
    y -= 104
    c.setStrokeColor(LINE); c.setLineWidth(.7); c.setFillColor(MUTED); c.setFont('Body', 9)
    for x in (lx, rx):
        c.line(x - 78, y, x + 78, y)
        c.drawString(x - 74, y - 13, '('); c.drawRightString(x + 74, y - 13, ')')
    c.setFillColor(INK); c.setFont('Bold', 9); c.drawCentredString(lx, y - 13, OWNER)
    if EMP.get('nama'):
        c.setFillColor(INK); c.setFont('Bold', 9); c.drawCentredString(rx, y - 13, EMP['nama'])
    y -= 46
    c.setFillColor(INK); c.setFont('Bold', 9); c.drawCentredString(W / 2, y, 'SAKSI (OPSIONAL)')
    y -= 54
    c.line(W / 2 - 78, y, W / 2 + 78, y)
    c.setFillColor(MUTED); c.setFont('Body', 9)
    c.drawString(W / 2 - 74, y - 13, '('); c.drawRightString(W / 2 + 74, y - 13, ')')
    return y - 16


BLOCKS = [  # (pasal number or None, draw function)
    (None, b_title),
    (None, b_parties),
    (1, pasal(1, 'Pekerjaan', numbered(
        f'{P2} bekerja sebagai karyawan GGS Beauty di GGS Ganteng Geulis Studio dengan jabatan sebagaimana tercantum di atas.',
        f'{P2} wajib melayani pelanggan dengan baik dan mematuhi peraturan yang berlaku.'))),
    (2, pasal(2, 'Jam Kerja', numbered(
        'Jam masuk: pukul 09.00–21.00 WIB.',
        'Jam kerja disesuaikan dengan jadwal piket masing-masing.',
        f'{P2} wajib hadir tepat waktu sesuai dengan jadwal.',
        'Keterlambatan lebih dari 15 (lima belas) menit dikenai pemotongan upah sesuai ketentuan.'))),
    (3, pasal(3, 'Libur', numbered(
        f'{P2} berhak atas libur 1 (satu) hari dalam 1 (satu) minggu.',
        'Jadwal libur ditentukan bersama sesuai dengan kebutuhan operasional.'))),
    (4, pasal(4, 'Izin', numbered(
        f'{P2} wajib meminta izin apabila tidak masuk kerja.',
        'Izin disampaikan paling lambat 1 (satu) hari sebelumnya.',
        'Tidak masuk kerja tanpa izin dianggap sebagai pelanggaran.',
        'Tidak masuk kerja tanpa izin dikenai pemotongan gaji sesuai ketentuan.'))),
    (5, pasal(5, 'Sistem Bagi Hasil dan Gaji', p5)),
    (6, pasal(6, 'Hak dan Kewajiban', numbered(
        f'{P1} wajib membayarkan bagi hasil atau gaji {P2} sesuai dengan Pasal 5.',
        f'{P1} wajib menyediakan tempat, peralatan, dan perlengkapan kerja yang layak.',
        f'{P2} berhak menerima penghasilan dan hari libur sesuai dengan perjanjian ini.',
        f'{P2} wajib bekerja dengan jujur, menjaga kebersihan dan kerapian tempat kerja, serta menjaga nama baik usaha.'))),
    (7, pasal(7, 'Larangan', p6)),
    (8, pasal(8, 'Kerahasiaan dan Aset Usaha', numbered(
        f'{P2} wajib menjaga kerahasiaan data pelanggan dan informasi usaha lainnya.',
        f'{P2} wajib merawat peralatan dan perlengkapan milik usaha serta menggunakannya hanya untuk keperluan kerja.',
        f'Peralatan dan perlengkapan milik usaha wajib dikembalikan kepada {P1} saat hubungan kerja berakhir.'))),
    (9, pasal(9, 'Sanksi', p7)),
    (10, pasal(10, 'Masa Kontrak', numbered(
        'Perjanjian ini berlaku selama 1 (satu) tahun, terhitung sejak tanggal 1 Desember 2026 '
        'sampai dengan tanggal 1 Desember 2027.',
        'Perjanjian ini dapat diperpanjang atas kesepakatan kedua belah pihak.',
        f'Apabila {P2} berhenti bekerja sebelum masa kontrak berakhir, {P2} dikenai denda sebesar '
        'Rp2.000.000 (dua juta rupiah).'))),
    (11, pasal(11, 'Pengakhiran Perjanjian', numbered(
        f'Perjanjian ini berakhir apabila masa kontrak habis dan tidak diperpanjang, kedua belah pihak sepakat '
        f'mengakhirinya, atau {P2} diberhentikan sesuai dengan Pasal 9.',
        f'Apabila {P2} berhenti bekerja sebelum masa kontrak berakhir, berlaku ketentuan denda dalam Pasal 10.',
        'Saat perjanjian berakhir, kedua belah pihak menyelesaikan hak dan kewajiban masing-masing yang masih tersisa.'))),
    (12, pasal(12, 'Penyelesaian Perselisihan', numbered(
        'Perselisihan yang timbul dari perjanjian ini diselesaikan terlebih dahulu secara musyawarah untuk mufakat.',
        'Hal-hal yang belum diatur dalam perjanjian ini ditetapkan kemudian atas kesepakatan kedua belah pihak.'))),
    (13, pasal(13, 'Penutup', p9)),
]


# ---------- page furniture ----------
def furniture(c, n, total, label):
    c.setFillColor(DEEP); c.rect(0, H - 92, W, 92, fill=1, stroke=0)
    c.setFillColor(PINK); c.rect(0, H - 92, W * .72, 92, fill=1, stroke=0)
    c.setFillColor(GOLD); c.rect(0, H - 96, W, 4, fill=1, stroke=0)
    c.setFillColor(WHITE); c.circle(M + 38, H - 46, 36, fill=1, stroke=0)
    c.drawImage(LOGO, M + 5, H - 79, width=66, height=66, mask='auto')
    c.setFillColor(WHITE); c.setFont('SerifBold', 20); c.drawString(M + 100, H - 45, 'GGS Beauty')
    c.setFont('Body', 8.5); c.drawString(M + 101, H - 63, 'GGS GANTENG GEULIS STUDIO  •  BARBERSHOP & SALON')
    c.setFillColor(HexColor('#F3D48A')); c.setFont('Bold', 7.5); c.drawRightString(W - M, H - 46, 'PERJANJIAN KERJA')
    c.setFillColor(WHITE); c.setFont('Body', 7.5); c.drawRightString(W - M, H - 60, label)
    c.setFillColor(PALE); c.rect(0, 0, W, 52, fill=1, stroke=0)
    c.setFillColor(GOLD); c.rect(0, 51, W, 1.2, fill=1, stroke=0)
    c.setFillColor(PINK); c.rect(0, 0, W, 5, fill=1, stroke=0)
    c.setFont('SerifItalic', 9); c.drawString(M, 24, 'Grooming is Better')
    c.setFillColor(MUTED); c.setFont('Body', 7.5)
    c.drawCentredString(W / 2, 24, 'Paraf Pihak Pertama: ________     Paraf Pihak Kedua: ________')
    c.setFillColor(DEEP); c.setFont('Bold', 8); c.drawRightString(W - M, 24, f'Halaman {n} dari {total}')


# ---------- layout: measure, paginate, draw ----------
scratch = canvas.Canvas(io.BytesIO(), pagesize=A4)
GAP = 16
heights = [1000 - fn(scratch, 1000) for _, fn in BLOCKS]
pages, cur, used = [], [], 0
for i, h in enumerate(heights):
    need = h + (GAP if cur else 0)
    if cur and used + need > TOP - BOTTOM:
        pages.append(cur); cur, used, need = [], 0, h
    cur.append(i); used += need
pages.append(cur)

c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle('MOU GGS — Perjanjian Kerja Karyawan'); c.setAuthor('GGS Ganteng Geulis Studio')
for n, idxs in enumerate(pages, 1):
    nums = [BLOCKS[i][0] for i in idxs if BLOCKS[i][0]]
    label = f'Pasal {nums[0]}–{nums[-1]}' if len(nums) > 1 else f'Pasal {nums[0]}'
    if n == 1:
        label = 'Identitas & ' + label
    furniture(c, n, len(pages), label)
    free = TOP - BOTTOM - sum(heights[i] for i in idxs) - GAP * (len(idxs) - 1)
    extra = min(16, free / max(1, len(idxs) - 1)) if n < len(pages) else 0
    y = TOP
    for i in idxs:
        y = BLOCKS[i][1](c, y) - GAP - extra
    c.showPage()
c.save()
print(len(pages), [[BLOCKS[i][0] for i in p] for p in pages], [round(h) for h in heights])
