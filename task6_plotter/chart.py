"""Chart layout and rendering orchestration."""

import math

from common.font import text_width
from task5_clipping.clip import window_to_viewport

from task6_plotter.chart_axes import draw_axes_and_labels, draw_grid, draw_legend
from task6_plotter.chart_series import draw_bars, draw_data_line, draw_debug_bar
from task6_plotter.chart_style import format_tick, nice_axis


def render_chart(canvas, labels, values, test_clip=False):
    """Draw a chart and return its pixel layout details."""
    # Check that every category has one numeric value.
    if not labels or len(labels) != len(values):
        raise ValueError("labels and values must contain the same non-zero number of rows")

    # Convert values to finite numbers for the chart calculations.
    numeric_values = [float(value) for value in values]
    if not all(math.isfinite(value) for value in numeric_values):
        raise ValueError("chart values must be finite numbers")

    # Pick a readable y-axis range strictly above the largest value.
    largest_value = max(0.0, max(numeric_values))
    tick_step, y_max = nice_axis(largest_value)

    # Set margins for the y labels and the category labels.
    max_tick_width = text_width(format_tick(y_max))
    left = max(120, max_tick_width + 35)
    bottom = 125
    right = canvas.width - 35
    top = canvas.height - 130
    if right - left < 80 or top - bottom < 80:
        raise ValueError("canvas is too small to draw the chart")

    # Store the plot rectangle and the data window.
    plot_area = (left, bottom, right, top)
    data_window = (0, 0, len(labels), y_max)

    # Make the matrix that maps data coordinates into plot pixels.
    transform = window_to_viewport(data_window, plot_area)

    # Draw the grid behind the data.
    draw_grid(canvas, plot_area, transform, tick_step, y_max)

    # Draw the clipped pattern bars.
    bar_spans = draw_bars(canvas, numeric_values, data_window, transform)

    # Add an out-of-range bar when clipping is being tested.
    debug_value = None
    debug_polygon = None
    if test_clip:
        debug_value, debug_polygon = draw_debug_bar(
            canvas,
            len(labels),
            data_window,
            transform,
        )

    # Draw the clipped dashed line and all visible markers.
    marker_centers, line_segments = draw_data_line(
        canvas,
        numeric_values,
        data_window,
        transform,
        plot_area,
    )

    # Draw axes, labels, titles, and the legend over the data.
    draw_axes_and_labels(canvas, labels, plot_area, transform, tick_step, y_max)
    legend_bounds = draw_legend(canvas)

    # Return details that help tests check the rendered chart.
    return {
        "plot_area": plot_area,
        "data_window": data_window,
        "y_max": y_max,
        "tick_step": tick_step,
        "bar_spans": bar_spans,
        "marker_centers": marker_centers,
        "line_segments": line_segments,
        "legend_bounds": legend_bounds,
        "debug_value": debug_value,
        "debug_polygon": debug_polygon,
    }
