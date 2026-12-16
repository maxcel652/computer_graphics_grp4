"""CSV input and validation for the chart plotter."""

import csv
import math


def load_csv(path):
    """Read the first two columns of a labelled CSV file."""
    try:
        with open(path, newline="", encoding="utf-8-sig") as file:
            rows = list(csv.reader(file))
    except OSError as error:
        raise ValueError(f"Could not open CSV file {path!r}: {error.strerror or error}") from error

    if not rows or len(rows[0]) < 2:
        raise ValueError(f"CSV file {path!r} is empty or has no two-column header.")

    labels = []
    values = []

    for row_number, row in enumerate(rows[1:], start=2):
        if not row or not any(cell.strip() for cell in row):
            continue
        if len(row) < 2:
            raise ValueError(f"CSV row {row_number} must contain a label and a value.")

        label = row[0].strip()
        if not label:
            raise ValueError(f"CSV row {row_number} has an empty label.")

        try:
            value = float(row[1].strip())
        except ValueError as error:
            raise ValueError(f"CSV row {row_number} has an invalid number: {row[1]!r}.") from error
        if not math.isfinite(value):
            raise ValueError(f"CSV row {row_number} must contain a finite number.")

        labels.append(label)
        values.append(value)

    if not labels:
        raise ValueError(f"CSV file {path!r} has a header but no data rows.")

    return labels, values
