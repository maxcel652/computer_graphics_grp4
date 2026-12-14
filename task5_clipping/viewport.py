"""Window-to-viewport transformation."""


def window_to_viewport(window, viewport):
    """Return a matrix that maps the window rectangle to the viewport."""
    # Read the source window and destination viewport edges.
    xmin, ymin, xmax, ymax = window
    vxmin, vymin, vxmax, vymax = viewport

    # The source window needs width and height to be mapped.
    if xmax == xmin or ymax == ymin:
        raise ValueError("window must have non-zero width and height")

    # Find the scale in each direction.
    scale_x = (vxmax - vxmin) / (xmax - xmin)
    scale_y = (vymax - vymin) / (ymax - ymin)

    # Use Task 4's transform helpers to move, scale, and place the window.
    from task4_transforms.matrix import compose, scaling, translation
    return compose(
        translation(vxmin, vymin),
        scaling(scale_x, scale_y),
        translation(-xmin, -ymin),
    )
