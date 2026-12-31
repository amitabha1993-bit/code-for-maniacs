# 397 FEFO Batch Picker (Expiry-First)

Picks stock First-Expiry-First-Out across batches, skipping expired batches and reporting shortfall.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/397-fefo-batch-picker
python3 -c "import fefo_batch_picker; help(fefo_batch_picker)"
```

## Test

```bash
python3 -m unittest test_fefo_batch_picker -v
```
