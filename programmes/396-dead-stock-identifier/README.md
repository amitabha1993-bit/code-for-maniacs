# 396 Dead Stock Identifier

Flags SKUs with no movement beyond a threshold (or zero sales with stock on hand) and totals the capital locked in them.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/396-dead-stock-identifier
python3 -c "import dead_stock_identifier; help(dead_stock_identifier)"
```

## Test

```bash
python3 -m unittest test_dead_stock_identifier -v
```
