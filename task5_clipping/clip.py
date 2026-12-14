"""Compatibility exports for the Task 5 clipping algorithms."""

from task5_clipping.line_clipping import cohen_sutherland
from task5_clipping.polygon_clipping import sutherland_hodgman
from task5_clipping.region import clip_point, region_code
from task5_clipping.viewport import window_to_viewport

__all__ = [
    "region_code",
    "cohen_sutherland",
    "sutherland_hodgman",
    "clip_point",
    "window_to_viewport",
]
