"""Checks on the generated site. Standard library only; run from the repo root:

    python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import dataclasses
import re
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build  # noqa: E402  (needs the sys.path entry above)
from content import CONTENT, LANGUAGE_ORDER, LANGUAGE_PATHS, SITE_URL  # noqa: E402
from cv_content import CV  # noqa: E402
from projects import PROJECT_PAGES  # noqa: E402


class _PageParser(HTMLParser):
    """Collects the elements the tests care about."""

    def __init__(self) -> None:
        super().__init__()
        self.images: list[dict[str, str | None]] = []
        self.ids: list[str] = []
        self.hrefs: list[str] = []
        self.srcsets: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "img":
            self.images.append(attributes)
        if "id" in attributes and attributes["id"]:
            self.ids.append(attributes["id"])
        if tag == "a" and attributes.get("href"):
            self.hrefs.append(attributes["href"])
        if "srcset" in attributes and attributes["srcset"]:
            self.srcsets.append(attributes["srcset"])


def parse(path: Path) -> _PageParser:
    parser = _PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


class ContentTests(unittest.TestCase):
    def test_every_language_is_fully_translated(self) -> None:
        """No empty strings in any language (dataclass fields are all required)."""
        for lang, content in CONTENT.items():
            for field in dataclasses.fields(content):
                value = getattr(content, field.name)
                self.assertTrue(value, f"{lang}.{field.name} is empty")

    def test_language_switcher_covers_all_languages(self) -> None:
        self.assertEqual(set(LANGUAGE_ORDER), set(CONTENT))
        self.assertEqual(set(LANGUAGE_PATHS), set(CONTENT))


class GeneratedPageTests(unittest.TestCase):
    def test_committed_pages_are_up_to_date(self) -> None:
        self.assertEqual(build.check(), 0)

    def test_every_image_has_alt_and_dimensions(self) -> None:
        for path in build.all_pages():
            for image in parse(path).images:
                with self.subTest(page=path, src=image.get("src")):
                    self.assertTrue(image.get("alt"), "missing alt text")
                    self.assertTrue(image.get("width") and image.get("height"))

    def test_referenced_images_exist(self) -> None:
        for path in build.all_pages():
            for srcset in parse(path).srcsets:
                for candidate in srcset.split(","):
                    relative = candidate.strip().split(" ")[0]
                    with self.subTest(page=path, file=relative):
                        self.assertTrue((path.parent / relative).is_file())

    def test_in_page_links_point_to_existing_ids(self) -> None:
        for path in build.all_pages():
            page = parse(path)
            for href in (h for h in page.hrefs if h.startswith("#")):
                with self.subTest(page=path, href=href):
                    self.assertIn(href[1:], page.ids)

    def test_relative_links_reach_a_file(self) -> None:
        for path in build.all_pages():
            for href in parse(path).hrefs:
                if re.match(r"[a-z]+:|#", href):
                    continue
                target = (path.parent / href.split("#")[0]).resolve()
                with self.subTest(page=path, href=href):
                    self.assertTrue(target.is_file() or (target / "index.html").is_file())

    def test_own_absolute_urls_reach_a_file(self) -> None:
        """Canonical, alternate, sharing and sitemap URLs (the link check skips our own domain)."""
        sources = [html for _, html in build.all_pages().values()] + [build.render_sitemap()]
        urls = {url for source in sources for url in re.findall(rf'{re.escape(SITE_URL)}[^"<#]*', source)}
        self.assertGreaterEqual(len(urls), len(build.all_pages()))
        for url in urls:
            target = ROOT / url.removeprefix(SITE_URL)
            with self.subTest(url=url):
                self.assertTrue(target.is_file() or (target / "index.html").is_file())

    def test_only_external_links_open_a_new_tab(self) -> None:
        for path, (_, html) in build.all_pages().items():
            for tag in re.findall(r"<a [^>]+>", html):
                with self.subTest(page=path, tag=tag):
                    self.assertEqual('href="http' in tag, 'target="_blank" rel="noopener"' in tag)

    def test_html_lang_and_canonical(self) -> None:
        for path, (lang, html) in build.all_pages().items():
            self.assertIn(f'<html lang="{lang}">', html)
            self.assertRegex(html, r'<link rel="canonical" href="https://[^"]+">')

    def test_no_unescaped_placeholders_left(self) -> None:
        for lang in CONTENT:
            html = build.output_path(lang).read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"\{[a-z_]+\}", html), f"template placeholder in {lang}")


class ProjectPageTests(unittest.TestCase):
    def test_languages_have_the_same_pages_and_pictures(self) -> None:
        def outline(lang: str) -> list[tuple[str, list[str], int, int]]:
            return [
                (p.slug, [s.image.name for s in p.shots], len(p.facts), len(p.chat)) for p in PROJECT_PAGES[lang]
            ]

        for lang in CONTENT:
            self.assertEqual(outline(lang), outline("es"))

    def test_resume_projects_have_a_page(self) -> None:
        for lang, cv in CV.items():
            self.assertLessEqual({p.slug for p in cv.projects}, {p.slug for p in PROJECT_PAGES[lang]})

    def test_sitemap_lists_every_page(self) -> None:
        self.assertEqual(build.render_sitemap().count("<loc>"), len(build.all_pages()))


class NightShiftTests(unittest.TestCase):
    def test_shifts_are_ordered_and_reachable_with_the_dial(self) -> None:
        """The dial moves in 10-minute steps, and the languages must agree on the times."""
        for lang, content in CONTENT.items():
            starts = [build.minutes(shift.time) for shift in content.shifts]
            with self.subTest(lang=lang):
                self.assertEqual(starts, sorted(set(starts)))
                self.assertTrue(all(start % 10 == 0 for start in starts))
                self.assertEqual([s.time for s in content.shifts], [s.time for s in CONTENT["es"].shifts])

    def test_toolbar_colours_match_the_stylesheet(self) -> None:
        css = (ROOT / "styles.css").read_text(encoding="utf-8")
        script = (ROOT / "shift.js").read_text(encoding="utf-8")
        for phase in ("dawn", "dusk", "night"):
            colour = re.search(rf'data-phase="{phase}"\] {{\s+--bg: (#\w+)', css).group(1)
            self.assertIn(f'{phase}: "{colour}"', script)
        self.assertIn(f'day: "{build.THEME_COLORS["light"]}"', script)
        self.assertIn(f'night: "{build.THEME_COLORS["dark"]}"', script)

    def test_page_loads_nothing_from_other_sites(self) -> None:
        css = (ROOT / "styles.css").read_text(encoding="utf-8")
        for relative in re.findall(r'url\("([^"]+)"\)', css):
            self.assertTrue((ROOT / relative).is_file(), relative)
        for lang in CONTENT:
            html = build.render_page(lang)
            self.assertNotRegex(html, r'<script[^>]+src="https?:|rel="(?:stylesheet|preload)" href="https?:')


class ScrollTests(unittest.TestCase):
    def test_every_page_has_a_way_back_to_the_top(self) -> None:
        for path, (lang, html) in build.all_pages().items():
            with self.subTest(page=path):
                self.assertIn(f'class="to-top" href="#top" aria-label="{CONTENT[lang].top_label}"', html)
                self.assertRegex(html, r'<script src="(?:\.\./)*scroll\.js" defer>')

    def test_face_and_name_stick_for_the_whole_home_page(self) -> None:
        """Sticky ends with the parent, so both must be direct children of <main>."""
        for lang in CONTENT:
            html = build.render_page(lang)
            self.assertRegex(html, r'<main class="home"><nav class="lang".*?</nav><picture>.*?</picture><h1>')


class SeoFilesTests(unittest.TestCase):
    def test_sitemap_lists_every_language(self) -> None:
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        for lang in LANGUAGE_ORDER:
            self.assertIn(f"<loc>{SITE_URL}{LANGUAGE_PATHS[lang]}</loc>", sitemap)

    def test_robots_points_to_sitemap(self) -> None:
        self.assertIn(f"Sitemap: {SITE_URL}sitemap.xml", (ROOT / "robots.txt").read_text(encoding="utf-8"))

    def test_social_card_exists_and_is_referenced(self) -> None:
        self.assertTrue((ROOT / "assets" / "og.jpg").exists())
        for lang in LANGUAGE_ORDER:
            html = build.render_page(lang)
            self.assertIn(f'property="og:image" content="{SITE_URL}assets/og.jpg"', html)
            self.assertIn('name="twitter:card"', html)
            self.assertIn("application/ld+json", html)

    def test_favicon_pack_exists_and_is_linked(self) -> None:
        names = ["favicon.svg", "favicon.ico", "favicon-192.png", "apple-touch-icon.png", "icon-192.png", "icon-512.png"]
        for name in names:
            self.assertTrue((ROOT / "assets" / name).exists(), name)
        for lang in LANGUAGE_ORDER:
            html = build.render_page(lang)
            self.assertIn("assets/favicon.svg", html)
            self.assertIn("assets/favicon.ico", html)
            self.assertIn("apple-touch-icon.png", html)
            self.assertIn("manifest.webmanifest", html)

    def test_404_page_exists(self) -> None:
        self.assertTrue((ROOT / "404.html").exists())


if __name__ == "__main__":
    unittest.main()
