"""Task 4 - 3x3 homogeneous matrices (needed EARLY by tasks 2, 5, 6).
Matrices are lists of 3 lists of 3 numbers."""
import math

def identity():
    return [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

def translation(tx, ty): raise NotImplementedError
def rotation(theta_rad): raise NotImplementedError
def scaling(sx, sy): raise NotImplementedError
def shear(shx, shy): raise NotImplementedError
def multiply(a, b): raise NotImplementedError
def compose(*matrices):
    """compose(A, B, C) = A*B*C (C applied first)."""
    raise NotImplementedError
def inverse_composite(*matrices):
    """Inverse of A*B*C = C^-1 * B^-1 * A^-1 (reverse order of inverses)."""
    raise NotImplementedError
def apply(m, point): raise NotImplementedError
def apply_all(m, points): return [apply(m, p) for p in points]

def reflect_about_line(m, c):
    """Reflect about y = m x + c:  T(0,c) . R(theta) . Ref_x . R(-theta) . T(0,-c), tan(theta)=m.
    Test: m=1, c=1 -> [[0,1,-1],[1,0,1],[0,0,1]]; (4,1)->(0,5)."""
    raise NotImplementedError
