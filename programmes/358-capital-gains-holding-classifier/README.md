# 358 Capital Gains Holding Period Classifier

Classifies a holding as short/long term from buy/sell dates using illustrative thresholds per asset class, and reports holding days.

Category: Finance / Business / India. Standard library only. Rates, slabs and thresholds are **illustrative** — verify current law/rates before real use; this is not tax or financial advice.

## Run

```bash
cd programmes/358-capital-gains-holding-classifier
python3 -c "import capital_gains_holding_classifier; help(capital_gains_holding_classifier)"
```

## Test

```bash
python3 -m unittest test_capital_gains_holding_classifier -v
```
