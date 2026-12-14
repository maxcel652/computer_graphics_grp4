"""Task 4 demo: prints the matrix test case step by step, then renders the solar system."""
import math

from task4_transforms.matrix import (translation, rotation, scaling, shear, reflection_x,
                                     compose, inverse_composite, apply,
                                     reflect_about_line, format_matrix)
from task4_transforms.solar import render_frames


def reflection_test():
    m, c = 1, 1
    theta = math.atan(m)
    print(f"Reflection about y = {m}x + {c}:  tan(theta) = {m}  ->  theta = {math.degrees(theta):.1f} deg")
    steps = [("T(0, c)", translation(0, c)), ("R(theta)", rotation(theta)),
             ("Ref_x", reflection_x()), ("R(-theta)", rotation(-theta)),
             ("T(0, -c)", translation(0, -c))]
    for name, mat in steps:
        print(f"{name}:\n{format_matrix(mat)}")
    composite = reflect_about_line(m, c)
    print(f"Composite T(0,c).R(theta).Ref_x.R(-theta).T(0,-c)  (expected [[0,1,-1],[1,0,1],[0,0,1]]):\n"
          f"{format_matrix(composite)}")
    p = apply(composite, (4, 1))
    q = apply(composite, p)
    print(f"(4, 1) -> ({p[0]:.4f}, {p[1]:.4f})   expected (0, 5)")
    print(f"(0, 5) -> ({q[0]:.4f}, {q[1]:.4f})   expected (4, 1)\n")


def inverse_test():
    parts = [translation(5, 2), rotation(math.radians(30)), scaling(2, 3), shear(0.5, 0)]
    m = compose(*parts)
    back = inverse_composite(*parts)
    p = (3, 4)
    moved = apply(m, p)
    print("M = T(5,2).R(30).S(2,3).Sh(0.5,0);  M^-1 = Sh^-1.S^-1.R^-1.T^-1 (reverse order)")
    print(f"(3, 4) -> M -> ({moved[0]:.4f}, {moved[1]:.4f}) -> M^-1 -> "
          f"({apply(back, moved)[0]:.4f}, {apply(back, moved)[1]:.4f})")
    print(f"M . M^-1 =\n{format_matrix(compose(m, back))}\n")


if __name__ == "__main__":
    reflection_test()
    inverse_test()
    render_frames(36)
