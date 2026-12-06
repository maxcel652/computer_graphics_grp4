import unittest
from task2_ellipses.ellipse import ellipse_first_quadrant

class T(unittest.TestCase):
    def test_ellipse(self):
        p1, r1, r2 = ellipse_first_quadrant(8, 6)
        self.assertEqual(p1, -332)
        self.assertEqual(list(r1), [(1,6),(2,6),(3,6),(4,5),(5,5),(6,4),(7,3)])
        self.assertEqual(list(r2), [(8,2),(8,1),(8,0)])
