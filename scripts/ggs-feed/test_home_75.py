import json
import unittest
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "home75.json").read_text())


class Home75Test(unittest.TestCase):
    def test_booking_goes_through_instagram_bio_link(self):
        self.assertEqual(DATA["booking"], "Link di Bio Instagram")

    def test_instagram_account(self):
        self.assertEqual(DATA["instagram"], "@ggsbeauty.hair.co")

    def test_png_is_feed_size(self):
        png = HERE.parents[1] / "public/ggs-feed/ggs-feed-75-home-service.png"
        self.assertEqual(Image.open(png).size, (2160, 2880))


if __name__ == "__main__":
    unittest.main()
