import unittest
from task5_clipping.clip import region_code, cohen_sutherland, sutherland_hodgman
W = (10, 10, 30, 25)

class T(unittest.TestCase):
    def test_codes(self):
        self.assertEqual(region_code(5, 15, W), "0001")
        self.assertEqual(region_code(35, 30, W), "1010")
        self.assertEqual(region_code(0, 0, W), "0101")
        self.assertEqual(region_code(8, 30, W), "1001")
    def test_line_clip(self):
        (a, b) = cohen_sutherland(5, 15, 35, 30, W)
        self.assertAlmostEqual(a[0], 10); self.assertAlmostEqual(a[1], 17.5)
        self.assertAlmostEqual(b[0], 25); self.assertAlmostEqual(b[1], 25)
    def test_reject(self):
        self.assertIsNone(cohen_sutherland(0, 0, 8, 30, W))
    def test_polygon(self):
        out = sutherland_hodgman([(15,5),(35,20),(20,30)], W)
        got = {(round(x, 2), round(y, 2)) for x, y in out}
        exp = {(19,25),(16,10),(21.67,10),(30,16.25),(30,23.33),(27.5,25)}
        self.assertEqual(got, exp)   # start vertex/direction may differ
