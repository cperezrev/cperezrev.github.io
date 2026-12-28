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

# Screenshots of the projects (demos with made-up data).
TV, PHONE = (16, 9), (195, 422)
ZAPEO_HOME = ImageSpec("zapeo-home", (480, 960), TV)
ZAPEO_CHANNELS = ImageSpec("zapeo-channels", (480, 960), TV)
ZAPEO_OPTIONS = ImageSpec("zapeo-options", (480, 960), TV)
MANDO_SCREEN = ImageSpec("mando-screen", (300, 600), PHONE)
MANDO_REMOTE = ImageSpec("mando-remote", (300, 600), PHONE)
FFCV_TEAM = ImageSpec("ffcv-team", (300, 600), PHONE)
FFCV_TABLE = ImageSpec("ffcv-table", (300, 600), PHONE)
FFCV_LINEUP = ImageSpec("ffcv-lineup", (300, 600), PHONE)
FFCV_PLAYER = ImageSpec("ffcv-player", (300, 600), PHONE)
SCREENSHOTS = (
    ZAPEO_HOME, ZAPEO_CHANNELS, ZAPEO_OPTIONS, MANDO_SCREEN, MANDO_REMOTE,
    FFCV_TEAM, FFCV_TABLE, FFCV_LINEUP, FFCV_PLAYER,
)

ALL_SPECS: tuple[ImageSpec, ...] = (AVATAR, CUENCA, KNEELING, TEAM, CAT, *SCREENSHOTS)
