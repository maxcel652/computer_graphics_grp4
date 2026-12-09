
"""Task 5 - Clipping algorithms demonstration.

Three panels:
1. Region codes
2. Cohen-Sutherland line clipping
3. Sutherland-Hodgman polygon clipping

All drawing is done through the shared Canvas.set_pixel().
"""

from common.canvas import Canvas, BLACK, RED, GREEN, BLUE, GREY
from task5_clipping.clip import (
    region_code,
    cohen_sutherland,
    sutherland_hodgman
)


WINDOW = (10, 10, 30, 25)


def transform_point(x, y, panel_left, scale=5):
    """Convert clipping coordinates to Canvas coordinates."""
    return (
        panel_left + 15 + round(x * scale),
        20 + round(y * scale)
    )


def draw_line(canvas, p1, p2, colour, panel_left, scale=5):
    """Draw a line using Bresenham's algorithm."""
    x0, y0 = transform_point(*p1, panel_left, scale)
    x1, y1 = transform_point(*p2, panel_left, scale)

    dx = abs(x1 - x0)
    dy = abs(y1 - y0)

    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1

    err = dx - dy

    while True:
        canvas.set_pixel(x0, y0, colour)

        if x0 == x1 and y0 == y1:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x0 += sx

        if e2 < dx:
            err += dx
            y0 += sy


def draw_polygon(canvas, points, colour, panel_left, scale=5):
    """Draw a closed polygon."""
    if len(points) < 2:
        return

    for i in range(len(points)):
        draw_line(
            canvas,
            points[i],
            points[(i + 1) % len(points)],
            colour,
            panel_left,
            scale
        )


def draw_window(canvas, panel_left, scale=5):
    """Draw the rectangular clipping window."""
    xmin, ymin, xmax, ymax = WINDOW

    corners = [
        (xmin, ymin),
        (xmax, ymin),
        (xmax, ymax),
        (xmin, ymax)
    ]

    draw_polygon(canvas, corners, BLACK, panel_left, scale)


def draw_region_points(canvas, panel_left):
    """Demonstrate region codes using points around the window."""
    points = [
        (5, 15),
        (35, 30),
        (15, 15),
        (35, 15),
        (15, 30),
        (5, 5),
        (35, 5),
        (15, 5),
        (5, 25)
    ]

    draw_window(canvas, panel_left)

    for x, y in points:
        code = region_code(x, y, WINDOW)

        if code == "0000":
            colour = GREEN
        else:
            colour = RED

        px, py = transform_point(x, y, panel_left)
        canvas.set_pixel(px, py, colour)

        print(f"Point ({x}, {y}) -> Region code: {code}")


def draw_line_clipping(canvas, panel_left):
    """Demonstrate Cohen-Sutherland line clipping."""
    original_line = ((5, 15), (35, 30))

    clipped_line = cohen_sutherland(
        *original_line[0],
        *original_line[1],
        WINDOW
    )

    draw_window(canvas, panel_left)

    # Original line in grey
    draw_line(
        canvas,
        original_line[0],
        original_line[1],
        GREY,
        panel_left
    )

    # Visible clipped part in green
    if clipped_line is not None:
        draw_line(
            canvas,
            clipped_line[0],
            clipped_line[1],
            GREEN,
            panel_left
        )

    print("Original line:", original_line)
    print("Clipped line:", clipped_line)


def draw_polygon_clipping(canvas, panel_left):
    """Demonstrate Sutherland-Hodgman polygon clipping."""
    original_polygon = [
        (15, 5),
        (35, 20),
        (20, 30)
    ]

    clipped_polygon = sutherland_hodgman(
        original_polygon,
        WINDOW
    )

    draw_window(canvas, panel_left)

    # Original polygon in blue
    draw_polygon(
        canvas,
        original_polygon,
        BLUE,
        panel_left
    )

    # Clipped polygon in red
    draw_polygon(
        canvas,
        clipped_polygon,
        RED,
        panel_left
    )

    print("Original polygon:", original_polygon)
    print("Clipped polygon:", clipped_polygon)


def main():
    canvas = Canvas(750, 230)

    # Panel 1: Region codes
    draw_region_points(canvas, 0)

    # Panel 2: Line clipping
    draw_line_clipping(canvas, 250)

    # Panel 3: Polygon clipping
    draw_polygon_clipping(canvas, 500)

    canvas.save("output/task5_all_clipping.png")
    canvas.show("Task 5 - Three Clipping Algorithms")

    print("\nTask 5 demonstration completed.")
    print("Image saved to output/task5_all_clipping.png")


if __name__ == "__main__":
    main()
