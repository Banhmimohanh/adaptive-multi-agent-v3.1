"""Static website contract checks; browser interactions are verified separately."""

import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = []
        self.local_paths = []
        self.anchors = []
        self.copy_targets = []
        self.translations = 0
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.append(attributes["id"])
        if "data-copy" in attributes:
            self.copy_targets.append(attributes["data-copy"])
        if "data-en" in attributes:
            self.translations += 1
        for key in ("src", "href"):
            target = attributes.get(key, "")
            if target.startswith("#"):
                self.anchors.append(target[1:])
            elif target and not urlsplit(target).scheme and not target.startswith("//"):
                self.local_paths.append(target)


class WebsiteTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.page = Page(self.text)

    def test_local_links_anchors_and_copy_targets_exist(self):
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        for anchor in self.page.anchors + self.page.copy_targets:
            self.assertIn(anchor, self.page.ids)
        for path in self.page.local_paths:
            self.assertTrue((ROOT / "docs" / path).is_file(), path)

    def test_bilingual_accessible_guide_has_essential_sections(self):
        self.assertIn('<html lang="vi"', self.text)
        self.assertIn('name="viewport"', self.text)
        self.assertGreaterEqual(self.page.translations, 140)
        self.assertIn('aria-live="polite"', self.text)
        for section in ("install", "first-task", "modes", "reasoning", "configuration",
                        "memory", "continuity", "recipes", "troubleshooting", "community"):
            self.assertIn(section, self.page.ids)

    def test_no_third_party_script_or_paid_service(self):
        self.assertNotIn('<script src="http', self.text)
        script = (ROOT / "docs/guide.js").read_text(encoding="utf-8")
        for remote_call in ("fetch(", "XMLHttpRequest", "sendBeacon", "eval("):
            self.assertNotIn(remote_call, script)
        self.assertIn("releases/download/v3.1/", self.text)
        self.assertIn("community/v3.1.1", self.text)


if __name__ == "__main__":
    unittest.main()
