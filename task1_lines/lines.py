"""Task 1 - Styled lines (5 marks). Integer arithmetic ONLY in Bresenham."""

def bresenham(x0, y0, x1, y1, verbose=False):
    """All 8 octants. Return (pixels, decision_parameters).
    pixels: list of (x, y) from start to end. Print parameters when verbose=True.
    Test: (5,5)->(17,12) gives dx=12, dy=7, p0=2 (see tests/test_task1.py)."""
    raise NotImplementedError

def draw_line(canvas, x0, y0, x1, y1, colour, pattern=0b11111111, width=1):
    """Styled line: `pattern` is a repeating bit mask (e.g. 0b11110000 = dashed),
    `width` = number of parallel pixels perpendicular to the major axis."""
    raise NotImplementedError

def graph_paper(canvas):
    """20x20 grid of dotted lines + solid 3-pixel-thick x and y axes."""
    raise NotImplementedError
