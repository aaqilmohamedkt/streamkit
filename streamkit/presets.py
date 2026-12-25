"""Bitrate presets and ingest ceiling checks for live streams."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

AUDIO_KBPS = 160

# name, width, height, fps, video_kbps
_PRESET_TABLE = (
    ("720p30", 1280, 720, 30, 3500),
    ("1080p30", 1920, 1080, 30, 5000),
    ("1080p60", 1920, 1080, 60, 7000),
    ("1440p60", 2560, 1440, 60, 12000),
    ("2160p60", 3840, 2160, 60, 24000),
)


@dataclass(frozen=True)
class Preset:
    name: str
    width: int
    height: int
    fps: int
    video_kbps: int
    audio_kbps: int = AUDIO_KBPS

    @property
    def total_kbps(self) -> int:
        return self.video_kbps + self.audio_kbps


def recommend_preset(height: int, fps: int, max_kbps: Optional[int] = None) -> Preset:
    """Pick the smallest preset that covers the requested height and fps.

    When nothing covers the request, the largest matching-height preset (or
    the largest preset overall) is returned. ``max_kbps`` is applied by
    :func:`check_ceiling`, not here.
    """
    if height <= 0 or fps <= 0:
        raise ValueError("height and fps must be positive")
    for name, width, h, f, kbps in _PRESET_TABLE:
        if h >= height and f >= fps:
            return Preset(name, width, h, f, kbps)
    name, width, h, f, kbps = _PRESET_TABLE[-1]
    return Preset(name, width, h, f, kbps)


def check_ceiling(total_kbps: int, max_kbps: Optional[int], headroom_percent: int = 10) -> List[str]:
    """Return human-readable warnings when a stream exceeds an ingest ceiling.

    A warning is also returned when the total uses more than
    ``100 - headroom_percent`` of the ceiling, so bursts do not hit the limit.
    """
    if total_kbps <= 0:
        raise ValueError("total_kbps must be positive")
    if max_kbps is None:
        return []
    if max_kbps <= 0:
        raise ValueError("max_kbps must be positive")
    if total_kbps > max_kbps:
        return [f"{total_kbps} kbps exceeds the {max_kbps} kbps ceiling"]
    safe_limit = max_kbps * (100 - headroom_percent) / 100
    if total_kbps > safe_limit:
        return [
            f"{total_kbps} kbps leaves less than {headroom_percent}% headroom "
            f"under the {max_kbps} kbps ceiling"
        ]
    return []


_PORTRAIT_PRESET_TABLE = (
    ("720x1280p30", 720, 1280, 30, 3500),
    ("1080x1920p30", 1080, 1920, 30, 5000),
    ("1080x1920p60", 1080, 1920, 60, 7000),
)


def recommend_portrait_preset(height: int, fps: int, max_kbps: Optional[int] = None) -> Preset:
    """Pick the smallest portrait preset covering the requested height and fps.

    ``height`` is the long (vertical) edge, so 1280 selects 720x1280.
    ``max_kbps`` is applied by :func:`check_ceiling`, not here.
    """
    if height <= 0 or fps <= 0:
        raise ValueError("height and fps must be positive")
    for name, width, h, f, kbps in _PORTRAIT_PRESET_TABLE:
        if h >= height and f >= fps:
            return Preset(name, width, h, f, kbps)
    name, width, h, f, kbps = _PORTRAIT_PRESET_TABLE[-1]
    return Preset(name, width, h, f, kbps)
