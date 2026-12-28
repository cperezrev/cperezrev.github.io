#!/usr/bin/env python3
"""Generate the PDF résumés from ``cv_content.py`` (Chrome headless).

Usage: python3 src/cv.py        # writes cv/Carles-Perez-Revert-CV-<lang>.pdf
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

from build import ROOT, cv_filename, project_paths
from content import EMAIL, GITHUB_URL, LINKEDIN_URL, OWNER_NAME, SITE_URL
from cv_content import CV, SKILLS, Entry

FONT = ROOT / "assets" / "fonts" / "figtree-latin.woff2"

# Same font and plum as the site, on white paper. One column, so that applicant
# tracking systems read it in order.
CSS = f"""
@font-face {{ font-family: Figtree; src: url("{FONT.as_uri()}"); font-weight: 300 900; }}
@page {{ size: A4; margin: 11mm 16mm 9mm; }}
* {{ margin: 0; padding: 0; }}
body {{ font: 9.2pt/1.38 Figtree, sans-serif; color: #2a1b3d; }}
a {{ color: inherit; text-decoration-thickness: .5pt; text-underline-offset: 1.5pt; }}
h1 {{ font-size: 25pt; font-weight: 800; letter-spacing: -.035em; line-height: 1; }}
.role {{ margin-top: 4pt; font-size: 12pt; font-weight: 600; }}
.contact {{ margin: 3pt 0 9pt; color: #6a4458; font-size: 9pt; }}
h2 {{ margin: 10pt 0 3pt; font-size: 13pt; font-weight: 800; letter-spacing: -.02em; }}
h3 {{ font-size: 10pt; font-weight: 700; }}
.entry {{ margin-bottom: 6pt; break-inside: avoid; }}
.head {{ display: flex; justify-content: space-between; gap: 12pt; }}
.when, .place {{ color: #6a4458; }}
.when {{ white-space: nowrap; }}
ul {{ margin: 2pt 0 0 11pt; }}
.project, .skill {{ margin-bottom: 3pt; }}
"""


def render_entry(entry: Entry) -> str:
    points = "".join(f"<li>{escape(point)}</li>" for point in entry.points)
    return (
        f'<div class="entry"><div class="head"><h3>{escape(entry.title)}</h3>'
        f'<span class="when">{escape(entry.period)}</span></div>'
        f'<p class="place">{escape(entry.place)}</p><ul>{points}</ul></div>'
    )


def render_cv(lang: str) -> str:
    cv = CV[lang]
    links = " · ".join(
        f'<a href="{url}">{escape(text)}</a>'
        for url, text in (
            (f"mailto:{EMAIL}", EMAIL),
            (SITE_URL, SITE_URL.removeprefix("https://").rstrip("/")),
            (LINKEDIN_URL, LINKEDIN_URL.removeprefix("https://www.")),
            (GITHUB_URL, GITHUB_URL.removeprefix("https://")),
        )
    )
    projects = "".join(
        f'<p class="project"><b><a href="{SITE_URL}{project_paths(p.slug)[lang]}">{escape(p.name)}</a>.</b> '
        f"{escape(p.text)}</p>"
        for p in cv.projects
    )
    skills = "".join(f'<p class="skill"><b>{escape(name)}:</b> {escape(text)}</p>' for name, text in SKILLS[lang])
    return (
        f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8">'
        f"<title>{escape(OWNER_NAME)} · CV</title><style>{CSS}</style></head><body>"
        f'<h1>{escape(OWNER_NAME)}</h1><p class="role">{escape(cv.role)}</p>'
        f'<p class="contact">{escape(cv.location)} · {links}</p><p>{escape(cv.summary)}</p>'
        f"<h2>{escape(cv.experience_heading)}</h2>{''.join(map(render_entry, cv.experience))}"
        f"<h2>{escape(cv.projects_heading)}</h2>{projects}"
        f"<h2>{escape(cv.skills_heading)}</h2>{skills}"
        f"<h2>{escape(cv.education_heading)}</h2>{''.join(map(render_entry, cv.education))}"
        f"<h2>{escape(cv.languages_heading)}</h2><p>{escape(cv.languages)}</p>"
        f"<h2>{escape(cv.other_heading)}</h2><p>{escape(cv.other)}</p>"
        "</body></html>"
    )


def main() -> int:
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        print("Chrome/Chromium not found", file=sys.stderr)
        return 1
    out = ROOT / "cv"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for lang in CV:
            html = Path(tmp) / f"{lang}.html"
            html.write_text(render_cv(lang), encoding="utf-8")
            target = out / cv_filename(lang)
            subprocess.run(
                [chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                 f"--print-to-pdf={target}", html.as_uri()],
                check=True, capture_output=True,
            )
            print(f"wrote {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
