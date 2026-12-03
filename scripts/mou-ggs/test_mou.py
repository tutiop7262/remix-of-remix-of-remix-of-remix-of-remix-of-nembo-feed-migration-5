"""Verify the printed MOU leaves payroll amounts for handwriting."""
import unittest
from pathlib import Path

from pypdf import PdfReader


class MouPayrollTest(unittest.TestCase):
    def test_signing_place_is_garut(self):
        folder = Path(__file__).resolve().parents[2] / 'public/downloads'
        pdfs = list(folder.glob('mou-ggs*-a4.pdf'))
        self.assertEqual(len(pdfs), 8)
        for pdf in pdfs:
            with self.subTest(pdf=pdf.name):
                self.assertIn('Tempat, tanggal : Garut, 1 Desember 2026', PdfReader(pdf).pages[-1].extract_text())

    def test_contract_period_in_every_mou(self):
        folder = Path(__file__).resolve().parents[2] / 'public/downloads'
        pdfs = list(folder.glob('mou-ggs*-a4.pdf'))
        self.assertEqual(len(pdfs), 8)
        for pdf in pdfs:
            with self.subTest(pdf=pdf.name):
                text = ' '.join(' '.join(page.extract_text() for page in PdfReader(pdf).pages).split())
                self.assertIn('Perjanjian ini berlaku selama 1 (satu) tahun, terhitung sejak tanggal 1 Desember 2026 sampai dengan tanggal 1 Desember 2027.', text)

    def test_owner_address_in_every_mou(self):
        folder = Path(__file__).resolve().parents[2] / 'public/downloads'
        pdfs = list(folder.glob('mou-ggs*-a4.pdf'))
        self.assertEqual(len(pdfs), 8)
        for pdf in pdfs:
            with self.subTest(pdf=pdf.name):
                text = PdfReader(pdf).pages[0].extract_text()
                owner = text.split('PIHAK PERTAMA', 1)[1].split('PIHAK KEDUA', 1)[0]
                self.assertIn('Alamat\n:\nJl. Cimanuk No.309, Garut', owner)

    def test_agreement_date_is_today_requested_on_december_1(self):
        folder = Path(__file__).resolve().parents[2] / 'public/downloads'
        pdfs = list(folder.glob('mou-ggs*-a4.pdf'))
        self.assertEqual(len(pdfs), 8)
        for pdf in pdfs:
            with self.subTest(pdf=pdf.name):
                reader = PdfReader(pdf)
                self.assertIn('Pada hari ini, Selasa, tanggal 1 bulan Desember tahun 2026', reader.pages[0].extract_text())
                self.assertIn('1 Desember 2026', reader.pages[-1].extract_text())

    def test_requested_therapist_positions(self):
        folder = Path(__file__).resolve().parents[2] / 'public/downloads'
        for slug in ('anggi', 'deni', 'siti'):
            with self.subTest(employee=slug):
                text = PdfReader(folder / f'mou-ggs-{slug}-a4.pdf').pages[0].extract_text()
                self.assertIn('Jabatan\n:\nTerapis', text)
    def test_rezha_hair_stylist(self):
        pdf = Path(__file__).resolve().parents[2] / 'public/downloads/mou-ggs-rezha-a4.pdf'
        self.assertIn('Jabatan\n:\nHair Stylist', PdfReader(pdf).pages[0].extract_text())

    def test_sipa_capster(self):
        pdf = Path(__file__).resolve().parents[2] / 'public/downloads/mou-ggs-sipa-a4.pdf'
        self.assertIn('Jabatan\n:\nCapster', PdfReader(pdf).pages[0].extract_text())

    def test_piping_hair_stylist(self):
        pdf = Path(__file__).resolve().parents[2] / 'public/downloads/mou-ggs-piping-a4.pdf'
        self.assertIn('Jabatan\n:\nHair Stylist', PdfReader(pdf).pages[0].extract_text())

    def test_owner_name_in_every_mou(self):
        folder = Path(__file__).resolve().parents[2] / 'public/downloads'
        pdfs = list(folder.glob('mou-ggs*-a4.pdf'))
        self.assertEqual(len(pdfs), 8)
        for pdf in pdfs:
            with self.subTest(pdf=pdf.name):
                reader = PdfReader(pdf)
                self.assertIn('Imel Arga Wijaya', reader.pages[0].extract_text())
                self.assertIn('Imel Arga Wijaya', reader.pages[-1].extract_text())

    def test_late_over_fifteen_minutes_deducts_wage(self):
        folder = Path(__file__).resolve().parents[2] / 'public/downloads'
        pdfs = list(folder.glob('mou-ggs*-a4.pdf'))
        self.assertEqual(len(pdfs), 8)
        for pdf in pdfs:
            with self.subTest(pdf=pdf.name):
                text = ' '.join(' '.join(page.extract_text() for page in PdfReader(pdf).pages).split())
                self.assertIn('Keterlambatan lebih dari 15 (lima belas) menit dikenai pemotongan upah sesuai ketentuan.', text)

    def test_absent_without_permission_deducts_salary(self):
        folder = Path(__file__).resolve().parents[2] / 'public/downloads'
        pdfs = list(folder.glob('mou-ggs*-a4.pdf'))
        self.assertEqual(len(pdfs), 8)
        for pdf in pdfs:
            with self.subTest(pdf=pdf.name):
                text = ' '.join(' '.join(page.extract_text() for page in PdfReader(pdf).pages).split())
                self.assertIn('Tidak masuk kerja tanpa izin dikenai pemotongan gaji sesuai ketentuan.', text)

    def test_payroll_amounts_are_blank(self):
        pdf = Path(__file__).resolve().parents[2] / 'public/downloads/mou-ggs-a4.pdf'
        reader = PdfReader(pdf)
        text = '\n'.join(page.extract_text() for page in reader.pages)
        payroll = text.split('Ketentuan gaji Admin adalah sebagai berikut:', 1)[1].split('PASAL 6', 1)[0]
        for label, blank in [('Gaji pokok', 'Rp ____________________'),
                             ('Uang insentif', 'Rp ____________________'),
                             ('Uang makan', 'Rp ______________ per hari (masuk kerja)')]:
            with self.subTest(label=label):
                self.assertIn(f'{label}\n:\n{blank}', payroll)
        for old_amount in ('Rp1.300.000', 'Rp200.000', 'Rp25.000'):
            self.assertNotIn(old_amount, payroll)
        self.assertEqual(len(reader.pages), 4)

    def test_employee_is_called_karyawan_not_kapster(self):
        pdf = Path(__file__).resolve().parents[2] / 'public/downloads/mou-ggs-a4.pdf'
        text = '\n'.join(page.extract_text() for page in PdfReader(pdf).pages).lower()
        self.assertNotIn('kapster', text)
        self.assertIn('penghasilan karyawan menggunakan sistem bagi hasil', text)
        self.assertIn('karyawan', text)

    def test_ismayanti_nailist(self):
        pdf = Path(__file__).resolve().parents[2] / 'public/downloads/mou-ggs-ismayanti-a4.pdf'
        text = PdfReader(pdf).pages[0].extract_text()
        self.assertIn('ISMAYANTI', text)
        self.assertIn('3205176309920001', text)
        self.assertIn('Jabatan\n:\nNailist', text)


if __name__ == '__main__':
    unittest.main()