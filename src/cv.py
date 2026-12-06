#!/usr/bin/env python3
"""Generate one PDF résumé per language from ``content.py`` (Chrome headless).

Usage: python3 src/cv.py        # writes cv/Carles-Perez-Revert-CV-<lang>.pdf
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

from build import ROOT, cv_filename
from content import CONTENT, EMAIL, GITHUB_URL, LINKEDIN_URL, OWNER_NAME, SITE_URL, Content

CSS = """
@page { size: A4; margin: 16mm 18mm; }
body { font: 10.5pt/1.45 Georgia, "DejaVu Serif", serif; color: #1b1a17; margin: 0; }
h1 { font-size: 24pt; margin: 0; }
.sub { color: #c2410c; margin: 2pt 0 4pt; font-size: 11.5pt; }
.contact { font-size: 9pt; color: #6b665b; margin-bottom: 10pt; }
h2 { font-size: 11pt; text-transform: uppercase; letter-spacing: .08em; color: #c2410c;
     border-bottom: 1px solid #ddd5c4; padding-bottom: 2pt; margin: 14pt 0 6pt; }
.row { display: flex; gap: 12pt; margin-bottom: 6pt; page-break-inside: avoid; }
.when { flex: 0 0 62pt; color: #6b665b; font-size: 9.5pt; }
p { margin: 0 0 4pt; }
"""


def render_cv(content: Content) -> str:
    jobs = "".join(
        f'<div class="row"><div class="when">{escape(j.period)}</div>'
        f"<div><b>{escape(j.organisation)}</b> · {escape(j.role)}<br>{escape(j.summary)}</div></div>"
        for j in content.jobs
    )
    projects = "".join(
        f'<div class="row"><div class="when">{escape(p.tags)}</div>'
        f"<div><b>{escape(p.name)}</b><br>{escape(p.description)}</div></div>"
        for p in content.projects
    )
    thesis = content.thesis
    projects += (
        f'<div class="row"><div class="when">UPV</div>'
        f"<div><b>{escape(thesis.title)}</b><br>{escape(thesis.description)}</div></div>"
    )
    contact = " · ".join(
        [EMAIL, SITE_URL.removeprefix("https://").rstrip("/"), LINKEDIN_URL.removeprefix("https://www."), GITHUB_URL.removeprefix("https://")]
    )
    return (
        f'<!DOCTYPE html><html lang="{content.lang}"><head><meta charset="UTF-8">'
        f"<title>{escape(OWNER_NAME)} · CV</title><style>{CSS}</style></head><body>"
        f"<h1>{escape(OWNER_NAME)}</h1><p class='sub'>{escape(content.kicker)}</p>"
        f"<div class='contact'>{escape(contact)}</div><p>{escape(content.lead)}</p>"
        f"<h2>{escape(content.experience_heading)}</h2>{jobs}"
        f"<h2>{escape(content.projects_heading)}</h2>{projects}"
        f"<h2>{escape(content.education.split(',')[0])}</h2><p>{escape(content.education)}</p>"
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
        for lang, content in CONTENT.items():
            html = Path(tmp) / f"{lang}.html"
            html.write_text(render_cv(content), encoding="utf-8")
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
