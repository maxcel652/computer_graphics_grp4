import os
import tempfile
import unittest

from common.font import draw_text, text_width
from task6_plotter.plotter import (
    BAR_COLOUR,
    DEBUG_COLOUR,
    LINE_COLOUR,
    MARKER_COLOUR,
    load_csv,
    render_chart,
)


class FakeCanvas:
    def __init__(self, width=900, height=600):
        self.width = width
        self.height = height
        self.calls = []

    def set_pixel(self, x, y, colour):
        self.calls.append((x, y, colour))


class Task6Tests(unittest.TestCase):
    def test_series_pixels_are_clipped_and_bars_scale_with_values(self):
        canvas = FakeCanvas()
        layout = render_chart(canvas, ["Low", "High", "Middle"], [10, 100, 50])
        left, bottom, right, top = layout["plot_area"]
        legend_left, legend_bottom, legend_right, legend_top = layout["legend_bounds"]

        # Every write must stay inside the fake canvas.
        self.assertTrue(all(0 <= x < canvas.width and 0 <= y < canvas.height
                            for x, y, _ in canvas.calls))

        # Ignore the legend sample and check every data-series pixel.
        for x, y, colour in canvas.calls:
            if colour not in (BAR_COLOUR, LINE_COLOUR):
                continue
            in_legend = (legend_left <= x <= legend_right
                         and legend_bottom <= y <= legend_top)
            if not in_legend:
                self.assertTrue(left <= x <= right and bottom <= y <= top)

        # Measure the bars from their recorded blue pixels.
        heights = []
        for bar_left, bar_right in layout["bar_spans"]:
            ys = [
                y for x, y, colour in canvas.calls
                if colour == BAR_COLOUR
                and bar_left <= x <= bar_right
                and bottom <= y <= top
            ]
            heights.append(max(ys) - bottom if ys else 0)
        self.assertGreater(heights[1], heights[0])
        self.assertGreater(heights[1], heights[2])

        # Each data row must have a marker pixel at its mapped centre.
        self.assertEqual(len(layout["marker_centers"]), 3)
        for center in layout["marker_centers"]:
            self.assertIn((*center, MARKER_COLOUR), canvas.calls)

        # Every dashed line segment must have pixels inside the plot area.
        line_pixels = [
            (x, y) for x, y, colour in canvas.calls
            if colour == LINE_COLOUR
            and not (legend_left <= x <= legend_right
                     and legend_bottom <= y <= legend_top)
        ]
        self.assertTrue(line_pixels)
        self.assertTrue(all(left <= x <= right and bottom <= y <= top
                            for x, y in line_pixels))

    def test_zero_value_keeps_its_axis_marker_and_has_no_bar_pixels(self):
        canvas = FakeCanvas()
        layout = render_chart(canvas, ["Zero", "Positive"], [0, 30])
        left, bottom, right, top = layout["plot_area"]
        zero_center = layout["marker_centers"][0]

        # Keep a visible single-pixel marker on the zero axis.
        self.assertEqual(zero_center[1], bottom)
        self.assertIn((*zero_center, MARKER_COLOUR), canvas.calls)

        # A zero-height bar must not add filled bar pixels.
        zero_left, zero_right = layout["bar_spans"][0]
        zero_bar_pixels = [
            (x, y) for x, y, colour in canvas.calls
            if colour == BAR_COLOUR
            and zero_left <= x <= zero_right
            and left <= x <= right
            and bottom <= y <= top
        ]
        self.assertEqual(zero_bar_pixels, [])

    def test_debug_clip_cuts_off_the_extra_bar(self):
        canvas = FakeCanvas()
        layout = render_chart(canvas, ["A", "B"], [10, 20], test_clip=True)
        xmin, ymin, xmax, ymax = layout["data_window"]

        # The test value must be above the chart range.
        self.assertGreater(layout["debug_value"], ymax)

        # The returned clipped polygon must stay inside the data window.
        self.assertTrue(layout["debug_polygon"])
        for x, y in layout["debug_polygon"]:
            self.assertTrue(xmin <= x <= xmax)
            self.assertTrue(ymin <= y <= ymax)

        # Its rendered pixels must stay inside the pixel plot rectangle.
        left, bottom, right, top = layout["plot_area"]
        debug_pixels = [(x, y) for x, y, colour in canvas.calls if colour == DEBUG_COLOUR]
        self.assertTrue(debug_pixels)
        self.assertTrue(all(left <= x <= right and bottom <= y <= top
                            for x, y in debug_pixels))

    def test_bitmap_font_draws_required_characters(self):
        canvas = FakeCanvas(600, 20)
        characters = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.,-/%(): "
        draw_text(canvas, 0, 0, characters, scale=1)
        self.assertEqual(text_width(characters), len(characters) * 6 - 1)
        self.assertTrue(all(0 <= x < canvas.width and 0 <= y < canvas.height
                            for x, y, _ in canvas.calls))

    def test_load_csv_reports_missing_and_empty_files(self):
        with tempfile.TemporaryDirectory() as folder:
            missing_path = os.path.join(folder, "missing.csv")
            empty_path = os.path.join(folder, "empty.csv")
            with open(empty_path, "w", encoding="utf-8") as file:
                file.write("")

            with self.assertRaisesRegex(ValueError, "Could not open CSV file"):
                load_csv(missing_path)
            with self.assertRaisesRegex(ValueError, "empty or has no two-column header"):
                load_csv(empty_path)


if __name__ == "__main__":
    unittest.main()
