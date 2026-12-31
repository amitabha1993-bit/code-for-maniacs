# 346 GSTIN Checksum Validator

Validates a GSTIN's structure (state code, PAN pattern, entity code, 'Z') and its mod-36 checksum character.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/346-gstin-checksum-validator
python3 -c "import gstin_checksum_validator; help(gstin_checksum_validator)"
```

## Test

```bash
python3 -m unittest test_gstin_checksum_validator -v
```
