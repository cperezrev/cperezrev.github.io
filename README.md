# cperezrev.dev

Personal website of Carles Pérez Revert, published with GitHub Pages at
<https://cperezrev.dev/>. It is a small static site in three languages
(Spanish at the root, Catalan in `/ca/`, English in `/en/`) with one small progressive-enhancement script (`intro.js`, the typed-CSS intro on the home pages).

## How it works

The HTML pages are **generated** by a small Python script and committed, because
GitHub Pages serves the repository root directly.

```
src/
  content.py      all text, per language (typed dataclasses, no markup)
  build.py        renders index.html, ca/index.html and en/index.html
  image_specs.py  responsive image widths and aspect ratios (shared data)
  images.py       crops and exports images from originals/ into assets/
styles.css        hand-written CSS (design tokens, dark mode, no framework)
tests/            standard-library tests for the generated pages
```

## Development

Requirements: Python 3.10+. Only the image pipeline needs a dependency (Pillow).

```bash
python3 src/build.py            # regenerate the pages after editing content.py
python3 src/build.py --check    # fail if committed pages are out of date
python3 -m unittest discover -s tests -v
```

To regenerate the images, put the full-size photos in `originals/`
(git-ignored) and run:

```bash
pip install -r requirements.txt
python3 src/images.py
```

Preview locally by opening `index.html`, or with `python3 -m http.server`.

## Favicon

`python3 src/favicon.py` generates the favicon pack from `src/data/guerrer-mask.png`,
an outline of the Iberian bronze statuette known as the *Guerrer de Moixent* (the
author's home town). The outline was traced from a photograph on Wikimedia Commons
(*Guerrer Moixent Bastida.jpg*, CC BY-SA 4.0); only the silhouette is used.
`src/vectorize.py` (a dev tool needing `potracer`, `numpy` and `pillow`) traces the same
mask into `assets/favicon.svg`.

## CI

On every push: tests and a check that the generated pages are current, a link check
(lychee) and a WCAG 2 AA accessibility check (pa11y-ci, `.pa11yci.json`).

## Design notes

- **Responsive images:** every photo is exported in several widths as WebP with a
  JPEG fallback, served through `<picture>` with `srcset`/`sizes`. Intrinsic
  `width`/`height` are set to prevent layout shifts; only the avatar loads eagerly.
- **Accessibility:** semantic landmarks, a skip link, alt text on every image,
  `prefers-reduced-motion` and `prefers-color-scheme` support.
- **i18n:** one page per language with `hreflang` alternates and a canonical URL.

## Conventions

- Code, comments, identifiers and commit messages are in English.
- Commits follow [Conventional Commits](https://www.conventionalcommits.org/)
  (`feat:`, `fix:`, `refactor:`, `docs:`, `test:`, `chore:`), in the imperative mood.
- Generated files (`*.html`, `assets/*`) are committed together with the change
  that produced them. CI fails if the tests do not pass.
- Photos in `assets/` are not covered by any open license. Do not reuse them.
