"""Clipped bar, line, and marker drawing for the chart."""

from task1_lines.lines import draw_line
from task2_ellipses.ellipse import fill_circle
from task3_filling.fill import checkerboard, fill_polygon, hatching
from task4_transforms.matrix import apply, apply_all
from task5_clipping.clip import clip_point, cohen_sutherland, sutherland_hodgman

from task6_plotter.chart_style import (
    BAR_COLOUR,
    DASH_PATTERN,
    DEBUG_COLOUR,
    LINE_COLOUR,
    MARKER_COLOUR,
)


def draw_bars(canvas, values, data_window, transform):
    bar_spans = []

    for index, value in enumerate(values):
        x0 = index + 0.15
        x1 = index + 0.85
        polygon = [(x0, 0), (x1, 0), (x1, value), (x0, value)]

        clipped = sutherland_hodgman(polygon, data_window)
        if len(clipped) >= 3:
            pixel_polygon = apply_all(transform, clipped)

            pattern = checkerboard if index % 2 == 0 else hatching
            fill_polygon(canvas, pixel_polygon, BAR_COLOUR, pattern=pattern)

        pixel_left = round(apply(transform, (x0, 0))[0])
        pixel_right = round(apply(transform, (x1, 0))[0])
        bar_spans.append((pixel_left, pixel_right))

    return bar_spans


def draw_debug_bar(canvas, row_count, data_window, transform):
    x0 = row_count - 0.35
    x1 = row_count + 0.20
    y_max = data_window[3]
    debug_value = y_max * 1.5
    polygon = [(x0, 0), (x1, 0), (x1, debug_value), (x0, debug_value)]

    clipped = sutherland_hodgman(polygon, data_window)
    if len(clipped) >= 3:
        fill_polygon(canvas, apply_all(transform, clipped), DEBUG_COLOUR, pattern=hatching)

    return debug_value, clipped


def draw_data_line(canvas, values, data_window, transform, plot_area):
    data_points = [(index + 0.5, value) for index, value in enumerate(values)]
    marker_centers = []
    line_segments = []

    for start, end in zip(data_points, data_points[1:]):
        clipped = cohen_sutherland(start[0], start[1], end[0], end[1], data_window)
        if clipped is None:
            continue

        pixel_start, pixel_end = apply_all(transform, clipped)
        pixel_start = (round(pixel_start[0]), round(pixel_start[1]))
        pixel_end = (round(pixel_end[0]), round(pixel_end[1]))

        draw_line(
            canvas,
            pixel_start[0],
            pixel_start[1],
            pixel_end[0],
            pixel_end[1],
            LINE_COLOUR,
            pattern=DASH_PATTERN,
            width=1,
        )
        line_segments.append((pixel_start, pixel_end))

    left, bottom, right, top = plot_area

    for point in data_points:
        if not clip_point(point[0], point[1], data_window):
            continue

        pixel_point = apply(transform, point)
        center_x = round(pixel_point[0])
        center_y = round(pixel_point[1])

        # Clamp the radius so the marker stays inside the plot.
        radius = min(
            4,
            center_x - left,
            right - center_x,
            center_y - bottom,
            top - center_y,
        )
        radius = max(0, radius)

        fill_circle(canvas, center_x, center_y, radius, MARKER_COLOUR)
        marker_centers.append((center_x, center_y))

    return marker_centers, line_segments
