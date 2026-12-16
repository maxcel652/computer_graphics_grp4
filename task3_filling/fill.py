
import math


EVEN_ODD = "evenodd"
NON_ZERO = "nonzero"


def _build_edge_table(polygon):
    edge_table = {}
    vertex_count = len(polygon)

    for vertex_index in range(vertex_count):

        x_start, y_start = polygon[vertex_index]
        next_vertex_index = (vertex_index + 1) % vertex_count
        x_end, y_end = polygon[next_vertex_index]

        if y_start == y_end:
            continue

        winding_direction = 1 if y_end > y_start else -1

        if y_start < y_end:
            bottom_x, bottom_y = x_start, y_start
            top_x, top_y = x_end, y_end
        else:
            bottom_x, bottom_y = x_end, y_end
            top_x, top_y = x_start, y_start

        inverse_slope = (
            (top_x - bottom_x) / (top_y - bottom_y)
        )

        # Excluding the top endpoint prevents shared vertices being counted twice.
        first_scanline = math.ceil(bottom_y)
        last_scanline = math.ceil(top_y)

        if first_scanline >= last_scanline:
            continue

        first_x_intersection = (
            bottom_x
            + (first_scanline - bottom_y) * inverse_slope
        )

        edge_table.setdefault(first_scanline, []).append({
            "maximum_y": last_scanline,
            "current_x": first_x_intersection,
            "inverse_slope": inverse_slope,
            "winding_direction": winding_direction,
        })

    return edge_table


def scanline_fill_pixels(polygon, rule=EVEN_ODD):
    """Return filled pixel coordinates using ET/AET and the selected fill rule."""

    if rule not in (EVEN_ODD, NON_ZERO):
        raise ValueError(f"Unsupported fill rule: {rule!r}")

    if len(polygon) < 3:
        return set()

    edge_table = _build_edge_table(polygon)

    if not edge_table:
        return set()

    first_scanline = min(edge_table)

    last_scanline = max(
        edge["maximum_y"]
        for edges in edge_table.values()
        for edge in edges
    )

    active_edge_table = []
    filled_pixels = set()

    for current_y in range(first_scanline, last_scanline):
        active_edge_table.extend(
            edge_table.get(current_y, [])
        )

        active_edge_table = [
            edge
            for edge in active_edge_table
            if edge["maximum_y"] > current_y
        ]

        active_edge_table.sort(
            key=lambda edge: edge["current_x"]
        )

        inside = False
        winding_count = 0

        for edge_index in range(len(active_edge_table) - 1):

            current_edge = active_edge_table[edge_index]
            next_edge = active_edge_table[edge_index + 1]

            if rule == EVEN_ODD:

                inside = not inside
                is_inside = inside

            else:

                winding_count += current_edge["winding_direction"]

                is_inside = winding_count != 0

            if is_inside:

                left_x = math.ceil(current_edge["current_x"])
                right_x = math.ceil(next_edge["current_x"])

                for pixel_x in range(left_x, right_x):
                    filled_pixels.add((pixel_x, current_y))

        for edge in active_edge_table:
            edge["current_x"] += edge["inverse_slope"]

    return filled_pixels


def winding_number(polygon, point):
    """
    Calculate the winding number of a polygon around a point.

    A ray is extended horizontally to the right from the point.
    Upward crossings increase the winding number.
    Downward crossings decrease it.
    """

    if len(polygon) < 3:
        return 0

    point_x, point_y = point
    winding_count = 0
    vertex_count = len(polygon)

    for vertex_index in range(vertex_count):

        x_start, y_start = polygon[vertex_index]

        next_vertex_index = (vertex_index + 1) % vertex_count
        x_end, y_end = polygon[next_vertex_index]

        if y_start <= point_y < y_end:

            intersection_x = (
                x_start
                + (point_y - y_start)
                * (x_end - x_start)
                / (y_end - y_start)
            )

            if intersection_x > point_x:
                winding_count += 1

        elif y_end <= point_y < y_start:

            intersection_x = (
                x_start
                + (point_y - y_start)
                * (x_end - x_start)
                / (y_end - y_start)
            )

            if intersection_x > point_x:
                winding_count -= 1

    return winding_count


def solid(x, y):
    """Select every pixel for a solid fill."""
    return True


def checkerboard(x, y):
    """Select alternating 4-by-4 pixel blocks."""
    return ((x // 4) + (y // 4)) % 2 == 0


def hatching(x, y):
    """Select diagonal stripes, 2 pixels wide, repeating every 8 pixels."""
    return (x - y) % 8 < 2


def fill_polygon(canvas, polygon, fill_color, rule=EVEN_ODD, pattern=solid):
    filled_pixels = scanline_fill_pixels(polygon, rule=rule)

    for pixel_x, pixel_y in filled_pixels:

        if pattern(pixel_x, pixel_y):
            canvas.set_pixel(pixel_x, pixel_y, fill_color)


def span_seed_fill(canvas, x, y, new_color):
    """Fill a connected region with horizontal spans using an explicit stack."""

    seed_x = int(x)
    seed_y = int(y)

    if not (
        0 <= seed_x < canvas.width
        and 0 <= seed_y < canvas.height
    ):
        return

    # Keep the source color fixed while filling, so recolored pixels are skipped.
    target_color = canvas.get_pixel(seed_x, seed_y)

    if target_color is None or target_color == new_color:
        return

    seed_stack = [(seed_x, seed_y)]

    while seed_stack:
        current_seed_x, current_seed_y = seed_stack.pop()

        if canvas.get_pixel(
            current_seed_x, current_seed_y
        ) != target_color:
            continue

        left_x = current_seed_x

        while (
            left_x > 0
            and canvas.get_pixel(left_x - 1, current_seed_y) == target_color
        ):
            left_x -= 1

        right_x = current_seed_x

        while (
            right_x + 1 < canvas.width
            and canvas.get_pixel(right_x + 1, current_seed_y) == target_color
        ):
            right_x += 1

        for pixel_x in range(left_x, right_x + 1):
            canvas.set_pixel(pixel_x, current_seed_y, new_color)

        neighboring_rows = (
            current_seed_y + 1,
            current_seed_y - 1
        )

        for neighbor_y in neighboring_rows:

            if not (0 <= neighbor_y < canvas.height):
                continue

            inside_run = False

            for pixel_x in range(left_x, right_x + 1):

                matches_target_color = (
                    canvas.get_pixel(pixel_x, neighbor_y) == target_color
                )

                if matches_target_color and not inside_run:
                    seed_stack.append((pixel_x, neighbor_y))
                    inside_run = True

                elif not matches_target_color:
                    inside_run = False
