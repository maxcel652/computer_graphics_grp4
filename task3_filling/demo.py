from common.canvas import Canvas, RED
from task3_filling.fill import fill_polygon, EVEN_ODD, NON_ZERO

STAR = [(10, 0), (16, 18), (1, 7), (19, 7), (4, 18)]

if __name__ == "__main__":
    big = [(x * 20, y * 20) for x, y in STAR]
    for rule in (EVEN_ODD, NON_ZERO):
        c = Canvas(420, 400)
        fill_polygon(c, big, RED, rule)
        c.save(f"output/task3_star_{rule}.png")
