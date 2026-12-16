"""Outcode helpers for clipping to a rectangular window."""


def region_code(x, y, window):
    """Return a TOP, BOTTOM, RIGHT, LEFT region code."""
    xmin, ymin, xmax, ymax = window

    code = 0

    if y > ymax:
        code |= 0b1000

    if y < ymin:
        code |= 0b0100

    if x > xmax:
        code |= 0b0010

    if x < xmin:
        code |= 0b0001

    return format(code, "04b")


def clip_point(x, y, window):
    """Return True when the point is inside or on the window edge."""
    return region_code(x, y, window) == "0000"
