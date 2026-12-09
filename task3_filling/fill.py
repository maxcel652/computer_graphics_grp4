"""Task 3 - Polygon filling (6 marks)."""
import math

EVEN_ODD, NON_ZERO = "evenodd", "nonzero"


def scanline_fill_pixels(polygon, rule=EVEN_ODD):
    """Edge table + active edge table. Return set of (x, y) filled pixels.
    polygon: list of (x, y) vertices joined in order, closed."""
    if rule not in (EVEN_ODD, NON_ZERO):
        raise ValueError(f"Unsupported fill rule: {rule!r}")
    if len(polygon) < 3:
        return set()

    edge_table = {}
    n = len(polygon)
    for i in range(n):
        x0, y0 = polygon[i]
        x1, y1 = polygon[(i + 1) % n]
        if y0 == y1:
            continue  # Horizontal edges never cross scanlines.

        direction = 1 if y1 > y0 else -1
        if y0 < y1:
            xb, yb, xt, yt = x0, y0, x1, y1
        else:
            xb, yb, xt, yt = x1, y1, x0, y0

        inv_slope = (xt - xb) / (yt - yb)
        # Half-open y-interval [yb, yt) avoids double-counting shared vertices.
        y_start = math.ceil(yb)
        y_end = math.ceil(yt)
        if y_start >= y_end:
            continue

        x_start = xb + (y_start - yb) * inv_slope
        edge_table.setdefault(y_start, []).append({
            "y_max": y_end,
            "x": x_start,
            "inv_slope": inv_slope,
            "dir": direction,
        })

    if not edge_table:
        return set()

    y_min_all = min(edge_table)
    y_max_all = max(e["y_max"] for edges in edge_table.values() for e in edges)

    aet = []
    filled = set()
    for y in range(y_min_all, y_max_all):
        aet.extend(edge_table.get(y, []))
        aet = [e for e in aet if e["y_max"] > y]
        aet.sort(key=lambda e: e["x"])

        inside = False
        winding = 0
        for i in range(len(aet) - 1):
            edge = aet[i]
            if rule == EVEN_ODD:
                inside = not inside
                active = inside
            else:
                winding += edge["dir"]
                active = winding != 0

            if active:
                x_left = math.ceil(edge["x"])
                x_right = math.ceil(aet[i + 1]["x"])
                for x in range(x_left, x_right):
                    filled.add((x, y))

        for edge in aet:
            edge["x"] += edge["inv_slope"]

    return filled


def winding_number(polygon, point):
    """Winding number at point (ray to the right). Star centre (10,9) -> 2."""
    if len(polygon) < 3:
        return 0

    px, py = point
    winding = 0
    n = len(polygon)
    for i in range(n):
        x0, y0 = polygon[i]
        x1, y1 = polygon[(i + 1) % n]

        if y0 <= py < y1:
            x_int = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
            if x_int > px:
                winding += 1
        elif y1 <= py < y0:
            x_int = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
            if x_int > px:
                winding -= 1

    return winding


def solid(x, y):
    return True


def checkerboard(x, y):
    return ((x // 4) + (y // 4)) % 2 == 0


def hatching(x, y):
    """Diagonal hatching pattern (2px stripes repeating every 8 pixels)."""
    return (x - y) % 8 < 2


def fill_polygon(canvas, polygon, colour, rule=EVEN_ODD, pattern=solid):
    """Fill polygon on canvas using scanline_fill_pixels and a pattern predicate."""
    for x, y in scanline_fill_pixels(polygon, rule=rule):
        if pattern(x, y):
            canvas.set_pixel(x, y, colour)


def span_seed_fill(canvas, x, y, new_colour):
    """Fill whole horizontal runs, push only seeds of runs above/below. NO recursion."""
    x, y = int(x), int(y)
    if not (0 <= x < canvas.width and 0 <= y < canvas.height):
        return

    target_colour = canvas.get_pixel(x, y)
    if target_colour is None or target_colour == new_colour:
        return

    stack = [(x, y)]
    while stack:
        sx, sy = stack.pop()
        if canvas.get_pixel(sx, sy) != target_colour:
            continue

        lx = sx
        while lx > 0 and canvas.get_pixel(lx - 1, sy) == target_colour:
            lx -= 1

        rx = sx
        while rx + 1 < canvas.width and canvas.get_pixel(rx + 1, sy) == target_colour:
            rx += 1

        for px in range(lx, rx + 1):
            canvas.set_pixel(px, sy, new_colour)

        for ny in (sy + 1, sy - 1):
            if 0 <= ny < canvas.height:
                in_run = False
                for px in range(lx, rx + 1):
                    matches = canvas.get_pixel(px, ny) == target_colour
                    if matches and not in_run:
                        stack.append((px, ny))
                        in_run = True
                    elif not matches:
                        in_run = False
