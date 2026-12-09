import unittest
from common.canvas import Canvas, WHITE, BLACK, RED, BLUE, GREEN
from task3_filling.fill import (
    scanline_fill_pixels,
    winding_number,
    solid,
    checkerboard,
    hatching,
    fill_polygon,
    span_seed_fill,
    EVEN_ODD,
    NON_ZERO,
)

STAR = [(10, 0), (16, 18), (1, 7), (19, 7), (4, 18)]


class T(unittest.TestCase):
    def test_rules(self):
        self.assertNotIn((10, 9), scanline_fill_pixels(STAR, EVEN_ODD))
        self.assertIn((10, 9), scanline_fill_pixels(STAR, NON_ZERO))

    def test_winding(self):
        self.assertEqual(abs(winding_number(STAR, (10, 9))), 2)

    def test_winding_regions(self):
        # Outside the star -> 0, inside a single tip -> |1|, central pentagon -> |2|
        self.assertEqual(winding_number(STAR, (0, 0)), 0)
        self.assertEqual(abs(winding_number(STAR, (10, 4))), 1)
        self.assertEqual(abs(winding_number(STAR, (10, 9))), 2)

    def test_rectangle_exact_pixels(self):
        rect = [(2, 3), (12, 3), (12, 13), (2, 13)]
        expected = {(x, y) for x in range(2, 12) for y in range(3, 13)}
        self.assertEqual(scanline_fill_pixels(rect, EVEN_ODD), expected)
        self.assertEqual(scanline_fill_pixels(rect, NON_ZERO), expected)

    def test_degenerate_and_invalid_rule(self):
        self.assertEqual(scanline_fill_pixels([(0, 0), (5, 5)], EVEN_ODD), set())
        self.assertEqual(winding_number([(0, 0), (5, 5)], (1, 1)), 0)
        with self.assertRaises(ValueError):
            scanline_fill_pixels(STAR, rule="invalid")

    def test_patterns(self):
        self.assertTrue(solid(3, 7))
        self.assertTrue(checkerboard(0, 0))
        self.assertFalse(checkerboard(4, 0))
        self.assertTrue(checkerboard(4, 4))
        self.assertTrue(hatching(10, 10))
        self.assertTrue(hatching(11, 10))
        self.assertFalse(hatching(12, 10))

    def test_fill_polygon_with_patterns(self):
        rect = [(0, 0), (16, 0), (16, 16), (0, 16)]
        for pattern, colour in ((solid, RED), (checkerboard, BLUE), (hatching, GREEN)):
            c = Canvas(20, 20)
            fill_polygon(c, rect, colour, rule=EVEN_ODD, pattern=pattern)
            for x in range(16):
                for y in range(16):
                    expected = colour if pattern(x, y) else WHITE
                    self.assertEqual(c.get_pixel(x, y), expected)

    def test_span_seed_fill_concave_with_island(self):
        c = Canvas(40, 40)
        # Closed outer box: x in [5..34], y in [5..34]
        for x in range(5, 35):
            c.set_pixel(x, 5, BLACK)
            c.set_pixel(x, 34, BLACK)
        for y in range(5, 35):
            c.set_pixel(5, y, BLACK)
            c.set_pixel(34, y, BLACK)
        # Inner peninsula (concave notch) + separate inner island [15..20, 15..20]
        for y in range(15, 34):
            c.set_pixel(12, y, BLACK)
        for x in range(15, 21):
            c.set_pixel(x, 15, BLACK)
            c.set_pixel(x, 20, BLACK)
        for y in range(15, 21):
            c.set_pixel(15, y, BLACK)
            c.set_pixel(20, y, BLACK)

        span_seed_fill(c, 8, 25, BLUE)

        # Both sides of the peninsula should be filled (connected below y=15)
        self.assertEqual(c.get_pixel(8, 25), BLUE)
        self.assertEqual(c.get_pixel(25, 25), BLUE)
        # Boundary, exterior, and inside of the island must remain untouched
        self.assertEqual(c.get_pixel(5, 5), BLACK)
        self.assertEqual(c.get_pixel(2, 2), WHITE)
        self.assertEqual(c.get_pixel(17, 17), WHITE)

    def test_span_seed_fill_edge_cases(self):
        c = Canvas(10, 10)
        c.set_pixel(5, 5, RED)
        # Calling with same colour or out-of-bounds must be a safe no-op
        span_seed_fill(c, 5, 5, RED)
        span_seed_fill(c, -1, 5, BLUE)
        span_seed_fill(c, 50, 50, BLUE)
        self.assertEqual(c.get_pixel(5, 5), RED)
        self.assertEqual(c.get_pixel(0, 0), WHITE)


if __name__ == "__main__":
    unittest.main()
