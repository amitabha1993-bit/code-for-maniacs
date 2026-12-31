# 337 GST Split Calculator (CGST/SGST vs IGST)

Splits GST into CGST+SGST for intra-state supply or IGST for inter-state supply, with paise-exact rounding so the parts sum to the total tax.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/337-gst-split-calculator
python3 -c "import gst_split_calculator; help(gst_split_calculator)"
```

## Test

```bash
python3 -m unittest test_gst_split_calculator -v
```
