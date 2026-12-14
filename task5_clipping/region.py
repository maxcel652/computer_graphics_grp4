"""Outcode helpers for clipping to a rectangular window."""


def region_code(x, y, window):
    """Return a TOP, BOTTOM, RIGHT, LEFT region code."""
    # Read the four window edges.
    xmin, ymin, xmax, ymax = window

    # Start with all four code bits clear.
    code = 0

    # Mark points above the top edge.
    if y > ymax:
        code |= 0b1000

    # Mark points below the bottom edge.
    if y < ymin:
        code |= 0b0100

    # Mark points right of the right edge.
    if x > xmax:
        code |= 0b0010

    # Mark points left of the left edge.
    if x < xmin:
        code |= 0b0001

    # Return the four bits in the required order.
    return format(code, "04b")


def clip_point(x, y, window):
    """Return True when the point is inside or on the window edge."""
    # A point is inside when no outcode bit is set.
    return region_code(x, y, window) == "0000"
