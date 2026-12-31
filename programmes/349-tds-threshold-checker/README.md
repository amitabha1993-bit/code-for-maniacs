# 349 TDS Threshold Checker

Checks whether a payment crosses illustrative per-transaction / annual TDS thresholds for common sections, considering cumulative payments.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/349-tds-threshold-checker
python3 -c "import tds_threshold_checker; help(tds_threshold_checker)"
```

## Test

```bash
python3 -m unittest test_tds_threshold_checker -v
```
