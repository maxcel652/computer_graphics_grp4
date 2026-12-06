"""Task 3 - Polygon filling (6 marks)."""

EVEN_ODD, NON_ZERO = "evenodd", "nonzero"

def scanline_fill_pixels(polygon, rule=EVEN_ODD):
    """Edge table + active edge table. Return set of (x, y) filled pixels.
    polygon: list of (x, y) vertices joined in order, closed."""
    raise NotImplementedError

def winding_number(polygon, point):
    """Winding number at point (ray to the right). Star centre (10,9) -> 2."""
    raise NotImplementedError

def solid(x, y):
    return True

def checkerboard(x, y):
    return ((x // 4) + (y // 4)) % 2 == 0

def hatching(x, y):
    raise NotImplementedError  # diagonal hatching

def fill_polygon(canvas, polygon, colour, rule=EVEN_ODD, pattern=solid):
    raise NotImplementedError

def span_seed_fill(canvas, x, y, new_colour):
    """Fill whole horizontal runs, push only seeds of runs above/below. NO recursion."""
    raise NotImplementedError
