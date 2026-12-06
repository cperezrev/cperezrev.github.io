#!/usr/bin/env python3
"""Trace ``src/data/guerrer-mask.png`` into ``assets/favicon.svg`` (dev tool).

Needs two extra packages that the site itself does not use:
    pip install potracer numpy pillow
    python3 src/vectorize.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import potrace
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
BG, ACCENT = "#f6f1e7", "#c2410c"
VIEW = 512  # SVG coordinate space
FILL = 0.84  # figure height as a share of the icon, same as the PNG favicons


def trace() -> tuple[str, int, int]:
    mask = Image.open(ROOT / "src" / "data" / "guerrer-mask.png").convert("L")
    mask = mask.filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 127 else 0)
    bitmap = potrace.Bitmap(np.array(mask) <= 127)  # potracer treats dark (False-ish) pixels as ink
    path = bitmap.trace(turdsize=20, alphamax=1.1, opttolerance=0.4)
    parts = []
    for curve in path:
        start = curve.start_point
        d = [f"M{start.x:.1f} {start.y:.1f}"]
        for seg in curve.segments:
            if seg.is_corner:
                d.append(f"L{seg.c.x:.1f} {seg.c.y:.1f}L{seg.end_point.x:.1f} {seg.end_point.y:.1f}")
            else:
                d.append(
                    f"C{seg.c1.x:.1f} {seg.c1.y:.1f} {seg.c2.x:.1f} {seg.c2.y:.1f} "
                    f"{seg.end_point.x:.1f} {seg.end_point.y:.1f}"
                )
        parts.append("".join(d) + "Z")
    return "".join(parts), mask.width, mask.height


def main() -> None:
    d, width, height = trace()
    scale = VIEW * FILL / max(width, height)
    tx, ty = (VIEW - width * scale) / 2, (VIEW - height * scale) / 2
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VIEW} {VIEW}">'
        f'<rect width="{VIEW}" height="{VIEW}" rx="{VIEW // 5}" fill="{BG}"/>'
        f'<path fill="{ACCENT}" fill-rule="evenodd" transform="translate({tx:.2f} {ty:.2f}) scale({scale:.5f})" d="{d}"/>'
        "</svg>\n"
    )
    (ROOT / "assets" / "favicon.svg").write_text(svg, encoding="utf-8")
    print(f"wrote assets/favicon.svg ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
