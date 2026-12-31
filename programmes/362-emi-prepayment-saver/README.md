# 362 EMI Prepayment Interest Saver

Simulates a lump-sum prepayment at a chosen month (EMI unchanged, tenure shrinks) and reports interest and months saved.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/362-emi-prepayment-saver
python3 -c "import emi_prepayment_saver; help(emi_prepayment_saver)"
```

## Test

```bash
python3 -m unittest test_emi_prepayment_saver -v
```
