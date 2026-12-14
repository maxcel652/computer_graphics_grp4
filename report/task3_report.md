# Task 3 --- Polygon Filling with Rules and Patterns

## 1. Aim

The aim of this task is to implement fundamental 2D region-filling
algorithms from first principles, using the `Canvas.set_pixel()` and
`Canvas.get_pixel()` operations. The work includes scan-line polygon
filling with the Even-Odd and Non-Zero Winding rules, winding-number
computation, coordinate-based pattern fills, and iterative span-based
seed filling without recursion.

## 2. Algorithm Design and Pseudocode

### 2.1 Scan-Line Polygon Filling (ET and AET)

``` text
FUNCTION scanline_fill_pixels(polygon, rule):
    IF rule is not EVEN_ODD or NON_ZERO: report invalid rule
    IF polygon has fewer than 3 vertices: RETURN empty set

    ET <- empty dictionary
    FOR each closed edge (x_start,y_start) -> (x_end,y_end):
        IF y_start == y_end: CONTINUE
        direction <- +1 if y_end > y_start else -1

        Arrange endpoints as bottom and top:
            (bottom_x,bottom_y), (top_x,top_y)
        inverse_slope <- (top_x - bottom_x) / (top_y - bottom_y)

        first_scanline <- ceil(bottom_y)
        last_scanline  <- ceil(top_y)
        IF first_scanline < last_scanline:
            first_x <- bottom_x + (first_scanline-bottom_y)*inverse_slope
            Add {maximum_y: last_scanline, current_x: first_x,
                 inverse_slope, winding_direction: direction}
            to ET[first_scanline]

    AET <- empty list; filled_pixels <- empty set
    FOR y from min(ET) to max(maximum_y) - 1:
        Add ET[y] edges to AET
        Remove edges where maximum_y <= y
        Sort AET by current_x
        inside <- FALSE; winding_count <- 0

        FOR each edge and its next edge in AET:
            IF rule is EVEN_ODD:
                inside <- NOT inside
            ELSE:
                winding_count <- winding_count + edge.winding_direction
                inside <- (winding_count != 0)

            IF inside:
                Add (x,y) for x in [ceil(edge.current_x),
                                    ceil(next_edge.current_x))

        For each edge in AET:
            edge.current_x <- edge.current_x + edge.inverse_slope

    RETURN filled_pixels
```

### 2.2 Winding Number (Rightward Ray Casting)

``` text
FUNCTION winding_number(polygon, (point_x,point_y)):
    winding_count <- 0
    FOR each closed edge (x_start,y_start) -> (x_end,y_end):
        IF y_start <= point_y < y_end:       // upward crossing
            Calculate intersection_x
            IF intersection_x > point_x: winding_count += 1
        ELSE IF y_end <= point_y < y_start:  // downward crossing
            Calculate intersection_x
            IF intersection_x > point_x: winding_count -= 1
    RETURN winding_count
```

### 2.3 Pattern Filling and Span Seed Filling

``` text
solid(x,y)        := TRUE
checkerboard(x,y) := ((x // 4) + (y // 4)) % 2 == 0
hatching(x,y)     := (x - y) % 8 < 2

fill_polygon(canvas, polygon, colour, rule, pattern):
    FOR each (x,y) in scanline_fill_pixels(polygon, rule):
        IF pattern(x,y):
            canvas.set_pixel(x,y,colour)

span_seed_fill(canvas,x,y,new_colour):
    Convert seed coordinates to integers
    IF seed is outside canvas: RETURN
    target_colour <- canvas.get_pixel(x,y)
    IF target is NONE or target == new_colour: RETURN
    stack <- [(x,y)]
    WHILE stack is not empty:
        Pop a seed; skip if its pixel is not target_colour
        Find left and right limits of its horizontal run
        Fill the complete run with new_colour
        For rows above and below:
            Find each contiguous target-coloured run
            Push one seed for each newly found run
```

## 3. Explanation

**Edge Table (ET) and Active Edge Table (AET):** The Edge Table stores
each non-horizontal polygon edge under the first scanline on which it
becomes active. The Active Edge Table contains the edges intersecting
the current scanline. Edges are sorted by their current x-intersections,
and each intersection is updated incrementally using:

\[ x\_{`\text{new}`{=tex}} = x\_{`\text{current}`{=tex}} +
`\text{inverse\_slope}`{=tex} \]

This avoids recalculating intersections from scratch on every scanline.

**Edge-case handling:** Horizontal edges are skipped because they do not
cross scanlines and would cause division by zero. The half-open vertical
interval (\[y\_{`\min`{=tex}}, y\_{`\max`{=tex}})) prevents a shared
vertex from being counted twice. In the implementation, the stored
`maximum_y` value is the exclusive ending scanline, calculated using
`ceil(top_y)`.

**Even-Odd and Non-Zero Winding rules:** Under the Even-Odd rule, each
edge crossing toggles the inside/outside state. Under the Non-Zero rule,
upward and downward edge crossings adjust a winding count; a point is
inside whenever that count is non-zero.

For the five-pointed star `[(10,0), (16,18), (1,7), (19,7), (4,18)]`,
the centre point `(10,9)` has winding number `+2`. Therefore, it is
outside under Even-Odd filling (two crossings) but inside under Non-Zero
filling (non-zero winding).

**Pattern fills:** Pattern selection is separated from polygon
rasterization. Solid selects every interior pixel; checkerboard selects
alternating 4×4 pixel blocks; and hatching selects diagonal stripes two
pixels wide, repeating every eight pixels. This allows patterns to be
combined with the supported polygon filling rules.

**Iterative span seed fill:** Instead of filling individual pixels
recursively, the algorithm fills an entire horizontal run at a time. It
uses an explicit stack to store seeds for unfilled runs above and below
the current run. This avoids recursion-depth limitations and fills
connected regions efficiently.

## 4. Demonstration Outputs

The demo is run with:

``` bash
python -m task3_filling.demo
```

-   `output/task3_star_evenodd.png` --- Star filled with the Even-Odd
    rule; centre remains empty.
-   `output/task3_star_nonzero.png` --- Star filled with the Non-Zero
    rule; centre is filled.
-   `output/task3_star_checkerboard.png` --- Star with a 4×4
    checkerboard pattern.
-   `output/task3_star_hatching.png` --- Star with diagonal hatching.
-   `output/task3_span_seed_fill.png` --- Concave U-shaped region filled
    while preserving the inner island.

## 5. Testing and Results

The reported test command was:

``` bash
python -m unittest tests/test_task3.py -v
```

**Result: 9 out of 9 unit tests passed.**

The tests covered both filling rules, winding-number calculations in
different star regions, exact rectangle pixels, degenerate polygons and
invalid rules, pattern functions, patterned polygon filling, concave
span filling with an inner island, and span-fill boundary cases.

The demo also confirmed the expected results:

``` text
Star centre (10, 9) winding number: 2 (|w|=2)
(10, 9) in even-odd fill: False
(10, 9) in non-zero fill: True
```

These results agree with the expected behaviour for the tested cases.
