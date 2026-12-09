"""Tests for Task 1 styles: patterns, thickness and graph paper.
Run from the repo root:  python tests/test_task1.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task1_lines.lines import draw_line, graph_paper, ORIGIN, CELL
from common.canvas import BLACK, GREY


class FakeCanvas:
    """Remembers every pixel that draw_line colours, so we can check them."""
    def __init__(self):
        self.pixels = {}                       # (x, y) -> colour

    def set_pixel(self, x, y, colour=BLACK):
        self.pixels[(x, y)] = colour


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


def main():
    test_solid_line()
    test_dashed_line()
    test_dotted_line()
    test_dashed_assignment_line()
    test_thick_lines()
    test_graph_paper()
    print("ALL TASK 1 TESTS PASSED")


if __name__ == "__main__":
    main()
