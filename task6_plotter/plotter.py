"""Task 6 - Chart plotter (Coordinator). Uses the toolkit only.
Needs: axes + tick marks, pattern-filled bar chart, dashed line graph with point markers,
legend box. Data -> plot area via window-to-viewport; clip everything to the plot area.
Usage: python -m task6_plotter.plotter task6_plotter/data/rainfall.csv"""
import sys

def load_csv(path):
    import csv
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    keys = list(rows[0].keys())
    return [r[keys[0]] for r in rows], [float(r[keys[1]]) for r in rows]

if __name__ == "__main__":
    labels, values = load_csv(sys.argv[1])
    raise NotImplementedError
