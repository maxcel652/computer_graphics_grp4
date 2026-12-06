import unittest
from task1_lines.lines import bresenham

class T(unittest.TestCase):
    def test_line(self):
        pixels, params = bresenham(5, 5, 17, 12)
        exp = [(5,5),(6,6),(7,6),(8,7),(9,7),(10,8),(11,9),(12,9),(13,10),(14,10),(15,11),(16,11),(17,12)]
        self.assertEqual(list(pixels), exp)
        self.assertEqual(params[0], 2)   # p0 = 2*dy - dx
