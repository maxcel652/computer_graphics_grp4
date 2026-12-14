import math
import unittest
from task4_transforms.matrix import (reflect_about_line, apply, translation, rotation,
                                     scaling, shear, compose, inverse_composite, identity)

def close(a, b): return all(abs(x - y) < 1e-9 for x, y in zip(a, b))

class T(unittest.TestCase):
    def test_reflection(self):
        m = reflect_about_line(1, 1)
        for row, exp in zip(m, [[0,1,-1],[1,0,1],[0,0,1]]):
            self.assertTrue(close(row, exp))
        self.assertTrue(close(apply(m, (4, 1)), (0, 5)))
        self.assertTrue(close(apply(m, (0, 5)), (4, 1)))

    def test_basic_matrices(self):
        self.assertTrue(close(apply(translation(3, -2), (1, 1)), (4, -1)))
        self.assertTrue(close(apply(rotation(math.pi / 2), (1, 0)), (0, 1)))
        self.assertTrue(close(apply(scaling(2, 3), (1, 1)), (2, 3)))
        self.assertTrue(close(apply(shear(2, 0), (1, 1)), (3, 1)))

    def test_compose_order(self):
        # C applied first: scale (1,0)->(2,0), then translate -> (7,0)
        self.assertTrue(close(apply(compose(translation(5, 0), scaling(2, 2)), (1, 0)), (7, 0)))

    def test_inverse_composite(self):
        parts = [translation(5, 2), rotation(0.7), scaling(2, 3), shear(0.5, 0.2)]
        product = compose(compose(*parts), inverse_composite(*parts))
        for row, exp in zip(product, identity()):
            self.assertTrue(close(row, exp))

    def test_reflection_is_its_own_inverse(self):
        m = reflect_about_line(-0.5, 3)
        self.assertTrue(close(apply(m, apply(m, (7, -2))), (7, -2)))
        on_line = (2, -0.5 * 2 + 3)          # a point ON the line does not move
        self.assertTrue(close(apply(m, on_line), on_line))
