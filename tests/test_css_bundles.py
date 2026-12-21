from pathlib import Path
import re
import runpy
import subprocess
import sys
import unittest
import gzip


ROOT = Path(__file__).resolve().parents[1]
BUILD_SCRIPT = ROOT / "tools" / "build_css_bundles.py"


class CssBundleTests(unittest.TestCase):
    def test_outer_containers_share_1340px_layout_grid(self):
        css = (ROOT / "assets" / "site.css").read_text()
        self.assertIn("--container-width: 1340px;", css)
        self.assertIn("width: min(var(--container-width), calc(100% - 2 * var(--gutter)));", css)
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        outer_classes = r"(?:container|home-hero-grid|blog-intro-inner|research-case-hero-grid|research-case-facts|research-case-reading|blog-reading-layout)"
        for selector, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            if re.search(r"\." + outer_classes + r"\s*$", selector.strip()) and selector.strip() != ".container":
                self.assertNotRegex(declarations, r"(?m)(?:^|;)\s*(?:max-)?width\s*:", selector)

    def test_blog_and_project_case_body_text_fills_the_reading_column(self):
        css = (ROOT / "assets" / "site.css").read_text()
        for selector, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            selectors = [part.strip() for part in selector.split(",")]
            if any(re.search(r"\.(?:blog-article|case-section-copy|case-content)\s+(?:>\s*)?(?:p|ul|ol)$", part) for part in selectors):
                self.assertNotRegex(declarations, r"(?m)(?:^|;)\s*(?:max-)?width\s*:", selector)

    def test_blog_and_project_case_share_reading_sidebar_width_and_gap(self):
        css = (ROOT / "assets" / "site.css").read_text()
        self.assertIn("--reading-sidebar-width: clamp(260px, calc(19vw + 60px), 310px);", css)
        self.assertIn("--reading-column-gap: clamp(28px, 4vw, 56px);", css)
        for selector in (".project-case-page .case-layout", ".blog-reading-layout"):
            rules = re.findall(re.escape(selector) + r"\s*\{([^{}]*)\}", css)
            self.assertTrue(any("grid-template-columns: var(--reading-sidebar-width) minmax(0, 1fr);" in rule
                                and "gap: var(--reading-column-gap);" in rule for rule in rules), selector)

    def test_back_to_top_uses_red_progress_and_soft_theme_hover(self):
        css = (ROOT / "assets" / "site.css").read_text()
        self.assertIn("conic-gradient(var(--riso-coral-action) 0deg var(--scroll-progress)", css)
        for selector, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            if re.search(r"\.back-to-top:hover\s*$", selector):
                self.assertNotRegex(declarations, r"(?:^|;)\s*background(?:-[a-z-]+)?\s*:", selector)
        self.assertIn(".back-to-top:hover::before { background: var(--riso-wash); }", css)
        inner = re.search(r"\.back-to-top::before\s*\{([^{}]*)\}", css)
        self.assertIsNotNone(inner)
        self.assertIn("border: 0;", inner.group(1))
        self.assertIn(".back-to-top:hover svg { color: var(--riso-cobalt-deep); }", css)

    def test_home_hero_uses_shared_container_in_every_language(self):
        for page in ("index.html", "en/index.html", "es/index.html"):
            with self.subTest(page=page):
                source = (ROOT / page).read_text()
                self.assertIn('class="container home-hero-grid"', source)

    def test_generated_bundles_match_the_source_stylesheet(self):
        result = subprocess.run(
            [sys.executable, str(BUILD_SCRIPT), "--check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_shared_layout_selects_a_bundle_for_every_page_family(self):
        include = (ROOT / "_includes" / "site-stylesheets.html").read_text()
        routes = {
            "home-page": "home",
            "curriculum-page": "curriculum",
            "project-case-page": "projects",
            "projects-page": "projects",
            "blog-index-page": "blog",
            "blog-article-page": "blog",
            "research-page": "research",
        }
        for page_class, family in routes.items():
            with self.subTest(page_class=page_class):
                blocks = re.findall(
                    r"\{%\s*(?:if|elsif)\s+([^%]+)%\}(.*?)(?=\{%\s*(?:elsif|else|endif)\b)",
                    include,
                    re.S,
                )
                route = next(
                    (re.search(r"site-([a-z]+)\.css", body).group(1)
                     for condition, body in blocks
                     if f"'{page_class}'" in condition and re.search(r"site-([a-z]+)\.css", body)),
                    None,
                )
                self.assertEqual(route, family)
        self.assertIn("site-core.css", include)

    def test_direct_entry_pages_use_the_shared_stylesheet_include(self):
        pages = (
            "index.html",
            "blog/index.html",
            "curriculo/index.html",
            "pesquisa/index.html",
            "projetos/index.html",
        )
        for page in pages:
            with self.subTest(page=page):
                source = (ROOT / page).read_text()
                self.assertIn("{% include site-stylesheets.html %}", source)
                self.assertNotIn("assets/site.min.css", source)

    def test_direct_entry_pages_declare_the_body_class_used_for_bundle_selection(self):
        expected = {
            "index.html": "home-page home-story-v2",
            "blog/index.html": "interior-page blog-index-page",
            "curriculo/index.html": "interior-page curriculum-page",
            "pesquisa/index.html": "interior-page research-page",
            "projetos/index.html": "interior-page projects-page",
        }
        for page, body_class in expected.items():
            with self.subTest(page=page):
                source = (ROOT / page).read_text()
                self.assertRegex(source, rf"(?m)^body_class: {re.escape(body_class)}$")

    def test_project_case_layout_selects_the_projects_bundle(self):
        include_lines = (ROOT / "_includes" / "site-stylesheets.html").read_text().splitlines()
        layout_condition = next(
            (index for index, line in enumerate(include_lines)
             if "page.layout == 'project-case-localized'" in line),
            None,
        )
        self.assertIsNotNone(layout_condition)
        self.assertIn("site-projects.css", include_lines[layout_condition + 1])
        case_pages = []
        for path in ROOT.rglob("index.html"):
            source = path.read_text(errors="ignore")
            if re.search(r"(?m)^layout:\s*project-case-localized\s*$", source):
                case_pages.append(path)
        self.assertTrue(case_pages, "Expected localized project case pages")

    def test_all_front_matter_page_classes_have_a_bundle(self):
        routes = {
            "home-page": "home",
            "curriculum-page": "curriculum",
            "curriculum-project-page": "curriculum",
            "project-case-page": "projects",
            "projects-page": "projects",
            "blog-index-page": "blog",
            "blog-article-page": "blog",
            "research-page": "research",
        }
        include = (ROOT / "_includes" / "site-stylesheets.html").read_text()
        for path in ROOT.rglob("*.html"):
            if ".git" in path.parts:
                continue
            source = path.read_text(errors="ignore")
            match = re.search(r"^body_class:\s*[\"']?([^\n\"']+)", source, re.M)
            if not match:
                continue
            body_classes = match.group(1).split()
            expected = next((family for token, family in routes.items() if token in body_classes), None)
            if expected:
                self.assertIn(f"site-{expected}.css", include, str(path))

    def test_generated_css_has_balanced_blocks(self):
        for path in (ROOT / "assets").glob("site-*.css"):
            css = path.read_text()
            css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
            css = re.sub(r"(['\"]).*?\1", "", css, flags=re.S)
            with self.subTest(path=path.name):
                self.assertEqual(css.count("{"), css.count("}"))

    def test_each_page_bundle_is_smaller_than_the_full_stylesheet(self):
        full = gzip.compress((ROOT / "assets" / "site.min.css").read_bytes(), compresslevel=9)
        for family in ("home", "curriculum", "projects", "blog", "research"):
            bundle = gzip.compress(
                (ROOT / "assets" / f"site-{family}.css").read_bytes(), compresslevel=9
            )
            with self.subTest(family=family):
                self.assertLess(len(bundle), len(full))

    def test_no_page_template_loads_the_old_full_bundle(self):
        for path in ROOT.rglob("*.html"):
            if ".git" in path.parts:
                continue
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotIn("assets/site.min.css", path.read_text(errors="ignore"))

    def test_each_generated_bundle_contains_its_page_styles(self):
        expected = {
            "core": ("@font-face", ".site-header", ".site-footer"),
            "home": (".home-story-v2", ".home-v2-contact"),
            "curriculum": (".curriculum-page .curriculum-intro", ".curriculum-project-page"),
            "projects": (".project-case-page", ".projects-page .work-pagination"),
            "blog": (".blog-index-page .blog-intro", ".blog-article-intro"),
            "research": (".research-overview-hero", ".research-case-hero-grid"),
        }
        for family, selectors in expected.items():
            css = (ROOT / "assets" / f"site-{family}.css").read_text()
            for selector in selectors:
                with self.subTest(family=family, selector=selector):
                    self.assertIn(selector, css)

    def test_page_bundle_omits_styles_for_other_families(self):
        home = (ROOT / "assets" / "site-home.css").read_text()
        research = (ROOT / "assets" / "site-research.css").read_text()
        self.assertNotIn(".research-case-hero-grid", home)
        self.assertNotIn(".home-v2-contact", research)

    def test_only_unambiguous_page_scoped_rules_are_pruned(self):
        ns = runpy.run_path(str(BUILD_SCRIPT), run_name="scope_test")
        prune = ns["prune_other_page_rules"]
        source = (
            ".research-page .card { color: red; }\n"
            ".blog-article-page .card { color: blue; }\n"
            "body.home-page .card, .research-page .note { color: green; }\n"
            ".research-page .card, .shared { color: purple; }\n"
            "html[data-theme=dark] .research-page .card { color: white; }\n"
            "@media (min-width: 760px) {\n"
            "  .research-page .card { color: black; }\n"
            "  .shared { color: gray; }\n"
            "}\n"
        )
        self.assertEqual(prune(source, "blog"), (
            ".blog-article-page .card { color: blue; }\n"
            ".research-page .card, .shared { color: purple; }\n"
            "html[data-theme=dark] .research-page .card { color: white; }\n"
            "@media (min-width: 760px) {\n"
            "  .shared { color: gray; }\n"
            "}\n"
        ))
        self.assertIn("body.home-page .card, .research-page .note", prune(source, "research"))

    def test_each_bundle_preserves_the_source_section_order(self):
        namespace = runpy.run_path(str(BUILD_SCRIPT), run_name="css_bundle_test")
        sections = namespace["divide_sections"]((ROOT / "assets" / "site.css").read_text())
        for family in ("home", "curriculum", "projects", "blog", "research"):
            expected = namespace["prune_other_page_rules"]("".join(content for owner, content in sections if owner in ("core", family)), family).rstrip() + "\n"
            actual = (ROOT / "assets" / f"site-{family}.css").read_text()
            with self.subTest(family=family):
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
