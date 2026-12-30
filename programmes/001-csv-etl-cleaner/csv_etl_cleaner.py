#!/usr/bin/env python3
"""Programme 001 — CSV ETL Cleaner (original, standard library only).

Why this programme: data engineering / ETL is one of the most demanded
Python skills. Real customer data arrives messy — extra spaces, mixed-case
headers, duplicate rows, empty values. This tool cleans a CSV safely:
it never edits the input file, writes a clean CSV, and prints a report.

Usage:
    python3 csv_etl_cleaner.py input.csv output.csv
    python3 csv_etl_cleaner.py input.csv output.csv --required name,email
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path


def clean_header(name: str) -> str:
    """' Full Name ' -> 'full_name' (stable, SQL-friendly column names)."""
    cleaned = "_".join(name.strip().lower().split())
    return cleaned or "column"


def clean_value(value: str | None) -> str:
    return (value or "").strip()


def clean_csv(input_path: Path, output_path: Path, required: list[str]) -> dict:
    """Clean one CSV file and return a report dict. Input is never changed."""
    if input_path.resolve() == output_path.resolve():
        raise ValueError("Output must be a different file from input (safety).")

    with input_path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("Input CSV has no header row.")
        headers = [clean_header(h) for h in reader.fieldnames]
        if len(set(headers)) != len(headers):
            raise ValueError(f"Duplicate column names after cleaning: {headers}")
        missing = [c for c in required if c not in headers]
        if missing:
            raise ValueError(f"Required columns missing: {missing}. Found: {headers}")

        rows_in = rows_out = duplicates = rejected = 0
        seen: set[tuple[str, ...]] = set()
        clean_rows: list[dict[str, str]] = []

        for raw in reader:
            rows_in += 1
            row = {clean_header(k): clean_value(v) for k, v in raw.items() if k}
            if not any(row.values()):
                rejected += 1  # completely empty row
                continue
            if any(not row.get(col) for col in required):
                rejected += 1  # required value missing
                continue
            key = tuple(row[h] for h in headers)
            if key in seen:
                duplicates += 1
                continue
            seen.add(key)
            clean_rows.append(row)
            rows_out += 1

    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        writer.writerows(clean_rows)

    return {
        "input": str(input_path),
        "output": str(output_path),
        "columns": headers,
        "rows_in": rows_in,
        "rows_out": rows_out,
        "duplicates_removed": duplicates,
        "rows_rejected": rejected,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Clean a messy CSV file safely.")
    parser.add_argument("input", type=Path, help="Input CSV (never modified)")
    parser.add_argument("output", type=Path, help="Clean CSV to write")
    parser.add_argument(
        "--required",
        default="",
        help="Comma-separated columns that must not be empty, e.g. name,email",
    )
    args = parser.parse_args(argv)
    required = [clean_header(c) for c in args.required.split(",") if c.strip()]
    try:
        report = clean_csv(args.input, args.output, required)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
