# Task 1 - Styled lines

## 1. Aim
Draw lines pixel by pixel with integer arithmetic only: a shared canvas, Bresenham's algorithm for all eight octants, dashed and dotted lines from a repeating 8-bit pattern, thick lines, and a sheet of graph paper (20 x 20 dotted grid with solid 3-pixel x and y axes).

## 2. Pseudocode
```
CANVAS(width, height, background)
    create an image width x height, every pixel = background
SET_PIXEL(x, y, colour)
    x = whole part of x, y = whole part of y
    IF 0 <= x < width AND 0 <= y < height THEN image[x, height - 1 - y] = colour
    (a pixel outside the image is ignored)
GET_PIXEL(x, y)   same test and flip, RETURN the colour, or None outside the image
SAVE(path)        create the folder if needed, write the image to the file

BRESENHAM(x0, y0, x1, y1)
    dx = |x1 - x0|     dy = |y1 - y0|
    sx = +1 or -1 (direction in x)     sy = +1 or -1 (direction in y)
    x = x0, y = y0, add (x, y) to the pixel list
    IF dx >= dy THEN                        (shallow: x is the major axis)
        p = 2*dy - dx
        REPEAT dx times
            record p
            IF p >= 0 THEN y = y + sy, p = p + 2*dy - 2*dx
            ELSE p = p + 2*dy
            x = x + sx, add (x, y) to the pixel list
    ELSE  same with x and y swapped         (steep: p = 2*dx - dy, y is the major axis)
    RETURN the pixel list and the list of p values

DRAW_LINE(canvas, x0, y0, x1, y1, colour, pattern, width)
    pixels = BRESENHAM(x0, y0, x1, y1)      shallow = (dx >= dy)
    offsets = start, start+1, ..., start+width-1   where start = -(width DIV 2)
    FOR k = 0, 1, 2, ... and (x, y) in pixels
        bit = (pattern >> (7 - k MOD 8)) AND 1
        IF bit = 1 THEN FOR each offset
            IF shallow THEN set_pixel(x, y + offset, colour)
            ELSE set_pixel(x + offset, y, colour)

GRAPH_PAPER(canvas)
    ORIGIN = 30, CELL = 22, top = ORIGIN + 20*CELL
    FOR i = 0 TO 20
        pos = ORIGIN + i*CELL
        DRAW_LINE vertical (pos, ORIGIN) to (pos, top) and horizontal (ORIGIN, pos) to (top, pos), grey, pattern 10101010
    DRAW_LINE x axis and y axis from (ORIGIN, ORIGIN), black, pattern 11111111, width 3
```

## 3. Explanation
- **Canvas:** an image stores row 0 at the top, but our y counts upwards from the bottom, so `set_pixel` converts y to row = height - 1 - y (on a 500-pixel-high canvas, y = 0 is row 499). Pixels outside the image are ignored. The flip happens only here, so the other functions work in ordinary y-up coordinates.
- **Bresenham:** the decision parameter p tells which of two candidate pixels is nearer the true line. Multiplying by dx and by 2 removes the division and the fraction 1/2, so only whole numbers are used. If p < 0 the pixel stays on the same row, if p >= 0 it goes up one row, and a tie (p = 0) goes up.
- **Eight octants:** dx and dy are positive distances, sx and sy give the direction, and a steep line swaps the roles of x and y. The function returns the pixel list and draws nothing, so the styles can work on the list.
- **Pattern:** pixel number k uses bit (7 - k mod 8) of the pattern, read from the left. `11110000` gives dashes and `10101010` gives dots.
- **Thickness:** the extra pixels are placed perpendicular to the major axis: above and below for shallow lines, left and right for steep lines.
- **Graph paper:** the canvas is 500 x 500 with a 30-pixel margin and 22-pixel squares (20 x 22 = 440, so the grid ends at 470). 21 lines make 20 squares. The axes are drawn last so they lie on top of the grid.

## 4. Screenshots
![Graph paper produced by demo.py](images/task1_graph_paper.png)

## 5. Test results
Assignment case (5,5) to (17,12): dx = 12, dy = 7, p0 = 2. The 13 pixels match exactly, and the decision parameters are 2, -8, 6, -4, 10, 0, -10, 4, -6, 8, -2, 12.

| Test file | What it checks | Result |
|---|---|---|
| tests/test_task1.py | assignment case (13 pixels, p0, all 12 parameters), 16 directions from one centre, solid, dashed, dotted, dashed assignment line, thick lines, graph paper | 8 tests passed |
| tests/test_bresenham.py | assignment case, eight octants, zero-length, horizontal, vertical and backwards lines | passed |

```
python tests/test_task1.py
Bresenham assignment line passed
All octants passed (16 directions)
Solid line passed
Dashed line passed
Dotted line passed
Dashed assignment line passed
Thick lines passed
Graph paper passed
ALL TASK 1 TESTS PASSED

python tests/test_bresenham.py
dx = 12  dy = 7  p0 = 2
Decision parameters: [2, -8, 6, -4, 10, 0, -10, 4, -6, 8, -2, 12]
Assignment test passed
Eight octants passed
Special cases passed
ALL TESTS PASSED
```
Run: `python tests/test_task1.py`, `python tests/test_bresenham.py`, `python -m task1_lines.demo`.
