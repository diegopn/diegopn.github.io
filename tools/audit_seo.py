#!/usr/bin/env python3
"""Validate the rendered site, rather than relying on source front matter alone."""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from html.parser import HTMLParser
from build_css_bundles import PAGE_SCOPE_FAMILIES

HOST = "https://diegopn.github.io"
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
LANG = {"pt-BR": "pt-BR", "en-US": "en", "es-ES": "es"}
SUBSITES = ("/potoo-site/", "/ovenbird-site/", "/bellbird-site/",
            "/github-ai-ml-privacy-documentation-gdpr/",
            "/msr-oss-privacy-legislation-ai-ml-gh-hf/")


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.tags, self.ids, self.headings, self.schemas, self.targets = [], set(), [], [], []
        self.in_head = False
        self.in_main = False
        self.in_related = False
        self.main_links, self.related_links = [], []
        self.title = ""
        self.capture = None
        self.text = ""
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "head":
            self.in_head = True
        self.tags.append((tag, a, self.in_head))
        if tag == "main":
            self.in_main = True
        if tag == "section" and "related-content" in a.get("class", "").split():
            self.in_related = True
        if tag == "a" and a.get("href"):
            if self.in_main:
                self.main_links.append(a["href"])
            if self.in_related:
                self.related_links.append(a["href"])
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "h1" or (tag == "title" and self.in_head) or (
                tag == "script" and a.get("type") == "application/ld+json"):
            self.capture, self.text = tag, ""
        if tag in ("a", "img", "script", "link"):
            target = a.get("href") or a.get("src")
            if target:
                self.targets.append(target)
        if tag in ("source", "img") and a.get("srcset"):
            self.targets.extend(candidate.strip().split()[0]
                                for candidate in a["srcset"].split(",") if candidate.strip())

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        if tag == "main":
            self.in_main = False
        if tag == "section" and self.in_related:
            self.in_related = False
        if tag == self.capture:
            if tag == "h1":
                self.headings.append(self.text.strip())
            elif tag == "title":
                self.title = self.text.strip()
            elif tag == "script":
                self.schemas.append(json.loads(self.text))
            self.capture = None

    def handle_data(self, data):
        if self.capture:
            self.text += data

    def select(self, tag, **attrs):
        return [a for t, a, head in self.tags if t == tag and head
                and all(a.get(k) == v for k, v in attrs.items())]


def audit(root):
    errors = []
    pages, alternates, references = {}, {}, {}
    totals = Counter()
    title_usage = {}
    description_usage = {}
    inventory = json.loads((Path(__file__).resolve().parents[1] / "_data" / "content_discovery.json").read_text())
    editorial = inventory["pages"]
    editorial_groups = set()
    related_expectations = {}
    all_related_count = 0
    citation_count = 0
    def check(ok, url, message):
        if not ok:
            errors.append(f"{url}: {message}")

    def file_for(url):
        path = root / unquote(urlsplit(url).path).lstrip("/")
        return path / "index.html" if path.is_dir() else path

    xml = ET.parse(root / "sitemap.xml")
    entries = xml.findall("s:url", NS)
    urls = [e.findtext("s:loc", namespaces=NS) for e in entries]
    check(bool(urls) and len(urls) == len(set(urls)), "sitemap", "empty or duplicate URLs")
    for entry, url in zip(entries, urls):
        path = file_for(url)
        check(url.startswith(HOST + "/") and path.suffix == ".html" and path.is_file(),
              url, "not a local HTML page")
        if not path.is_file():
            continue
        try:
            page = Page(path.read_text(encoding="utf-8"))
        except (ValueError, UnicodeError) as exc:
            errors.append(f"{url}: {exc}")
            continue
        pages[url] = page
        langs = [a.get("lang") for tag, a, _ in page.tags if tag == "html"]
        lang = langs[0] if langs else None
        check(lang in LANG, url, "missing or unsupported document language")
        stylesheet_families = []
        for link in page.select("link", rel="stylesheet"):
            match = re.fullmatch(r"/assets/site-([a-z]+)\.css", urlsplit(link.get("href", "")).path)
            if match:
                stylesheet_families.append(match.group(1))
        check(len(stylesheet_families) == 1, url, "missing or multiple family stylesheets")
        if stylesheet_families:
            loaded_family = stylesheet_families[0]
            for _, attrs, _ in page.tags:
                owners = {PAGE_SCOPE_FAMILIES[token] for token in attrs.get("class", "").split()
                          if token in PAGE_SCOPE_FAMILIES}
                check(not owners or owners == {loaded_family}, url,
                      f"page scope belongs to {owners}, but {loaded_family} stylesheet is loaded")
            if any(tag == "main" and "blog-main" in attrs.get("class", "").split()
                   for tag, attrs, _ in page.tags):
                check(loaded_family == "blog", url, "article must load blog stylesheet")
        icons = page.select("link", rel="icon")
        check(len(icons) == 1 and icons[0].get("sizes") == "96x96", url, "missing optimized favicon")
        if icons:
            icon_path = file_for(urljoin(url, icons[0].get("href", "")))
            check(icon_path.is_file() and icon_path.stat().st_size < 15000, url, "favicon exceeds performance budget")
        check("G-ZDDZ53GLB8" in path.read_text(encoding="utf-8"), url, "analytics tracking missing")

        totals[lang] += 1
        check(len(page.select("title")) == 1 and bool(page.title), url, "title must occur exactly once in head")
        check(page.title not in title_usage, url, f"duplicate title: {title_usage.get(page.title)}")
        title_usage[page.title] = url
        check(len(page.headings) == 1 and bool(page.headings[0]), url, "missing or empty H1")
        for name in ("description", "robots"):
            meta = page.select("meta", name=name)
            check(len(meta) == 1 and bool(meta[0].get("content", "").strip()), url, f"invalid {name}")
            if name == "description" and meta:
                desc = meta[0].get("content", "").strip()
                check(desc not in description_usage, url, f"duplicate description: {description_usage.get(desc)}")
                description_usage[desc] = url
            if name == "robots" and meta:
                check("noindex" not in meta[0].get("content", ""), url, "noindex in sitemap")
        canonical = page.select("link", rel="canonical")
        check(len(canonical) == 1 and canonical[0].get("href") == url, url, "canonical mismatch")
        for prop in ("og:title", "og:description", "og:url", "og:image", "og:locale"):
            check(len(page.select("meta", property=prop)) == 1, url, f"missing {prop}")
        html_alt = {a["hreflang"]: a["href"] for a in page.select("link", rel="alternate")
                    if "hreflang" in a}
        xml_alt = {a.attrib["hreflang"]: a.attrib["href"] for a in entry.findall("x:link", NS)}
        check(html_alt == xml_alt and html_alt.get(LANG.get(lang)) == url and
              set(html_alt) == {"pt-BR", "en", "es", "x-default"}, url, "hreflang mismatch")
        check(html_alt.get("x-default") == html_alt.get("pt-BR"), url, "invalid x-default")
        alternates[url] = html_alt
        canonical_pt = urlsplit(html_alt.get("pt-BR", "")).path
        editorial_groups.add(canonical_pt)
        entry_data = editorial.get(canonical_pt, {})
        check(bool(entry_data.get("titles", {}).get(lang)), url, "missing editorial title or intent")
        if entry_data.get("titles", {}).get(lang):
            check(page.title.startswith(entry_data["titles"][lang]), url, "editorial title not rendered")
        related_expectations[url] = entry_data.get("related", [])
        related_urls = [urljoin(url, link) for link in page.related_links]
        check(len(related_urls) == len(set(related_urls)), url, "duplicate contextual links")
        all_related_count += len(related_urls)
        if entry.findtext("s:lastmod", namespaces=NS):
            check(bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", entry.findtext("s:lastmod", namespaces=NS))),
                  url, "invalid lastmod")
        check(len(page.schemas) == 1, url, "missing or duplicate JSON-LD graph")
        if page.schemas:
            graph = page.schemas[0].get("@graph", [])
            nodes = {n.get("@id"): n for n in graph}
            check(len(nodes) == len(graph) and None not in nodes, url, "duplicate or absent graph IDs")
            for kind in ("WebSite", "Person"):
                check(any(n.get("@type") == kind for n in graph), url, f"missing {kind}")
            web = nodes.get(url + "#webpage", {})
            check(web.get("url") == url and web.get("inLanguage") == lang, url, "WebPage schema mismatch")
            check(web.get("relatedLink", []) == related_urls, url, "relatedLink schema differs from visible reading links")
            if web.get("mainEntity"):
                check(web["mainEntity"].get("@id") in nodes, url, "unresolved main entity")
            if urlsplit(url).path not in ("/", "/en/", "/es/"):
                crumb = nodes.get(url + "#breadcrumbs", {})
                items = crumb.get("itemListElement", [])
                check(len(items) >= 2 and items[-1].get("item") == url and
                      [x.get("position") for x in items] == list(range(1, len(items)+1)),
                      url, "invalid breadcrumbs")
            for node in graph:
                citations = [source.get("url") for source in node.get("citation", [])]
                citation_count += len(citations)
                check(all(ref in [urljoin(url, a) for a in page.main_links] for ref in citations),
                      url, "structured citation is not visible in content")
                totals[node.get("@type")] += 1
                if node.get("@type") == "BlogPosting":
                    check(all(node.get(k) for k in ("headline", "datePublished", "author", "image")),
                          url, "incomplete BlogPosting")
                if node.get("@type") == "CreativeWork":
                    check(bool(node.get("name") and node.get("author") and node.get("inLanguage")),
                          url, "incomplete case/research schema")
        for tag, a, _ in page.tags:
            if tag == "img":
                check("alt" in a and bool(a.get("src")), url, "image missing alt/src")
        references[url] = page.targets
        # A case must have actual content and imagery, not just a shell.
        if "/projects/" in url or "/projetos/" in url:
            if urlsplit(url).path.count("/") > (3 if lang in ("en-US", "es-ES") else 2):
                check(any(tag == "article" for tag, _, _ in page.tags), url, "case article absent")

    check(editorial_groups == set(editorial), "inventory", "editorial inventory differs from sitemap")
    for key, entry in editorial.items():
        for target in entry.get("related", []):
            check(target in editorial and target != key, key, f"invalid editorial target {target}")
        if entry.get("topic"):
            check(entry["topic"] in inventory["topics"], key, "unknown topic")
    for url, expected in related_expectations.items():
        if url not in pages:
            continue
        group = alternates[url]
        code = next((lang for lang, target in group.items() if target == url and lang != "x-default"), None)
        expected_urls = [alternates.get(HOST+key, {}).get(code) for key in expected]
        actual = [urljoin(url, link) for link in pages[url].related_links]
        check(expected_urls == actual, url, "missing, wrong-language or reordered editorial link")
        if expected:
            check(all(alternates.get(target, {}).get(code) == target for target in actual),
                  url, "contextual link does not match page language")
    for url, group in alternates.items():
        for target in group.values():
            check(alternates.get(target) == group, url, f"non-reciprocal alternate {target}")
    for url, targets in references.items():
        for target in targets:
            v = urlsplit(urljoin(url, target))
            if v.scheme not in ("http", "https") or v.netloc != urlsplit(HOST).netloc:
                continue
            if v.path.startswith(SUBSITES):
                continue
            resolved = HOST + v.path
            path = file_for(resolved)
            check(path.is_file(), url, f"broken internal target {target}")
            if v.fragment and resolved in pages:
                check(unquote(v.fragment) in pages[resolved].ids, url, f"broken anchor {target}")
    for url in urls:
        check(url in (root / "llms.txt").read_text(encoding="utf-8"), url, "missing from llms.txt")
    print(f"{len(urls)} canonical pages | {dict(totals)}")
    print(f"{len(editorial_groups)} editorial groups | {all_related_count} contextual links | {citation_count} visible schema citations")
    for error in sorted(set(errors)):
        print(error, file=sys.stderr)
    print(f"{len(set(errors))} SEO errors")
    return bool(errors)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path, help="Jekyll output directory")
    sys.exit(audit(parser.parse_args().build))
