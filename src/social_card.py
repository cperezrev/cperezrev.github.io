#!/usr/bin/env python3
"""Generate the 1200x630 social-sharing card (``assets/og.jpg``) with Pillow.

It shows the home page during the night shift: same font, colours and dial.

Usage: python3 src/social_card.py   (needs originals/avatar.jpg)
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "assets" / "fonts" / "figtree-latin.woff2"
BG, INK, MUTED = "#2a1b3d", "#fdeedd", "#cdb9da"
SCALE = 2  # draw large, then downscale for smooth edges
LEFT = 190
DIAL_TOP, DIAL_BOTTOM = 60, 570


def font(size: int, weight: int) -> ImageFont.FreeTypeFont:
    face = ImageFont.truetype(str(FONT), size * SCALE)
    face.set_variation_by_axes([weight])
    return face


def scaled(*values: float) -> tuple[int, ...]:
    return tuple(round(value * SCALE) for value in values)


def draw_dial(draw: ImageDraw.ImageDraw, minute: int) -> None:
    """One tick per hour and the handle at ``minute``."""
    length = DIAL_BOTTOM - DIAL_TOP
    for hour in range(25):
        y = DIAL_TOP + length * hour / 24
        width = 30 if hour % 6 == 0 else 16
        draw.rectangle(scaled(60, y - 1.5, 60 + width, y + 1.5), fill=INK)
    y = DIAL_TOP + length * minute / 1440
    draw.ellipse(scaled(49, y - 26, 101, y + 26), fill=BG)
    draw.ellipse(scaled(55, y - 20, 95, y + 20), fill=INK)


def main() -> None:
    card = Image.new("RGB", scaled(1200, 630), BG)
    draw = ImageDraw.Draw(card)
    draw_dial(draw, 310)

    size = 130 * SCALE
    avatar = ImageOps.fit(Image.open(ROOT / "originals" / "avatar.jpg").convert("RGB"), (size, size))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    card.paste(avatar, scaled(LEFT, 60), mask)

    draw.text(scaled(350, 118), "Carles Pérez Revert", font=font(78, 800), fill=INK, anchor="ls")
    draw.text(scaled(352, 172), "Full-stack developer · València", font=font(34, 400), fill=MUTED, anchor="ls")
    draw.text(scaled(LEFT - 12, 490), "05:10", font=font(350, 300), fill=INK, anchor="ls")
    draw.text(scaled(LEFT, 566), "cperezrev.dev", font=font(38, 700), fill=INK, anchor="ls")

    draw.text(scaled(1030, 566), "Angular · NestJS · Python", font=font(34, 400), fill=MUTED, anchor="rs")

    card.resize((1200, 630), Image.LANCZOS).save(
        ROOT / "assets" / "og.jpg", quality=90, optimize=True, progressive=True
    )


if __name__ == "__main__":
    main()
