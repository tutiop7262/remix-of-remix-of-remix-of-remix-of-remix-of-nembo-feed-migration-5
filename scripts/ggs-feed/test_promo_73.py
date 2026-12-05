"""Concrete price and duration checks for GGS Feed 73."""
import json
from pathlib import Path
import unittest

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = json.loads((HERE / "promo73.json").read_text())
OFFERS = {item["name"]: item for item in DATA["offers"]}


class Promo73Tests(unittest.TestCase):
    def test_reflexy_package_original_price(self):
        self.assertEqual(OFFERS["Creambath + Reflexy Kaki"]["original_price"], 175000)

    def test_reflexy_package_promo_price(self):
        self.assertEqual(OFFERS["Creambath + Reflexy Kaki"]["price"], 150000)

    def test_reflexy_package_duration(self):
        self.assertEqual(OFFERS["Creambath + Reflexy Kaki"]["minutes"], 30)

    def test_head_massage_package_price(self):
        self.assertEqual(OFFERS["Creambath + Pijat Kepala"]["price"], 120000)

    def test_head_massage_package_duration(self):
        self.assertEqual(OFFERS["Creambath + Pijat Kepala"]["minutes"], 30)

    def test_pedicure_package_original_price(self):
        self.assertEqual(OFFERS["Creambath + Pedicure"]["original_price"], 200000)

    def test_pedicure_package_promo_price(self):
        self.assertEqual(OFFERS["Creambath + Pedicure"]["price"], 170000)

    def test_promo_title(self):
        self.assertEqual(DATA["eyebrow"], "PROMO MALAM MINGGU")

    def test_embedded_download_dimensions(self):
        with Image.open(ROOT / "public/ggs-feed/ggs-feed-73-promo-malam-minggu.png") as image:
            self.assertEqual(image.size, (2160, 2880))


if __name__ == "__main__":
    unittest.main()
