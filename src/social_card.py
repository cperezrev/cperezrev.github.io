#!/usr/bin/env python3
"""Generate the 1200x630 social-sharing card (``assets/og.jpg``) with Pillow.

Usage: python3 src/social_card.py   (needs originals/avatar.jpg)
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
BG, INK, MUTED, ACCENT = "#f6f1e7", "#1b1a17", "#6b665b", "#c2410c"
SERIF = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
]


def font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in SERIF:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main() -> None:
    card = Image.new("RGB", (1200, 630), BG)
    draw = ImageDraw.Draw(card)
    size = 300
    avatar = ImageOps.fit(Image.open(ROOT / "originals" / "avatar.jpg").convert("RGB"), (size, size))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
    card.paste(avatar, (100, 165), mask)
    draw.text((460, 200), "Carles Pérez Revert", font=font(60), fill=INK)
    draw.text((460, 290), "Software developer · València", font=font(34), fill=MUTED)
    draw.text((460, 350), "Angular · Node · automatización", font=font(30), fill=MUTED)
    draw.rectangle((460, 430, 620, 436), fill=ACCENT)
    draw.text((460, 460), "cperezrev.dev", font=font(30), fill=ACCENT)
    card.save(ROOT / "assets" / "og.jpg", quality=88, optimize=True)


if __name__ == "__main__":
    main()
