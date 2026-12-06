"""Opening-hours checks for GGS Feed 74."""
import json
from pathlib import Path
import unittest

from PIL import Image

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "open74.json").read_text())


class Open74Tests(unittest.TestCase):
    def test_opens_at_nine(self):
        self.assertEqual(DATA["open"], "09.00")

    def test_closes_at_twenty_one(self):
        self.assertEqual(DATA["close"], "21.00")

    def test_download_is_feed_size(self):
        image = Image.open(HERE.parents[1] / "public/ggs-feed/ggs-feed-74-we-are-open.png")
        self.assertEqual(image.size, (2160, 2880))


if __name__ == "__main__":
    unittest.main()
