# 341 GST Late Fee Estimator

Illustrative late fee: Rs.50/day (Rs.20/day for nil returns), capped, plus optional interest on delayed tax payment.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/341-gst-late-fee-estimator
python3 -c "import gst_late_fee_estimator; help(gst_late_fee_estimator)"
```

## Test

```bash
python3 -m unittest test_gst_late_fee_estimator -v
```
