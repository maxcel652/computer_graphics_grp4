
"""Task 5 - Clipping and viewports (6 marks).
Print region codes and intermediate polygons.
"""

# Region code bit order: TOP BOTTOM RIGHT LEFT


def region_code(x, y, window):
    """Return the four-bit region code of a point."""
    xmin, ymin, xmax, ymax = window

    top = 1 if y > ymax else 0
    bottom = 1 if y < ymin else 0
    right = 1 if x > xmax else 0
    left = 1 if x < xmin else 0

    return f"{top}{bottom}{right}{left}"


def clip_point(x, y, window):
    """Return True if the point is inside or on the window boundary."""
    return region_code(x, y, window) == "0000"


def cohen_sutherland(x0, y0, x1, y1, window, verbose=False):
    """Clip a line using the Cohen-Sutherland algorithm."""

    xmin, ymin, xmax, ymax = window

    while True:
        code0 = region_code(x0, y0, window)
        code1 = region_code(x1, y1, window)

        if verbose:
            print("Endpoint codes:", code0, code1)

        # Trivial acceptance: both endpoints are inside.
        if code0 == "0000" and code1 == "0000":
            return ((x0, y0), (x1, y1))

        # Trivial rejection: both endpoints share an outside region.
        if int(code0, 2) & int(code1, 2):
            return None

        # Select an endpoint that is outside.
        code = code0 if code0 != "0000" else code1

        x = y = 0

        dx = x1 - x0
        dy = y1 - y0

        # Intersect with TOP boundary.
        if code[0] == "1":
            if dy == 0:
                return None
            x = x0 + dx * (ymax - y0) / dy
            y = ymax

        # Intersect with BOTTOM boundary.
        elif code[1] == "1":
            if dy == 0:
                return None
            x = x0 + dx * (ymin - y0) / dy
            y = ymin

        # Intersect with RIGHT boundary.
        elif code[2] == "1":
            if dx == 0:
                return None
            y = y0 + dy * (xmax - x0) / dx
            x = xmax

        # Intersect with LEFT boundary.
        elif code[3] == "1":
            if dx == 0:
                return None
            y = y0 + dy * (xmin - x0) / dx
            x = xmin

        # Replace the outside endpoint.
        if code == code0:
            x0, y0 = x, y
        else:
            x1, y1 = x, y


def sutherland_hodgman(polygon, window, verbose=False):
    """Clip a polygon using the Sutherland-Hodgman algorithm."""

    xmin, ymin, xmax, ymax = window

    # Each boundary has an inside test and an intersection calculation.
    boundaries = [
        (
            lambda p: p[1] >= ymin,
            lambda a, b: (
                a[0] + (b[0] - a[0]) * (ymin - a[1]) / (b[1] - a[1]),
                ymin
            )
        ),
        (
            lambda p: p[0] <= xmax,
            lambda a, b: (
                xmax,
                a[1] + (b[1] - a[1]) * (xmax - a[0]) / (b[0] - a[0])
            )
        ),
        (
            lambda p: p[1] <= ymax,
            lambda a, b: (
                a[0] + (b[0] - a[0]) * (ymax - a[1]) / (b[1] - a[1]),
                ymax
            )
        ),
        (
            lambda p: p[0] >= xmin,
            lambda a, b: (
                xmin,
                a[1] + (b[1] - a[1]) * (xmin - a[0]) / (b[0] - a[0])
            )
        )
    ]

    output = list(polygon)

    # Clip against bottom, right, top, then left.
    for inside, intersection in boundaries:
        if not output:
            break

        input_polygon = output
        output = []

        previous = input_polygon[-1]

        for current in input_polygon:
            previous_inside = inside(previous)
            current_inside = inside(current)

            if current_inside:
                if not previous_inside:
                    output.append(intersection(previous, current))
                output.append(current)

            elif previous_inside:
                output.append(intersection(previous, current))

            previous = current

        if verbose:
            print("Intermediate polygon:", output)

    return output


def window_to_viewport(window, viewport):
    """Return a 3x3 matrix (use task4 matrix module) mapping window -> viewport."""
    raise NotImplementedError
