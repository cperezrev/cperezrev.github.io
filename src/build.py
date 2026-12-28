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
    EMAIL,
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
from cv_content import CV, SKILLS
from image_specs import AVATAR, CAT, CUENCA, KNEELING, TEAM, ImageSpec
from projects import LABELS, PROJECT_PAGES, SECTION_PATHS, ProjectPage

ROOT = Path(__file__).resolve().parent.parent

# `sizes` hints: they must match the CSS layout so the browser picks the right file.
AVATAR_SIZES = "96px"
CAT_SIZES = "(max-width: 47.99rem) calc(100vw - 3rem), 352px"
KICK_SIZES = "(max-width: 63.99rem) calc(100vw - 3rem), 640px"
TV_SIZES = "(max-width: 63.99rem) calc(100vw - 3rem), 960px"
TV_SMALL_SIZES = "(max-width: 47.99rem) calc(100vw - 3rem), 480px"
PHONE_SIZES = "(max-width: 47.99rem) min(100vw - 3rem, 300px), 300px"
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


def external_link(url: str, text: str) -> str:
    """A link to another site: it opens in a new tab."""
    return f'<a href="{url}" target="_blank" rel="noopener">{escape(text)}</a>'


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


KNOWS_ABOUT = ["Angular", "NestJS", "Node.js", "TypeScript", "Python", "MySQL", "PostgreSQL", "Docker", "Android"]
OG_IMAGE_ALT = "Carles Pérez Revert, full-stack developer, València"
OG_LOCALES = {"es": "es_ES", "ca": "ca_ES", "en": "en_GB"}


def person_json_ld(content: Content) -> str:
    """schema.org Person markup, so search engines tie the name to the site."""
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": OWNER_NAME,
        "url": SITE_URL,
        "image": f"{SITE_URL}assets/og.jpg",
        "jobTitle": "Full-stack developer",
        "worksFor": {"@type": "Organization", "name": "Display None Studio"},
        "knowsAbout": KNOWS_ABOUT,
        "description": content.description,
        "birthPlace": {"@type": "Place", "name": "Moixent"},
        "homeLocation": {"@type": "Place", "name": "València"},
        "sameAs": [GITHUB_URL, LINKEDIN_URL],
        "address": {"@type": "PostalAddress", "addressLocality": "València", "addressCountry": "ES"},
    }
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def project_paths(slug: str) -> dict[str, str]:
    """Path of a project page in every language."""
    return {code: f"{LANGUAGE_PATHS[code]}{SECTION_PATHS[code]}{slug}/" for code in LANGUAGE_ORDER}


def render_sitemap() -> str:
    urls = ""
    for paths in (LANGUAGE_PATHS, *(project_paths(p.slug) for p in PROJECT_PAGES[DEFAULT_LANGUAGE])):
        alternates = "".join(
            f'<xhtml:link rel="alternate" hreflang="{code}" href="{SITE_URL}{paths[code]}"/>'
            for code in LANGUAGE_ORDER
        )
        urls += "".join(f"<url><loc>{SITE_URL}{paths[code]}</loc>{alternates}</url>" for code in LANGUAGE_ORDER)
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
    """The résumé for ``lang``, or the default one if there is none in that language."""
    lang = lang if lang in CV else DEFAULT_LANGUAGE
    return f"Carles-Perez-Revert-CV-{lang}.pdf"


def root_prefix(path: str) -> str:
    """Relative path from the page in directory ``path`` back to the site root."""
    return "../" * path.count("/")


def render_head(content: Content, root: str, page: ProjectPage | None = None) -> str:
    """The <head> of the home page or, with ``page``, of a project page."""
    lang = content.lang
    paths = project_paths(page.slug) if page else LANGUAGE_PATHS
    title = f"{page.name} · {OWNER_NAME}" if page else content.title
    share_title = title if page else OWNER_NAME
    description = page.summary if page else content.description
    json_ld = "" if page else f'<script type="application/ld+json">{person_json_ld(content)}</script>'
    dial = "" if page else f'<script src="{root}shift.js" defer></script>'
    canonical = SITE_URL + paths[lang]
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE_URL}{paths[code]}">'
        for code in LANGUAGE_ORDER
    )
    alternates += f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{paths[DEFAULT_LANGUAGE]}">'
    theme = "".join(
        f'<meta name="theme-color" content="{color}" media="(prefers-color-scheme: {scheme})">'
        for scheme, color in THEME_COLORS.items()
    )
    return (
        '<meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{escape(title)}</title>"
        f'<meta name="description" content="{escape(content.description)}">'
        f'<meta property="og:type" content="website">'
        f'<meta property="og:title" content="{escape(OWNER_NAME)}">'
        f'<meta property="og:description" content="{escape(content.description)}">'
        f'<meta property="og:url" content="{canonical}">'
        f'<meta property="og:image" content="{SITE_URL}assets/og.jpg">'
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        f'<meta property="og:image:alt" content="{OG_IMAGE_ALT}">'
        f'<meta property="og:site_name" content="{escape(OWNER_NAME)}">'
        f'<meta property="og:locale" content="{OG_LOCALES[lang]}">'
        '<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:title" content="{escape(OWNER_NAME)}">'
        f'<meta name="twitter:description" content="{escape(content.description)}">'
        f'<meta name="twitter:image" content="{SITE_URL}assets/og.jpg">'
        f'<link rel="canonical" href="{canonical}">'
        f"{alternates}{theme}"
        f"{json_ld}"
        f'<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml" sizes="any">'
        f'<link rel="icon" href="{root}assets/favicon.ico" sizes="48x48">'
        f'<link rel="icon" href="{root}assets/favicon-192.png" type="image/png" sizes="192x192">'
        f'<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">'
        f'<link rel="manifest" href="{root}manifest.webmanifest">'
        f"<script>{PHASE_SCRIPT}</script>"
        f'<link rel="preload" href="{root}assets/fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>'
        f'<link rel="stylesheet" href="{root}styles.css">'
        f'{dial}<script src="{root}scroll.js" defer></script>'
    )


def render_language_switcher(current: str, root: str, paths: dict[str, str] = LANGUAGE_PATHS) -> str:
    links = []
    for code in LANGUAGE_ORDER:
        current_attr = ' aria-current="page"' if code == current else ""
        links.append(
            f'<a href="{root}{paths[code]}"{current_attr} hreflang="{code}" lang="{code}">{code.upper()}</a>'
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


def render_to_top(content: Content) -> str:
    label = escape(content.top_label)
    return (
        f'<a class="to-top" href="#top" aria-label="{label}" title="{label}">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20V5M5 11.5 12 4.5l7 7"/></svg></a>'
    )


def render_hero(content: Content, root: str) -> str:
    """The start of the home page.

    The face and the name are direct children of <main>, because `position: sticky` only
    lasts as long as the parent does (see scroll.js).
    """
    avatar = picture(AVATAR, OWNER_NAME, AVATAR_SIZES, root, css_class="avatar", eager=True)
    return (
        f"{render_language_switcher(content.lang, root)}"
        f"{avatar}<h1>{escape(OWNER_NAME)}</h1>"
        f'<p class="role">{escape(content.kicker)}</p>'
        f'<p class="lead">{escape(content.lead)}</p>'
        '<nav class="links">'
        f'<a href="mailto:{EMAIL}">{escape(content.contact_label)}</a>'
        f"{external_link(GITHUB_URL, 'GitHub')}"
        f"{external_link(LINKEDIN_URL, 'LinkedIn')}"
        f'<a href="{root}cv/{cv_filename(content.lang)}">{escape(content.cv_label)}</a>'
        f'<a href="#experience">{escape(content.experience_label)}</a>'
        "</nav>"
        f'<div class="clock" data-idle="{escape(content.idle_text)}" data-next="{escape(content.next_label)}">'
        '<p class="clock__time" id="clock" aria-hidden="true">05:10</p>'
        '<div class="clock__status"><p id="doing"></p><p id="next"></p>'
        f'<p class="clock__hint">{escape(content.dial_hint)}</p></div></div>'
    )


def render_projects(content: Content) -> str:
    pages = PROJECT_PAGES[content.lang]
    section = SECTION_PATHS[content.lang]
    items = [
        f'<li><h3><a href="{section}{page.slug}/">{escape(p.name)}</a></h3><div>'
        f"<p>{escape(p.description)}</p>"
        f'<p class="tag">{escape(p.tags)}</p></div></li>'
        for p, page in zip(content.projects, pages, strict=True)
    ]
    thesis = content.thesis
    items.append(
        f"<li><h3>{escape(thesis.title)}</h3><div><p>{escape(thesis.description)}</p>"
        f'<p class="tag">{external_link(THESIS_REPO_URL, thesis.code_label)}'
        f" · {external_link(THESIS_REPORT_URL, thesis.report_label)}</p></div></li>"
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
    """The current job comes first with what was built there; the earlier ones are a short list."""
    current, *earlier = content.jobs

    def case_name(name: str, url: str) -> str:
        return external_link(url, name) if url else escape(name)

    cases = "".join(
        f"<li><h4>{case_name(c.name, c.url)}</h4><p>{escape(c.text)}</p>"
        f'<p class="tag">{escape(c.tags)}</p></li>'
        for c in content.cases
    )
    jobs = "".join(
        f"<div><dt>{escape(j.period)}</dt><dd><b>{escape(j.organisation)}</b> · "
        f"{escape(j.role)}<br>{escape(j.summary)}</dd></div>"
        for j in earlier
    )
    skills = "".join(
        f"<div><dt>{escape(name)}</dt><dd>{escape(text)}</dd></div>" for name, text in SKILLS[content.lang]
    )
    return (
        f'<section id="experience"><h2>{escape(content.experience_heading)}</h2>'
        f'<h3 class="job">{escape(current.organisation)}</h3>'
        f'<p class="role">{escape(current.role)}, {escape(current.period)}</p>'
        f'<p class="prose">{escape(current.summary)}</p><ul class="cases">{cases}</ul>'
        f'<dl class="resume">{jobs}</dl><p class="note">{escape(content.education)}</p>'
        f'<h3 class="job">{escape(content.skills_heading)}</h3><dl class="resume skills">{skills}</dl></section>'
    )


def render_project_page(lang: str, page: ProjectPage) -> str:
    """Render one project page: what it is, a hard problem, pictures and what is inside."""
    content, labels = CONTENT[lang], LABELS[lang]
    paths = project_paths(page.slug)
    root = root_prefix(paths[lang])
    figures: dict[str, str] = {"tv": "", "phone": ""}
    for index, shot in enumerate(page.shots):
        wide = shot.image.aspect[0] > shot.image.aspect[1]
        sizes = (TV_SIZES if index == 0 else TV_SMALL_SIZES) if wide else PHONE_SIZES
        figures["tv" if wide else "phone"] += (
            f"<figure>{picture(shot.image, shot.alt, sizes, root, eager=index == 0)}"
            f"<figcaption>{escape(shot.caption)}</figcaption></figure>"
        )
    media = "".join(f'<div class="shots shots--{kind}">{html}</div>' for kind, html in figures.items() if html)
    if page.chat:
        messages = "".join(
            f'<li{" class=bot" if m.bot else ""}><b>{escape(m.author)}</b><p>{escape(m.text)}</p></li>'
            for m in page.chat
        )
        media = f'<ol class="chat">{messages}</ol>'
    note = page.note or (labels.chat_note if page.chat else labels.demo_note)
    problem = "".join(f"<p>{escape(text)}</p>" for text in page.problem)
    facts = "".join(f"<li>{escape(text)}</li>" for text in page.facts)
    others = "".join(
        f'<li><a href="../{other.slug}/">{escape(other.name)}</a></li>'
        for other in PROJECT_PAGES[lang]
        if other.slug != page.slug
    )
    home = root + LANGUAGE_PATHS[lang] or "./"
    body = (
        f'<a class="skip" href="#content">{escape(content.skip_label)}</a>'
        '<main><header class="project-head">'
        f'<a class="back" href="{home}#projects">{escape(labels.back)}</a>'
        f"{render_language_switcher(lang, root, paths)}"
        f'<h1 id="content">{escape(page.name)}</h1><p class="lead">{escape(page.summary)}</p>'
        f'<p class="tag">{escape(page.tags)}</p></header>'
        f'{media}<p class="tag shots-note">{escape(note)}</p>'
        f'<section class="split"><h2>{escape(page.problem_heading)}</h2><div class="prose">{problem}</div></section>'
        f'<section class="split"><h2>{escape(labels.inside)}</h2><ul class="facts prose">{facts}</ul></section>'
        f'<section class="split"><h2>{escape(labels.more)}</h2><ul class="more">{others}</ul></section></main>'
        f'<footer><p>© {COPYRIGHT_YEAR} {escape(OWNER_NAME)} · <a href="mailto:{EMAIL}">{EMAIL}</a></p></footer>'
        f"{render_to_top(content)}"
    )
    return (
        f'<!DOCTYPE html>\n<html lang="{lang}"><head>{render_head(content, root, page)}</head>'
        f'<body id="top" class="project">{body}</body></html>\n'
    )


def render_page(lang: str) -> str:
    """Render the home page for one language."""
    content = CONTENT[lang]
    root = root_prefix(LANGUAGE_PATHS[lang])
    body = (
        f'<a class="skip" href="#experience">{escape(content.skip_label)}</a>'
        f"{render_dial(content)}"
        '<div class="bar" aria-hidden="true"></div><main class="home">'
        f"{render_hero(content, root)}"
        f"{render_experience(content)}"
        f"{render_projects(content)}"
        f"{render_home(content)}"
        f"{render_football(content, root)}"
        f"{render_cat(content, root)}"
        "</main>"
        f"<footer><p>© {COPYRIGHT_YEAR} {escape(OWNER_NAME)}</p></footer>{render_to_top(content)}"
    )
    return f'<!DOCTYPE html>\n<html lang="{lang}"><head>{render_head(content, root)}</head><body id="top">{body}</body></html>\n'


def output_path(lang: str) -> Path:
    return ROOT / LANGUAGE_PATHS[lang] / "index.html"


def all_pages() -> dict[Path, tuple[str, str]]:
    """Every generated page: file -> (language, HTML)."""
    pages = {output_path(lang): (lang, render_page(lang)) for lang in CONTENT}
    for lang in CONTENT:
        for page in PROJECT_PAGES[lang]:
            path = ROOT / project_paths(page.slug)[lang] / "index.html"
            pages[path] = (lang, render_project_page(lang, page))
    return pages


def build() -> None:
    for path, (_, html) in all_pages().items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    for name, render in EXTRA_FILES.items():
        (ROOT / name).write_text(render(), encoding="utf-8")
        print(f"wrote {name}")


def check() -> int:
    """Return 1 if any committed page differs from a fresh render."""
    stale = [
        str(path.relative_to(ROOT))
        for path, (_, html) in all_pages().items()
        if not path.exists() or path.read_text(encoding="utf-8") != html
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
