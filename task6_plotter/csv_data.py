"""CSV input and validation for the chart plotter."""

import csv
import math


def load_csv(path):
    """Read the first two columns of a labelled CSV file."""
    # Open the CSV file and report file errors clearly.
    try:
        with open(path, newline="", encoding="utf-8-sig") as file:
            rows = list(csv.reader(file))
    except OSError as error:
        raise ValueError(f"Could not open CSV file {path!r}: {error.strerror or error}") from error

    # Reject an empty file or one without a header row.
    if not rows or len(rows[0]) < 2:
        raise ValueError(f"CSV file {path!r} is empty or has no two-column header.")

    # Prepare lists for the category labels and data values.
    labels = []
    values = []

    # Skip blank lines and read each data row after the header.
    for row_number, row in enumerate(rows[1:], start=2):
        if not row or not any(cell.strip() for cell in row):
            continue
        if len(row) < 2:
            raise ValueError(f"CSV row {row_number} must contain a label and a value.")

        # Read and check the category label.
        label = row[0].strip()
        if not label:
            raise ValueError(f"CSV row {row_number} has an empty label.")

        # Read the number and explain invalid values.
        try:
            value = float(row[1].strip())
        except ValueError as error:
            raise ValueError(f"CSV row {row_number} has an invalid number: {row[1]!r}.") from error
        if not math.isfinite(value):
            raise ValueError(f"CSV row {row_number} must contain a finite number.")

        # Keep the valid label and number.
        labels.append(label)
        values.append(value)

    # Reject a file that has a header but no data rows.
    if not labels:
        raise ValueError(f"CSV file {path!r} has a header but no data rows.")

    # Return the two columns expected by the chart.
    return labels, values
