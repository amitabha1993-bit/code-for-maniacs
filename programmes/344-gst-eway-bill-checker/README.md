# 344 GST E-Way Bill Requirement Checker

Illustrative e-way bill check: required above Rs.50,000 consignment value; validity estimated at 1 day per 200 km (rounded up).

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/344-gst-eway-bill-checker
python3 -c "import gst_eway_bill_checker; help(gst_eway_bill_checker)"
```

## Test

```bash
python3 -m unittest test_gst_eway_bill_checker -v
```
