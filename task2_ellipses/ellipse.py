"""Task 2 - Midpoint ellipse drawing using the shared pixel canvas."""
from math import isqrt, radians


def ellipse_first_quadrant(rx, ry, verbose=False):
    """Return the initial decision value and points from the top to the right."""
    if rx < 0 or ry < 0:
        raise ValueError("ellipse radii must be non-negative")

    rx2 = rx * rx
    ry2 = ry * ry

    # Scaling the decision value by four keeps midpoint updates integral.
    p1_scaled = 4 * ry2 - 4 * rx2 * ry + rx2
    if p1_scaled % 4 == 0:
        p1_initial = p1_scaled // 4
    else:
        p1_initial = p1_scaled / 4

    region1_points = []
    region2_points = []

    if ry == 0:
        region2_points = [(x, 0) for x in range(1, rx + 1)]
    elif rx == 0:
        region2_points = [(0, y) for y in range(ry - 1, -1, -1)]
    else:
        x = 0
        y = ry
        dx = 0
        dy = 2 * rx2 * y

        while dx < dy:
            x += 1
            dx += 2 * ry2

            if p1_scaled < 0:
                p1_scaled += 4 * (dx + ry2)
            else:
                y -= 1
                dy -= 2 * rx2
                p1_scaled += 4 * (dx - dy + ry2)

            region1_points.append((x, y))

        p2_scaled = (
            4 * ry2 * x * x
            + 4 * ry2 * x
            + ry2
            + 4 * rx2 * (y - 1) * (y - 1)
            - 4 * rx2 * ry2
        )

        while y > 0:
            y -= 1
            dy -= 2 * rx2

            if p2_scaled > 0:
                p2_scaled += 4 * (rx2 - dy)
            else:
                x += 1
                dx += 2 * ry2
                p2_scaled += 4 * (rx2 - dy + dx)

            region2_points.append((x, y))

    if verbose:
        print("Initial region-1 decision parameter:", p1_initial)
        print("Region 1 points:", region1_points)
        print("Region 2 points:", region2_points)

    return p1_initial, region1_points, region2_points


def ellipse_points(xc, yc, rx, ry):
    """Return the ellipse perimeter in order using four-way symmetry."""
    _, region1_points, region2_points = ellipse_first_quadrant(rx, ry)
    quadrant = [(0, ry)] + region1_points + region2_points

    ordered = list(quadrant)
    reversed_quadrant = list(reversed(quadrant))
    ordered.extend((x, -y) for x, y in reversed_quadrant[1:])
    ordered.extend((-x, -y) for x, y in quadrant[1:])
    ordered.extend((-x, y) for x, y in reversed_quadrant[1:])

    translated = []
    seen = set()
    for x, y in ordered:
        point = (xc + x, yc + y)
        if point not in seen:
            seen.add(point)
            translated.append(point)

    return translated


def draw_ellipse(canvas, xc, yc, rx, ry, colour, angle_deg=0):
    """Draw an ellipse, rotating and joining its points when an angle is given."""
    points = ellipse_points(xc, yc, rx, ry)

    if angle_deg == 0:
        for x, y in points:
            canvas.set_pixel(x, y, colour)
        return

    from task1_lines.lines import draw_line
    from task4_transforms.matrix import apply_all, compose, rotation, translation

    transform = compose(
        translation(xc, yc),
        rotation(radians(angle_deg)),
        translation(-xc, -yc),
    )
    rotated = [(round(x), round(y)) for x, y in apply_all(transform, points)]

    # Do not close degenerate ellipses: they represent line segments.
    if rx == 0 or ry == 0:
        segment_count = max(0, len(rotated) - 1)
    else:
        segment_count = len(rotated)

    for index in range(segment_count):
        start = rotated[index]
        end = rotated[(index + 1) % len(rotated)]
        draw_line(canvas, start[0], start[1], end[0], end[1], colour)

    if not rotated:
        return
    if segment_count == 0:
        canvas.set_pixel(rotated[0][0], rotated[0][1], colour)


def fill_circle(canvas, xc, yc, r, colour):
    """Fill a circle by drawing one horizontal pixel run for each y coordinate."""
    if r < 0:
        raise ValueError("circle radius must be non-negative")

    for offset_y in range(-r, r + 1):
        remaining = r * r - offset_y * offset_y
        run = isqrt(remaining)

        for x in range(xc - run, xc + run + 1):
            canvas.set_pixel(x, yc + offset_y, colour)
