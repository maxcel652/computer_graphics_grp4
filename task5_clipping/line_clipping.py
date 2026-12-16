"""Cohen-Sutherland line clipping."""

from task5_clipping.region import region_code


def cohen_sutherland(x0, y0, x1, y1, window, verbose=False):
    """Return a clipped line segment or None when it misses the window."""
    xmin, ymin, xmax, ymax = window

    iteration = 1
    while True:
        code0 = region_code(x0, y0, window)
        code1 = region_code(x1, y1, window)

        if verbose:
            print(f"Iteration {iteration}: start code={code0}, end code={code1}")

        if code0 == "0000" and code1 == "0000":
            return ((float(x0), float(y0)), (float(x1), float(y1)))

        # A shared outcode bit means both endpoints lie outside one boundary.
        if int(code0, 2) & int(code1, 2):
            return None

        outside_code = code0 if code0 != "0000" else code1
        clipped_start = code0 != "0000"

        if outside_code[0] == "1":
            edge = "TOP"
            boundary = ymax
            if y1 == y0:
                return None
            new_x = x0 + (x1 - x0) * (boundary - y0) / (y1 - y0)
            new_y = boundary
        elif outside_code[1] == "1":
            edge = "BOTTOM"
            boundary = ymin
            if y1 == y0:
                return None
            new_x = x0 + (x1 - x0) * (boundary - y0) / (y1 - y0)
            new_y = boundary
        elif outside_code[2] == "1":
            edge = "RIGHT"
            boundary = xmax
            if x1 == x0:
                return None
            new_x = boundary
            new_y = y0 + (y1 - y0) * (boundary - x0) / (x1 - x0)
        else:
            edge = "LEFT"
            boundary = xmin
            if x1 == x0:
                return None
            new_x = boundary
            new_y = y0 + (y1 - y0) * (boundary - x0) / (x1 - x0)

        if verbose:
            endpoint = "start" if clipped_start else "end"
            print(f"  Clip {endpoint} against {edge}: new point=({new_x}, {new_y})")

        if clipped_start:
            x0, y0 = new_x, new_y
        else:
            x1, y1 = new_x, new_y

        iteration += 1
