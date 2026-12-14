"""Show clipping and viewports with the shared pixel canvas."""

import os
import sys

from common.canvas import BLACK, BLUE, Canvas, GREEN, GREY, RED
from task1_lines.lines import draw_line
from task4_transforms.matrix import apply
from task5_clipping.line_clipping import cohen_sutherland
from task5_clipping.polygon_clipping import sutherland_hodgman
from task5_clipping.region import clip_point, region_code
from task5_clipping.viewport import window_to_viewport

# Keep the full scene inside this square.
SCENE_WINDOW = (0, 0, 100, 100)

# Start with a square zoom window inside the scene.
START_ZOOM = (28, 25, 63, 60)

# Store the scene lines as endpoints and a colour.
SCENE_LINES = [
    ((4, 15, 96, 78), RED),
    ((10, 90, 90, 12), BLUE),
    ((0, 48, 100, 48), GREEN),
    ((12, 8, 75, 96), GREY),
    ((70, 0, 70, 100), RED),
]

# Store the scene polygons as vertices and a colour.
SCENE_POLYGONS = [
    ([(16, 18), (43, 20), (29, 47)], BLUE),
    ([(54, 43), (83, 38), (77, 73), (48, 69)], RED),
    ([(8, 76), (22, 94), (42, 80), (36, 62)], GREEN),
    ([(64, 12), (90, 19), (86, 38), (65, 31)], GREY),
]

# Store the scene markers as points and colours.
SCENE_MARKERS = [
    ((20, 20), BLACK),
    ((35, 35), RED),
    ((62, 50), BLUE),
    ((82, 76), GREEN),
    ((51, 82), BLACK),
]


def _draw_mapped_line(canvas, transform, segment, colour):
    # Read the two world-space endpoints.
    start, end = segment

    # Map both endpoints into the viewport.
    screen_start = apply(transform, start)
    screen_end = apply(transform, end)

    # Draw the mapped line with the Task 1 rasterizer.
    draw_line(
        canvas,
        round(screen_start[0]),
        round(screen_start[1]),
        round(screen_end[0]),
        round(screen_end[1]),
        colour,
    )


def _draw_world_line(canvas, transform, line, visible_window, colour):
    # Clip the line to the visible world-space rectangle.
    clipped = cohen_sutherland(*line, visible_window)

    # Skip lines that do not cross the visible rectangle.
    if clipped is None:
        return

    # Draw the clipped line after mapping it to the viewport.
    _draw_mapped_line(canvas, transform, clipped, colour)


def _draw_world_polygon(canvas, transform, polygon, visible_window, colour):
    # Clip the polygon to the visible world-space rectangle.
    clipped = sutherland_hodgman(polygon, visible_window)

    # Skip polygons with no visible points.
    if not clipped:
        return

    # Map each remaining vertex into the viewport.
    mapped = [apply(transform, point) for point in clipped]

    # Draw a single clipped vertex as one pixel.
    if len(mapped) == 1:
        canvas.set_pixel(round(mapped[0][0]), round(mapped[0][1]), colour)
        return

    # Draw every polygon edge, including the closing edge.
    for index, start in enumerate(mapped):
        end = mapped[(index + 1) % len(mapped)]
        draw_line(
            canvas,
            round(start[0]),
            round(start[1]),
            round(end[0]),
            round(end[1]),
            colour,
        )


def _draw_marker(canvas, transform, point, visible_window, colour):
    # Skip the marker when its centre is outside the visible window.
    if not clip_point(point[0], point[1], visible_window):
        return

    # Make a small plus sign around the marker centre.
    x, y = point
    arms = [
        (x - 1, y, x + 1, y),
        (x, y - 1, x, y + 1),
    ]

    # Clip each arm before mapping it to the viewport.
    for arm in arms:
        clipped = cohen_sutherland(*arm, visible_window)
        if clipped is not None:
            _draw_mapped_line(canvas, transform, clipped, colour)


def _draw_viewport_border(canvas, offset_x):
    # Set the four corners of this viewport border.
    left = offset_x + 10
    right = offset_x + 390
    bottom = 10
    top = 390

    # Draw all four border edges with Bresenham lines.
    draw_line(canvas, left, bottom, right, bottom, BLACK)
    draw_line(canvas, right, bottom, right, top, BLACK)
    draw_line(canvas, right, top, left, top, BLACK)
    draw_line(canvas, left, top, left, bottom, BLACK)


def _draw_canvas_border(canvas):
    """Draw one black boundary around the complete output canvas."""
    right = canvas.width - 1
    top = canvas.height - 1
    draw_line(canvas, 0, 0, right, 0, BLACK)
    draw_line(canvas, right, 0, right, top, BLACK)
    draw_line(canvas, right, top, 0, top, BLACK)
    draw_line(canvas, 0, top, 0, 0, BLACK)


def _draw_scene(canvas, visible_window, viewport, offset_x, show_zoom, zoom_window=START_ZOOM):
    # Build the matrix that maps the visible world rectangle to this viewport.
    transform = window_to_viewport(visible_window, viewport)

    # Clip and draw every scene line.
    for line, colour in SCENE_LINES:
        _draw_world_line(canvas, transform, line, visible_window, colour)

    # Clip and draw every scene polygon.
    for polygon, colour in SCENE_POLYGONS:
        _draw_world_polygon(canvas, transform, polygon, visible_window, colour)

    # Clip and draw every scene marker.
    for point, colour in SCENE_MARKERS:
        _draw_marker(canvas, transform, point, visible_window, colour)

    # Show the current zoom window on the overview.
    if show_zoom:
        xmin, ymin, xmax, ymax = zoom_window
        zoom_edges = [
            (xmin, ymin, xmax, ymin),
            (xmax, ymin, xmax, ymax),
            (xmax, ymax, xmin, ymax),
            (xmin, ymax, xmin, ymin),
        ]
        for edge in zoom_edges:
            _draw_world_line(canvas, transform, edge, visible_window, BLACK)

    # Draw the border after the scene so it stays visible.
    _draw_viewport_border(canvas, offset_x)


def make_overview(zoom_window=START_ZOOM):
    # Make a canvas for the overview pane.
    canvas = Canvas(400, 400, (245, 245, 245))

    # Map the whole scene into the left viewport and show the zoom box.
    _draw_scene(canvas, SCENE_WINDOW, (20, 20, 380, 380), 0, True, zoom_window)
    _draw_canvas_border(canvas)

    # Return the finished overview image.
    return canvas


def make_zoom(zoom_window=START_ZOOM):
    # Make a canvas for the zoom pane.
    canvas = Canvas(400, 400, (245, 245, 245))

    # Map only the clipped zoom-window contents into the right viewport.
    _draw_scene(canvas, zoom_window, (20, 20, 380, 380), 0, False)
    _draw_canvas_border(canvas)

    # Return the finished zoom image.
    return canvas


def make_both(zoom_window=START_ZOOM):
    # Make one canvas wide enough for both viewports.
    canvas = Canvas(800, 400, (245, 245, 245))

    # Draw the overview on the left half.
    _draw_scene(canvas, SCENE_WINDOW, (20, 20, 380, 380), 0, True, zoom_window)

    # Draw the zoomed contents on the right half.
    _draw_scene(canvas, zoom_window, (420, 20, 780, 380), 400, False)
    _draw_canvas_border(canvas)

    # Return the finished two-viewport image.
    return canvas


def _make_clipped_line_image():
    # Set the example window and the line that crosses it.
    window = (10, 10, 30, 25)
    line = (5, 15, 35, 30)

    # Make a small canvas for the line example.
    canvas = Canvas(400, 300, (245, 245, 245))

    # Map the example window into the image area.
    viewport = (20, 20, 380, 280)
    transform = window_to_viewport(window, viewport)

    # Clip the example line before drawing it.
    clipped = cohen_sutherland(*line, window)
    if clipped is not None:
        _draw_mapped_line(canvas, transform, clipped, RED)

    # Draw a border around the example viewport.
    draw_line(canvas, 10, 10, 390, 10, BLACK)
    draw_line(canvas, 390, 10, 390, 290, BLACK)
    draw_line(canvas, 390, 290, 10, 290, BLACK)
    draw_line(canvas, 10, 290, 10, 10, BLACK)
    _draw_canvas_border(canvas)

    # Return the finished clipped-line image.
    return canvas


def _make_clipped_polygon_image():
    # Set the example window and triangle.
    window = (10, 10, 30, 25)
    polygon = [(15, 5), (35, 20), (20, 30)]

    # Make a small canvas for the polygon example.
    canvas = Canvas(400, 300, (245, 245, 245))

    # Map the example window into the image area.
    viewport = (20, 20, 380, 280)
    transform = window_to_viewport(window, viewport)

    # Clip and draw the triangle.
    _draw_world_polygon(canvas, transform, polygon, window, BLUE)

    # Draw a border around the example viewport.
    draw_line(canvas, 10, 10, 390, 10, BLACK)
    draw_line(canvas, 390, 10, 390, 290, BLACK)
    draw_line(canvas, 390, 290, 10, 290, BLACK)
    draw_line(canvas, 10, 290, 10, 10, BLACK)
    _draw_canvas_border(canvas)

    # Return the finished clipped-polygon image.
    return canvas


def run_brief_checks():
    # Set the exact window used by the assignment examples.
    window = (10, 10, 30, 25)

    # Print the example region codes.
    print("Region code examples:")
    for point in ((5, 15), (35, 30), (0, 0), (8, 30)):
        print(f"  {point}: {region_code(point[0], point[1], window)}")

    # Print every clipping step for the accepted line example.
    print("\nAccepted line clipping:")
    print("  Result:", cohen_sutherland(5, 15, 35, 30, window, verbose=True))

    # Print every clipping step for the rejected line example.
    print("\nRejected line clipping:")
    print("  Result:", cohen_sutherland(0, 0, 8, 30, window, verbose=True))

    # Print the polygon after each clipping edge.
    print("\nPolygon clipping:")
    polygon = [(15, 5), (35, 20), (20, 30)]
    print("  Result:", sutherland_hodgman(polygon, window, verbose=True))


def render_files():
    # Make the output folder when it is missing.
    os.makedirs("output", exist_ok=True)

    # Print the verbose examples from the assignment.
    run_brief_checks()

    # Save the overview image.
    make_overview().save("output/task5_overview.png")

    # Save the zoom image.
    make_zoom().save("output/task5_zoom.png")

    # Save both viewports side by side.
    make_both().save("output/task5_both.png")

    # Save one clipped-line example.
    _make_clipped_line_image().save("output/task5_clipped_line.png")

    # Save one clipped-polygon example.
    _make_clipped_polygon_image().save("output/task5_clipped_polygon.png")

    # Report all generated files.
    print("\nSaved Task 5 images to output/.")


def run_interactive():
    # Import Tk only for displaying the finished canvas and reading keys.
    import tkinter as tk
    from PIL import ImageTk

    # Keep the zoom rectangle's original size.
    zoom_width = START_ZOOM[2] - START_ZOOM[0]
    zoom_height = START_ZOOM[3] - START_ZOOM[1]
    zoom = list(START_ZOOM)

    # Make the application window.
    root = tk.Tk()
    root.title("Task 5 - clipping and viewports")

    # Make one image label for the two canvas viewports.
    label = tk.Label(root)
    label.pack()

    # Draw the current scene and show the finished canvas image.
    def redraw():
        canvas = make_both(tuple(zoom))
        photo = ImageTk.PhotoImage(canvas._img)
        label.configure(image=photo)
        label.image = photo

    # Move the zoom window when an arrow key is pressed.
    def move_zoom(event):
        # Set the requested movement for this key.
        moves = {
            "Left": (-2, 0),
            "Right": (2, 0),
            "Down": (0, -2),
            "Up": (0, 2),
        }
        movement = moves.get(event.keysym)
        if movement is None:
            return

        # Clamp the new lower-left corner so the window stays in the scene.
        xmin = max(SCENE_WINDOW[0], min(zoom[0] + movement[0], SCENE_WINDOW[2] - zoom_width))
        ymin = max(SCENE_WINDOW[1], min(zoom[1] + movement[1], SCENE_WINDOW[3] - zoom_height))

        # Keep the zoom window at its original size.
        zoom[:] = [xmin, ymin, xmin + zoom_width, ymin + zoom_height]

        # Re-clip and redraw both viewports.
        redraw()

    # Listen for all arrow-key presses.
    root.bind("<KeyPress>", move_zoom)

    # Draw the first frame and give the window keyboard focus.
    redraw()
    root.focus_force()

    # Tell the user how to move the window.
    print("Interactive Task 5 is open. Use the arrow keys to move the zoom window.")

    # Keep the display open until the user closes it.
    root.mainloop()


if __name__ == "__main__":
    # Open the interactive display only when requested.
    if "--interactive" in sys.argv:
        run_interactive()
    else:
        render_files()
