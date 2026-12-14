"""Draw an atom, a circle, and a regular ellipse with the shared canvas."""
from common.canvas import BLACK, BLUE, RED, Canvas
from task2_ellipses.ellipse import draw_ellipse, fill_circle
from task1_lines.lines import draw_line


def draw_canvas_border(canvas):
    """Draw a visible border around the whole output canvas."""
    right = canvas.width - 1
    top = canvas.height - 1
    draw_line(canvas, 0, 0, right, 0, BLACK)
    draw_line(canvas, right, 0, right, top, BLACK)
    draw_line(canvas, right, top, 0, top, BLACK)
    draw_line(canvas, 0, top, 0, 0, BLACK)


if __name__ == "__main__":
    # Make the atom canvas and place three ellipses around its centre.
    atom = Canvas(500, 500)
    for angle in (0, 60, 120):
        draw_ellipse(atom, 250, 250, 200, 70, BLUE, angle_deg=angle)
    # Draw the filled nucleus over the middle of the orbits.
    fill_circle(atom, 250, 250, 20, RED)
    draw_canvas_border(atom)
    # Save the finished atom illustration.
    atom.save("output/task2_atom.png")

    # Make a separate canvas and draw a circle with equal radii.
    circle = Canvas(500, 500)
    draw_ellipse(circle, 250, 250, 110, 110, BLUE)
    draw_canvas_border(circle)
    # Save the circle illustration.
    circle.save("output/task2_circle.png")

    # Make another canvas and draw an ordinary, unrotated ellipse.
    ellipse = Canvas(500, 500)
    draw_ellipse(ellipse, 250, 250, 170, 90, BLUE)
    draw_canvas_border(ellipse)
    # Save the ellipse illustration.
    ellipse.save("output/task2_ellipse.png")

    # Tell the user where the three images were saved.
    print("saved output/task2_atom.png")
    print("saved output/task2_circle.png")
    print("saved output/task2_ellipse.png")
