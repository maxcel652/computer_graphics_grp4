
from common.canvas import Canvas, RED, BLUE, GREEN, BLACK
from task3_filling.fill import (
    EVEN_ODD,
    NON_ZERO,
    checkerboard,
    fill_polygon,
    hatching,
    scanline_fill_pixels,
    solid,
    span_seed_fill,
    winding_number,
)


# Polygon definitions
STAR_VERTICES = [(10, 0), (16, 18), (1, 7), (19, 7), (4, 18)]

# RECTANGLE_VERTICES = [(2, 2), (8, 2), (8, 6), (2, 6)]


def _draw_line_segment(canvas, x_start, y_start, x_end, y_end, color):
    #Draw a line between two points using Bresenham's algorithm.

    horizontal_distance = abs(x_end - x_start)
    vertical_distance = abs(y_end - y_start)

    x_step = 1 if x_start < x_end else -1
    y_step = 1 if y_start < y_end else -1

    error = horizontal_distance - vertical_distance

    current_x = x_start
    current_y = y_start

    while True:
        canvas.set_pixel(current_x, current_y, color)

        if current_x == x_end and current_y == y_end:
            break

        doubled_error = 2 * error

        if doubled_error > -vertical_distance:
            error -= vertical_distance
            current_x += x_step

        if doubled_error < horizontal_distance:
            error += horizontal_distance
            current_y += y_step


def _draw_closed_polygon(canvas, vertices, color):
    """Draw all edges of a closed polygon."""

    vertex_count = len(vertices)

    for vertex_index in range(vertex_count):
        x_start, y_start = vertices[vertex_index]

        next_vertex_index = (vertex_index + 1) % vertex_count
        x_end, y_end = vertices[next_vertex_index]

        _draw_line_segment(
            canvas, x_start, y_start, x_end, y_end, color
        )


def main():

    # Enlarged polygon coordinates
    scaled_star_vertices = [
        (x_coordinate * 20, y_coordinate * 20)
        for x_coordinate, y_coordinate in STAR_VERTICES
    ]

    # scaled_rectangle_vertices = [
    #     (x_coordinate * 20, y_coordinate * 20)
    #     for x_coordinate, y_coordinate in RECTANGLE_VERTICES
    # ]

    # Verify the star filling rules

    even_odd_filled_pixels = scanline_fill_pixels(
        STAR_VERTICES, EVEN_ODD
    )

    non_zero_filled_pixels = scanline_fill_pixels(
        STAR_VERTICES, NON_ZERO
    )

    center_winding_number = winding_number(
        STAR_VERTICES, (10, 9)
    )

    print(f"Star centre (10, 9) winding number: "
          f"{center_winding_number} "
          f"(|w|={abs(center_winding_number)})")

    print("(10, 9) in even-odd fill:",
          (10, 9) in even_odd_filled_pixels)

    print("(10, 9) in non-zero fill:",
          (10, 9) in non_zero_filled_pixels)


    # # --------------------------------------------------
    # # Rectangle filling tests
    # # --------------------------------------------------

    # rectangle_even_odd_pixels = scanline_fill_pixels(
    #     RECTANGLE_VERTICES, EVEN_ODD
    # )

    # rectangle_non_zero_pixels = scanline_fill_pixels(
    #     RECTANGLE_VERTICES, NON_ZERO
    # )

    # print("\nRECTANGLE TEST")

    # print("Even-Odd filled pixels:",
    #       len(rectangle_even_odd_pixels))

    # print("Non-Zero filled pixels:",
    #       len(rectangle_non_zero_pixels))

    # print("Even-Odd equals Non-Zero:",
    #       rectangle_even_odd_pixels == rectangle_non_zero_pixels)

    # print("Point (5, 4) filled:",
    #       (5, 4) in rectangle_even_odd_pixels)

    # print("Point (10, 4) filled:",
    #       (10, 4) in rectangle_even_odd_pixels)


    # # --------------------------------------------------
    # # Draw solid rectangle
    # # --------------------------------------------------

    # rectangle_canvas = Canvas(220, 180)

    # fill_polygon(
    #     rectangle_canvas,
    #     scaled_rectangle_vertices,
    #     RED,
    #     rule=EVEN_ODD,
    #     pattern=solid
    # )

    # rectangle_canvas.save("output/task3_rectangle.png")
    # print("saved output/task3_rectangle.png")


    # # --------------------------------------------------
    # # Draw checkerboard rectangle
    # # --------------------------------------------------

    # rectangle_checkerboard_canvas = Canvas(220, 180)

    # fill_polygon(
    #     rectangle_checkerboard_canvas,
    #     scaled_rectangle_vertices,
    #     BLUE,
    #     rule=NON_ZERO,
    #     pattern=checkerboard
    # )

    # rectangle_checkerboard_canvas.save(
    #     "output/task3_rectangle_checkerboard.png"
    # )

    # print("saved output/task3_rectangle_checkerboard.png")


    # --------------------------------------------------
    # Draw star using both filling rules
    # --------------------------------------------------

    for filling_rule in (EVEN_ODD, NON_ZERO):

        star_canvas = Canvas(420, 400)

        fill_polygon(
            star_canvas,
            scaled_star_vertices,
            RED,
            rule=filling_rule,
            pattern=solid
        )

        output_path = f"output/task3_star_{filling_rule}.png"

        star_canvas.save(output_path)
        print(f"saved {output_path}")


    # --------------------------------------------------
    # Draw checkerboard star
    # --------------------------------------------------

    star_checkerboard_canvas = Canvas(420, 400)

    fill_polygon(
        star_checkerboard_canvas,
        scaled_star_vertices,
        BLUE,
        rule=NON_ZERO,
        pattern=checkerboard
    )

    star_checkerboard_canvas.save(
        "output/task3_star_checkerboard.png"
    )

    print("saved output/task3_star_checkerboard.png")


    # --------------------------------------------------
    # Draw diagonally hatched star
    # --------------------------------------------------

    star_hatching_canvas = Canvas(420, 400)

    fill_polygon(
        star_hatching_canvas,
        scaled_star_vertices,
        GREEN,
        rule=NON_ZERO,
        pattern=hatching
    )

    star_hatching_canvas.save(
        "output/task3_star_hatching.png"
    )

    print("saved output/task3_star_hatching.png")


    # --------------------------------------------------
    # 9. Iterative span seed filling test
    # --------------------------------------------------

    seed_fill_canvas = Canvas(400, 360)

    outer_u_vertices = [
        (50, 50), (350, 50), (350, 300), (260, 300),
        (260, 140), (140, 140), (140, 300), (50, 300),
    ]

    inner_island_vertices = [
        (170, 75), (230, 75), (230, 115), (170, 115)
    ]

    _draw_closed_polygon(
        seed_fill_canvas, outer_u_vertices, BLACK
    )

    _draw_closed_polygon(
        seed_fill_canvas, inner_island_vertices, BLACK
    )

    span_seed_fill(seed_fill_canvas, 100, 90, BLUE)

    seed_fill_canvas.save("output/task3_span_seed_fill.png")

    print("saved output/task3_span_seed_fill.png")


if __name__ == "__main__":
    main()
