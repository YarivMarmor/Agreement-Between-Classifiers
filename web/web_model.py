"""Input validation and export for the web interface; no GUI dependencies."""
import csv
import io
import re
import numpy as np
from agreement_calculator import calculate_metrics

EXAMPLE = "0.8\t0.1\t0.1\n0.7\t0.2\t0.1\n0.9\t0.05\t0.05"
METRICS = {
    "agreement": "Agreement value",
    "repeatability": "Repeatability",
    "inter_classifier_variation": "Inter-classifier variation",
    "total_variation": "Total variation",
}

def evaluate(text, k, l):
    """Apply desktop-compatible validation and call the original calculation."""
    if not (2 <= k <= 100 and 2 <= l <= 100):
        raise ValueError("Enter 2–100 categories and classifiers.")
    if len(text) > 300_000:
        raise ValueError("Input is too large.")
    rows = [re.split(r"[,;\s]+", line.strip()) for line in text.splitlines() if line.strip()]
    if len(rows) != l or any(len(row) != k for row in rows):
        raise ValueError(f"Enter exactly {l} rows with {k} probabilities per row.")
    try:
        matrix = np.array(rows, dtype=float)
    except ValueError:
        raise ValueError("Enter numeric probabilities using a decimal point.") from None
    if not np.isfinite(matrix).all() or np.any((matrix < 0) | (matrix > 1)):
        raise ValueError("All probabilities must be finite and between 0 and 1.")
    bad = np.flatnonzero(np.abs(matrix.sum(axis=1) - 1) >= 1e-6)
    if len(bad):
        raise ValueError(f"Probabilities in classifier row {bad[0]+1} must sum to 1.")
    return calculate_metrics(matrix, k, l)

def results_csv(result):
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(["metric", "value"])
    writer.writerows((key, result[key]) for key in METRICS)
    return output.getvalue()
