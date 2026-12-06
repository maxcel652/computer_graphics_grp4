"""Task 5 - Clipping and viewports (6 marks). Print region codes and intermediate polygons."""

# Region code bit order: TOP BOTTOM RIGHT LEFT, e.g. left only = "0001"

def region_code(x, y, window):
    """window = (xmin, ymin, xmax, ymax). Return string like '1010'."""
    raise NotImplementedError

def cohen_sutherland(x0, y0, x1, y1, window, verbose=False):
    """Return clipped ((x0,y0),(x1,y1)) or None if rejected. Print codes when verbose.
    Window (10,10,30,25): (5,15)-(35,30) -> (10,17.5)-(25,25); (0,0)-(8,30) rejected."""
    raise NotImplementedError

def sutherland_hodgman(polygon, window, verbose=False):
    """Return clipped polygon (list of points). Print each intermediate polygon.
    Triangle (15,5),(35,20),(20,30) -> hexagon (see tests)."""
    raise NotImplementedError

def clip_point(x, y, window):
    raise NotImplementedError

def window_to_viewport(window, viewport):
    """Return a 3x3 matrix (use task4 matrix module) mapping window -> viewport."""
    raise NotImplementedError
