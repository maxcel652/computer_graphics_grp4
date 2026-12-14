"""Task 2 - Midpoint ellipse drawing using the shared pixel canvas."""
from math import isqrt, radians


def ellipse_first_quadrant(rx, ry, verbose=False):
    """Return the initial decision value and points from the top to the right."""
    # Reject radii that cannot describe an ellipse.
    if rx < 0 or ry < 0:
        raise ValueError("ellipse radii must be non-negative")

    # Square each radius once because the midpoint decisions use squared radii.
    rx2 = rx * rx
    ry2 = ry * ry

    # Keep four times the decision value so every decision uses integers.
    p1_scaled = 4 * ry2 - 4 * rx2 * ry + rx2
    # Return the usual decision value, keeping it an integer when possible.
    if p1_scaled % 4 == 0:
        p1_initial = p1_scaled // 4
    else:
        p1_initial = p1_scaled / 4

    # Prepare the two lists of pixels in the first quadrant.
    region1_points = []
    region2_points = []

    # Handle a horizontal ellipse as a line segment.
    if ry == 0:
        region2_points = [(x, 0) for x in range(1, rx + 1)]
    # Handle a vertical ellipse as a line segment.
    elif rx == 0:
        region2_points = [(0, y) for y in range(ry - 1, -1, -1)]
    else:
        # Start at the top and track the slope changes using doubled deltas.
        x = 0
        y = ry
        dx = 0
        dy = 2 * rx2 * y

        # Step through region 1 while the curve is shallow.
        while dx < dy:
            # Move one pixel to the right and update the x-side delta.
            x += 1
            dx += 2 * ry2

            # Keep the same y when the midpoint is inside the ellipse.
            if p1_scaled < 0:
                p1_scaled += 4 * (dx + ry2)
            # Otherwise move one pixel down and account for that choice.
            else:
                y -= 1
                dy -= 2 * rx2
                p1_scaled += 4 * (dx - dy + ry2)

            # Record each region-1 point after the first x step.
            region1_points.append((x, y))

        # Set the region-2 decision value at the region boundary, scaled by four.
        p2_scaled = (
            4 * ry2 * x * x
            + 4 * ry2 * x
            + ry2
            + 4 * rx2 * (y - 1) * (y - 1)
            - 4 * rx2 * ry2
        )

        # Step downward through region 2 until the horizontal axis is reached.
        while y > 0:
            # Move down and update the y-side delta.
            y -= 1
            dy -= 2 * rx2

            # Keep x when the midpoint is outside the ellipse.
            if p2_scaled > 0:
                p2_scaled += 4 * (rx2 - dy)
            # Otherwise move one pixel right as well.
            else:
                x += 1
                dx += 2 * ry2
                p2_scaled += 4 * (rx2 - dy + dx)

            # Record each region-2 point after its step.
            region2_points.append((x, y))

    # Print the decision value and points when requested for the demo.
    if verbose:
        print("Initial region-1 decision parameter:", p1_initial)
        print("Region 1 points:", region1_points)
        print("Region 2 points:", region2_points)

    # Return the initial value and both point lists.
    return p1_initial, region1_points, region2_points


def ellipse_points(xc, yc, rx, ry):
    """Return the ellipse perimeter in order using four-way symmetry."""
    # Get the midpoint pixels from the top toward the right.
    _, region1_points, region2_points = ellipse_first_quadrant(rx, ry)
    quadrant = [(0, ry)] + region1_points + region2_points

    # Build the other three arcs from reflections of that quadrant.
    ordered = list(quadrant)
    reversed_quadrant = list(reversed(quadrant))
    ordered.extend((x, -y) for x, y in reversed_quadrant[1:])
    ordered.extend((-x, -y) for x, y in quadrant[1:])
    ordered.extend((-x, y) for x, y in reversed_quadrant[1:])

    # Translate each perimeter point to the requested centre.
    translated = []
    seen = set()
    for x, y in ordered:
        point = (xc + x, yc + y)
        # Keep each symmetric point only once.
        if point not in seen:
            seen.add(point)
            translated.append(point)

    # Return the ordered, unique perimeter pixels.
    return translated


def draw_ellipse(canvas, xc, yc, rx, ry, colour, angle_deg=0):
    """Draw an ellipse, rotating and joining its points when an angle is given."""
    # Get perimeter points around the unrotated centre.
    points = ellipse_points(xc, yc, rx, ry)

    # Draw directly when no rotation is requested.
    if angle_deg == 0:
        for x, y in points:
            canvas.set_pixel(x, y, colour)
        return

    # Import the shared transform helpers and line rasterizer when rotation is needed.
    from task1_lines.lines import draw_line
    from task4_transforms.matrix import apply_all, compose, rotation, translation

    # Build a transform that moves to the origin, rotates, and moves back.
    transform = compose(
        translation(xc, yc),
        rotation(radians(angle_deg)),
        translation(-xc, -yc),
    )
    # Rotate all points and round them back to integer pixel coordinates.
    rotated = [(round(x), round(y)) for x, y in apply_all(transform, points)]

    # Keep degenerate ellipses open because they are line segments, not loops.
    if rx == 0 or ry == 0:
        segment_count = max(0, len(rotated) - 1)
    else:
        segment_count = len(rotated)

    # Draw each neighboring segment with Bresenham so the rotated curve has no gaps.
    for index in range(segment_count):
        start = rotated[index]
        end = rotated[(index + 1) % len(rotated)]
        draw_line(canvas, start[0], start[1], end[0], end[1], colour)

    # Draw the only point when both radii are zero.
    if not rotated:
        return
    if segment_count == 0:
        canvas.set_pixel(rotated[0][0], rotated[0][1], colour)


def fill_circle(canvas, xc, yc, r, colour):
    """Fill a circle by drawing one horizontal pixel run for each y coordinate."""
    # Reject a radius that cannot describe a circle.
    if r < 0:
        raise ValueError("circle radius must be non-negative")

    # Visit every horizontal row through the circle.
    for offset_y in range(-r, r + 1):
        # Find the farthest integer x pixel that remains inside the circle.
        remaining = r * r - offset_y * offset_y
        run = isqrt(remaining)

        # Fill the full horizontal run using only canvas pixel writes.
        for x in range(xc - run, xc + run + 1):
            canvas.set_pixel(x, yc + offset_y, colour)
