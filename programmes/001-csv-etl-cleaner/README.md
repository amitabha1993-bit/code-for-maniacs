# 001 — CSV ETL Cleaner

**Skill in demand:** Data engineering / ETL pipelines. Companies receive messy
CSV files every day — extra spaces, mixed-case headers, duplicate rows and
empty values. Cleaning that data safely is real, paid Python work.

## What it does

- Normalises headers: ` Full Name ` → `full_name`
- Trims every value
- Removes exact duplicate rows and empty rows
- Rejects rows where a required column is empty
- **Never modifies your input file** — output must be a different file
- Prints a JSON report: rows in, rows out, duplicates, rejected
- Python standard library only. Nothing to install.

## Run it (30 seconds)

```bash
cd programmes/001-csv-etl-cleaner
python3 csv_etl_cleaner.py sample_input.csv clean_output.csv --required name,email
cat clean_output.csv
```

Expected report: 4 rows in, 2 rows out, 1 duplicate removed, 1 row rejected.

## Run the tests

```bash
python3 -m unittest -v
```

## What you learn

`csv.DictReader`, `argparse`, `pathlib`, type hints, input validation,
safe file handling, and unit testing with `unittest` — the exact habits
employers test for.
