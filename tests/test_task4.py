import unittest
from task4_transforms.matrix import reflect_about_line, apply

def close(a, b): return all(abs(x - y) < 1e-9 for x, y in zip(a, b))

class T(unittest.TestCase):
    def test_reflection(self):
        m = reflect_about_line(1, 1)
        for row, exp in zip(m, [[0,1,-1],[1,0,1],[0,0,1]]):
            self.assertTrue(close(row, exp))
        self.assertTrue(close(apply(m, (4, 1)), (0, 5)))
        self.assertTrue(close(apply(m, (0, 5)), (4, 1)))
