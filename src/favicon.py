#!/usr/bin/env python3
"""Generate the favicon pack from the Guerrer de Moixent silhouette.

Usage: python3 src/favicon.py   (needs Pillow; reads src/data/guerrer-mask.png)

The mask is an outline traced from a photograph of the Iberian bronze statuette
known as the Guerrer de Moixent (see README for credits).
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BG, ACCENT = "#2a1b3d", "#ffe9a8"  # night and day in styles.css
WORK = 1024  # draw large, then downscale for smooth edges


def silhouette(size: int, fill_ratio: float) -> Image.Image:
    """The warrior, smoothed, as an RGBA layer scaled to ``fill_ratio`` of ``size``."""
    mask = Image.open(ROOT / "src" / "data" / "guerrer-mask.png").convert("L")
    mask = mask.filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 127 else 0)
    scale = size * fill_ratio / max(mask.size)
    mask = mask.resize((round(mask.width * scale), round(mask.height * scale)), Image.LANCZOS)
    layer = Image.new("RGBA", mask.size, ACCENT)
    layer.putalpha(mask)
    return layer


def render(rounded: bool, fill_ratio: float) -> Image.Image:
    canvas = Image.new("RGBA", (WORK, WORK), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    if rounded:
        draw.rounded_rectangle((0, 0, WORK - 1, WORK - 1), WORK // 5, fill=BG)
    else:
        draw.rectangle((0, 0, WORK, WORK), fill=BG)
    figure = silhouette(WORK, fill_ratio)
    canvas.alpha_composite(figure, ((WORK - figure.width) // 2, (WORK - figure.height) // 2))
    return canvas


def save(image: Image.Image, name: str, size: int) -> None:
    image.resize((size, size), Image.LANCZOS).save(ASSETS / name, optimize=True)
    print(f"wrote assets/{name}")


def main() -> None:
    tab = render(rounded=True, fill_ratio=0.84)  # browser tab / favicon
    full = render(rounded=False, fill_ratio=0.66)  # full-bleed: Apple and maskable icons
    save(tab, "favicon-32.png", 32)
    save(tab, "favicon-192.png", 192)
    save(full, "apple-touch-icon.png", 180)
    save(full, "icon-192.png", 192)
    save(full, "icon-512.png", 512)
    tab.resize((256, 256), Image.LANCZOS).save(
        ASSETS / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)]
    )
    print("wrote assets/favicon.ico")


if __name__ == "__main__":
    main()
