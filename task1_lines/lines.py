"""Bresenham line rasterization and styled line drawing."""


def bresenham(x0, y0, x1, y1, verbose=False):
    """Bresenham's line algorithm for all 8 octants.

    Returns (pixels, decision_parameters).
    pixels: list of (x, y) from the start point to the end point.
    Only whole-number additions, subtractions and comparisons are used.
    """
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x1 > x0 else -1
    sy = 1 if y1 > y0 else -1

    x, y = x0, y0
    pixels = [(x, y)]
    params = []

    if dx >= dy:
        p = 2 * dy - dx
        for _ in range(dx):
            params.append(p)
            if p >= 0:                # Keep the tie-break consistent across octants.
                y += sy
                p += 2 * dy - 2 * dx
            else:
                p += 2 * dy
            x += sx
            pixels.append((x, y))
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            params.append(p)
            if p >= 0:
                x += sx
                p += 2 * dx - 2 * dy
            else:
                p += 2 * dx
            y += sy
            pixels.append((x, y))

    if verbose:
        print("dx =", dx, " dy =", dy, " p0 =", params[0] if params else "n/a")
        print("Plotted pixels:", pixels)
        print("Decision parameters:", params)
    return pixels, params


def draw_line(canvas, x0, y0, x1, y1, colour, pattern=0b11111111, width=1):
    """Draw a line using a repeating 8-bit pattern and a thickness."""
    pixels, params = bresenham(x0, y0, x1, y1)

    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    shallow = dx >= dy

    start = -(width // 2)
    offsets = [start + i for i in range(width)]

    k = 0
    for (x, y) in pixels:
        bit = (pattern >> (7 - k % 8)) & 1
        if bit == 1:
            for offset in offsets:
                if shallow:
                    canvas.set_pixel(x, y + offset, colour)
                else:
                    canvas.set_pixel(x + offset, y, colour)
        k = k + 1


ORIGIN = 30
CELL = 22
DOTTED = 0b10101010


def graph_paper(canvas):
    """20x20 dotted grid with solid 3-pixel x and y axes."""
    from common.canvas import GREY, BLACK
    top = ORIGIN + 20 * CELL

    for i in range(21):
        pos = ORIGIN + i * CELL
        draw_line(canvas, pos, ORIGIN, pos, top, GREY, DOTTED)
        draw_line(canvas, ORIGIN, pos, top, pos, GREY, DOTTED)

    draw_line(canvas, ORIGIN, ORIGIN, top, ORIGIN, BLACK, 0b11111111, 3)
    draw_line(canvas, ORIGIN, ORIGIN, ORIGIN, top, BLACK, 0b11111111, 3)