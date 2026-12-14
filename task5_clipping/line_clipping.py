"""Cohen-Sutherland line clipping."""

from task5_clipping.region import region_code


def cohen_sutherland(x0, y0, x1, y1, window, verbose=False):
    """Return a clipped line segment or None when it misses the window."""
    # Read the four window edges.
    xmin, ymin, xmax, ymax = window

    # Clip until the line is accepted or rejected.
    iteration = 1
    while True:
        # Find the current outcode for each endpoint.
        code0 = region_code(x0, y0, window)
        code1 = region_code(x1, y1, window)

        # Print both outcodes at every iteration when requested.
        if verbose:
            print(f"Iteration {iteration}: start code={code0}, end code={code1}")

        # Accept the line when both endpoints are inside.
        if code0 == "0000" and code1 == "0000":
            return ((float(x0), float(y0)), (float(x1), float(y1)))

        # Reject the line when both endpoints are outside the same edge.
        if int(code0, 2) & int(code1, 2):
            return None

        # Choose one endpoint that is outside.
        outside_code = code0 if code0 != "0000" else code1
        clipped_start = code0 != "0000"

        # Find which window edge to clip against.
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

        # Print the clipped endpoint and the edge used.
        if verbose:
            endpoint = "start" if clipped_start else "end"
            print(f"  Clip {endpoint} against {edge}: new point=({new_x}, {new_y})")

        # Replace the endpoint that was outside.
        if clipped_start:
            x0, y0 = new_x, new_y
        else:
            x1, y1 = new_x, new_y

        # Count this clipping iteration.
        iteration += 1
