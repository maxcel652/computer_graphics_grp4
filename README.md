COME5101 Group 5 - Computer Graphics
====================================

This is our computer graphics coursework, split into six tasks. It starts
with drawing pixels and lines, then builds up to ellipses, polygon fills,
2D transforms, clipping/viewports, and a chart renderer. The tasks share a
small Canvas implementation in common\.

The canvas treats (0, 0) as the bottom-left corner, with y increasing
upwards. Pillow flips that coordinate system when it saves an image.

Setup

Install the one external dependency from the project folder:

python -m pip install -r requirements.txt

Run the commands below from the repository root. Use python -m with the
dotted module name; running a demo by its file path can stop Python finding
the sibling common package.

Running the tasks
-----------------

1. Lines

python -m task1_lines.demo

Prints a Bresenham line example and saves the graph-paper image to
output\task1_graph_paper.png. The line routines are in
task1_lines\lines.py.

2. Ellipses

python -m task2_ellipses.demo

Saves three pictures to output\: an atom with rotated orbits, a circle,
and an ellipse (task2_atom.png, task2_circle.png, and task2_ellipse.png).
The drawing code is in task2_ellipses\ellipse.py.

3. Polygon filling

python -m task3_filling.demo

Prints a few fill-rule checks and writes five images to output\: star fills
using even-odd and non-zero rules, checkerboard and hatched fills, and a span
seed fill of a concave shape. The algorithms are in
task3_filling\fill.py.

4. 2D transforms

python -m task4_transforms.demo

Prints reflection and inverse-transform examples, then renders 36 frames of a
simple sun/planet/moon animation. The frames go in output\frames\; the
animated result is output\task4_solar.gif. Matrix helpers live in
task4_transforms\matrix.py.

5. Clipping and viewports

python -m task5_clipping.demo

Prints line and polygon clipping steps and saves overview, zoom, side-by-side,
clipped-line, and clipped-polygon images in output\.

For the interactive version:

run python -m task5_clipping.demo --interactive

Move the zoom box with the arrow keys. This opens a Tkinter window; close it
to quit. Tkinter is only needed for this mode.

6. CSV chart

python -m task6_plotter.plotter task6_plotter\data\rainfall.csv

Reads the sample rainfall data and saves output\chart.png. Input CSVs need
a header and at least one data row. The first column is a label, the second
is a finite number; any additional columns are ignored.

To draw an extra out-of-range bar and see the clipping behavior:

python -m task6_plotter.plotter task6_plotter\data\rainfall.csv --test-clip

Tests

Run the test suite from the repository root:

python -m unittest discover -v

A note on the files


The demo modules are the entry points for each task. The other Python files
contain algorithms and helpers imported by those demos; for example,
python -m task5_clipping.viewport imports the module but does not show a
window. Generated images and animation files go in output\, and the tests
are in tests\.
