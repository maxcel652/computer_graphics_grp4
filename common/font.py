"""Pixel font (NOT assigned in the brief - give to one member).
Needed for tick labels, axis titles and the legend. Draw text with set_pixel only.
Suggested: 5x7 bitmap glyph table for 0-9, A-Z, a-z, '.', '-', '/', ' '."""

def draw_text(canvas, x, y, text, colour=(0, 0, 0), scale=1):
    """Draw `text` with its bottom-left corner at (x, y). TODO."""
    raise NotImplementedError

def text_width(text, scale=1):
    raise NotImplementedError
