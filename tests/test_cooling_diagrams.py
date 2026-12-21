"""Regression checks for the localized technical cooling illustrations."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = (
    "blog/ia-consumo-agua-data-centers/index.html",
    "_posts/en/2026-12-20-ai-water-consumption-data-centers.html",
    "_posts/es/2026-12-20-ia-consumo-agua-centros-datos.html",
)
FIGURES = ("cooling-loop-diagram.html", "cooling-comparison-diagram.html")


class CoolingDiagramTests(unittest.TestCase):
    def test_all_article_translations_use_both_shared_illustrations(self):
        for path in PAGES:
            with self.subTest(path=path):
                source = (ROOT / path).read_text()
                for name in FIGURES:
                    self.assertEqual(source.count("{% include " + name + " %}"), 1)
                self.assertNotIn("blog-ai-water-closed-loop.webp", source)
                self.assertNotIn("blog-ai-water-dry-vs-evaporative.webp", source)

    def test_all_illustration_labels_are_translated(self):
        strings = json.loads((ROOT / "_data/cooling_diagrams.json").read_text())
        self.assertEqual(set(strings), {"pt-BR", "en-US", "es-ES"})
        required = set()
        for name in FIGURES:
            source = (ROOT / "_includes" / name).read_text()
            required.update(re.findall(r"{{\s*cooling\.(\w+)", source))
            self.assertIn('role="img" aria-label=', source)
            self.assertIn('<figcaption>', source)
            self.assertIn('href="#fonte-2"', source)
        for lang, labels in strings.items():
            with self.subTest(lang=lang):
                self.assertTrue(required.issubset(labels))
                self.assertTrue(all(isinstance(labels[key], str) and labels[key].strip() for key in required))

    def test_diagram_components_have_valid_reference_ids(self):
        defs = (ROOT / "_includes/cooling-diagram-symbols.html").read_text()
        ids = set(re.findall(r'id="{{ include.id }}-([\w-]+)"', defs))
        self.assertTrue({"rack", "cdu", "dry", "tower", "hot-arrow", "cold-arrow"}.issubset(ids))
        for name in FIGURES:
            source = (ROOT / "_includes" / name).read_text()
            prefix = re.search(r'include cooling-diagram-symbols.html id="([^"]+)"', source).group(1)
            referenced = set(re.findall(r'href="#' + re.escape(prefix) + r'-([\w-]+)"', source))
            self.assertTrue(referenced.issubset(ids), name)

    def test_diagrams_follow_live_theme_and_only_ship_in_blog_css(self):
        css = (ROOT / "assets/site-blog.css").read_text()
        self.assertIn("--cooling-hot: var(--riso-coral-text);", css)
        self.assertIn("--cooling-cold: var(--riso-icon-cobalt);", css)
        self.assertIn(".cooling-art .cooling-flow-compact", css)
        self.assertIn("@container (min-width: 650px)", css)
        for family in ("core", "home", "projects", "curriculum", "research"):
            self.assertNotIn(".cooling-art", (ROOT / "assets" / f"site-{family}.css").read_text())


if __name__ == "__main__":
    unittest.main()
