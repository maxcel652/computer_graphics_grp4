"""2D affine transforms using 3x3 homogeneous-coordinate matrices.

Points are column vectors. In compose(A, B, C), C is applied first.
"""
import math


def identity():
    return [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def translation(tx, ty):
    """Move by (tx, ty)."""
    return [[1, 0, tx],
            [0, 1, ty],
            [0, 0, 1]]


def rotation(theta_rad):
    """Rotate anticlockwise by theta (radians) about the origin."""
    c, s = math.cos(theta_rad), math.sin(theta_rad)
    return [[c, -s, 0],
            [s,  c, 0],
            [0,  0, 1]]


def scaling(sx, sy):
    """Scale about the origin. sx = sy gives a uniform scale."""
    return [[sx, 0, 0],
            [0, sy, 0],
            [0,  0, 1]]


def shear(shx, shy):
    """x' = x + shx*y,  y' = y + shy*x."""
    return [[1,   shx, 0],
            [shy, 1,   0],
            [0,   0,   1]]


def reflection_x():
    """Ref_x: reflect about the x axis (y -> -y)."""
    return [[1,  0, 0],
            [0, -1, 0],
            [0,  0, 1]]


def multiply(a, b):
    """Matrix product a . b: entry [i][j] = sum over k of a[i][k] * b[k][j]."""
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


def compose(*matrices):
    """compose(A, B, C) = A*B*C (C applied first)."""
    result = identity()
    for m in matrices:
        result = multiply(result, m)
    return result


def inverse(m):
    """Invert an affine transform, raising ValueError when it is singular."""
    a, b, tx = m[0]
    c, d, ty = m[1]
    det = a * d - b * c
    if abs(det) < 1e-12:
        raise ValueError("matrix is not invertible (determinant is 0)")
    ia, ib = d / det, -b / det
    ic, id_ = -c / det, a / det
    return [[ia, ib, -(ia * tx + ib * ty)],
            [ic, id_, -(ic * tx + id_ * ty)],
            [0, 0, 1]]


def inverse_composite(*matrices):
    """Inverse of A*B*C = C^-1 * B^-1 * A^-1 (reverse order of inverses)."""
    return compose(*[inverse(m) for m in reversed(matrices)])


def apply(m, point):
    """Transform one point: [x', y', 1] = M . [x, y, 1]. Returns (x', y')."""
    x, y = point
    return (m[0][0] * x + m[0][1] * y + m[0][2],
            m[1][0] * x + m[1][1] * y + m[1][2])


def apply_all(m, points): return [apply(m, p) for p in points]


def reflect_about_line(m, c):
    """Reflect across y = m*x + c using translation, rotation, and x reflection."""
    theta = math.atan(m)
    return compose(translation(0, c), rotation(theta), reflection_x(),
                   rotation(-theta), translation(0, -c))


def clean(m, digits=10):
    """Round away floating-point noise (e.g. 6.1e-17 -> 0.0) for printing."""
    return [[round(v, digits) + 0.0 for v in row] for row in m]


def format_matrix(m):
    return "\n".join("  [" + ", ".join(f"{v:8.4f}" for v in row) + " ]" for row in clean(m))
