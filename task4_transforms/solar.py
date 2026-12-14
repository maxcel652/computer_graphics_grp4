"""Solar system animation, >= 36 frames. Sun at centre, planet orbits sun,
moon orbits planet - using a hierarchy of transformations and YOUR ellipse/fill functions.

The hierarchy (a "scene graph"). Each body has a LOCAL frame; a child's frame is
its parent's frame times its own motion, so the moon automatically follows the planet:

    sun_frame    = T(cx, cy)                                  centre of the picture
    planet_frame = sun_frame    . R(planet_angle) . T(PLANET_ORBIT, 0)
    moon_frame   = planet_frame . R(moon_angle)   . T(MOON_ORBIT, 0)

A body is a unit circle (radius 1, centre 0,0) drawn with  frame . S(r, r).
Bodies are filled with Task 3 fill_polygon, orbits are drawn with Task 2 draw_ellipse.
"""
import math
import os

from common.canvas import Canvas, BLACK, BLUE
from task4_transforms.matrix import (compose, translation, rotation, scaling,
                                     apply, apply_all)
from task1_lines.lines import draw_line

WIDTH, HEIGHT = 400, 400
SPACE = (10, 10, 40)
SUN_COLOUR = (255, 200, 40)
PLANET_COLOUR = BLUE
MOON_COLOUR = (220, 220, 220)
ORBIT_COLOUR = (90, 90, 120)

SUN_R, PLANET_R, MOON_R = 40, 16, 6
PLANET_ORBIT, MOON_ORBIT = 140, 32
MOON_TURNS_PER_YEAR = 4          # moon goes round the planet 4 times per planet orbit

UNIT_CIRCLE = [(math.cos(2 * math.pi * k / 48), math.sin(2 * math.pi * k / 48))
               for k in range(48)]


# ---------------------------------------------------------------- the hierarchy
def frames_at(t):
    """t in [0, 1) = fraction of one planet year. Returns the three local frames."""
    planet_angle = 2 * math.pi * t
    moon_angle = 2 * math.pi * MOON_TURNS_PER_YEAR * t
    sun_frame = translation(WIDTH // 2, HEIGHT // 2)
    planet_frame = compose(sun_frame, rotation(planet_angle), translation(PLANET_ORBIT, 0))
    moon_frame = compose(planet_frame, rotation(moon_angle), translation(MOON_ORBIT, 0))
    return sun_frame, planet_frame, moon_frame


def body_polygon(frame, radius):
    """Unit circle -> scaled to the body's radius -> placed by its frame."""
    return apply_all(compose(frame, scaling(radius, radius)), UNIT_CIRCLE)


# ---------------------------------------------------------------- drawing
def _draw_orbit(canvas, centre, radius):
    try:
        from task2_ellipses.ellipse import draw_ellipse
        draw_ellipse(canvas, round(centre[0]), round(centre[1]), radius, radius, ORBIT_COLOUR)
    except NotImplementedError:
        _fallback_orbit(canvas, centre, radius)


def _fill_body(canvas, polygon, colour):
    try:
        from task3_filling.fill import fill_polygon
        fill_polygon(canvas, polygon, colour)
    except NotImplementedError:
        _fallback_fill_convex(canvas, polygon, colour)


def draw_frame(t):
    canvas = Canvas(WIDTH, HEIGHT, SPACE)
    sun_frame, planet_frame, moon_frame = frames_at(t)
    sun_c = apply(sun_frame, (0, 0))
    planet_c = apply(planet_frame, (0, 0))

    _draw_orbit(canvas, sun_c, PLANET_ORBIT)      # planet's path around the sun
    _draw_orbit(canvas, planet_c, MOON_ORBIT)     # moon's path around the planet
    _fill_body(canvas, body_polygon(sun_frame, SUN_R), SUN_COLOUR)
    _fill_body(canvas, body_polygon(planet_frame, PLANET_R), PLANET_COLOUR)
    _fill_body(canvas, body_polygon(moon_frame, MOON_R), MOON_COLOUR)
    draw_line(canvas, 0, 0, WIDTH - 1, 0, BLACK)
    draw_line(canvas, WIDTH - 1, 0, WIDTH - 1, HEIGHT - 1, BLACK)
    draw_line(canvas, WIDTH - 1, HEIGHT - 1, 0, HEIGHT - 1, BLACK)
    draw_line(canvas, 0, HEIGHT - 1, 0, 0, BLACK)
    return canvas


def render_frames(n_frames=36, out_dir="output/frames"):
    os.makedirs(out_dir, exist_ok=True)
    images = []
    for i in range(n_frames):
        canvas = draw_frame(i / n_frames)
        path = os.path.join(out_dir, f"solar_{i:03d}.png")
        canvas.save(path)
        images.append(canvas._img)
    # Pillow only SAVES the frames we drew as an animated GIF (allowed: saving).
    gif = os.path.join(os.path.dirname(out_dir.rstrip("/")) or ".", "task4_solar.gif")
    images[0].save(gif, save_all=True, append_images=images[1:], duration=80, loop=0)
    print(f"Saved {n_frames} frames to {out_dir}/ and the animation to {gif}")


# ---------------------------------------------------------------- TEMPORARY fallbacks
# Used ONLY while Task 2 (draw_ellipse) and Task 3 (fill_polygon) still raise
# NotImplementedError, so the animation can be produced now. As soon as those
# tasks are merged the code above calls them instead. Delete this section then.
def _fallback_orbit(canvas, centre, radius):
    n = max(8, int(2 * math.pi * radius))
    ring = [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]
    for x, y in apply_all(compose(translation(*centre), scaling(radius, radius)), ring):
        canvas.set_pixel(round(x), round(y), ORBIT_COLOUR)


def _fallback_fill_convex(canvas, polygon, colour):
    ys = [p[1] for p in polygon]
    for y in range(math.ceil(min(ys)), math.floor(max(ys)) + 1):
        xs = []
        for (x0, y0), (x1, y1) in zip(polygon, polygon[1:] + polygon[:1]):
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        if len(xs) >= 2:
            for x in range(math.ceil(min(xs)), math.floor(max(xs)) + 1):
                canvas.set_pixel(x, y, colour)
