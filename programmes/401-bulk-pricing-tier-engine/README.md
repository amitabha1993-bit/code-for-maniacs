# 401 Bulk Pricing Tier Engine

Quantity-tier pricing: finds the applicable slab, unit and total price, and how many more units unlock the next tier.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/401-bulk-pricing-tier-engine
python3 -c "import bulk_pricing_tier_engine; help(bulk_pricing_tier_engine)"
```

## Test

```bash
python3 -m unittest test_bulk_pricing_tier_engine -v
```
