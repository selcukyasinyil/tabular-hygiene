import csv
import math
from pathlib import Path


def validate_numeric_column(csv_path: str, column: str, min_val: float, max_val: float) -> dict:
    """Checks a CSV column for missing values, non-numeric entries, and out-of-range anomalies."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")

    total, missing, invalid, out_of_bounds = 0, 0, 0, 0

    with path.open(mode="r", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if column not in (reader.fieldnames or []):
            raise ValueError(f"Column '{column}' not found in header.")

        for row in reader:
            total += 1
            raw = (row.get(column) or "").strip()
            if raw == "" or raw.lower() in {"na", "nan", "null"}:
                missing += 1
                continue
            try:
                val = float(raw)
                if math.isnan(val) or math.isinf(val):
                    invalid += 1
                elif val < min_val or val > max_val:
                    out_of_bounds += 1
            except ValueError:
                invalid += 1

    return {
        "column": column,
        "total_rows": total,
        "missing": missing,
        "invalid": invalid,
        "out_of_bounds": out_of_bounds,
        "passed": (missing == 0 and invalid == 0 and out_of_bounds == 0),
    }
