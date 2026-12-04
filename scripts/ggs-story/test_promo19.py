import json
import unittest
from pathlib import Path

DATA = json.loads((Path(__file__).parent/'promo19.json').read_text())
OFFERS = {item['name']: item for item in DATA['offers']}

class Promo19Tests(unittest.TestCase):
    def test_massage_price(self):
        self.assertEqual(OFFERS['Massage']['price'],85000)
    def test_massage_duration(self):
        self.assertEqual(OFFERS['Massage']['minutes'],60)
    def test_nail_art_start_price(self):
        self.assertEqual((OFFERS['Nail Art']['start'],OFFERS['Nail Art']['price']),(True,35000))
    def test_creambath_start_price(self):
        self.assertEqual((OFFERS['Creambath']['start'],OFFERS['Creambath']['price']),(True,80000))
    def test_false_nails_price(self):
        self.assertEqual(OFFERS['Polosan kuku palsu']['price'],80000)
    def test_cat_eye_regular_price(self):
        self.assertEqual(OFFERS['Cat Eye kuku biasa']['price'],80000)
    def test_cat_eye_false_price(self):
        self.assertEqual(OFFERS['Cat Eye kuku palsu']['price'],100000)
    def test_package_price(self):
        self.assertEqual(DATA['package']['price'],250000)
    def test_package_massage_duration(self):
        self.assertEqual(DATA['package']['massage_minutes'],60)
    def test_package_lulur_duration(self):
        self.assertEqual(DATA['package']['lulur_minutes'],30)
    def test_package_period_ends_december_2026(self):
        self.assertEqual(DATA['package']['period'], '24 November – 31 Desember 2026')

if __name__ == '__main__':
    unittest.main()