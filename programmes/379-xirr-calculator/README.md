# 379 XIRR Calculator

XIRR for dated cash flows (investments negative, redemptions positive) solved by bisection on the annual rate.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/379-xirr-calculator
python3 -c "import xirr_calculator; help(xirr_calculator)"
```

## Test

```bash
python3 -m unittest test_xirr_calculator -v
```
