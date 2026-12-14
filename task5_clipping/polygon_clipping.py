"""Sutherland-Hodgman polygon clipping."""


def _intersection(start, end, edge, boundary):
    # Read the two endpoints of the polygon edge.
    x0, y0 = start
    x1, y1 = end

    # Find the crossing point for a vertical window edge.
    if edge in ("left", "right"):
        x = boundary
        y = y0 + (y1 - y0) * (boundary - x0) / (x1 - x0)
        return (x, y)

    # Find the crossing point for a horizontal window edge.
    y = boundary
    x = x0 + (x1 - x0) * (boundary - y0) / (y1 - y0)
    return (x, y)


def _inside_edge(point, edge, boundary):
    # Read the point coordinates.
    x, y = point

    # Check which side of this window edge contains the point.
    if edge == "left":
        return x >= boundary
    if edge == "right":
        return x <= boundary
    if edge == "bottom":
        return y >= boundary
    return y <= boundary


def _same_point(first, second):
    # Ignore tiny rounding differences between duplicate vertices.
    return abs(first[0] - second[0]) < 1e-10 and abs(first[1] - second[1]) < 1e-10


def _remove_repeated_neighbors(points):
    # Keep one copy of each neighboring point.
    cleaned = []
    for point in points:
        if not cleaned or not _same_point(cleaned[-1], point):
            cleaned.append(point)

    # Remove a repeated copy of the first point at the end.
    if len(cleaned) > 1 and _same_point(cleaned[0], cleaned[-1]):
        cleaned.pop()

    # Return the points without duplicate neighbors.
    return cleaned


def sutherland_hodgman(polygon, window, verbose=False):
    """Return the polygon clipped against the four window edges."""
    # Read the window edges in the required order.
    xmin, ymin, xmax, ymax = window
    edges = [("left", xmin), ("right", xmax), ("bottom", ymin), ("top", ymax)]

    # Copy the input so the caller's polygon stays unchanged.
    output = list(polygon)

    # Clip the polygon against each window edge.
    for edge, boundary in edges:
        # Save the polygon from the previous pass.
        source = output
        output = []

        # Walk around the polygon, including its closing edge.
        if source:
            previous = source[-1]
            previous_inside = _inside_edge(previous, edge, boundary)

            # Keep points and add intersections where needed.
            for current in source:
                current_inside = _inside_edge(current, edge, boundary)

                # Keep the current point when both endpoints are inside.
                if previous_inside and current_inside:
                    output.append(current)
                # Add the crossing point when the polygon leaves the window.
                elif previous_inside and not current_inside:
                    output.append(_intersection(previous, current, edge, boundary))
                # Add the crossing and current point when the polygon enters.
                elif not previous_inside and current_inside:
                    output.append(_intersection(previous, current, edge, boundary))
                    output.append(current)

                # Advance to the next polygon edge.
                previous = current
                previous_inside = current_inside

        # Remove duplicate neighbors after this pass.
        output = _remove_repeated_neighbors(output)

        # Print this intermediate polygon when requested.
        if verbose:
            print(f"After {edge} pass: {output}")

    # Return the final clipped polygon.
    return output
