"""Shared chart sizes, colours, and axis helpers."""

import math

from common.canvas import BLACK, BLUE, GREY, RED
from common.font import text_width

CANVAS_WIDTH = 900
CANVAS_HEIGHT = 600

BAR_COLOUR = BLUE
LINE_COLOUR = RED
MARKER_COLOUR = BLACK
AXIS_COLOUR = (50, 50, 50)
DEBUG_COLOUR = (180, 0, 180)

DASH_PATTERN = 0b11110000


def format_tick(value):
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))

    formatted = f"{value:.6g}"
    return formatted.replace("e+", "e")


def nice_axis(maximum):
    if maximum <= 0:
        return 1.0, 1.0

    raw_step = maximum / 6
    power = 10 ** math.floor(math.log10(raw_step))
    fraction = raw_step / power

    # 1-2-5 steps produce familiar, readable tick intervals.
    if fraction <= 1:
        step = power
    elif fraction <= 2:
        step = 2 * power
    elif fraction <= 5:
        step = 5 * power
    else:
        step = 10 * power

    top = step * (math.floor(maximum / step) + 1)
    return step, top


def clamp_text_x(x, text, canvas):
    return max(0, min(x, canvas.width - text_width(text)))
