#!/usr/bin/env python3
"""Generate the responsive images in ``assets/`` from the files in ``originals/``.

``originals/`` is git-ignored: it holds the full-size source photos. Each image
gets a fixed crop (so results are reproducible) and is exported at several
widths, as WebP and as a progressive JPEG fallback.

Usage:
    python3 src/images.py
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from PIL import Image

from image_specs import AVATAR, CAT, CUENCA, KNEELING, SCREENSHOTS, TEAM, ImageSpec

ROOT = Path(__file__).resolve().parent.parent
ORIGINALS = ROOT / "originals"
ASSETS = ROOT / "assets"

WEBP_QUALITY = 78
JPEG_QUALITY = 72

Box = tuple[int, int, int, int]  # left, top, right, bottom


def scaled_box(image: Image.Image, box: Box, reference_width: int) -> Box:
    """Scale a crop box defined on an image ``reference_width`` px wide."""
    factor = image.width / reference_width
    left, top, right, bottom = (round(value * factor) for value in box)
    return left, top, right, bottom


@dataclass(frozen=True)
class Source:
    """Where an image comes from and how it is cropped."""

    spec: ImageSpec
    original: str
    crop: Callable[[Image.Image], Box]


SOURCES: tuple[Source, ...] = (
    # Square crop around the face.
    Source(AVATAR, "avatar.jpg", lambda im: scaled_box(im, (155, 300, 1305, 1450), 1500)),
    # Action shot cut from a two-photo collage; keeps the photographer's watermark.
    Source(CUENCA, "cuenca-collage.jpg", lambda im: (305, 1322, 1754, 2288)),
    # Portrait shot, 2:3, keeps the watermark in the top-right corner.
    Source(KNEELING, "cuenca-kneeling.jpg", lambda im: (0, 20, 720, 1100)),
    # Team photo centred horizontally and vertically on the players.
    Source(TEAM, "team.jpg", lambda im: (0, 962, 1376, 1879)),
    Source(CAT, "cat.jpg", lambda im: scaled_box(im, (230, 330, 1330, 1705), 1500)),
    # Screenshots are used whole.
    *(Source(spec, f"{spec.name}.png", lambda im: (0, 0, im.width, im.height)) for spec in SCREENSHOTS),
)


def export(source: Source) -> None:
    """Crop one original and write every width in both formats."""
    spec = source.spec
    with Image.open(ORIGINALS / source.original) as original:
        cropped = original.convert("RGB").crop(source.crop(original))

    expected = spec.aspect[0] / spec.aspect[1]
    actual = cropped.width / cropped.height
    if abs(actual - expected) > 0.01:
        raise ValueError(
            f"{spec.name}: crop ratio {actual:.3f} does not match expected {expected:.3f}"
        )

    for width in spec.widths:
        resized = cropped.resize((width, spec.height_for(width)), Image.LANCZOS)
        resized.save(
            ASSETS / f"{spec.name}-{width}.jpg",
            quality=JPEG_QUALITY,
            optimize=True,
            progressive=True,
        )
        resized.save(ASSETS / f"{spec.name}-{width}.webp", quality=WEBP_QUALITY, method=6)
    print(f"{spec.name}: {cropped.size} -> widths {list(spec.widths)}")


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for source in SOURCES:
        export(source)


if __name__ == "__main__":
    main()
