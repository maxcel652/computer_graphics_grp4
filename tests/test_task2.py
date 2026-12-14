import unittest
import math
from task1_lines.lines import bresenham
from task2_ellipses.ellipse import (
    draw_ellipse,
    ellipse_first_quadrant,
    ellipse_points,
    fill_circle,
)
from task4_transforms.matrix import apply_all, compose, rotation, translation


class FakeCanvas:
    def __init__(self):
        self.pixels = set()

    def set_pixel(self, x, y, colour):
        self.pixels.add((x, y))

class T(unittest.TestCase):
    def test_ellipse(self):
        p1, r1, r2 = ellipse_first_quadrant(8, 6)
        self.assertEqual(p1, -332)
        self.assertEqual(list(r1), [(1,6),(2,6),(3,6),(4,5),(5,5),(6,4),(7,3)])
        self.assertEqual(list(r2), [(8,2),(8,1),(8,0)])

    def test_four_way_symmetry_and_circle(self):
        points = set(ellipse_points(10, 20, 8, 6))
        self.assertIn((10, 26), points)
        self.assertIn((18, 20), points)
        self.assertIn((10, 14), points)
        self.assertIn((2, 20), points)
        for x, y in points:
            self.assertIn((20 - x, y), points)
            self.assertIn((x, 40 - y), points)

        circle = set(ellipse_points(0, 0, 4, 4))
        for point in ((0, 4), (4, 0), (0, -4), (-4, 0)):
            self.assertIn(point, circle)

    def test_fill_circle_uses_horizontal_runs(self):
        canvas = FakeCanvas()
        fill_circle(canvas, 5, 5, 2, "red")
        expected = {
            (5, 3),
            (4, 4), (5, 4), (6, 4),
            (3, 5), (4, 5), (5, 5), (6, 5), (7, 5),
            (4, 6), (5, 6), (6, 6),
            (5, 7),
        }
        self.assertEqual(canvas.pixels, expected)

    def test_rotated_ellipse_joins_neighboring_points(self):
        canvas = FakeCanvas()
        xc, yc, rx, ry, angle = 30, 30, 12, 5, 45
        draw_ellipse(canvas, xc, yc, rx, ry, "blue", angle_deg=angle)

        transform = compose(
            translation(xc, yc),
            rotation(math.radians(angle)),
            translation(-xc, -yc),
        )
        base_points = ellipse_points(xc, yc, rx, ry)
        rotated = [(round(x), round(y)) for x, y in apply_all(transform, base_points)]
        expected = set()
        for index, start in enumerate(rotated):
            end = rotated[(index + 1) % len(rotated)]
            expected.update(bresenham(start[0], start[1], end[0], end[1])[0])
        self.assertTrue(expected.issubset(canvas.pixels))
