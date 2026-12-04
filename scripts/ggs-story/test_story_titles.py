"""The botanical Story titles must share one capital height and baseline."""
from pathlib import Path
import unittest

from PIL import Image

from normalize_titles import BASELINE, CAPITAL_HEIGHT, TITLES, prepare_title

ROOT = Path(__file__).resolve().parents[2]


class StoryTitleTests(unittest.TestCase):
    def test_all_botanical_titles_have_the_same_size_and_baseline(self):
        self.assertEqual(CAPITAL_HEIGHT, 158)
        self.assertEqual(BASELINE, 3245)
        for number, name in TITLES:
            with self.subTest(slide=number):
                title, x, y, capital_height = prepare_title(name)
                self.assertEqual(capital_height, CAPITAL_HEIGHT)
                self.assertGreaterEqual(x, 400)
                self.assertGreaterEqual(y, 2976)
                self.assertLessEqual(y + title.height, 3332)

    def test_every_title_has_a_high_resolution_story_artwork(self):
        for number, name in TITLES:
            with self.subTest(slide=number):
                path = ROOT / f"public/ggs-story/ggs-story-{number}-{name}.png"
                self.assertTrue(path.is_file())
                self.assertEqual(Image.open(path).size, (2160, 3840))


if __name__ == "__main__":
    unittest.main()
