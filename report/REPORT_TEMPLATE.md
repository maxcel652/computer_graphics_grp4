# COME5101 Computer Graphics Project Report

Course: COME5101

Institution: University of Bamenda, National Higher Polytechnic Institute, Department of Computer Engineering

Instructor: Kunde N. Godfrey

Group number: [PLACEHOLDER]

Group members: [PLACEHOLDER]

## Contents

0. Cover page and contents

1. Introduction and toolkit overview

2. Task 1: Styled Lines

3. Task 2: Ellipses

4. Task 3: Polygon Filling

5. Task 4: Transformations and Hierarchy

6. Task 5: Clipping and Viewports

7. Task 6: Chart Plotter

8. Contribution Table

## 0. Cover Page and Contents

This report presents the 2D graphics work completed for COME5101. The project starts from individual pixels and then builds line drawing, curved shapes, polygon filling, geometric transformations, clipping, and a chart plotter. All of the visual results were produced from the same coordinate and drawing rules.

The pages that follow describe what each task was meant to solve, how the problem was handled, the main pseudocode, the tests, and the results obtained. Screenshot spaces have been left where figures should be placed.

## 1. Introduction and Toolkit Overview

We developed a two-dimensional graphics toolkit using Python 3. The toolkit uses a bottom-left coordinate system. The point (0,0) is at the bottom left of the canvas, x increases towards the right, and y increases upwards.

All shapes are finally represented as individual coloured pixels. A shared canvas is responsible for receiving and storing those pixels. In this way, a line, ellipse, filled polygon, clipped shape, marker, or piece of text is all built from the same basic pixel operation.

The work is divided into tasks that depend on one another. The line algorithm is used wherever an outline or an axis is required. Ellipse drawing supplies circles and rotated curves. The filling methods provide complete regions and pattern fills. Matrix operations place and move objects. Clipping keeps graphics inside a required window. The plotter brings these methods together and maps measured values into a pixel chart.

The complete toolkit was tested from the project root. The task demonstrations generate the images used for screenshots, and the full unittest discovery command runs the test classes for all tasks.

## 2. Task 1: Styled Lines

### 2.1 Aim

Task 1 aims to draw straight line segments correctly in any direction. The task also asks for repeating dashed and dotted patterns, line thickness, and graph paper.

A normal line could be drawn by simply joining endpoints. This is not sufficient for a computer display because pixels are discrete. The solution must decide, one step at a time, which nearest pixel should represent the ideal straight segment.

### 2.2 Pseudocode

Pseudocode for Bresenham's line algorithm:

```text
1. Set dx to the absolute horizontal distance.
2. Set dy to the absolute vertical distance.
3. Set sx and sy according to the travel direction.
4. Start with (x0, y0).
5. If dx is greater than or equal to dy:
       Set p to 2 times dy minus dx.
       Repeat dx times:
           If p is greater than or equal to zero:
               Move y by sy.
               Set p to p plus 2 times dy minus 2 times dx.
           Otherwise:
               Set p to p plus 2 times dy.
           Move x by sx.
           Add the new (x, y) pixel.
6. Otherwise:
       Set p to 2 times dx minus dy.
       Repeat dy times:
           If p is greater than or equal to zero:
               Move x by sx.
               Set p to p plus 2 times dx minus 2 times dy.
           Otherwise:
               Set p to p plus 2 times dx.
           Move y by sy.
           Add the new (x, y) pixel.
7. Return all pixels and decision parameters.
```

Pseudocode for patterns and thickness:

```text
1. Obtain the complete Bresenham pixel sequence.
2. Read the pattern bit for sequence position k.
3. Repeat each pattern bit every eight pixels.
4. If the bit is one, draw that pixel.
5. For a thick line, also draw perpendicular offsets.
6. Use horizontal offsets for a shallow line.
7. Use vertical offsets for a steep line.
```

Pseudocode for graph paper:

```text
1. Set the lower-left origin and grid spacing.
2. Draw the vertical grid lines with a dotted pattern.
3. Draw the horizontal grid lines with the same pattern.
4. Draw the x axis and y axis as solid lines.
5. Make both axes three pixels thick.
```

### 2.3 Explanation

Bresenham's method is important because it uses integers instead of floating-point calculations. For a line, the first midpoint decision is p0 = 2dy - dx. The value 2dy is the amount used when the line stays on the present minor coordinate. The value 2dy - 2dx is used when the algorithm must also move along the minor coordinate. These updates keep the decision within a consistent integer error model.

The test line from (5,5) to (17,12) has dx = 12 and dy = 7. Therefore p0 = 2(7) - 12 = 2. The positive and negative values in the remaining sequence decide whether the line moves one pixel horizontally and also rises vertically.

If dx is greater than or equal to dy, x is the major axis. The line advances one x pixel at every step. The signs sx and sy decide whether x moves left or right and whether y moves down or up. If dy is greater than dx, y becomes the major axis and the roles are exchanged. In this way, the same rule handles the eight possible slope directions.

At p = 0 the tie is treated as a move along the minor coordinate. This follows the project test rule p >= 0. The result for the assignment line is:

```text
dx = 12
dy = 7
p0 = 2

(5,5), (6,6), (7,6), (8,7), (9,7),
(10,8), (11,9), (12,9), (13,10),
(14,10), (15,11), (16,11), (17,12)

Decision parameters:
[2, -8, 6, -4, 10, 0, -10, 4, -6, 8, -2, 12]
```

The pattern is formed from an eight-bit number. The pattern position k decides whether a line pixel is drawn. For example, 11110000 draws four pixels and leaves four pixels empty. A pattern of 10101010 produces dots. Because k is reduced modulo eight, the pattern repeats along the whole line.

Thickness is applied by drawing extra offsets beside the main line. Shallow lines are thickened in y, while steep lines are thickened in x. A width of three therefore produces three rows or three columns around the central raster.

The graph-paper scene places a 20 by 20 dotted grid inside a fixed origin and spacing. Solid x and y axes are drawn across the grid. The grid and axes are all based on the same line algorithm, so the visual result is consistent with the rest of the project.

### 2.4 Test Results

| Test | Expected result | Obtained result | Status |
|:---|:---|:---|:---:|
| Assignment line | dx 12, dy 7, p0 2, and 13 listed pixels | Exact printed pixels and parameters | Pass |
| Sixteen directions | All lines reach their endpoints without gaps | All octant and axis directions passed | Pass |
| Solid line | All ten pixels of a 10-pixel horizontal line | All ten pixels recorded | Pass |
| Dashed line | Pixels 0 to 3 and 8 to 11 only | Exact dashed positions obtained | Pass |
| Dotted line | Pixels 0, 2, 4, and 6 | Exact dotted positions obtained | Pass |
| Thick line | Three-pixel width in the perpendicular direction | 33 pixels with -1, 0, and 1 offsets | Pass |
| Graph paper | Dotted grid with a three-pixel origin axes | Grid, gaps, axes, and maximum extent passed | Pass |

Actual printed demo output:

```text
dx = 12  dy = 7  p0 = 2
Plotted pixels: [(5, 5), (6, 6), (7, 6), (8, 7), (9, 7), (10, 8), (11, 9), (12, 9), (13, 10), (14, 10), (15, 11), (16, 11), (17, 12)]
Decision parameters: [2, -8, 6, -4, 10, 0, -10, 4, -6, 8, -2, 12]
```

### 2.5 Screenshots

> [FIGURE 2.1 - PLACEHOLDER] Caption: Graph paper with dotted grid lines and thick x and y axes.
> Capture: Task 1 graph-paper demo.
> Size: full width.



### 2.6 Notes

The reported pixels include both endpoints. The decision parameter list contains twelve values because it is recorded before the twelve movement steps.

The pattern system counts the most-significant bit first. Thickness is always perpendicular to the major axis.

The Task 2 output canvases also have a black outer border, so the complete 500 by 500 image boundary is visible.

## 3. Task 2: Ellipses

### 3.1 Aim

Task 2 aims to draw ellipses and circles as sequences of pixel positions. The task also demonstrates that midpoint decisions can be divided into two regions and that symmetry can reduce the number of decisions.

The ellipse also appears in the atom demonstration. It is transformed and joined with line segments so the rotated curve has no visible gaps.

### 3.2 Pseudocode

Pseudocode for midpoint ellipse drawing:

```text
1. Set rx2 to rx squared and ry2 to ry squared.
2. Set the first region decision parameter.
3. Start at (0, ry).
4. While 2 times ry2 times x is less than 2 times rx2 times y:
       Move x to the right.
       Update the x-side decision value.
       If p1 is less than zero:
           Keep y at the present row.
       Otherwise:
           Move y down one row.
       Save (x, y).
5. Calculate the second-region decision parameter.
6. While y is greater than zero:
       Move y down one row.
       Update the y-side decision value.
       If p2 is greater than zero:
           Keep x unchanged.
       Otherwise:
           Move x to the right.
       Save (x, y).
7. Reflect the first-quadrant points through four-way symmetry.
8. Translate all points to the ellipse centre.
9. Remove duplicate points.
```

Pseudocode for drawing and filling a circle:

```text
1. Obtain the ellipse points.
2. If no rotation is requested:
       Set each perimeter pixel.
3. Otherwise:
       Move to the origin, rotate, and move back.
       Round the transformed points to integer pixels.
       Join neighbouring points with line drawing.
4. For a filled circle:
       Visit each y offset from -r to r.
       Calculate run = square root of r squared minus y squared.
       Draw every x from xc - run to xc + run.
```

### 3.3 Explanation

An ellipse has two main regions because its slope changes from one side of the centre to the other. Region 1 starts near the top. The condition

```text
2 times ry² times x is greater than or equal to 2 times rx² times y
```

marks the point at which region 2 begins. In region 1, the x movement is the main direction and y is used only when the midpoint decision requires it. Region 2 moves downward and uses x only when needed.

The first region begins with p1 = -332 for an ellipse with rx = 8 and ry = 6. Its decision value is stored at a scaled value of four in the actual decision calculations. The returned initial value is -332. The region produces:

```text
(1,6), (2,6), (3,6), (4,5),
(5,5), (6,4), (7,3)
```

Region 2 begins with p2 = -92 and produces:

```text
(8,2), (8,1), (8,0)
```

The step-by-step decision values obtained from the calculation are:

| Region | Step | p before | Point after step | p after |
|:---|---:|---:|:---|---:|
| 1 | 1 | -1328 | (1,6) | -896 |
| 1 | 2 | -896 | (2,6) | -176 |
| 1 | 3 | -176 | (3,6) | 832 |
| 1 | 4 | 832 | (4,5) | -432 |
| 1 | 5 | -432 | (5,5) | 1152 |
| 1 | 6 | 1152 | (6,4) | 976 |
| 1 | 7 | 976 | (7,3) | 1600 |
| 2 | 1 | -92 | (8,2) | 1444 |
| 2 | 2 | 1444 | (8,1) | 1188 |
| 2 | 3 | 1188 | (8,0) | 1444 |

After the first-quadrant points are known, four-way symmetry gives the remaining arcs. The points (x,y), (-x,y), (-x,-y), and (x,-y) represent the same shape around the centre. This is why the midpoint decisions do not need to be repeated in every quadrant.

When rx equals ry, the ellipse becomes a circle. The midpoint ellipse method produces points at equal distances in the four directions. A separate circle fill scans rows and computes the horizontal in-circle run for each y position.

For rotated ellipses, every point is moved to the origin, rotated, and moved back to the required centre. The line between neighbouring rotated points is drawn with Bresenham's method. This is important because simply setting isolated rotated points may leave tiny gaps.

### 3.4 Test Results

| Test | Expected result | Obtained result | Status |
|:---|:---|:---|:---:|
| Midpoint ellipse 8 by 6 | p1 -332 and the listed region points | Exact p1 and both point lists obtained | Pass |
| Symmetry and circle | Four-way points and four cardinal circle points | Symmetric and circle points found | Pass |
| Filled circle radius 2 | Exact 13-pixel horizontal-run set | Exact expected set obtained | Pass |
| Rotated ellipse | Neighbouring rotated points joined without gaps | Every generated segment was present | Pass |

Actual verbose ellipse result:

```text
Initial region-1 decision parameter: -332
Region 1 points: [(1,6),(2,6),(3,6),(4,5),(5,5),(6,4),(7,3)]
Region 2 points: [(8,2),(8,1),(8,0)]
```

### 3.5 Screenshots

> [FIGURE 3.1 - PLACEHOLDER] Caption: Atom illustration with three rotated ellipses and a filled circular nucleus.
> Capture: Task 2 atom demo.
> Size: full width.



### 3.6 Notes

The ellipse uses one scaled decision value in Region 1 and another scaled value in Region 2. Rotated ellipses use the task's matrix and line methods, while unrotated ellipses set the midpoint pixels directly.

The ellipse, circle, and atom outputs include a black outer border drawn through the same line method.

## 4. Task 3: Polygon Filling

### 4.1 Aim

Task 3 aims to fill closed polygons and enclosed regions. It also requires even-odd and non-zero winding rules. A polygon cannot be displayed correctly by merely drawing its outline; the pixels inside the outline must be determined.

The task also studies patterns and a separate seed-fill process. These methods allow the same shape to be drawn as solid, checkerboard, or diagonal hatching.

### 4.2 Pseudocode

Pseudocode for scan-line polygon filling:

```text
1. Validate the fill rule.
2. Build an edge table from all polygon edges.
3. Skip horizontal edges.
4. Store the lower y, upper y, current x, inverse slope, and direction.
5. For each integer scan line:
       Add edges that begin on this line.
       Remove edges that have passed their upper y.
       Sort active edges by x.
       Set winding to zero and inside to false.
       For each pair of active edges:
           For even-odd:
               Toggle inside at each crossing.
           For non-zero:
               Add the edge direction and fill if winding is non-zero.
           Fill the integer span between the two crossings.
       Move every active edge forward by inverse slope.
6. Return all filled pixels.
```

Pseudocode for the winding number:

```text
1. Set winding to zero.
2. For every polygon edge:
       If the edge crosses upward:
           Add 1 when the intersection is to the right.
       If the edge crosses downward:
           Subtract 1 when the intersection is to the right.
3. Return winding.
```

Pseudocode for span seed fill:

```text
1. Check that the seed is inside the canvas.
2. Record the existing colour.
3. Push the seed onto a stack.
4. While the stack is not empty:
       Pop a seed.
       Find the left and right ends of its matching run.
       Fill all pixels in that run.
       Inspect the row above and the row below.
       Push one new seed for each matching run.
5. Stop when the stack is empty.
```

### 4.3 Explanation

A scan-line fill builds an edge table and an active edge table. The edge table records an edge under its starting scan line. The active edge table contains edges that cross the current line. The active intersections are sorted, and then the area between pairs is filled.

The even-odd rule toggles on and off whenever a boundary is crossed. The non-zero rule adds or subtracts edge directions according to their winding. It stays filled while the accumulated winding is not zero.

The difference appears in the five-pointed star:

```text
(10,0), (16,18), (1,7), (19,7), (4,18)
```

At (10,9), the winding number is 2. Even-odd considers the two crossings to mean that the point is outside, so it is not filled. Non-zero keeps a point whenever the absolute winding is not zero, so (10,9) is filled.

The pattern functions operate from the final pixel coordinates. Checkerboard uses blocks based on x and y, while hatching uses the value (x-y) modulo eight. Hatching is true for two pixels of every eight-position diagonal stripe.

For seed fill, a stack replaces recursion. The algorithm finds the whole horizontal run containing the seed, fills it, and puts matching runs above and below on the stack. The method can fill concave regions and can stop around an island.

### 4.4 Test Results

| Test | Expected result | Obtained result | Status |
|:---|:---|:---|:---:|
| Star centre (10,9) | Winding 2, even-odd false, non-zero true | All three values obtained | Pass |
| Winding regions | Outside 0, tip 1, central area 2 | Correct absolute winding values | Pass |
| Rectangle | Exact interior pixels for both rules | Exact pixel set obtained | Pass |
| Degenerate polygon | Empty set and invalid rule handled | Empty result and ValueError passed | Pass |
| Patterns | Checkerboard and hatching conditions | All coordinate checks passed | Pass |
| Span seed fill | Concave area filled while island remains empty | Boundary, concavity, and island checks passed | Pass |

Actual star demo output:

```text
Star centre (10, 9) winding number: 2 (|w|=2)
(10, 9) in even-odd fill: False
(10, 9) in non-zero fill: True
```

### 4.5 Screenshots

> [FIGURE 4.1 - PLACEHOLDER] Caption: Five-pointed star using even-odd and non-zero fill.
> Capture: Task 3 star demo.
> Size: two side by side.



### 4.6 Notes

Floating-point intersections are used only to find the exact edge crossing. The result is reduced to integer scan-line spans before pixels are recorded.

Horizontal edges are ignored in scan-line filling because they do not cross a scan line. Seed fill has no recursive calls.

Every Task 3 demonstration image has a black outer border so the canvas limit can be seen around the filled shape.

## 5. Task 4: Transformations and Hierarchy

### 5.1 Aim

Task 4 aims to represent two-dimensional transformations mathematically and to combine them. The task includes translation, rotation, scaling, shear, reflection, inverse operations, and an ordered scene hierarchy.

The same matrices are used in later tasks to rotate ellipses and transform values into pixel positions.

### 5.2 Pseudocode

Pseudocode for transformation and composition:

```text
1. Represent (x,y) as the column [x,y,1].
2. Create the required 3 by 3 matrix.
3. Multiply A and B to obtain A times B.
4. Compose A, B, C as A times B times C.
5. Apply C first, then B, then A.
6. Apply M to a point by M times [x,y,1].
7. For a composite inverse:
       Invert each matrix.
       Apply the inverses in reverse order.
```

Pseudocode for reflection in y = mx + c:

```text
1. Set theta to arctangent(m).
2. Translate down by c.
3. Rotate by -theta.
4. Reflect across the x axis.
5. Rotate by theta.
6. Translate up by c.
7. Combine the five matrices.
```

Pseudocode for the solar hierarchy:

```text
1. Set the sun frame at the centre of the canvas.
2. Build the planet frame from the sun frame.
3. Add planet rotation and planet distance.
4. Build the moon frame from the planet frame.
5. Add moon rotation and moon distance.
6. Transform a unit circle with each frame.
7. Scale the unit circle to the required body radius.
8. Draw 36 frames using evenly spaced time values.
```

### 5.3 Explanation

Homogeneous coordinates use a third value of 1. They allow translation to be represented in the same 3 by 3 matrix system as rotation, scaling, and shear.

Translation moves a point by tx and ty. Rotation turns it about the origin. Scaling changes the distance from the origin. Shear moves x according to y or y according to x.

Matrix composition follows a right-to-left application order. In compose(A,B,C), C is applied to the point first, B second, and A last. This order is important when the matrices perform operations such as rotation and translation.

The inverse of a single composite reverses the order of the individual operations. If the composite is A times B times C, its inverse is C inverse times B inverse times A inverse.

For reflection in y = x + 1, the sequence translates, rotates to place the line on the x axis, reflects, rotates back, and translates again. The result is:

```text
[[0,1,-1],
 [1,0,1],
 [0,0,1]]
```

The point (4,1) becomes (0,5). Applying the composite again gives (4,1).

In the solar system, the sun is the root frame. The planet frame is based on the sun frame and then rotated and moved to its orbit position. The moon frame is based on the planet frame and is then moved around the planet. This means that the moon naturally follows the planet when the planet moves.

Thirty-six animation frames were made. The moon moves four times around the planet during one planet orbit.

### 5.4 Test Results

| Test | Expected result | Obtained result | Status |
|:---|:---|:---|:---:|
| Reflection in y=x+1 | Matrix values and (4,1) to (0,5) to (4,1) | Exact matrix and reverse result | Pass |
| Basic matrices | Translation, rotation, scaling, shear | All results within tolerance | Pass |
| Composition order | Translation after scaling gives (7,0) from (1,0) | Exact expected result | Pass |
| Inverse composite | Composite multiplied by inverse is identity | Identity matrix matched | Pass |
| Solar animation | 36 frames and hierarchy | 36 PNG frames and an animated GIF | Pass |

Actual reflection output:

```text
Composite T(0,c).R(theta).Ref_x.R(-theta).T(0,-c):
  [  0.0000,   1.0000,  -1.0000 ]
  [  1.0000,   0.0000,   1.0000 ]
  [  0.0000,   0.0000,   1.0000 ]
(4,1) -> (0.0000,5.0000)
(0,5) -> (4.0000,1.0000)
Saved 36 frames and the solar-system animation.
```

### 5.5 Screenshots

> [FIGURE 5.1 - PLACEHOLDER] Caption: One frame from the solar-system hierarchy, and the complete animation.
> Capture: Task 4 solar-system demo.
> Size: full width.



### 5.6 Notes

Matrix operations assume that the 3 by 3 homogeneous form is used consistently. Reflection supports a line with a defined slope and intercept. If a matrix has zero determinant, it cannot be inverted.

Each solar-system frame includes a black border around the 400 by 400 canvas.

## 6. Task 5: Clipping and Viewports

### 6.1 Aim

Task 5 aims to remove or cut every line, polygon, and marker that lies outside a rectangular window. It also aims to map the contents of a window into a viewport.

The task includes an overview, a zoomed view, and an interactive movement of the zoom window.

### 6.2 Pseudocode

Pseudocode for region codes:

```text
1. Set TOP, BOTTOM, RIGHT, and LEFT bits.
2. Set the code to zero.
3. Add TOP if y is above ymax.
4. Add BOTTOM if y is below ymin.
5. Add RIGHT if x is above xmax.
6. Add LEFT if x is below xmin.
7. Return the four-character code.
```

Pseudocode for Cohen-Sutherland line clipping:

```text
1. Calculate both endpoint region codes.
2. If both codes are 0000:
       Accept the line.
3. If both codes have a common set bit:
       Reject the line.
4. Choose an outside endpoint.
5. Find the intersection with one of the four window edges.
6. Replace the outside endpoint with the intersection.
7. Repeat from step 1.
```

Pseudocode for Sutherland-Hodgman polygon clipping:

```text
1. Start with the complete polygon.
2. Clip against the left edge.
3. Clip against the right edge.
4. Clip against the bottom edge.
5. Clip against the top edge.
6. For every pair of previous and current points:
       Keep both when both are inside.
       Add the intersection when a point leaves.
       Add the intersection and current point when a point enters.
7. Remove duplicate neighbours.
8. Return the final polygon.
```

Pseudocode for viewport mapping:

```text
1. sx = viewport width divided by window width.
2. sy = viewport height divided by window height.
3. Translate the window minimum to the origin.
4. Scale the points by sx and sy.
5. Translate to the viewport minimum.
6. Return the resulting matrix.
```

### 6.3 Explanation

Region codes use the order TOP, BOTTOM, RIGHT, LEFT. A left point gives 0001, a top-right point gives 1010, and a point below and to the left gives 0101. A point inside or on an edge gives 0000.

Cohen-Sutherland can accept or reject a line quickly. If both endpoints are inside, the line is accepted. If both endpoints are outside the same side, the logical AND of their codes is non-zero and the line is rejected. Otherwise, an outside endpoint is moved to the first edge crossed and the process repeats.

Sutherland-Hodgman works one edge at a time. The result after each pass becomes the input to the next pass. This makes the final polygon respect all four boundaries.

Viewport mapping changes world coordinates into pixel coordinates. The same matrix is applied to lines and polygon vertices. Markers are treated as points and are checked before they are drawn.

For the sample window 10 <= x <= 30 and 10 <= y <= 25:

```text
(5,15)  -> 0001
(35,30) -> 1010
(0,0)   -> 0101
(8,30)  -> 1001
```

The line from (5,15) to (35,30) is clipped to:

```text
(10,17.5) to (25,25)
```

The line from (0,0) to (8,30) is rejected. The triangle from (15,5), (35,20), and (20,30) becomes the hexagon:

```text
(19,25), (16,10), (21.67,10),
(30,16.25), (30,23.33), (27.5,25)
```

The demonstration contains one whole-scene overview and one zoomed view. The overview includes the current zoom box. The zoomed view clips and magnifies the scene inside that box. In interactive mode, the arrow keys move the zoom window. The window is clamped so it cannot move outside the scene.

### 6.4 Test Results

| Test | Expected result | Obtained result | Status |
|:---|:---|:---|:---:|
| Region codes | 0001, 1010, 0101, and 1001 | Exact codes printed | Pass |
| Accepted line | (10,17.5) to (25,25) | Exact floating-point endpoints | Pass |
| Rejected line | None | None returned | Pass |
| Polygon | The required six-vertex hexagon | The six vertices matched regardless of order | Pass |

Actual verbose output:

```text
Region code examples:
  (5, 15): 0001
  (35, 30): 1010
  (0, 0): 0101
  (8, 30): 1001

Accepted line clipping:
Iteration 1: start code=0001, end code=1010
  Clip start against LEFT: new point=(10,17.5)
Iteration 2: start code=0000, end code=1010
  Clip end against TOP: new point=(25.0,25)
Iteration 3: start code=0000, end code=0000
  Result: ((10.0,17.5),(25.0,25.0))

Rejected line clipping:
Iteration 1: start code=0101, end code=1001
  Result: None

Polygon clipping:
After left pass: [(15,5),(35,20),(20,30)]
After right pass: [(15,5),(30,16.25),(30,23.333333333333332),(20,30)]
After bottom pass: [(16.0,10),(21.666666666666668,10),(30,16.25),(30,23.333333333333332),(20,30)]
After top pass: [(19.0,25),(16.0,10),(21.666666666666668,10),(30,16.25),(30,23.333333333333332),(27.5,25)]
```

### 6.5 Screenshots

> [FIGURE 6.1 - PLACEHOLDER] Caption: Overview and zoomed viewport shown side by side.
> Capture: Task 5 two-viewport demo.
> Size: full width.



### 6.6 Notes

Points on a window boundary are considered inside. The clipping window and both viewports use the bottom-left coordinate convention.

Tkinter is only used for displaying the completed canvas and reading arrow keys. Drawing continues to use the shared pixel canvas.

The clipping images have both viewport borders and an outer black border showing the complete canvas boundary.

## 7. Task 6: Chart Plotter

### 7.1 Aim

Task 6 aims to produce a complete chart from a CSV file. The chart is a combination of bars, axes, grid lines, tick labels, category labels, a dashed line, point markers, a title, and a legend.

The values must be scaled so that zero and positive data values appear at the correct vertical position. Every shape must remain inside the plotting area.

### 7.2 Pseudocode

Pseudocode for loading data:

```text
1. Open the CSV file.
2. Read the header and data rows.
3. Skip blank rows.
4. For each row:
       Read a label and a number.
       Reject invalid or non-finite numbers.
5. Return the label and value arrays.
```

Pseudocode for drawing the chart:

```text
1. Select a readable y-axis maximum and tick step.
2. Reserve margins for labels.
3. Build the data window and plot rectangle.
4. Create the window-to-viewport matrix.
5. Draw grid lines.
6. Clip each bar, then map and pattern-fill it.
7. Clip each line segment.
8. Map and draw the dashed line.
9. Check and clip every marker.
10. Draw axes, labels, title, and legend.
11. Save the finished chart.
```

Pseudocode for text:

```text
1. Read the required character.
2. Look up its 5 by 7 bitmap.
3. For every bitmap row and column:
       If the bit is one:
           Set one or more pixels according to scale.
4. Move to the next character position.
```

### 7.3 Explanation

The input file supplies a label and a value for each row. Blank rows are skipped. Missing files, files with no two-column header, malformed labels, invalid numbers, and non-finite values produce clear errors.

The data window has x coordinates from 0 to the number of rows and y coordinates from 0 to a readable maximum. A maximum value of 380 was represented by a y maximum of 400 with 100-unit tick steps.

The plotter first maps data coordinates to pixel coordinates. The mapping is also used for bars, line points, and markers. This keeps all series in the same scale.

The complete chart canvas is enclosed by a black boundary drawn with the same line method used by the rest of the toolkit. This boundary makes the 900 by 600 image extent clear when the result is inspected.

Each bar is treated as a polygon. It is clipped against the data window before it is mapped. A bar of zero height produces no filled pixel. For normal bars, checkerboard and hatching patterns are alternated.

The line is split into neighbouring point pairs. Each pair is clipped before drawing. A repeating 11110000 pattern gives a dashed line. For every data row, the mapped point is checked and a small circle marker is drawn.

The text is not drawn with a graphics-library text routine. A 5 by 7 bitmap font stores letters, digits, punctuation, and space. Each set bitmap bit becomes a pixel drawn through the common canvas.

The checked-in rainfall values are illustrative. They are Jan to Dec values:

```text
10,25,80,150,210,260,330,380,330,240,60,10
```

The real rainfall source and citation have not yet been identified.

The chart is saved as a 900 by 600 image. The plotter also has a clipping-test mode that deliberately adds a value greater than the y maximum. The extra bar is clipped at the top of the plot.

### 7.4 Test Results

| Test | Expected result | Obtained result | Status |
|:---|:---|:---|:---:|
| Twelve rainfall rows | y maximum above 380 and chart output | y maximum 400, tick step 100, plot window (0,0,12,400) | Pass |
| Out-of-range debug bar | Attempted value cut at plot boundary | Value 600 attempted and clipped at y 400 | Pass |
| Pixel bounds | No bar or line pixel outside the plot rectangle | All fake-canvas checks passed | Pass |
| Bar scaling | The largest value gives the tallest bar | High bar was taller than low and middle bars | Pass |
| Marker count | One marker for every row | Three markers for three test rows | Pass |
| Zero value | Marker on y=0 and no filled bar | Marker remained on the axis, no bar pixels added | Pass |
| Bitmap font | Required characters draw through pixels | Required digits, letters, punctuation, and width passed | Pass |
| CSV errors | Missing and empty files give clear errors | Required ValueError messages obtained | Pass |

Actual normal and clipping output:

```text
```

```text
Test clip: attempted value 600.0
Clipped polygon: [(11.65,400),(11.65,0),(12,0.0),(12.0,400)]
```

### 7.5 Screenshots

> [FIGURE 7.1 - PLACEHOLDER] Caption: Completed monthly rainfall chart with bars, dashed line, markers, axes, labels, title, and legend.
> Capture: Task 6 chart plotter.
> Size: full width.



### 7.6 Notes

The plotter is general for label and value CSV rows. It is not limited to twelve months. The category labels may skip some positions when their text would overlap.

The y title is set for values in millimetres. It may need to be changed if another unit or data source is used.

The final chart has a black outer border around the complete 900 by 600 canvas.

## 8. Contribution Table

| No | Name | Matricule | Role/Task | Contribution Summary | Signature |
|---:|:---|:---|:---|:---|:---|
| 1 | [PLACEHOLDER] | [PLACEHOLDER] | Coordinator | [PLACEHOLDER] | [PLACEHOLDER] |
| 2 | [PLACEHOLDER] | [PLACEHOLDER] | Task 1 | [PLACEHOLDER] | [PLACEHOLDER] |
| 3 | [PLACEHOLDER] | [PLACEHOLDER] | Task 1 | [PLACEHOLDER] | [PLACEHOLDER] |
| 4 | [PLACEHOLDER] | [PLACEHOLDER] | Task 2 | [PLACEHOLDER] | [PLACEHOLDER] |
| 5 | [PLACEHOLDER] | [PLACEHOLDER] | Task 3 | [PLACEHOLDER] | [PLACEHOLDER] |
| 6 | [PLACEHOLDER] | [PLACEHOLDER] | Task 3 | [PLACEHOLDER] | [PLACEHOLDER] |
| 7 | [PLACEHOLDER] | [PLACEHOLDER] | Task 4 | [PLACEHOLDER] | [PLACEHOLDER] |
| 8 | [PLACEHOLDER] | [PLACEHOLDER] | Task 4 | [PLACEHOLDER] | [PLACEHOLDER] |
| 9 | [PLACEHOLDER] | [PLACEHOLDER] | Task 5 | [PLACEHOLDER] | [PLACEHOLDER] |
| 10 | [PLACEHOLDER] | [PLACEHOLDER] | Task 5 | [PLACEHOLDER] | [PLACEHOLDER] |

Signed by all members

## Page Estimate

| Section | Estimated pages |
|:---|---:|
| Cover page and contents | 1.0 |
| Introduction and toolkit overview | 1.0 |
| Task 1 | 1.5 |
| Task 2 | 1.5 |
| Task 3 | 2.0 |
| Task 4 | 2.0 |
| Task 5 | 2.0 |
| Task 6 | 2.0 |
| Contribution table | 1.0 |
| Estimated total | 14.0 |

## Figure Checklist

| Figure | Screenshot | Section |
|:---|:---|:---:|
| Figure 2.1 | Graph paper output | 2 |
| Figure 3.1 | Atom illustration | 3 |
| Figure 4.1 | Even-odd and non-zero star results | 4 |
| Figure 5.1 | Solar-system animation frame | 5 |
| Figure 6.1 | Overview and zoomed view | 6 |
| Figure 7.1 | Completed chart | 7 |
