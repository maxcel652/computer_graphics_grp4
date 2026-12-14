"""Task 4 - 3x3 homogeneous matrices (needed EARLY by tasks 2, 5, 6).
Matrices are lists of 3 lists of 3 numbers.

A point (x, y) is written as the column vector [x, y, 1]. A matrix M moves it to
M . [x, y, 1]. Because the third row is always [0, 0, 1], every 2D transformation
(translate, rotate, scale, shear, reflect) is one 3x3 matrix, and a sequence of
them is just their product.

Order rule used everywhere in this project:
    compose(A, B, C) = A . B . C   ->  C is applied to the point FIRST, then B, then A.
"""
import math


def identity():
    return [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


# ---------------------------------------------------------------- basic matrices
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


# ---------------------------------------------------------------- operations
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
    """Inverse of ONE matrix [[a, b, tx], [c, d, ty], [0, 0, 1]].
    Invert the 2x2 part [[a, b], [c, d]], then undo the translation with it.
    (For the basic matrices this gives the familiar results:
     T(tx,ty)^-1 = T(-tx,-ty), R(t)^-1 = R(-t), S(sx,sy)^-1 = S(1/sx,1/sy).)"""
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
    """Reflect about y = m x + c:  T(0,c) . R(theta) . Ref_x . R(-theta) . T(0,-c), tan(theta)=m.
    Test: m=1, c=1 -> [[0,1,-1],[1,0,1],[0,0,1]]; (4,1)->(0,5).

    Read right to left (the order in which the point meets them):
      T(0,-c)   slide everything down so the line passes through the origin
      R(-theta) turn it so the line lies on the x axis
      Ref_x     reflect about the x axis (now the same as reflecting about the line)
      R(theta)  turn back
      T(0,c)    slide back up
    """
    theta = math.atan(m)
    return compose(translation(0, c), rotation(theta), reflection_x(),
                   rotation(-theta), translation(0, -c))


# ---------------------------------------------------------------- printing helpers
def clean(m, digits=10):
    """Round away floating-point noise (e.g. 6.1e-17 -> 0.0) for printing."""
    return [[round(v, digits) + 0.0 for v in row] for row in m]


def format_matrix(m):
    return "\n".join("  [" + ", ".join(f"{v:8.4f}" for v in row) + " ]" for row in clean(m))
