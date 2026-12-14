"""Task 3 Demo - Scanline fill rules, pattern fills, and iterative span seed fill."""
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
from task1_lines.lines import draw_line

STAR = [(10, 0), (16, 18), (1, 7), (19, 7), (4, 18)]


def draw_canvas_border(canvas):
    """Draw a visible border around the whole output canvas."""
    right = canvas.width - 1
    top = canvas.height - 1
    draw_line(canvas, 0, 0, right, 0, BLACK)
    draw_line(canvas, right, 0, right, top, BLACK)
    draw_line(canvas, right, top, 0, top, BLACK)
    draw_line(canvas, 0, top, 0, 0, BLACK)


def _draw_segment(canvas, x0, y0, x1, y1, colour):
    """Integer Bresenham helper using Canvas.set_pixel only (keeps Task 3 standalone)."""
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    x, y = x0, y0
    while True:
        canvas.set_pixel(x, y, colour)
        if x == x1 and y == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x += sx
        if e2 < dx:
            err += dx
            y += sy


def _draw_closed_poly(canvas, vertices, colour):
    n = len(vertices)
    for i in range(n):
        x0, y0 = vertices[i]
        x1, y1 = vertices[(i + 1) % n]
        _draw_segment(canvas, x0, y0, x1, y1, colour)


def main():
    big_star = [(x * 20, y * 20) for x, y in STAR]

    # Verify the brief's exact star test values
    eo_pixels = scanline_fill_pixels(STAR, EVEN_ODD)
    nz_pixels = scanline_fill_pixels(STAR, NON_ZERO)
    wn = winding_number(STAR, (10, 9))
    print(f"Star centre (10, 9) winding number: {wn} (|w|={abs(wn)})")
    print(f"(10, 9) in even-odd fill: {(10, 9) in eo_pixels}")
    print(f"(10, 9) in non-zero fill: {(10, 9) in nz_pixels}")

    # 1 & 2. Solid star with even-odd vs non-zero rules
    for rule in (EVEN_ODD, NON_ZERO):
        c = Canvas(420, 400)
        fill_polygon(c, big_star, RED, rule=rule, pattern=solid)
        draw_canvas_border(c)
        out_path = f"output/task3_star_{rule}.png"
        c.save(out_path)
        print(f"saved {out_path}")

    # 3. Checkerboard pattern fill (non-zero)
    c_chk = Canvas(420, 400)
    fill_polygon(c_chk, big_star, BLUE, rule=NON_ZERO, pattern=checkerboard)
    draw_canvas_border(c_chk)
    c_chk.save("output/task3_star_checkerboard.png")
    print("saved output/task3_star_checkerboard.png")

    # 4. Diagonal hatching pattern fill (non-zero)
    c_hatch = Canvas(420, 400)
    fill_polygon(c_hatch, big_star, GREEN, rule=NON_ZERO, pattern=hatching)
    draw_canvas_border(c_hatch)
    c_hatch.save("output/task3_star_hatching.png")
    print("saved output/task3_star_hatching.png")

    # 5. Iterative span seed fill on a concave U-shape with an inner island
    c_seed = Canvas(400, 360)
    outer_u = [
        (50, 50), (350, 50), (350, 300), (260, 300),
        (260, 140), (140, 140), (140, 300), (50, 300),
    ]
    inner_island = [(170, 75), (230, 75), (230, 115), (170, 115)]
    _draw_closed_poly(c_seed, outer_u, BLACK)
    _draw_closed_poly(c_seed, inner_island, BLACK)
    span_seed_fill(c_seed, 100, 90, BLUE)
    draw_canvas_border(c_seed)
    c_seed.save("output/task3_span_seed_fill.png")
    print("saved output/task3_span_seed_fill.png")


if __name__ == "__main__":
    main()
