"""Exercise standalone premise ballot generation and no-overwrite behavior."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "roblox-research" / "scripts"))
import first_pick


def read_seed(page):
    match = re.search(r'<script id="seeds" type="application/json">(.*?)</script>', page, re.S)
    return json.loads(match.group(1))


class FirstPick(unittest.TestCase):
    def test_portable_seed(self):
        ideas = [('Mãos ao alto', '  Gardez le gâteau.\nPartez vite. '), ('🚤', 'متى نغادر؟')]
        games = read_seed(first_pick.render(ideas))
        self.assertEqual(games, [dict(title="Mãos ao alto", premise="Gardez le gâteau. Partez vite."),
                                 dict(title="🚤", premise="متى نغادر؟")])
        self.assertEqual(read_seed(first_pick.SOURCE.read_text(encoding="utf8")), [])

    def test_embedded_data(self):
        val = '</script><b>Sample</b>'
        doc = first_pick.render([("One", val), ("Two", '[] & " <>')])
        self.assertNotIn(val, doc)
        self.assertEqual(read_seed(doc)[0]["premise"], val)

    def test_nonchoices(self):
        valid = ("A", "Race me")
        for data in [[], [valid], [(str(i),str(i)) for i in range(6)],
                     [valid, ("B", " ＲＡＣＥ   me ")], [valid, ("", "abc")],
                     [valid, ("C", "   ")], [valid, ("B", "None / keep scrolling")]]:
            with self.subTest(ideas=data), self.assertRaises(ValueError):
                first_pick.render(data)

    def test_length_matches_browser(self):
        two = ("B", "Build a dam")
        first_pick.render([("🐳"*25, "🌟"*55), two])
        for idea in [("🐳"*26, "Round up whales"), ("A","🌟"*56)]:
            with self.assertRaises(ValueError):
                first_pick.render([idea,two])

    def test_cli_preserves_existing_tests(self):
        with tempfile.TemporaryDirectory() as temp:
            dst = Path(temp) / "Try them.html"
            call = [sys.executable, "-B", first_pick.__file__, "--idea", "A", "Race me",
                    "--idea", "B", "Fight a cloud", "--out", str(dst)]
            subprocess.run(call, check=True)
            self.assertEqual(len(read_seed(dst.read_text(encoding="utf8"))),2)
            dst.write_text("Preserve", encoding="utf8")
            self.assertNotEqual(subprocess.run(call,capture_output=True).returncode,0)
            self.assertEqual(dst.read_text(encoding="utf8"),"Preserve")


if __name__ == "__main__":
    unittest.main()
