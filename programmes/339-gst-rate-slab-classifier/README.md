# 339 GST Rate Slab Classifier

Validates a rate against the illustrative GST slab set {0,5,12,18,28}% and labels the band; suggests the nearest valid slab for invalid input.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/339-gst-rate-slab-classifier
python3 -c "import gst_rate_slab_classifier; help(gst_rate_slab_classifier)"
```

## Test

```bash
python3 -m unittest test_gst_rate_slab_classifier -v
```
