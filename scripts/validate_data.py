#!/usr/bin/env python3
"""Validate reconstructed CSV inputs and evaluate the specified controller."""
import csv, sys
from pathlib import Path

REQUIRED = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
BITS = ["reset", "enable", "input_a", "input_b", "expected_output"]

def evaluate(row):
    return (1 - int(row["reset"])) & int(row["enable"]) & int(row["input_a"]) & int(row["input_b"])

def main(path):
    errors = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED:
            print("FAIL: CSV header/schema mismatch")
            print("Expected:", ",".join(REQUIRED))
            print("Found:", reader.fieldnames)
            return 2
        rows = list(reader)
    if not rows:
        print("FAIL: input file contains no data rows")
        return 2
    for line, row in enumerate(rows, start=2):
        missing = [k for k in REQUIRED if row.get(k) is None or row[k].strip() == ""]
        if missing:
            errors.append(f"line {line}: missing/empty field(s): {', '.join(missing)}")
            continue
        bad = [k for k in BITS if row[k].strip() not in ("0", "1")]
        if bad:
            errors.append(f"line {line}: constraint violation; non-binary field(s): {', '.join(bad)}")
            continue
        observed = evaluate(row)
        expected = int(row["expected_output"])
        if observed != expected:
            errors.append(f"line {line} ({row['case_id']}): expected {expected}, observed {observed}")
    if errors:
        print("VALIDATION FAILED")
        for item in errors: print(item)
        return 1
    print(f"PASS: {len(rows)} records; schema and binary constraints valid; all outputs match.")
    return 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate_data.py data/practice-data-reconstructed.csv")
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
