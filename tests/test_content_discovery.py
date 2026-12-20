"""Regression tests for the editorial inventory and evidence assets."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LANGS = {"pt-BR", "en-US", "es-ES"}


class ContentDiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.inventory = json.loads((ROOT / "_data/content_discovery.json").read_text())
        self.pages = self.inventory["pages"]

    def test_current_inteli_role_appears_first_in_each_resume(self):
        for page in ("curriculo/index.html", "en/resume/index.html", "es/curriculum/index.html"):
            with self.subTest(page=page):
                source = (ROOT / page).read_text()
                leadership = source.split('curriculum-role-list--featured">', 1)[1].split("</ol>", 1)[0]
                first_role = leadership.split('<li class="curriculum-role">', 1)[1].split("</li>", 1)[0]
                self.assertIn('Inteli —', first_role)

    def test_all_project_cases_have_editorial_entries(self):
        cases = json.loads((ROOT / "_data/project_cases.json").read_text())
        expected = {f"/projetos/{case}/" for case in cases}
        actual = {key for key in self.pages if key.startswith("/projetos/") and key != "/projetos/"}
        self.assertEqual(actual, expected)

    def test_titles_and_descriptions_are_localized(self):
        for key, entry in self.pages.items():
            self.assertEqual(set(entry["titles"]), LANGS, key)
            self.assertTrue(all(title.strip() for title in entry["titles"].values()), key)
            if "descriptions" in entry:
                self.assertEqual(set(entry["descriptions"]), LANGS, key)
            for target in entry.get("related", []):
                self.assertIn(target, self.pages, key)
                self.assertNotEqual(key, target)

    def test_topics_link_to_existing_content(self):
        for topic, entry in self.inventory["topics"].items():
            self.assertEqual(set(entry["names"]), LANGS, topic)
            self.assertGreaterEqual(len(entry["links"]), 2, topic)
            for link in entry["links"]:
                self.assertIn(link, self.pages, topic)

    def test_evidence_variants_preserve_the_original(self):
        assets = json.loads((ROOT / "_data/evidence_image_variants.json").read_text())
        for original, variants in assets.items():
            self.assertEqual(variants[-1]["src"], original)
            widths = [item["width"] for item in variants]
            self.assertEqual(widths, sorted(set(widths)))
            original_file = ROOT / original.lstrip("/")
            for item in variants[:-1]:
                path = ROOT / item["src"].lstrip("/")
                self.assertTrue(path.is_file(), item)
                self.assertLess(path.stat().st_size, original_file.stat().st_size)
