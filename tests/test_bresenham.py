"""Self-checking tests for Bresenham (run from the repo root:
python -m tests.test_bresenham   or   python tests/test_bresenham.py)"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task1_lines.lines import bresenham

EXPECTED = [(5, 5), (6, 6), (7, 6), (8, 7), (9, 7), (10, 8), (11, 9),
            (12, 9), (13, 10), (14, 10), (15, 11), (16, 11), (17, 12)]
EXPECTED_P = [2, -8, 6, -4, 10, 0, -10, 4, -6, 8, -2, 12]


def check_line(x0, y0, x1, y1):
    pixels, _ = bresenham(x0, y0, x1, y1)
    n = max(abs(x1 - x0), abs(y1 - y0)) + 1
    assert len(pixels) == n, "wrong pixel count"
    assert pixels[0] == (x0, y0) and pixels[-1] == (x1, y1), "bad endpoints"
    for (ax, ay), (bx, by) in zip(pixels, pixels[1:]):
        assert abs(bx - ax) <= 1 and abs(by - ay) <= 1, "gap in line"


def main():
    # 1. The assignment's test case (must match exactly)
    pixels, params = bresenham(5, 5, 17, 12, verbose=True)
    assert pixels == EXPECTED, "pixels do not match the assignment"
    assert params[0] == 2, "p0 should be 2"
    assert params == EXPECTED_P, "decision parameters differ"
    print("Assignment test passed")

    # 2. All eight octants, from the centre (10, 10)
    for tx, ty in [(20, 14), (14, 20), (6, 20), (0, 14),
                   (0, 6), (6, 0), (14, 0), (20, 6)]:
        check_line(10, 10, tx, ty)
    print("Eight octants passed")

    # 3. Special cases
    check_line(3, 3, 3, 3)      # zero-length line
    check_line(2, 5, 12, 5)     # horizontal
    check_line(4, 1, 4, 15)     # vertical
    check_line(17, 12, 5, 5)    # same test line, drawn backwards
    print("Special cases passed")
    print("ALL TESTS PASSED")


if __name__ == "__main__":
    main()
