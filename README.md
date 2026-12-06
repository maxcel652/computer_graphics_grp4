# COME5101 Group N - 2D Graphics Toolkit

University of Bamenda, NAHPI, Computer Engineering. Instructor: Kunde N. Godfrey.

## Setup (once)
```
python -m venv .venv
.venv\Scripts\activate        # Windows   (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
```
Tkinter ships with Python on Windows/Mac (Linux: `sudo apt install python3-tk`).

## Run the tests (the expected results from the brief)
```
python -m unittest discover -s tests -v
```
Tests fail with NotImplementedError until a task is implemented. All green = test cases pass.

## Run each program (from the project root)
| Task | Command | Output |
|---|---|---|
| 1 Styled lines | `python -m task1_lines.demo` | output/task1_*.png |
| 2 Ellipses / atom | `python -m task2_ellipses.demo` | output/task2_atom.png |
| 3 Filling | `python -m task3_filling.demo` | output/task3_*.png |
| 4 Transforms / solar system | `python -m task4_transforms.demo` | output/frames/solar_###.png (>=36) |
| 5 Clipping / viewports | `python -m task5_clipping.demo` (add `--interactive` for arrow keys) | output/task5_*.png |
| 6 Plotter | `python -m task6_plotter.plotter task6_plotter/data/rainfall.csv` | output/chart.png |

## Folder layout
```
common/        canvas.py (shared, DONE), font.py (pixel font, needs owner)
task1_lines/ ... task5_clipping/   one package per task
task6_plotter/ plotter + data
tests/         one test file per task = the brief's expected results
output/        images and animation frames
report/        report sections + contribution table
```

## Rules reminder (from the brief)
- Pixels are drawn ONLY through `Canvas.set_pixel`. No ImageDraw, lineTo, OpenCV drawing, Matplotlib charts.
- y increases UPWARDS. Canvas handles the flip when saving.
- Task 1 Bresenham: integers only.
- Every algorithm: pseudocode + code + tests. Every member can explain any code.

See `TEAM_PLAN.md`, `CONTRIBUTION_LOG.md`, `SUBMISSION_CHECKLIST.md`.
