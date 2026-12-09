# Task 3 — Polygon Filling with Rules and Patterns (2 Pages Max)

## 1. Aim
Implement fundamental 2D region-filling algorithms from first principles using only `Canvas.set_pixel` and `Canvas.get_pixel`:
1. Scan-line polygon filling using an Edge Table (ET) and Active Edge Table (AET) supporting both the **even–odd** and **non-zero winding** fill rules.
2. Ray-casting **winding number** computation.
3. Coordinate-based **pattern fills** (`solid`, `checkerboard`, and diagonal `hatching`).
4. Iterative **span-based seed fill** (non-recursive) for enclosed arbitrary regions.

---

## 2. Pseudocode

### 2.1 Scan-Line Polygon Fill (ET + AET, Even–Odd & Non-Zero)
```text
FUNCTION scanline_fill_pixels(polygon, rule):
    ET <- empty dictionary mapping y_start -> list of edge records
    FOR each closed edge (x0, y0) -> (x1, y1) in polygon:
        IF y0 == y1: CONTINUE                      // skip horizontal edges
        dir <- +1 if y1 > y0 else -1
        (xb, yb), (xt, yt) <- endpoints ordered so yb < yt
        inv_slope <- (xt - xb) / (yt - yb)
        y_start <- ceil(yb); y_end <- ceil(yt)    // half-open [yb, yt)
        IF y_start < y_end:
            x_start <- xb + (y_start - yb) * inv_slope
            append {y_max: y_end, x: x_start, inv_slope: inv_slope, dir: dir} to ET[y_start]

    AET <- []; filled <- empty set
    FOR y FROM min_y(ET) TO max_y(ET) - 1:
        append ET[y] to AET
        remove edges from AET where edge.y_max <= y
        sort AET by edge.x ascending
        inside <- FALSE; winding <- 0
        FOR i FROM 0 TO len(AET) - 2:
            IF rule == "evenodd":
                inside <- NOT inside
                active <- inside
            ELSE:
                winding <- winding + AET[i].dir
                active <- (winding != 0)
            IF active:
                FOR x FROM ceil(AET[i].x) TO ceil(AET[i+1].x) - 1:
                    add (x, y) to filled
        FOR each edge in AET:
            edge.x <- edge.x + edge.inv_slope
    RETURN filled
```

### 2.2 Winding Number (Rightward Ray Cast)
```text
FUNCTION winding_number(polygon, (px, py)):
    winding <- 0
    FOR each closed edge (x0, y0) -> (x1, y1) in polygon:
        IF y0 <= py < y1:                         // upward crossing
            x_int <- x0 + (py - y0) * (x1 - x0) / (y1 - y0)
            IF x_int > px: winding <- winding + 1
        ELSE IF y1 <= py < y0:                    // downward crossing
            x_int <- x0 + (py - y0) * (x1 - x0) / (y1 - y0)
            IF x_int > px: winding <- winding - 1
    RETURN winding
```

### 2.3 Pattern Predicates & Polygon Fill
```text
solid(x, y)        := TRUE
checkerboard(x, y) := ((x // 4) + (y // 4)) mod 2 == 0
hatching(x, y)     := (x - y) mod 8 < 2

FUNCTION fill_polygon(canvas, polygon, colour, rule, pattern):
    FOR (x, y) IN scanline_fill_pixels(polygon, rule):
        IF pattern(x, y): canvas.set_pixel(x, y, colour)
```

### 2.4 Iterative Span Seed Fill (No Recursion)
```text
FUNCTION span_seed_fill(canvas, x, y, new_colour):
    target <- canvas.get_pixel(x, y)
    IF target is NONE OR target == new_colour: RETURN
    stack <- [(x, y)]
    WHILE stack not empty:
        (sx, sy) <- pop(stack)
        IF canvas.get_pixel(sx, sy) != target: CONTINUE
        lx <- sx; WHILE lx > 0 AND canvas.get_pixel(lx - 1, sy) == target: lx <- lx - 1
        rx <- sx; WHILE rx + 1 < width AND canvas.get_pixel(rx + 1, sy) == target: rx <- rx + 1
        FOR px FROM lx TO rx: canvas.set_pixel(px, sy, new_colour)
        FOR ny IN (sy + 1, sy - 1):
            IF 0 <= ny < height:
                in_run <- FALSE
                FOR px FROM lx TO rx:
                    IF canvas.get_pixel(px, ny) == target AND NOT in_run:
                        push (px, ny) to stack; in_run <- TRUE
                    ELSE IF canvas.get_pixel(px, ny) != target:
                        in_run <- FALSE
```

---

## 3. Explanation
* **Edge Table (ET) & Active Edge Table (AET):** Instead of intersecting every polygon edge against every scan-line, edges are bucketed by their lowest scan-line `y_start`. On scan-line `y`, only active edges are maintained in `AET` and updated incrementally via $x \leftarrow x + \Delta x / \Delta y$.
* **Edge-case handling:** Horizontal edges ($y_0 = y_1$) are skipped because they do not cross scan-lines and would cause division by zero. Half-open vertical intervals $[y_{\min}, y_{\max})$ prevent shared vertices from being counted twice at corners.
* **Even–odd vs. non-zero winding:** For the five-pointed star `[(10,0), (16,18), (1,7), (19,7), (4,18)]`, a rightward ray from `(10, 9)` crosses two upward edges (`(10,0)->(16,18)` at $x=13.0$ and `(19,7)->(4,18)` at $x \approx 16.27$), yielding winding number `+2`. Even–odd parity treats 2 crossings as outside (hollow central pentagon), whereas non-zero winding treats $2 \ne 0$ as inside (solid central pentagon).
* **Pattern fills:** Separating rasterization (`scanline_fill_pixels`) from shading (`pattern(x, y)`) lets any fill rule combine cleanly with solid, 4×4 checkerboard, or 45° diagonal hatching patterns.
* **Iterative span seed fill:** A naive recursive 4-connected flood fill overflows Python's recursion limit on standard canvases. Span seed fill uses an explicit stack, paints entire horizontal spans `[lx, rx]` in one pass, and pushes only one seed per contiguous target-coloured run on rows `sy + 1` and `sy - 1`.

---

## 4. Screenshots
Generated via `python -m task3_filling.demo`:
* `output/task3_star_evenodd.png` — Even–odd rule on scaled star (central pentagon empty).
* `output/task3_star_nonzero.png` — Non-zero rule on scaled star (central pentagon filled).
* `output/task3_star_checkerboard.png` — Non-zero star with 4×4 `checkerboard` pattern.
* `output/task3_star_hatching.png` — Non-zero star with diagonal `hatching` pattern.
* `output/task3_span_seed_fill.png` — Concave U-shaped polygon with an untouched inner island filled via iterative `span_seed_fill`.

---

## 5. Test Results
Command run: `python -m unittest tests/test_task3.py -v`

* **9/9 unit tests passed** (`Ran 9 tests in 0.023s — OK`):
  * `test_rules`: `(10, 9)` excluded under `EVEN_ODD` and included under `NON_ZERO`.
  * `test_winding`: `abs(winding_number(STAR, (10, 9))) == 2`.
  * `test_winding_regions`: exterior `0`, star tip `1`, star centre `2`.
  * `test_rectangle_exact_pixels`, `test_degenerate_and_invalid_rule`, `test_patterns`, `test_fill_polygon_with_patterns`, `test_span_seed_fill_concave_with_island`, `test_span_seed_fill_edge_cases` — all `ok`.
* Demo verification output:
  * `Star centre (10, 9) winding number: 2 (|w|=2)`
  * `(10, 9) in even-odd fill: False`
  * `(10, 9) in non-zero fill: True`
