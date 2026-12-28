from pathlib import Path
import re
import tempfile
import unittest

from scripts.generate_accents import badge, ticker, typing
from scripts.generate_scene import desk
from scripts.theme import LIGHT, light, write
from scripts.update_languages import COLORS

README = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")


class ThemeTests(unittest.TestCase):
    def test_every_drawing_has_light_colours(self):
        for svg in (desk(), ticker(880), typing(), badge("Email", "@", 92), " ".join(COLORS)):
            for colour in re.findall(r"#[0-9A-F]{6}\b", light(svg)):
                self.assertIn(colour, LIGHT.values())

    def test_unknown_colour_is_rejected(self):
        with self.assertRaises(ValueError):
            light('<rect fill="#123456"/>')

    def test_both_files_are_written(self):
        with tempfile.TemporaryDirectory() as folder:
            write(Path(folder) / "a.svg", '<rect fill="#111113"/>')
            self.assertEqual(sorted(p.name for p in Path(folder).iterdir()), ["a-light.svg", "a.svg"])
            self.assertIn("#FCFCFD", (Path(folder) / "a-light.svg").read_text())

    def test_readme_files_exist(self):
        root = Path(__file__).resolve().parent.parent
        for name in re.findall(r'(?:src|srcset)="(assets/[^"]+)"', README):
            self.assertTrue((root / name).is_file(), name)


if __name__ == "__main__":
    unittest.main()
