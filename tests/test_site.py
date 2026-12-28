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


def parse(lang: str) -> _PageParser:
    parser = _PageParser()
    parser.feed(build.output_path(lang).read_text(encoding="utf-8"))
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
        for lang in CONTENT:
            for image in parse(lang).images:
                with self.subTest(lang=lang, src=image.get("src")):
                    self.assertTrue(image.get("alt"), "missing alt text")
                    self.assertTrue(image.get("width") and image.get("height"))

    def test_referenced_images_exist(self) -> None:
        for lang in CONTENT:
            page_dir = build.output_path(lang).parent
            for srcset in parse(lang).srcsets:
                for candidate in srcset.split(","):
                    relative = candidate.strip().split(" ")[0]
                    with self.subTest(lang=lang, file=relative):
                        self.assertTrue((page_dir / relative).is_file())

    def test_in_page_links_point_to_existing_ids(self) -> None:
        for lang in CONTENT:
            page = parse(lang)
            for href in (h for h in page.hrefs if h.startswith("#")):
                with self.subTest(lang=lang, href=href):
                    self.assertIn(href[1:], page.ids)

    def test_html_lang_and_canonical(self) -> None:
        for lang in CONTENT:
            html = build.output_path(lang).read_text(encoding="utf-8")
            self.assertIn(f'<html lang="{lang}">', html)
            self.assertRegex(html, r'<link rel="canonical" href="https://[^"]+">')

    def test_no_unescaped_placeholders_left(self) -> None:
        for lang in CONTENT:
            html = build.output_path(lang).read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"\{[a-z_]+\}", html), f"template placeholder in {lang}")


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
