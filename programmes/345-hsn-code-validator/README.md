# 345 HSN Code Validator

Validates HSN/SAC-style codes: numeric, 4/6/8 digits for goods (or 6-digit SAC starting 99), and extracts the chapter.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/345-hsn-code-validator
python3 -c "import hsn_code_validator; help(hsn_code_validator)"
```

## Test

```bash
python3 -m unittest test_hsn_code_validator -v
```
