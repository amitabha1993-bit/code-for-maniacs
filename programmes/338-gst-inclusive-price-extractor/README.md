# 338 GST-Inclusive Price Extractor

Back-calculates the taxable base and embedded GST from a GST-inclusive (MRP-style) price.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/338-gst-inclusive-price-extractor
python3 -c "import gst_inclusive_price_extractor; help(gst_inclusive_price_extractor)"
```

## Test

```bash
python3 -m unittest test_gst_inclusive_price_extractor -v
```
