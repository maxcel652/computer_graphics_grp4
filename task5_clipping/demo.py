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

SCENE_WINDOW = (0, 0, 100, 100)

START_ZOOM = (28, 25, 63, 60)

SCENE_LINES = [
    ((4, 15, 96, 78), RED),
    ((10, 90, 90, 12), BLUE),
    ((0, 48, 100, 48), GREEN),
    ((12, 8, 75, 96), GREY),
    ((70, 0, 70, 100), RED),
]

SCENE_POLYGONS = [
    ([(16, 18), (43, 20), (29, 47)], BLUE),
    ([(54, 43), (83, 38), (77, 73), (48, 69)], RED),
    ([(8, 76), (22, 94), (42, 80), (36, 62)], GREEN),
    ([(64, 12), (90, 19), (86, 38), (65, 31)], GREY),
]

SCENE_MARKERS = [
    ((20, 20), BLACK),
    ((35, 35), RED),
    ((62, 50), BLUE),
    ((82, 76), GREEN),
    ((51, 82), BLACK),
]


def _draw_mapped_line(canvas, transform, segment, colour):
    start, end = segment

    screen_start = apply(transform, start)
    screen_end = apply(transform, end)

    draw_line(
        canvas,
        round(screen_start[0]),
        round(screen_start[1]),
        round(screen_end[0]),
        round(screen_end[1]),
        colour,
    )


def _draw_world_line(canvas, transform, line, visible_window, colour):
    clipped = cohen_sutherland(*line, visible_window)

    if clipped is None:
        return

    _draw_mapped_line(canvas, transform, clipped, colour)

def _draw_world_polygon(canvas, transform, polygon, visible_window, colour):
    clipped = sutherland_hodgman(polygon, visible_window)

    if not clipped:
        return

    mapped = [apply(transform, point) for point in clipped]

    # Clipping can collapse a polygon to one point.
    if len(mapped) == 1:
        canvas.set_pixel(round(mapped[0][0]), round(mapped[0][1]), colour)
        return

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
    if not clip_point(point[0], point[1], visible_window):
        return

    x, y = point
    arms = [
        (x - 1, y, x + 1, y),
        (x, y - 1, x, y + 1),
    ]

    for arm in arms:
        clipped = cohen_sutherland(*arm, visible_window)
        if clipped is not None:
            _draw_mapped_line(canvas, transform, clipped, colour)


def _draw_viewport_border(canvas, offset_x):
    left = offset_x + 10
    right = offset_x + 390
    bottom = 10
    top = 390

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
    transform = window_to_viewport(visible_window, viewport)

    for line, colour in SCENE_LINES:
        _draw_world_line(canvas, transform, line, visible_window, colour)

    for polygon, colour in SCENE_POLYGONS:
        _draw_world_polygon(canvas, transform, polygon, visible_window, colour)

    for point, colour in SCENE_MARKERS:
        _draw_marker(canvas, transform, point, visible_window, colour)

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

    _draw_viewport_border(canvas, offset_x)


def make_overview(zoom_window=START_ZOOM):
    canvas = Canvas(400, 400, (245, 245, 245))

    _draw_scene(canvas, SCENE_WINDOW, (20, 20, 380, 380), 0, True, zoom_window)
    _draw_canvas_border(canvas)

    return canvas


def make_zoom(zoom_window=START_ZOOM):
    canvas = Canvas(400, 400, (245, 245, 245))

    _draw_scene(canvas, zoom_window, (20, 20, 380, 380), 0, False)
    _draw_canvas_border(canvas)

    return canvas


def make_both(zoom_window=START_ZOOM):
    canvas = Canvas(800, 400, (245, 245, 245))

    _draw_scene(canvas, SCENE_WINDOW, (20, 20, 380, 380), 0, True, zoom_window)

    _draw_scene(canvas, zoom_window, (420, 20, 780, 380), 400, False)
    _draw_canvas_border(canvas)

    return canvas


def _make_clipped_line_image():
    window = (10, 10, 30, 25)
    line = (5, 15, 35, 30)

    canvas = Canvas(400, 300, (245, 245, 245))

    viewport = (20, 20, 380, 280)
    transform = window_to_viewport(window, viewport)

    clipped = cohen_sutherland(*line, window)
    if clipped is not None:
        _draw_mapped_line(canvas, transform, clipped, RED)

    draw_line(canvas, 10, 10, 390, 10, BLACK)
    draw_line(canvas, 390, 10, 390, 290, BLACK)
    draw_line(canvas, 390, 290, 10, 290, BLACK)
    draw_line(canvas, 10, 290, 10, 10, BLACK)
    _draw_canvas_border(canvas)

    return canvas


def _make_clipped_polygon_image():
    window = (10, 10, 30, 25)
    polygon = [(15, 5), (35, 20), (20, 30)]

    canvas = Canvas(400, 300, (245, 245, 245))

    viewport = (20, 20, 380, 280)
    transform = window_to_viewport(window, viewport)

    _draw_world_polygon(canvas, transform, polygon, window, BLUE)

    draw_line(canvas, 10, 10, 390, 10, BLACK)
    draw_line(canvas, 390, 10, 390, 290, BLACK)
    draw_line(canvas, 390, 290, 10, 290, BLACK)
    draw_line(canvas, 10, 290, 10, 10, BLACK)
    _draw_canvas_border(canvas)

    return canvas


def run_brief_checks():
    window = (10, 10, 30, 25)

    print("Region code examples:")
    for point in ((5, 15), (35, 30), (0, 0), (8, 30)):
        print(f"  {point}: {region_code(point[0], point[1], window)}")

    print("\nAccepted line clipping:")
    print("  Result:", cohen_sutherland(5, 15, 35, 30, window, verbose=True))

    print("\nRejected line clipping:")
    print("  Result:", cohen_sutherland(0, 0, 8, 30, window, verbose=True))

    print("\nPolygon clipping:")
    polygon = [(15, 5), (35, 20), (20, 30)]
    print("  Result:", sutherland_hodgman(polygon, window, verbose=True))


def render_files():
    os.makedirs("output", exist_ok=True)

    run_brief_checks()

    make_overview().save("output/task5_overview.png")

    make_zoom().save("output/task5_zoom.png")

    make_both().save("output/task5_both.png")

    _make_clipped_line_image().save("output/task5_clipped_line.png")

    _make_clipped_polygon_image().save("output/task5_clipped_polygon.png")

    print("\nSaved Task 5 images to output/.")


def run_interactive():
    import tkinter as tk
    from PIL import ImageTk

    zoom_width = START_ZOOM[2] - START_ZOOM[0]
    zoom_height = START_ZOOM[3] - START_ZOOM[1]
    zoom = list(START_ZOOM)

    root = tk.Tk()
    root.title("Task 5 - clipping and viewports")

    label = tk.Label(root)
    label.pack()

    def redraw():
        canvas = make_both(tuple(zoom))
        photo = ImageTk.PhotoImage(canvas._img)
        label.configure(image=photo)
        label.image = photo

    def move_zoom(event):
        moves = {
            "Left": (-2, 0),
            "Right": (2, 0),
            "Down": (0, -2),
            "Up": (0, 2),
        }
        movement = moves.get(event.keysym)
        if movement is None:
            return

        xmin = max(SCENE_WINDOW[0], min(zoom[0] + movement[0], SCENE_WINDOW[2] - zoom_width))
        ymin = max(SCENE_WINDOW[1], min(zoom[1] + movement[1], SCENE_WINDOW[3] - zoom_height))

        zoom[:] = [xmin, ymin, xmin + zoom_width, ymin + zoom_height]

        redraw()

    root.bind("<KeyPress>", move_zoom)

    redraw()
    root.focus_force()

    print("Interactive Task 5 is open. Use the arrow keys to move the zoom window.")

    root.mainloop()


if __name__ == "__main__":
    if "--interactive" in sys.argv:
        run_interactive()
    else:
        render_files()
