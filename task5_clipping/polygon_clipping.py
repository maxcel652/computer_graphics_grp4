"""Sutherland-Hodgman polygon clipping."""


def _intersection(start, end, edge, boundary):
    x0, y0 = start
    x1, y1 = end

    if edge in ("left", "right"):
        x = boundary
        y = y0 + (y1 - y0) * (boundary - x0) / (x1 - x0)
        return (x, y)

    y = boundary
    x = x0 + (x1 - x0) * (boundary - y0) / (y1 - y0)
    return (x, y)


def _inside_edge(point, edge, boundary):
    x, y = point

    if edge == "left":
        return x >= boundary
    if edge == "right":
        return x <= boundary
    if edge == "bottom":
        return y >= boundary
    return y <= boundary


def _same_point(first, second):
    # Treat nearly identical intersections as the same vertex.
    return abs(first[0] - second[0]) < 1e-10 and abs(first[1] - second[1]) < 1e-10


def _remove_repeated_neighbors(points):
    cleaned = []
    for point in points:
        if not cleaned or not _same_point(cleaned[-1], point):
            cleaned.append(point)

    if len(cleaned) > 1 and _same_point(cleaned[0], cleaned[-1]):
        cleaned.pop()

    return cleaned


def sutherland_hodgman(polygon, window, verbose=False):
    """Return the polygon clipped against the four window edges."""
    xmin, ymin, xmax, ymax = window
    edges = [("left", xmin), ("right", xmax), ("bottom", ymin), ("top", ymax)]

    output = list(polygon)

    for edge, boundary in edges:
        source = output
        output = []

        if source:
            previous = source[-1]
            previous_inside = _inside_edge(previous, edge, boundary)

            for current in source:
                current_inside = _inside_edge(current, edge, boundary)

                if previous_inside and current_inside:
                    output.append(current)
                elif previous_inside and not current_inside:
                    output.append(_intersection(previous, current, edge, boundary))
                elif not previous_inside and current_inside:
                    output.append(_intersection(previous, current, edge, boundary))
                    output.append(current)

                previous = current
                previous_inside = current_inside

        output = _remove_repeated_neighbors(output)

        if verbose:
            print(f"After {edge} pass: {output}")

    return output
