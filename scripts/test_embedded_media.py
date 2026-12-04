import unittest
from audit_embedded_media import ROOT, verify_saved_files


class EmbeddedMediaTests(unittest.TestCase):
    def test_every_recorded_original_survives(self):
        self.assertGreater(verify_saved_files(), 0)

    def test_latest_ggs_designs_are_real_project_files(self):
        for name in ("ggs-story-17-nail-art.png", "ggs-story-18-massage.png"):
            with self.subTest(name=name):
                path = ROOT / "public" / "ggs-story" / name
                self.assertTrue(path.is_file())
                self.assertEqual(path.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_page_fonts_are_embedded(self):
        css = (ROOT / "public" / "fonts" / "project-fonts.css").read_text()
        self.assertIn("@font-face", css)
        self.assertNotIn("https://", css)


if __name__ == "__main__":
    unittest.main()