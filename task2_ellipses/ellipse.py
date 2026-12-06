"""Task 2 - Midpoint ellipse (4 marks)."""

def ellipse_first_quadrant(rx, ry, verbose=False):
    """Return (p1_initial, region1_points, region2_points) for centre (0,0).
    Test: rx=8, ry=6 -> p1=-332, region1 (1,6)(2,6)(3,6)(4,5)(5,5)(6,4)(7,3),
    region2 (8,2)(8,1)(8,0)."""
    raise NotImplementedError

def ellipse_points(xc, yc, rx, ry):
    """All points of the ellipse using 4-way symmetry. rx == ry must give a circle."""
    raise NotImplementedError

def draw_ellipse(canvas, xc, yc, rx, ry, colour, angle_deg=0):
    """Plot ellipse; if angle_deg != 0 rotate the points with task4 matrices."""
    raise NotImplementedError

def fill_circle(canvas, xc, yc, r, colour):
    raise NotImplementedError
