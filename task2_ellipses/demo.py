"""Atom: ellipses at 0, 60, 120 degrees + filled nucleus."""
from common.canvas import Canvas, BLUE, RED
from task2_ellipses.ellipse import draw_ellipse, fill_circle

if __name__ == "__main__":
    c = Canvas(500, 500)
    for a in (0, 60, 120):
        draw_ellipse(c, 250, 250, 200, 70, BLUE, angle_deg=a)
    fill_circle(c, 250, 250, 20, RED)
    c.save("output/task2_atom.png")
