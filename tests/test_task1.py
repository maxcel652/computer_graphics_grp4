"""Tests for Task 1: Bresenham, patterns, thickness and graph paper.
Run from the repo root, either way:
    python tests/test_task1.py
    python -m unittest discover -s tests -v"""
import os
import sys
import unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task1_lines.lines import bresenham, draw_line, graph_paper, ORIGIN, CELL
from common.canvas import BLACK, GREY


class FakeCanvas:
    """Remembers every pixel that draw_line colours, so we can check them."""
    def __init__(self):
        self.pixels = {}                       # (x, y) -> colour

    def set_pixel(self, x, y, colour=BLACK):
        self.pixels[(x, y)] = colour


def test_bresenham_assignment():
    """The test case from the brief: must match exactly."""
    pixels, params = bresenham(5, 5, 17, 12)
    expected = [(5, 5), (6, 6), (7, 6), (8, 7), (9, 7), (10, 8), (11, 9),
                (12, 9), (13, 10), (14, 10), (15, 11), (16, 11), (17, 12)]
    assert pixels == expected, "pixels differ from the brief"
    assert params[0] == 2, "p0 must be 2*dy - dx = 2"
    assert params == [2, -8, 6, -4, 10, 0, -10, 4, -6, 8, -2, 12], "parameters wrong"
    print("Bresenham assignment line passed")


def test_all_octants():
    """16 directions from one centre: every octant plus the axes and diagonals."""
    cx, cy = 50, 50
    ends = [(70, 55), (55, 70), (45, 70), (30, 55), (30, 45), (45, 30), (55, 30), (70, 45),
            (70, 50), (50, 70), (30, 50), (50, 30), (70, 70), (30, 30), (70, 30), (30, 70)]
    for ex, ey in ends:
        pixels, _ = bresenham(cx, cy, ex, ey)
        assert pixels[0] == (cx, cy) and pixels[-1] == (ex, ey), f"ends wrong for {(ex, ey)}"
        assert len(pixels) == max(abs(ex - cx), abs(ey - cy)) + 1, f"length wrong for {(ex, ey)}"
        for (a, b), (c, d) in zip(pixels, pixels[1:]):
            assert abs(c - a) <= 1 and abs(d - b) <= 1 and (a, b) != (c, d), f"gap for {(ex, ey)}"
    print("All octants passed (16 directions)")


def test_solid_line():
    c = FakeCanvas()
    draw_line(c, 0, 0, 9, 0, BLACK)            # default pattern = solid
    assert len(c.pixels) == 10, "solid line should colour all 10 pixels"
    print("Solid line passed")


def test_dashed_line():
    c = FakeCanvas()
    draw_line(c, 0, 0, 15, 0, BLACK, 0b11110000)
    drawn = {x for (x, y) in c.pixels}
    assert drawn == {0, 1, 2, 3, 8, 9, 10, 11}, "dashes are wrong"
    print("Dashed line passed")


def test_dotted_line():
    c = FakeCanvas()
    draw_line(c, 0, 0, 7, 0, BLACK, 0b10101010)
    drawn = {x for (x, y) in c.pixels}
    assert drawn == {0, 2, 4, 6}, "dots are wrong"
    print("Dotted line passed")


def test_dashed_assignment_line():
    expected = [(5, 5), (6, 6), (7, 6), (8, 7), (9, 7), (10, 8), (11, 9),
                (12, 9), (13, 10), (14, 10), (15, 11), (16, 11), (17, 12)]
    c = FakeCanvas()
    draw_line(c, 5, 5, 17, 12, BLACK, 0b11110000)
    want = set(expected[0:4] + expected[8:12])   # k = 0-3 and 8-11
    assert set(c.pixels) == want, "dashed (5,5)-(17,12) is wrong"
    print("Dashed assignment line passed")


def test_thick_lines():
    c = FakeCanvas()
    draw_line(c, 0, 0, 10, 0, BLACK, 0b11111111, 3)    # shallow
    assert {y for (x, y) in c.pixels} == {-1, 0, 1}, "shallow: extra pixels must be in y"
    assert len(c.pixels) == 33
    c = FakeCanvas()
    draw_line(c, 0, 0, 0, 10, BLACK, 0b11111111, 3)    # steep
    assert {x for (x, y) in c.pixels} == {-1, 0, 1}, "steep: extra pixels must be in x"
    assert len(c.pixels) == 33
    print("Thick lines passed")


def test_graph_paper():
    c = FakeCanvas()
    graph_paper(c)
    top = ORIGIN + 20 * CELL
    # x axis: 3 pixels thick and solid at the middle of its length
    mid = ORIGIN + 100
    for dy in (-1, 0, 1):
        assert c.pixels.get((mid, ORIGIN + dy)) == BLACK, "x axis is not 3 thick"
        assert c.pixels.get((ORIGIN + dy, mid)) == BLACK, "y axis is not 3 thick"
    # a grid line is dotted: k=10 is drawn, k=11 is skipped
    gx = ORIGIN + CELL
    assert c.pixels.get((gx, ORIGIN + 10)) == GREY, "grid dot missing"
    assert (gx, ORIGIN + 11) not in c.pixels, "grid gap missing"
    assert max(x for (x, y) in c.pixels) == top
    print("Graph paper passed")


class Task1Tests(unittest.TestCase):
    """Lets `python -m unittest discover -s tests -v` find the tests above."""
    def test_bresenham_assignment(self): test_bresenham_assignment()
    def test_all_octants(self): test_all_octants()
    def test_solid_line(self): test_solid_line()
    def test_dashed_line(self): test_dashed_line()
    def test_dotted_line(self): test_dotted_line()
    def test_dashed_assignment_line(self): test_dashed_assignment_line()
    def test_thick_lines(self): test_thick_lines()
    def test_graph_paper(self): test_graph_paper()


def main():
    test_bresenham_assignment()
    test_all_octants()
    test_solid_line()
    test_dashed_line()
    test_dotted_line()
    test_dashed_assignment_line()
    test_thick_lines()
    test_graph_paper()
    print("ALL TASK 1 TESTS PASSED")


if __name__ == "__main__":
    main()