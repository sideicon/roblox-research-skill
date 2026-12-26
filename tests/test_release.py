"""Release contents, attribution and case-sensitive links in public files."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install
from tools.package import build


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        self.links.extend(v for k, v in attrs if k in ("href", "src") and v)


class ReleaseTests(unittest.TestCase):
    def test_archive_matches_manual_install(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "skill.zip"
            build(output)
            with ZipFile(output) as archive:
                self.assertEqual(set(archive.namelist()),
                                 {f"{install.NAME}/{path}" for path in install.FILES})
                for name in ("LICENSE", "NOTICE"):
                    self.assertEqual(archive.read(f"{install.NAME}/{name}"), (ROOT / name).read_bytes())
                archive.extractall(folder)
            unpacked = Path(folder) / install.NAME
            self.assertEqual(install.files(unpacked), install.files(install.SOURCE))
            self.assertIn("license: Apache-2.0", (unpacked / "SKILL.md").read_text(encoding="utf-8"))

    def test_local_links(self):
        documents = [ROOT / "README.md", ROOT / "CONTRIBUTING.md",
                     ROOT / "Start here.html", ROOT / "tests" / "README.md"]
        for base in (install.SOURCE, ROOT / "examples" / "hide-a-t-rex-from-mom"):
            documents.extend(base.rglob("*.md"))
            documents.extend(base.rglob("*.html"))
        for page in documents:
            text = page.read_text(encoding="utf-8")
            if page.suffix == ".html":
                parser = Links()
                parser.feed(text)
                links = parser.links
            else:
                links = re.findall(r"\]\(([^)]+)\)", text)
            for link in links:
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                target = (page.parent / unquote(url.path)).resolve() if url.path else page
                with self.subTest(page=str(page.relative_to(ROOT)), link=link):
                    self.assertTrue(target.exists(), target)
                    self.assertTrue(target.is_relative_to(ROOT))
                    if page.is_relative_to(install.SOURCE):
                        self.assertTrue(target.is_relative_to(install.SOURCE))
                    for part in target.relative_to(ROOT).parts[::-1]:
                        self.assertIn(part, {child.name for child in target.parent.iterdir()})
                        target = target.parent
                    if url.fragment:
                        dest = page.parent / unquote(url.path) if url.path else page
                        raw = dest.read_text(encoding="utf-8")
                        if dest.suffix == ".html":
                            self.assertIn(f'id="{url.fragment}"', raw)
                        elif dest.suffix == ".md":
                            slugs = [re.sub(r"[^\w -]", "", s.lower()).replace(" ", "-")
                                     for s in re.findall(r"^#+ (.+)$", raw, re.M)]
                            self.assertIn(url.fragment, slugs)
