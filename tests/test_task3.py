import unittest
from task3_filling.fill import scanline_fill_pixels, winding_number, EVEN_ODD, NON_ZERO
STAR = [(10,0),(16,18),(1,7),(19,7),(4,18)]

class T(unittest.TestCase):
    def test_rules(self):
        self.assertNotIn((10, 9), scanline_fill_pixels(STAR, EVEN_ODD))
        self.assertIn((10, 9), scanline_fill_pixels(STAR, NON_ZERO))
    def test_winding(self):
        self.assertEqual(abs(winding_number(STAR, (10, 9))), 2)
