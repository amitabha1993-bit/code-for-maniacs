# 481 Exponential Smoothing Forecaster

**Category:** ML / Text / Automation / Productivity
**Skill in demand:** Time series

Original, tested, stdlib-only Python programme from Code for Maniacs
(1000 demanding programmes). No third-party dependencies.

## Run

```bash
python3 exponential_smoothing_forecaster.py
python3 -m unittest test_exponential_smoothing_forecaster.py -v
```

## API

`holt_winters(series,season,steps)` trend+seasonality; `fit_alpha` grid search
