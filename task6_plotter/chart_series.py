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
    # Keep the pixel span for each bar so tests and callers can inspect it.
    bar_spans = []

    # Draw one clipped polygon for each data row.
    for index, value in enumerate(values):
        # Make a bar centered in this category slot.
        x0 = index + 0.15
        x1 = index + 0.85
        polygon = [(x0, 0), (x1, 0), (x1, value), (x0, value)]

        # Clip the bar to the data window before mapping it to pixels.
        clipped = sutherland_hodgman(polygon, data_window)
        if len(clipped) >= 3:
            pixel_polygon = apply_all(transform, clipped)

            # Alternate the two supplied fill patterns across the bars.
            pattern = checkerboard if index % 2 == 0 else hatching
            fill_polygon(canvas, pixel_polygon, BAR_COLOUR, pattern=pattern)

        # Save this bar's horizontal pixel range for inspection.
        pixel_left = round(apply(transform, (x0, 0))[0])
        pixel_right = round(apply(transform, (x1, 0))[0])
        bar_spans.append((pixel_left, pixel_right))

    # Return each bar's horizontal span.
    return bar_spans


def draw_debug_bar(canvas, row_count, data_window, transform):
    # Place a deliberately too-tall bar against the right side of the plot.
    x0 = row_count - 0.35
    x1 = row_count + 0.20
    y_max = data_window[3]
    debug_value = y_max * 1.5
    polygon = [(x0, 0), (x1, 0), (x1, debug_value), (x0, debug_value)]

    # Clip the test bar so its top and right side stop at the plot boundary.
    clipped = sutherland_hodgman(polygon, data_window)
    if len(clipped) >= 3:
        fill_polygon(canvas, apply_all(transform, clipped), DEBUG_COLOUR, pattern=hatching)

    # Return the attempted value and its clipped shape.
    return debug_value, clipped


def draw_data_line(canvas, values, data_window, transform, plot_area):
    # Save the data points in their category centers.
    data_points = [(index + 0.5, value) for index, value in enumerate(values)]
    marker_centers = []
    line_segments = []

    # Clip each neighboring pair before drawing the dashed line.
    for start, end in zip(data_points, data_points[1:]):
        clipped = cohen_sutherland(start[0], start[1], end[0], end[1], data_window)
        if clipped is None:
            continue

        # Map the clipped endpoints into the plot.
        pixel_start, pixel_end = apply_all(transform, clipped)
        pixel_start = (round(pixel_start[0]), round(pixel_start[1]))
        pixel_end = (round(pixel_end[0]), round(pixel_end[1]))

        # Draw this segment with the Task 1 dashed-line pattern.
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

    # Read the plot area's pixel edges.
    left, bottom, right, top = plot_area

    # Draw one clipped circle marker for every visible data point.
    for point in data_points:
        if not clip_point(point[0], point[1], data_window):
            continue

        # Map the marker center into the plot.
        pixel_point = apply(transform, point)
        center_x = round(pixel_point[0])
        center_y = round(pixel_point[1])

        # Keep the whole marker inside the plot rectangle.
        radius = min(
            4,
            center_x - left,
            right - center_x,
            center_y - bottom,
            top - center_y,
        )
        radius = max(0, radius)

        # Draw this point with the Task 2 circle helper.
        fill_circle(canvas, center_x, center_y, radius, MARKER_COLOUR)
        marker_centers.append((center_x, center_y))

    # Return the visible marker centers and line segments.
    return marker_centers, line_segments
