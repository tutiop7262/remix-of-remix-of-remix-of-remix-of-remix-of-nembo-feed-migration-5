"""Feed 72 portrait identity and requested clothing-colour checks."""
from pathlib import Path
import unittest

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
INPUTS = Path(__file__).resolve().parent / "therapist-inputs"


class TherapistArtworkTests(unittest.TestCase):
    def test_original_faces_are_pixel_identical(self):
        checks = {
            "siti": ("siti-pink.png", (430, 720, 590, 1050)),
            "anggi": ("anggi-pink.png", (365, 565, 800, 1040)),
            "deni": ("deni-cream.png", (340, 90, 665, 490)),
        }
        for name, (edited_name, box) in checks.items():
            with self.subTest(person=name):
                original = np.asarray(Image.open(INPUTS / f"{name}.jpeg").convert("RGB"))
                edited = np.asarray(Image.open(INPUTS / edited_name).convert("RGB"))
                x1, y1, x2, y2 = box
                self.assertTrue(np.array_equal(original[y1:y2, x1:x2], edited[y1:y2, x1:x2]))

    def test_women_have_pink_clothing(self):
        for name, point in (("siti-pink.png", (750, 1300)), ("anggi-pink.png", (850, 1400))):
            with self.subTest(portrait=name):
                red, green, blue = Image.open(INPUTS / name).convert("RGB").getpixel(point)
                self.assertGreater(red, green + 35)
                self.assertGreater(blue, green)

    def test_deni_has_cream_clothing(self):
        red, green, blue = Image.open(INPUTS / "deni-cream.png").convert("RGB").getpixel((700, 1100))
        self.assertGreater(red, 220)
        self.assertGreater(red, green)
        self.assertGreater(green, blue)

    def test_download_is_high_resolution(self):
        image = Image.open(ROOT / "public/ggs-feed/ggs-feed-72-terapis.png")
        self.assertEqual(image.size, (2160, 2880))


if __name__ == "__main__":
    unittest.main()
