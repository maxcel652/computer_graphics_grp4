from common.canvas import Canvas
from task1_lines.lines import graph_paper, bresenham

if __name__ == "__main__":
    bresenham(5, 5, 17, 12, verbose=True)
    c = Canvas(500, 500)
    graph_paper(c)
    c.save("output/task1_graph_paper.png")
    print("saved output/task1_graph_paper.png")
