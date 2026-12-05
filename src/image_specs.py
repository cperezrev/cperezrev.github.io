"""Single source of truth for the responsive images used by the site.

This module is pure data (no Pillow), so both the page generator and the image
pipeline can import it, and the tests can run without any image library.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ImageSpec:
    """A responsive image published as ``assets/<name>-<width>.{webp,jpg}``."""

    name: str
    widths: tuple[int, ...]
    aspect: tuple[int, int]  # (width, height) ratio of the final crop

    @property
    def largest(self) -> int:
        return max(self.widths)

    @property
    def fallback_width(self) -> int:
        """Width of the JPEG used as the plain ``src`` fallback (the middle one)."""
        return sorted(self.widths)[len(self.widths) // 2]

    def height_for(self, width: int) -> int:
        return round(width * self.aspect[1] / self.aspect[0])


AVATAR = ImageSpec("avatar", (240, 480), (1, 1))
CUENCA = ImageSpec("cuenca", (400, 700, 1000), (3, 2))
KNEELING = ImageSpec("kneeling", (300, 450, 700), (2, 3))
TEAM = ImageSpec("team", (400, 700, 1000), (3, 2))
CAT = ImageSpec("cat", (300, 450, 700), (4, 5))

ALL_SPECS: tuple[ImageSpec, ...] = (AVATAR, CUENCA, KNEELING, TEAM, CAT)
