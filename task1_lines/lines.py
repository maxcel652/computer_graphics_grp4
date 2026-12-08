"""Task 1 - Styled lines (5 marks). Integer arithmetic ONLY in Bresenham."""


def bresenham(x0, y0, x1, y1, verbose=False):
    """Bresenham's line algorithm for all 8 octants.

    Returns (pixels, decision_parameters).
    pixels: list of (x, y) from the start point to the end point.
    Only whole-number additions, subtractions and comparisons are used.
    """
    dx = abs(x1 - x0)                 # distance across (always positive)
    dy = abs(y1 - y0)                 # distance up/down (always positive)
    sx = 1 if x1 > x0 else -1         # direction in x: +1 right, -1 left
    sy = 1 if y1 > y0 else -1         # direction in y: +1 up, -1 down

    x, y = x0, y0
    pixels = [(x, y)]
    params = []

    if dx >= dy:                      # shallow line: x is the major axis
        p = 2 * dy - dx               # p0
        for _ in range(dx):
            params.append(p)
            if p >= 0:                # tie (p = 0) goes up, as the test needs
                y += sy
                p += 2 * dy - 2 * dx  # const2
            else:
                p += 2 * dy           # const1
            x += sx
            pixels.append((x, y))
    else:                             # steep line: y is the major axis
        p = 2 * dx - dy               # roles of x and y swapped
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
    if dx >= dy:
        shallow = True
    else:
        shallow = False

    start = -(width // 2)
    offsets = []
    for i in range(width):
        offsets.append(start + i)

    k = 0
    for (x, y) in pixels:
        position = k % 8
        bit_place = 7 - position
        shifted = pattern >> bit_place
        bit = shifted & 1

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
