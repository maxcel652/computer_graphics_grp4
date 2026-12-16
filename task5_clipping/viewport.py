"""Window-to-viewport transformation."""


def window_to_viewport(window, viewport):
    """Return a matrix that maps the window rectangle to the viewport."""
    xmin, ymin, xmax, ymax = window
    vxmin, vymin, vxmax, vymax = viewport

    if xmax == xmin or ymax == ymin:
        raise ValueError("window must have non-zero width and height")

    scale_x = (vxmax - vxmin) / (xmax - xmin)
    scale_y = (vymax - vymin) / (ymax - ymin)

    from task4_transforms.matrix import compose, scaling, translation
    return compose(
        translation(vxmin, vymin),
        scaling(scale_x, scale_y),
        translation(-xmin, -ymin),
    )
