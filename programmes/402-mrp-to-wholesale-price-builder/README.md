# 402 MRP to Wholesale Price Builder

Builds a price chain backwards from MRP: retailer margin, distributor margin, GST removal, down to ex-factory price.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/402-mrp-to-wholesale-price-builder
python3 -c "import mrp_to_wholesale_price_builder; help(mrp_to_wholesale_price_builder)"
```

## Test

```bash
python3 -m unittest test_mrp_to_wholesale_price_builder -v
```
