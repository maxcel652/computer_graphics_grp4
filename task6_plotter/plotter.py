"""Command-line entry point for the Task 6 chart plotter."""

import argparse
import os

from common.canvas import BLACK, Canvas, WHITE
from task1_lines.lines import draw_line

from task6_plotter.chart import render_chart
from task6_plotter.chart_style import (
    AXIS_COLOUR,
    BAR_COLOUR,
    CANVAS_HEIGHT,
    CANVAS_WIDTH,
    DASH_PATTERN,
    DEBUG_COLOUR,
    LINE_COLOUR,
    MARKER_COLOUR,
)
from task6_plotter.csv_data import load_csv

__all__ = [
    "AXIS_COLOUR",
    "BAR_COLOUR",
    "CANVAS_HEIGHT",
    "CANVAS_WIDTH",
    "DASH_PATTERN",
    "DEBUG_COLOUR",
    "LINE_COLOUR",
    "MARKER_COLOUR",
    "load_csv",
    "main",
    "render_chart",
]


def main(argv=None):
    # Read the CSV path and optional clipping-test flag.
    parser = argparse.ArgumentParser(description="Draw a pattern-filled chart from a CSV file.")
    parser.add_argument("csv_path", help="CSV file with a label,value header and data rows")
    parser.add_argument(
        "--test-clip",
        action="store_true",
        help="draw an extra out-of-range bar to demonstrate clipping",
    )
    args = parser.parse_args(argv)

    # Load the data and show useful errors for bad files.
    try:
        labels, values = load_csv(args.csv_path)
    except ValueError as error:
        parser.error(str(error))

    # Make the shared canvas and draw the chart.
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT, WHITE)
    layout = render_chart(canvas, labels, values, test_clip=args.test_clip)

    # Draw a clear black boundary around the complete 900 by 600 chart.
    right = canvas.width - 1
    top = canvas.height - 1
    draw_line(canvas, 0, 0, right, 0, BLACK)
    draw_line(canvas, right, 0, right, top, BLACK)
    draw_line(canvas, right, top, 0, top, BLACK)
    draw_line(canvas, 0, top, 0, 0, BLACK)

    # Save the chart into the output folder.
    output_path = os.path.join("output", "chart.png")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    canvas.save(output_path)

    # Report the saved path and any debug clipping result.
    print(f"Saved chart to {output_path}")
    if args.test_clip:
        print(
            f"Test clip: attempted value {layout['debug_value']}; "
            f"clipped polygon: {layout['debug_polygon']}"
        )


if __name__ == "__main__":
    main()
