#!/usr/bin/env python3
"""Render the static site (one HTML page per language) from ``content.py``.

Usage:
    python3 src/build.py           # write index.html, ca/index.html, en/index.html
    python3 src/build.py --check   # exit 1 if the committed pages are out of date
"""

from __future__ import annotations

import argparse
import json
import sys
from html import escape
from pathlib import Path

from content import (
    CONTENT,
    COPYRIGHT_YEAR,
    DEFAULT_LANGUAGE,
    GITHUB_URL,
    LINKEDIN_URL,
    LANGUAGE_ORDER,
    LANGUAGE_PATHS,
    OWNER_NAME,
    SITE_URL,
    THESIS_REPORT_URL,
    THESIS_REPO_URL,
    Content,
)
from image_specs import AVATAR, CAT, CUENCA, KNEELING, TEAM, ImageSpec

ROOT = Path(__file__).resolve().parent.parent

# `sizes` hints: they must match the CSS layout so the browser picks the right file.
AVATAR_SIZES = "96px"
CAT_SIZES = "(max-width: 47.99rem) calc(100vw - 3rem), 352px"
KICK_SIZES = "(max-width: 63.99rem) calc(100vw - 3rem), 640px"
GALLERY_SIZES = "(max-width: 47.99rem) calc(100vw - 3rem), 400px"
# Same values as the day and night phases in styles.css.
THEME_COLORS = {"light": "#ffe9a8", "dark": "#2a1b3d"}


# Runs before the first paint, so the page never flashes the wrong light. It opens at the
# current time in València; visitors who prefer dark colours start in the night shift.
# `phaseOf` is shared with shift.js.
PHASE_SCRIPT = (
    "function phaseOf(m){return m<390||m>=1260?'night':m<600?'dawn':m<1080?'day':'dusk'}"
    "(function(d){var t=new Date().toLocaleTimeString('en-GB',{timeZone:'Europe/Madrid'}).split(':'),"
    "m=matchMedia('(prefers-color-scheme: dark)').matches?310:t[0]%24*60+ +t[1];"
    "d.className='js';d.dataset.minute=m;d.dataset.phase=phaseOf(m)})(document.documentElement)"
)


def picture(
    spec: ImageSpec,
    alt: str,
    sizes: str,
    root: str,
    *,
    css_class: str | None = None,
    eager: bool = False,
) -> str:
    """Return a <picture> with WebP sources and a JPEG fallback.

    The intrinsic width/height reserve space before the image loads, which
    avoids layout shifts. Only the avatar (above the fold) loads eagerly.
    """

    def srcset(extension: str) -> str:
        return ", ".join(
            f"{root}assets/{spec.name}-{width}.{extension} {width}w" for width in sorted(spec.widths)
        )

    loading = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    class_attr = f' class="{css_class}"' if css_class else ""
    fallback = f"{root}assets/{spec.name}-{spec.fallback_width}.jpg"
    return (
        f'<picture><source type="image/webp" srcset="{srcset("webp")}" sizes="{sizes}">'
        f'<img{class_attr} src="{fallback}" srcset="{srcset("jpg")}" sizes="{sizes}" '
        f'width="{spec.largest}" height="{spec.height_for(spec.largest)}" '
        f'alt="{escape(alt)}" {loading}></picture>'
    )


OG_LOCALES = {"es": "es_ES", "ca": "ca_ES", "en": "en_GB"}


def person_json_ld(content: Content) -> str:
    """schema.org Person markup, so search engines tie the name to the site."""
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": OWNER_NAME,
        "url": SITE_URL,
        "image": f"{SITE_URL}assets/og.jpg",
        "jobTitle": "Software developer",
        "description": content.description,
        "birthPlace": {"@type": "Place", "name": "Moixent"},
        "homeLocation": {"@type": "Place", "name": "València"},
        "sameAs": [GITHUB_URL, LINKEDIN_URL],
        "address": {"@type": "PostalAddress", "addressLocality": "València", "addressCountry": "ES"},
    }
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def render_sitemap() -> str:
    alternates = "".join(
        f'<xhtml:link rel="alternate" hreflang="{code}" href="{SITE_URL}{LANGUAGE_PATHS[code]}"/>'
        for code in LANGUAGE_ORDER
    )
    urls = "".join(
        f"<url><loc>{SITE_URL}{LANGUAGE_PATHS[code]}</loc>{alternates}</url>" for code in LANGUAGE_ORDER
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        f"{urls}</urlset>\n"
    )


def render_robots() -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n"


def render_404() -> str:
    """Error page served by GitHub Pages for unknown URLs (absolute paths: any depth)."""
    return (
        '<!DOCTYPE html>\n<html lang="en"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="robots" content="noindex">'
        "<title>404 · Carles Pérez Revert</title>"
        '<link rel="stylesheet" href="/styles.css"></head><body><main>'
        '<header class="hero"><p class="clock__time">404</p><h1>Not found · No encontrada · No trobada</h1>'
        '<nav class="links"><a href="/ca/">CA</a><a href="/">ES</a><a href="/en/">EN</a></nav>'
        "</header></main></body></html>\n"
    )


def render_manifest() -> str:
    icons = [
        {"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
        {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"},
    ]
    data = {
        "name": OWNER_NAME,
        "short_name": "Carles",
        "start_url": "/",
        "display": "browser",
        "background_color": THEME_COLORS["light"],
        "theme_color": THEME_COLORS["light"],
        "icons": icons,
    }
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


EXTRA_FILES = {
    "manifest.webmanifest": render_manifest,
    "sitemap.xml": render_sitemap,
    "robots.txt": render_robots,
    "404.html": render_404,
}


def cv_filename(lang: str) -> str:
    return f"Carles-Perez-Revert-CV-{lang}.pdf"


def root_prefix(lang: str) -> str:
    """Relative path from a language's page back to the site root."""
    return "../" if LANGUAGE_PATHS[lang] else ""


def render_head(content: Content, root: str) -> str:
    lang = content.lang
    canonical = SITE_URL + LANGUAGE_PATHS[lang]
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE_URL}{LANGUAGE_PATHS[code]}">'
        for code in LANGUAGE_ORDER
    )
    alternates += f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{LANGUAGE_PATHS[DEFAULT_LANGUAGE]}">'
    theme = "".join(
        f'<meta name="theme-color" content="{color}" media="(prefers-color-scheme: {scheme})">'
        for scheme, color in THEME_COLORS.items()
    )
    return (
        '<meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{escape(content.title)}</title>"
        f'<meta name="description" content="{escape(content.description)}">'
        f'<meta property="og:type" content="website">'
        f'<meta property="og:title" content="{escape(OWNER_NAME)}">'
        f'<meta property="og:description" content="{escape(content.description)}">'
        f'<meta property="og:url" content="{canonical}">'
        f'<meta property="og:image" content="{SITE_URL}assets/og.jpg">'
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        f'<meta property="og:locale" content="{OG_LOCALES[lang]}">'
        '<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:title" content="{escape(OWNER_NAME)}">'
        f'<meta name="twitter:description" content="{escape(content.description)}">'
        f'<meta name="twitter:image" content="{SITE_URL}assets/og.jpg">'
        f'<link rel="canonical" href="{canonical}">'
        f"{alternates}{theme}"
        f'<script type="application/ld+json">{person_json_ld(content)}</script>'
        f'<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml" sizes="any">'
        f'<link rel="icon" href="{root}assets/favicon.ico" sizes="48x48">'
        f'<link rel="icon" href="{root}assets/favicon-192.png" type="image/png" sizes="192x192">'
        f'<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">'
        f'<link rel="manifest" href="{root}manifest.webmanifest">'
        f"<script>{PHASE_SCRIPT}</script>"
        f'<link rel="preload" href="{root}assets/fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>'
        f'<link rel="stylesheet" href="{root}styles.css">'
        f'<script src="{root}shift.js" defer></script>'
    )


def render_language_switcher(current: str, root: str) -> str:
    links = []
    for code in LANGUAGE_ORDER:
        current_attr = ' aria-current="page"' if code == current else ""
        links.append(
            f'<a href="{root}{LANGUAGE_PATHS[code]}"{current_attr} hreflang="{code}" lang="{code}">{code.upper()}</a>'
        )
    return f'<nav class="lang" aria-label="Language · Idioma · Llengua">{" · ".join(links)}</nav>'


def minutes(time: str) -> int:
    hours, mins = time.split(":")
    return int(hours) * 60 + int(mins)


def render_dial(content: Content) -> str:
    """The 24-hour axis. Hidden by CSS without JavaScript, where it could do nothing."""
    marks = "".join(f'<i style="--at:{minutes(s.time) / 1440:.4f}"></i>' for s in content.shifts)
    hours = "".join(f'<span style="--at:{h / 24:.2f}">{h:02d}</span>' for h in (0, 6, 12, 18, 24))
    return (
        f'<aside class="dial" aria-label="{escape(content.dial_label)}">'
        '<div class="dial__scale">'
        f'<div class="dial__marks" aria-hidden="true"><div class="dial__line"></div>{hours}{marks}</div>'
        f'<input id="time" type="range" min="0" max="1430" step="10" value="310" '
        f'aria-label="{escape(content.dial_label)}" autocomplete="off"></div>'
        f'<button type="button" id="now">{escape(content.now_label)}</button></aside>'
    )


def render_hero(content: Content, root: str) -> str:
    avatar = picture(AVATAR, OWNER_NAME, AVATAR_SIZES, root, css_class="avatar", eager=True)
    return (
        '<header class="hero">'
        f"{render_language_switcher(content.lang, root)}"
        f'<div class="hero__name">{avatar}<div><h1>{escape(OWNER_NAME)}</h1>'
        f'<p class="role">{escape(content.kicker)}</p></div></div>'
        f'<p class="lead">{escape(content.lead)}</p>'
        '<nav class="links">'
        f'<a href="{GITHUB_URL}">GitHub</a>'
        f'<a href="{LINKEDIN_URL}">LinkedIn</a>'
        f'<a href="{root}cv/{cv_filename(content.lang)}">{escape(content.cv_label)}</a>'
        f'<a href="#experience">{escape(content.experience_label)}</a>'
        "</nav>"
        f'<div class="clock" data-idle="{escape(content.idle_text)}" data-next="{escape(content.next_label)}">'
        '<p class="clock__time" id="clock" aria-hidden="true">05:10</p>'
        '<div class="clock__status"><p id="doing"></p><p id="next"></p>'
        f'<p class="clock__hint">{escape(content.dial_hint)}</p></div></div></header>'
    )


def render_projects(content: Content) -> str:
    items = [
        f"<li><h3>{escape(p.name)}</h3><div><p>{escape(p.description)}</p>"
        f'<p class="tag">{escape(p.tags)}</p></div></li>'
        for p in content.projects
    ]
    thesis = content.thesis
    items.append(
        f"<li><h3>{escape(thesis.title)}</h3><div><p>{escape(thesis.description)}</p>"
        f'<p class="tag"><a href="{THESIS_REPO_URL}">{escape(thesis.code_label)}</a>'
        f' · <a href="{THESIS_REPORT_URL}">{escape(thesis.report_label)}</a></p></div></li>'
    )
    return (
        f'<section id="projects"><h2>{escape(content.projects_heading)}</h2>'
        f'<ol class="project-list">{"".join(items)}</ol></section>'
    )


def render_home(content: Content) -> str:
    shifts = "".join(
        f'<li class="shift" data-start="{minutes(s.time)}"><time datetime="{s.time}">{s.time}</time>'
        f"<div><h3>{escape(s.title)}</h3><p>{escape(s.text)}</p></div></li>"
        for s in content.shifts
    )
    always = "".join(f"<li><h4>{escape(c.title)}</h4><p>{escape(c.text)}</p></li>" for c in content.always)
    return (
        f'<section id="home"><h2>{escape(content.home_heading)}</h2>'
        f'<p class="subtitle">{escape(content.home_subtitle)}</p>'
        f'<ol class="shifts">{shifts}</ol>'
        f'<h3 class="always-heading">{escape(content.always_heading)}</h3><ul class="always">{always}</ul>'
        f'<p class="rule"><b>{escape(content.rule.title)}.</b> {escape(content.rule.text)}</p></section>'
    )


def render_football(content: Content, root: str) -> str:
    credit = f"CD Cuenca Mestallistes 1925 · {escape(content.cuenca_credit)}"
    return (
        f'<section id="football"><h2>{escape(content.football_heading)}</h2>'
        f'<div class="football-intro"><p class="prose">{escape(content.origin)} {escape(content.football_text)}</p>'
        f"<figure>{picture(TEAM, content.team_alt, GALLERY_SIZES, root)}"
        f"<figcaption>{escape(content.team_caption)}</figcaption></figure></div>"
        '<div class="gallery">'
        f"<figure>{picture(CUENCA, content.cuenca_action_alt, KICK_SIZES, root)}"
        f"<figcaption>{credit}</figcaption></figure>"
        f'<figure class="gallery__tall">{picture(KNEELING, content.cuenca_kneeling_alt, GALLERY_SIZES, root)}'
        f"<figcaption>{credit}</figcaption></figure>"
        "</div></section>"
    )


def render_cat(content: Content, root: str) -> str:
    return (
        f'<section id="cat"><h2>{escape(content.cat_heading)}</h2>'
        f'<figure class="cat">{picture(CAT, content.cat_alt, CAT_SIZES, root)}'
        f"<figcaption>{escape(content.cat_caption)}</figcaption></figure></section>"
    )


def render_experience(content: Content) -> str:
    jobs = "".join(
        f"<div><dt>{escape(j.period)}</dt><dd><b>{escape(j.organisation)}</b> · "
        f"{escape(j.role)}<br>{escape(j.summary)}</dd></div>"
        for j in content.jobs
    )
    return (
        f'<section id="experience"><h2>{escape(content.experience_heading)}</h2>'
        f'<dl class="resume">{jobs}</dl><p class="note">{escape(content.education)}</p></section>'
    )


def render_page(lang: str) -> str:
    """Render the complete HTML document for one language."""
    content = CONTENT[lang]
    root = root_prefix(lang)
    body = (
        f'<a class="skip" href="#home">{escape(content.skip_label)}</a>'
        f"{render_dial(content)}"
        "<main>"
        f"{render_hero(content, root)}"
        f"{render_home(content)}"
        f"{render_projects(content)}"
        f"{render_football(content, root)}"
        f"{render_cat(content, root)}"
        f"{render_experience(content)}"
        "</main>"
        f'<footer><p>© {COPYRIGHT_YEAR} {escape(OWNER_NAME)}</p></footer>'
    )
    return f'<!DOCTYPE html>\n<html lang="{lang}"><head>{render_head(content, root)}</head><body>{body}</body></html>\n'


def output_path(lang: str) -> Path:
    return ROOT / LANGUAGE_PATHS[lang] / "index.html"


def build() -> None:
    for lang in CONTENT:
        path = output_path(lang)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_page(lang), encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    for name, render in EXTRA_FILES.items():
        (ROOT / name).write_text(render(), encoding="utf-8")
        print(f"wrote {name}")


def check() -> int:
    """Return 1 if any committed page differs from a fresh render."""
    stale = [
        str(output_path(lang).relative_to(ROOT))
        for lang in CONTENT
        if not output_path(lang).exists()
        or output_path(lang).read_text(encoding="utf-8") != render_page(lang)
    ]
    stale += [
        name
        for name, render in EXTRA_FILES.items()
        if not (ROOT / name).exists() or (ROOT / name).read_text(encoding="utf-8") != render()
    ]
    if stale:
        print("Out of date (run `python3 src/build.py`): " + ", ".join(stale), file=sys.stderr)
        return 1
    print("All pages are up to date.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="verify committed pages are current")
    args = parser.parse_args()
    if args.check:
        return check()
    build()
    return 0


if __name__ == "__main__":
    sys.exit(main())
