# 340 GST Input Tax Credit Eligibility Checker

Estimates eligible ITC after blocked-credit percentage and apportionment for taxable vs exempt use (illustrative rules).

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/340-gst-itc-eligibility-checker
python3 -c "import gst_itc_eligibility_checker; help(gst_itc_eligibility_checker)"
```

## Test

```bash
python3 -m unittest test_gst_itc_eligibility_checker -v
```
