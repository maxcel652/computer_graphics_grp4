# Task 1 - Styled lines

## 1. Aim
Draw lines pixel by pixel with integer arithmetic only: Bresenham's algorithm for all eight octants, dashed and dotted lines from a repeating 8-bit pattern, thick lines, and a sheet of graph paper (20 x 20 dotted grid with solid 3-pixel x and y axes).

## 2. Pseudocode
```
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
- **Bresenham:** the decision parameter p tells which of two candidate pixels is nearer the true line. Multiplying by dx and by 2 removes the division and the fraction 1/2, so only whole numbers are used. If p < 0 the pixel stays on the same row, if p >= 0 it goes up one row, and a tie (p = 0) goes up.
- **Eight octants:** dx and dy are positive distances, sx and sy give the direction, and a steep line swaps the roles of x and y. The function only returns the pixel list and draws nothing, so the styles can work on the list.
- **Pattern:** pixel number k uses bit (7 - k mod 8) of the pattern, read from the left. `11110000` gives dashes and `10101010` gives dots.
- **Thickness:** the extra pixels are placed perpendicular to the major axis: above and below for shallow lines, left and right for steep lines.
- **Graph paper:** the canvas is 500 x 500 with a 30-pixel margin and 22-pixel squares (20 x 22 = 440, so the grid ends at 470). 21 lines make 20 squares. The axes are drawn last so they lie on top of the grid. The canvas keeps y pointing up by converting the row as height - 1 - y.

## 4. Screenshots
![Graph paper produced by demo.py](images/task1_graph_paper.png)

![Test output](images/task1_tests.png)

## 5. Test results
Assignment case (5,5) to (17,12): dx = 12, dy = 7, p0 = 2. The 13 pixels match exactly, and the decision parameters are 2, -8, 6, -4, 10, 0, -10, 4, -6, 8, -2, 12.

| Test file | What it checks | Result |
|---|---|---|
| tests/test_bresenham.py | assignment case, all eight octants, zero-length, horizontal, vertical and backwards lines | passed |
| tests/test_task1.py | solid, dashed, dotted, dashed assignment line, thick lines, graph paper | passed |

Run: `python tests/test_bresenham.py`, `python tests/test_task1.py`, `python -m task1_lines.demo`.
