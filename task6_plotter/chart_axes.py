"""Grid, axes, labels, and legend drawing for the chart."""

import math

from common.canvas import GREY
from common.font import draw_text, text_width
from task1_lines.lines import draw_line
from task2_ellipses.ellipse import fill_circle
from task3_filling.fill import checkerboard, fill_polygon, hatching
from task4_transforms.matrix import apply

from task6_plotter.chart_style import (
    AXIS_COLOUR,
    BAR_COLOUR,
    DASH_PATTERN,
    LINE_COLOUR,
    MARKER_COLOUR,
    clamp_text_x,
    format_tick,
)


def draw_grid(canvas, plot_area, transform, tick_step, y_max):
    # Read the plot area's pixel edges.
    left, bottom, right, top = plot_area

    # Draw horizontal dotted grid lines for each y tick.
    tick = 0.0
    while tick <= y_max + tick_step * 1e-9:
        y = round(apply(transform, (0, tick))[1])
        draw_line(
            canvas,
            left,
            y,
            right,
            y,
            GREY,
            pattern=0b10101010,
            width=1,
        )
        tick += tick_step


def draw_axes_and_labels(canvas, labels, plot_area, transform, tick_step, y_max):
    # Read the plot area's pixel edges.
    left, bottom, right, top = plot_area

    # Draw the solid x and y axes.
    draw_line(canvas, left, bottom, right, bottom, AXIS_COLOUR, pattern=0b11111111, width=1)
    draw_line(canvas, left, bottom, left, top, AXIS_COLOUR, pattern=0b11111111, width=1)

    # Draw y-axis tick marks and their number labels.
    tick = 0.0
    while tick <= y_max + tick_step * 1e-9:
        y = round(apply(transform, (0, tick))[1])
        draw_line(canvas, left - 5, y, left, y, AXIS_COLOUR, pattern=0b11111111, width=1)
        tick_text = format_tick(tick)
        tick_x = left - text_width(tick_text) - 10
        draw_text(canvas, max(0, tick_x), y - 3, tick_text, AXIS_COLOUR)
        tick += tick_step

    # Find how many category labels fit without crowding each other.
    slot_width = (right - left) / len(labels)
    widest_label = max(text_width(label) for label in labels)
    label_step = max(1, math.ceil((widest_label + 6) / slot_width))

    # Draw a tick for every row and a label at readable intervals.
    for index, label in enumerate(labels):
        x = round(apply(transform, (index + 0.5, 0))[0])
        draw_line(canvas, x, bottom - 5, x, bottom, AXIS_COLOUR, pattern=0b11111111, width=1)
        if index % label_step == 0 or index == len(labels) - 1:
            label_x = x - text_width(label) // 2
            draw_text(canvas, clamp_text_x(label_x, label, canvas), bottom - 21, label, AXIS_COLOUR)

    # Add the two axis titles.
    draw_text(canvas, 12, top + 18, "Value (mm)", AXIS_COLOUR)
    draw_text(canvas, (canvas.width - text_width("Category")) // 2, 34, "Category", AXIS_COLOUR)

    # Add a chart title at the top of the canvas.
    title = "Values by Category"
    title_x = (canvas.width - text_width(title)) // 2
    draw_text(canvas, clamp_text_x(title_x, title, canvas), canvas.height - 26, title, AXIS_COLOUR)


def draw_legend(canvas):
    # Place the legend above and to the right of the plot.
    left = canvas.width - 245
    bottom = canvas.height - 100
    right = left + 220
    top = canvas.height - 30

    # Draw the legend border.
    draw_line(canvas, left, bottom, right, bottom, AXIS_COLOUR, pattern=0b11111111, width=1)
    draw_line(canvas, right, bottom, right, top, AXIS_COLOUR, pattern=0b11111111, width=1)
    draw_line(canvas, right, top, left, top, AXIS_COLOUR, pattern=0b11111111, width=1)
    draw_line(canvas, left, top, left, bottom, AXIS_COLOUR, pattern=0b11111111, width=1)

    # Split the bar swatch into checkerboard and hatching samples.
    swatch_left = left + 10
    swatch_mid = left + 24
    swatch_right = left + 38
    swatch_bottom = bottom + 42
    swatch_top = bottom + 58
    checker = [
        (swatch_left, swatch_bottom),
        (swatch_mid, swatch_bottom),
        (swatch_mid, swatch_top),
        (swatch_left, swatch_top),
    ]
    hatch = [
        (swatch_mid, swatch_bottom),
        (swatch_right, swatch_bottom),
        (swatch_right, swatch_top),
        (swatch_mid, swatch_top),
    ]
    fill_polygon(canvas, checker, BAR_COLOUR, pattern=checkerboard)
    fill_polygon(canvas, hatch, BAR_COLOUR, pattern=hatching)
    draw_text(canvas, left + 47, bottom + 47, "Bars", AXIS_COLOUR)

    # Draw a dashed line and a circle for the line-series sample.
    sample_y = bottom + 19
    draw_line(
        canvas,
        left + 10,
        sample_y,
        left + 38,
        sample_y,
        LINE_COLOUR,
        pattern=DASH_PATTERN,
        width=1,
    )
    fill_circle(canvas, left + 24, sample_y, 3, MARKER_COLOUR)
    draw_text(canvas, left + 47, bottom + 14, "Line", AXIS_COLOUR)

    # Return the legend bounds for inspection.
    return (left, bottom, right, top)
