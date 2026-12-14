"""Shared chart sizes, colours, and axis helpers."""

import math

from common.canvas import BLACK, BLUE, GREY, RED
from common.font import text_width

# Keep the chart image close to the requested size.
CANVAS_WIDTH = 900
CANVAS_HEIGHT = 600

# Give each kind of chart item its own colour.
BAR_COLOUR = BLUE
LINE_COLOUR = RED
MARKER_COLOUR = BLACK
AXIS_COLOUR = (50, 50, 50)
DEBUG_COLOUR = (180, 0, 180)

# Use a broken eight-bit pattern for the data line.
DASH_PATTERN = 0b11110000


def format_tick(value):
    # Print whole tick values without a decimal point.
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))

    # Use short text for decimal tick values.
    formatted = f"{value:.6g}"
    return formatted.replace("e+", "e")


def nice_axis(maximum):
    # Use a small positive range when all values are zero or negative.
    if maximum <= 0:
        return 1.0, 1.0

    # Aim for about five or six horizontal grid spaces.
    raw_step = maximum / 6
    power = 10 ** math.floor(math.log10(raw_step))
    fraction = raw_step / power

    # Choose a readable step from 1, 2, 5, or 10.
    if fraction <= 1:
        step = power
    elif fraction <= 2:
        step = 2 * power
    elif fraction <= 5:
        step = 5 * power
    else:
        step = 10 * power

    # Put the top edge strictly above the largest value.
    top = step * (math.floor(maximum / step) + 1)
    return step, top


def clamp_text_x(x, text, canvas):
    # Keep text within the canvas width.
    return max(0, min(x, canvas.width - text_width(text)))
