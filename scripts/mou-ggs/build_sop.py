"""Builds the GGS SOP + Visi, Misi & Budaya Kerja handbook, A4, auto-paginated.
Usage (from this folder): python build_sop.py <out.pdf>. Wording follows the owner's printed SOP."""
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from ggs_doc import *  # noqa: F401,F403

BOTTOM = 52 + 22
BODY = ParagraphStyle('b', fontName='Body', fontSize=10, leading=15, textColor=INK, alignment=4)
QUOTE = ParagraphStyle('q', parent=BODY, fontName='SerifItalic', fontSize=11.5, leading=17, textColor=DEEP, alignment=1)


def para(c, y, text, x=M, gap=6, style=BODY):
    p = Paragraph(text, style); _, h = p.wrap(W - M - x, 900); p.drawOn(c, x, y - h); return y - h - gap


def head(c, y, mark, text):
    c.setFillColor(PALE); c.roundRect(M, y - 26, CW, 26, 4, fill=1, stroke=0)
    c.setFillColor(PINK); c.roundRect(M, y - 26, 30, 26, 4, fill=1, stroke=0)
    c.setFillColor(WHITE); c.setFont('Bold', 10); c.drawCentredString(M + 15, y - 16.5, mark)
    c.setFillColor(INK); c.setFont('Bold', 11.5); c.drawString(M + 42, y - 17.2, text)
    return y - 38


def sub(c, y, text):
    c.setFillColor(PINK); c.rect(M + 6, y - 11, 3, 12, fill=1, stroke=0)
    c.setFillColor(DEEP); c.setFont('Bold', 10.5); c.drawString(M + 15, y - 9.5, text)
    return y - 20


def items(lst, numbered=True, indent=0):
    def draw(c, y):
        for i, t in enumerate(lst, 1):
            x = M + 10 + indent
            c.setFillColor(PINK); c.setFont('Bold', 10)
            c.drawString(x, y - 11, f'{i}.' if numbered else '•')
            y = para(c, y, t, x=x + 18, gap=3)
        return y - 4
    return draw


def block(*parts):
    def draw(c, y):
        for p in parts: y = p(c, y)
        return y
    return draw


def H_(mark, text): return lambda c, y: head(c, y, mark, text)
def S_(text): return lambda c, y: sub(c, y, text)
def P_(text, style=BODY, x=M): return lambda c, y: para(c, y, text, x=x, style=style)


def part_title(text, subt):
    return lambda c, y: title(c, y, text, subt) - 22


BLOCKS = [
    (True, part_title('SOP BARBERSHOP & SALON', 'STANDAR OPERASIONAL  •  GGS GANTENG GEULIS STUDIO')),
    (False, block(H_('A', 'Identitas Usaha'), items([
        '<b>Nama Usaha:</b> GGS – Ganteng Geulis Studio', '<b>Bidang:</b> Jasa Grooming, Barber &amp; Salon',
        '<b>Tagline:</b> <i>Grooming is Better</i>'], numbered=False), S_('Core Value GGS'), items([
        '<b>Antusias Bekerja</b> – bekerja dengan semangat, positif, dan proaktif.',
        '<b>Integritas</b> – jujur, disiplin, dan bertanggung jawab.',
        '<b>Melayani</b> – mengutamakan kepuasan dan kenyamanan pelanggan.']))),
    (False, block(H_('B', 'Tujuan SOP'), items([
        'Menjamin kualitas layanan yang konsisten.', 'Menciptakan pelayanan yang profesional dan ramah.',
        'Menjaga kebersihan, keamanan, dan kenyamanan.', 'Menjadi pedoman kerja bagi seluruh tim GGS.']))),
    (False, block(H_('C', 'Standar Sikap & Etika Kerja'), items([
        'Datang tepat waktu dan siap bekerja.', 'Berpenampilan rapi, bersih, dan wangi.',
        'Menyapa pelanggan dengan senyum dan bahasa yang sopan.', 'Tidak bermain HP saat melayani pelanggan.',
        'Menghormati rekan kerja dan pelanggan.', 'Menjunjung tinggi nilai <b>Antusias, Integritas, dan Melayani</b>.']))),
    (False, block(H_('D', 'SOP Operasional Harian'), S_('1. Pembukaan Toko'), items([
        'Datang minimal 15 menit sebelum jam buka.', 'Membersihkan area kerja, kursi, cermin, dan lantai.',
        'Mensterilkan alat (clipper, gunting, sisir, razor).', 'Memeriksa ketersediaan produk dan alat.',
        'Menyalakan musik dan pengharum ruangan.'], numbered=False))),
    (False, block(S_('2. Pelayanan Pelanggan'), items([
        'Menyapa pelanggan dengan ramah: <i>“Selamat datang di GGS – Ganteng Geulis Studio.”</i>',
        'Menanyakan kebutuhan dan model rambut yang diinginkan.', 'Memberikan saran sesuai bentuk wajah dan keinginan pelanggan.',
        'Mengonfirmasi harga dan layanan sebelum mulai.', 'Melayani dengan fokus dan profesional.',
        'Menanyakan kenyamanan pelanggan selama proses.', 'Menyelesaikan grooming dengan rapi dan detail.']))),
    (False, block(S_('3. Penggunaan Alat'), items([
        'Alat wajib disterilkan sebelum dan sesudah dipakai.', 'Handuk diganti untuk setiap pelanggan.',
        'Razor bersifat sekali pakai (disposable).', 'Clipper dibersihkan dari sisa rambut setelah digunakan.',
        'Alat yang rusak wajib dilaporkan kepada penanggung jawab.'], numbered=False))),
    (False, block(S_('4. Kebersihan & Kesehatan'), items([
        'Mencuci tangan sebelum dan sesudah melayani.', 'Menggunakan masker bila diperlukan.',
        'Area kerja selalu bersih dan bebas dari sisa rambut.', 'Sampah dibuang pada tempatnya.',
        'Toilet dan wastafel selalu dijaga kebersihannya.'], numbered=False))),
    (False, block(S_('5. Transaksi & Pembayaran'), items([
        'Menyebutkan total biaya dengan jelas.', 'Menerima pembayaran tunai maupun non-tunai.',
        'Mengucapkan terima kasih setelah transaksi.', 'Mencatat transaksi harian dengan jujur.'], numbered=False))),
    (False, block(S_('6. Penanganan Komplain'), items([
        'Mendengarkan keluhan dengan tenang.', 'Meminta maaf tanpa menyalahkan pelanggan.',
        'Menawarkan solusi (perbaikan atau penyesuaian).', 'Melaporkan kepada penanggung jawab bila diperlukan.',
        'Tetap menjaga sikap ramah dan profesional.']))),
    (False, block(S_('7. Penutupan Toko'), items([
        'Membersihkan seluruh area kerja.', 'Mensterilkan semua alat.', 'Mematikan listrik dan air.',
        'Mengamankan uang dan alat.', 'Melakukan evaluasi singkat pelayanan hari itu.'], numbered=False))),
    (False, block(H_('E', 'Penutup'), P_('SOP ini wajib dipahami dan dijalankan oleh seluruh tim <b>GGS – Ganteng Geulis Studio</b> '
        'sebagai bentuk komitmen terhadap kualitas layanan, dengan semangat:'),
        P_('Antusias Bekerja – Integritas – Melayani', QUOTE), P_('Karena di GGS, <b>Grooming is Better.</b>', QUOTE))),
    ('break', part_title('VISI, MISI & BUDAYA KERJA', 'PEDOMAN TIM  •  GGS GANTENG GEULIS STUDIO')),
    (False, block(H_('A', 'Visi'), P_('Menjadi barbershop dan salon pilihan utama yang profesional, nyaman, dan berkualitas, '
        'dengan pelayanan terbaik yang membuat setiap pelanggan tampil lebih percaya diri.', x=M + 10))),
    (False, block(H_('B', 'Misi'), items([
        'Memberikan layanan grooming yang rapi, higienis, dan berkualitas tinggi.',
        'Mengutamakan kepuasan pelanggan melalui pelayanan yang ramah dan profesional.',
        'Membangun tim yang antusias, disiplin, dan berintegritas.',
        'Menciptakan suasana studio yang nyaman, bersih, dan modern.',
        'Terus berkembang mengikuti tren grooming tanpa meninggalkan kualitas layanan.']))),
    (False, block(H_('C', 'Nilai Inti (Core Value) GGS'), S_('1. Antusias Bekerja'), items([
        'Bekerja dengan semangat dan energi positif.', 'Siap belajar dan berkembang.',
        'Proaktif membantu pelanggan dan rekan kerja.'], numbered=False), S_('2. Integritas'), items([
        'Jujur dalam pekerjaan dan transaksi.', 'Disiplin terhadap waktu dan tanggung jawab.',
        'Menjaga kepercayaan pelanggan dan tim.'], numbered=False), S_('3. Melayani'), items([
        'Mengutamakan kenyamanan dan kepuasan pelanggan.', 'Mendengarkan kebutuhan pelanggan dengan baik.',
        'Memberikan solusi terbaik, bukan sekadar memotong rambut.'], numbered=False))),
    (False, block(H_('D', 'Budaya Kerja GGS'), items([
        '<b>Senyum, Sapa, Salam</b> — setiap pelanggan adalah tamu kehormatan.',
        '<b>Kerja Tim di Atas Ego</b> — saling membantu, saling menghargai, dan solid.',
        '<b>Rapi Itu Wajib</b> — rapi penampilan, rapi alat, rapi hasil kerja.',
        '<b>Datang Tepat Waktu, Pulang dengan Tanggung Jawab</b> — disiplin adalah bagian dari profesionalisme.',
        '<b>Pelanggan Adalah Prioritas</b> — kepuasan pelanggan adalah keberhasilan GGS.',
        '<b>Belajar &amp; Berkembang</b> — terbuka terhadap kritik, evaluasi, dan peningkatan keterampilan.']))),
    (False, block(H_('E', 'Motto Kerja'), P_('“Bekerja dengan Antusias, Melayani dengan Integritas.”', QUOTE))),
    (False, block(H_('F', 'Komitmen Tim GGS'), P_('Seluruh tim <b>GGS – Ganteng Geulis Studio</b> berkomitmen menjalankan visi, misi, '
        'dan budaya kerja ini sebagai pedoman dalam memberikan pelayanan terbaik. Karena bagi kami, <b>Grooming is Better.</b>', x=M + 10),
        lambda c, y: signatures(c, y - 14, ('Mengetahui', 'PEMILIK USAHA'), ('Karyawan', 'TANDA TANGAN')) - 6)),
]

GAP = 12
c = canvas.Canvas(sys.argv[1], pagesize=A4)
c.setTitle('GGS — SOP, Visi, Misi & Budaya Kerja'); c.setAuthor('GGS Ganteng Geulis Studio')
scratch = canvas.Canvas('/dev/null', pagesize=A4)
pages, cur, used = [], [], 0
for i, (kind, fn) in enumerate(BLOCKS):
    h = 1000 - fn(scratch, 1000)
    if cur and (kind == 'break' or used + h > TOP - BOTTOM):
        pages.append(cur); cur, used = [], 0
    cur.append(i); used += h + GAP
pages.append(cur)
for n, idxs in enumerate(pages, 1):
    furniture(c, 'SOP & BUDAYA KERJA', 'Pedoman Tim GGS', 'GGS Ganteng Geulis Studio', f'Halaman {n} / {len(pages)}')
    y = TOP
    for i in idxs: y = BLOCKS[i][1](c, y) - GAP
    assert y > BOTTOM - GAP, (n, y)
    c.showPage()
c.save(); print(len(pages), 'pages', pages)
