#!/usr/bin/env python3
"""Build page-family stylesheets from the canonical site stylesheet."""

import argparse
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "site.css"
OUTPUT_DIR = ROOT / "assets"

SECTION_FAMILIES = {
    "Home: a short narrative, one evidence point at a time": "home",
    "Selected homepage opening: portrait first on mobile, split editorial layout on desktop.": "home",
    "The home keeps its dedicated risograph compositions.": "home",
    "Home narrative v2: personal trajectory, one engineering case, one research thread.": "home",
    "Home: personal trajectory timeline.": "home",
    "Home: editorial overview of the three projects and research thread.": "home",
    "Home: career evidence follows the project overview.": "home",
    "The current home keeps a light footer; the alternate home copy stays intact.": "home",
    "Curriculum: concise professional overview, internal navigation, and clear study status.": "curriculum",
    "Curriculum: tell the professional story after the approved hero and metrics.": "curriculum",
    "Focused project pages linked from the CV portfolio.": "curriculum",
    "Project list and internal case studies": "projects",
    "Case pages use individual editorial illustrations and inline evidence.": "projects",
    "Web project list and pagination on the Projects page": "projects",
    "Project cases without reliable dates use three compact context facts.": "projects",
    "Articles": "blog",
    "Blog index and long-form reading pages": "blog",
    "Research overview and evidence-led study pages.": "research",
    "Research case pages: visual narrative, method, evidence, and interpretation.": "research",
}

FAMILIES = ("core", "home", "curriculum", "projects", "blog", "research")
SECTION_HEADER = re.compile(r"^/\* (.+?) \*/\s*$")

# Only prune complete one-line rules whose *every* selector begins with an
# explicit, mutually exclusive page-family class. Leave complex, multiline,
# shared, and ambiguous rules alone; preserve cascade order and declarations.
# These classes are assigned by the page templates, not by interactive JS.
PAGE_SCOPE_FAMILIES = {
    "home-page": "home",
    "home-story-v2": "home",
    "curriculum-page": "curriculum",
    "curriculum-project-page": "curriculum",
    "projects-page": "projects",
    "project-case-page": "projects",
    "blog-index-page": "blog",
    "blog-article-page": "blog",
    "research-page": "research",
}
COMPLETE_RULE = re.compile(r"^\s*([^{}]+)\{[^{}]*\}\s*$")
PAGE_SCOPE = re.compile(r"^(?:body)?\.([a-z0-9-]+)(?=$|[\s.:#\[>+~])")


def scoped_families(line):
    rule = COMPLETE_RULE.fullmatch(line)
    if not rule:
        return None
    owners = set()
    for selector in rule.group(1).split(","):
        scope = PAGE_SCOPE.match(selector.strip())
        if not scope or scope.group(1) not in PAGE_SCOPE_FAMILIES:
            return None
        owners.add(PAGE_SCOPE_FAMILIES[scope.group(1)])
    return owners


def prune_other_page_rules(content, family):
    return "".join(
        line for line in content.splitlines(keepends=True)
        if (owners := scoped_families(line)) is None or family in owners
    )


def divide_sections(source):
    lines = source.splitlines(keepends=True)
    headers = [
        (index, match.group(1))
        for index, line in enumerate(lines)
        if (match := SECTION_HEADER.match(line.rstrip("\r\n")))
    ]
    sections = []
    if headers:
        sections.append(("core", "".join(lines[: headers[0][0]])))
    else:
        sections.append(("core", source))

    seen = set()
    for position, (start, title) in enumerate(headers):
        end = headers[position + 1][0] if position + 1 < len(headers) else len(lines)
        family = SECTION_FAMILIES.get(title, "core")
        if title in SECTION_FAMILIES:
            seen.add(title)
        sections.append((family, "".join(lines[start:end])))

    missing = set(SECTION_FAMILIES) - seen
    if missing:
        raise ValueError("Missing CSS section markers: " + ", ".join(sorted(missing)))
    return sections


def outputs():
    source = SOURCE.read_text()
    sections = divide_sections(source)
    bundles = {
        family: prune_other_page_rules("".join(content for owner, content in sections if owner in ("core", family)), family).rstrip() + "\n"
        for family in FAMILIES
    }
    return {
        OUTPUT_DIR / f"site-{family}.css": content
        for family, content in bundles.items()
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated files are stale")
    args = parser.parse_args()

    stale = []
    for path, content in outputs().items():
        if args.check:
            if not path.exists() or path.read_text() != content:
                stale.append(path.relative_to(ROOT).as_posix())
        else:
            path.write_text(content)

    if stale:
        print("Generated CSS bundles are stale: " + ", ".join(stale), file=sys.stderr)
        return 1
    if args.check:
        print("Generated CSS bundles match assets/site.css")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
