
import math


# Supported polygon filling rules
EVEN_ODD = "evenodd"
NON_ZERO = "nonzero"


def _build_edge_table(polygon):
    edge_table = {}
    vertex_count = len(polygon)

    for vertex_index in range(vertex_count):

        # Get the current vertex and the next vertex
        x_start, y_start = polygon[vertex_index]
        next_vertex_index = (vertex_index + 1) % vertex_count
        x_end, y_end = polygon[next_vertex_index]

        # Horizontal edges do not cross scanlines
        if y_start == y_end:
            continue

        winding_direction = 1 if y_end > y_start else -1

        # Arrange the endpoints from bottom to top
        if y_start < y_end:
            bottom_x, bottom_y = x_start, y_start
            top_x, top_y = x_end, y_end
        else:
            bottom_x, bottom_y = x_end, y_end
            top_x, top_y = x_start, y_start

        # Calculate how much x changes when y increases by 1
        inverse_slope = (
            (top_x - bottom_x) / (top_y - bottom_y)
        )

        # Determine the scanlines where this edge is active.
        # The interval is half-open: [bottom_y, top_y).
        first_scanline = math.ceil(bottom_y)
        last_scanline = math.ceil(top_y)

        if first_scanline >= last_scanline:
            continue

        # Find the x-intersection at the first scanline
        first_x_intersection = (
            bottom_x
            + (first_scanline - bottom_y) * inverse_slope
        )

        # Store the edge under the scanline where it becomes active
        edge_table.setdefault(first_scanline, []).append({
            "maximum_y": last_scanline,
            "current_x": first_x_intersection,
            "inverse_slope": inverse_slope,
            "winding_direction": winding_direction,
        })

    return edge_table


def scanline_fill_pixels(polygon, rule=EVEN_ODD):
    """
    Fill a polygon using the Edge Table (ET) and
    Active Edge Table (AET).

    Supports:
    - Even-Odd filling rule
    - Non-Zero winding rule

    Returns a set of filled (x, y) pixel coordinates.
    """

    if rule not in (EVEN_ODD, NON_ZERO):
        raise ValueError(f"Unsupported fill rule: {rule!r}")

    if len(polygon) < 3:
        return set()

    # Step 1: Build the Edge Table
    edge_table = _build_edge_table(polygon)

    if not edge_table:
        return set()

    # Determine the first and last scanlines to process
    first_scanline = min(edge_table)

    last_scanline = max(
        edge["maximum_y"]
        for edges in edge_table.values()
        for edge in edges
    )

    # Step 2: Initialize the Active Edge Table and filled pixels
    active_edge_table = []
    filled_pixels = set()

    # Step 3: Process the polygon one scanline at a time
    for current_y in range(first_scanline, last_scanline):

        # Add edges that become active on this scanline
        active_edge_table.extend(
            edge_table.get(current_y, [])
        )

        # Remove edges that have reached their last scanline
        active_edge_table = [
            edge
            for edge in active_edge_table
            if edge["maximum_y"] > current_y
        ]

        # Sort active edges by their current x-intersection
        active_edge_table.sort(
            key=lambda edge: edge["current_x"]
        )

        # Initialize the filling-rule tracking variables
        inside = False
        winding_count = 0

        # Step 4: Examine the spaces between consecutive edges
        for edge_index in range(len(active_edge_table) - 1):

            current_edge = active_edge_table[edge_index]
            next_edge = active_edge_table[edge_index + 1]

            # Update the inside/outside state
            if rule == EVEN_ODD:

                # Every edge crossing changes the inside/outside state
                inside = not inside
                is_inside = inside

            else:

                # Add the direction of the current edge
                winding_count += current_edge["winding_direction"]

                # The region is inside if winding count is non-zero
                is_inside = winding_count != 0

            # Fill the horizontal interval if it is inside
            if is_inside:

                left_x = math.ceil(current_edge["current_x"])
                right_x = math.ceil(next_edge["current_x"])

                for pixel_x in range(left_x, right_x):
                    filled_pixels.add((pixel_x, current_y))

        # Step 5: Move each active edge to the next scanline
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

        # Check whether the edge crosses the horizontal ray upwards
        if y_start <= point_y < y_end:

            intersection_x = (
                x_start
                + (point_y - y_start)
                * (x_end - x_start)
                / (y_end - y_start)
            )

            if intersection_x > point_x:
                winding_count += 1

        # Check whether the edge crosses the horizontal ray downwards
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


# --------------------------------------------------
# Pattern functions
# --------------------------------------------------

def solid(x, y):
    """Select every pixel for a solid fill."""
    return True


def checkerboard(x, y):
    """Select alternating 4-by-4 pixel blocks."""
    return ((x // 4) + (y // 4)) % 2 == 0


def hatching(x, y):
    """Select diagonal stripes, 2 pixels wide, repeating every 8 pixels."""
    return (x - y) % 8 < 2


# --------------------------------------------------
# Polygon pattern filling
# --------------------------------------------------

def fill_polygon(canvas, polygon, fill_color, rule=EVEN_ODD, pattern=solid):
    """
    Fill a polygon on the canvas.

    First, determine the polygon's interior pixels using
    the selected filling rule.

    Then, use the pattern function to decide which pixels
    should receive the fill color.
    """

    filled_pixels = scanline_fill_pixels(polygon, rule=rule)

    for pixel_x, pixel_y in filled_pixels:

        if pattern(pixel_x, pixel_y):
            canvas.set_pixel(pixel_x, pixel_y, fill_color)


# --------------------------------------------------
# Iterative span seed filling
# --------------------------------------------------

def span_seed_fill(canvas, x, y, new_color):
    """
    Fill a connected region using horizontal spans.

    Instead of filling one pixel at a time:
    1. Find the left and right limits of the current horizontal run.
    2. Fill the entire run.
    3. Search the rows above and below for new runs.
    4. Store one seed for each newly discovered run.

    Uses a stack and does not use recursion.
    """

    seed_x = int(x)
    seed_y = int(y)

    # Step 1: Check whether the seed is inside the canvas
    if not (
        0 <= seed_x < canvas.width
        and 0 <= seed_y < canvas.height
    ):
        return

    # Remember the original color of the region
    target_color = canvas.get_pixel(seed_x, seed_y)

    # Nothing to fill if the seed has no color or is already filled
    if target_color is None or target_color == new_color:
        return

    # Stack stores seeds of horizontal runs waiting to be filled
    seed_stack = [(seed_x, seed_y)]

    while seed_stack:

        # Get the next seed from the stack
        current_seed_x, current_seed_y = seed_stack.pop()

        # Skip if this seed has already been filled
        if canvas.get_pixel(
            current_seed_x, current_seed_y
        ) != target_color:
            continue

        # Step 2: Find the left boundary of the horizontal run
        left_x = current_seed_x

        while (
            left_x > 0
            and canvas.get_pixel(left_x - 1, current_seed_y) == target_color
        ):
            left_x -= 1

        # Step 3: Find the right boundary of the horizontal run
        right_x = current_seed_x

        while (
            right_x + 1 < canvas.width
            and canvas.get_pixel(right_x + 1, current_seed_y) == target_color
        ):
            right_x += 1

        # Step 4: Fill the entire horizontal run
        for pixel_x in range(left_x, right_x + 1):
            canvas.set_pixel(pixel_x, current_seed_y, new_color)

        # Step 5: Examine the rows immediately above and below
        neighboring_rows = (
            current_seed_y + 1,
            current_seed_y - 1
        )

        for neighbor_y in neighboring_rows:

            # Ignore rows outside the canvas
            if not (0 <= neighbor_y < canvas.height):
                continue

            inside_run = False

            # Search only within the horizontal span we just filled
            for pixel_x in range(left_x, right_x + 1):

                matches_target_color = (
                    canvas.get_pixel(pixel_x, neighbor_y) == target_color
                )

                # Store one seed when a new horizontal run is found
                if matches_target_color and not inside_run:
                    seed_stack.append((pixel_x, neighbor_y))
                    inside_run = True

                # A different color means the current run has ended
                elif not matches_target_color:
                    inside_run = False
