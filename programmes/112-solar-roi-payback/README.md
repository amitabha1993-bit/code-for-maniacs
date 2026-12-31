# 112 - Solar ROI & Payback Calculator

Simple payback, 25-year savings with tariff escalation and degradation, subsidy-aware.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from solar_roi_payback import *  # see solar_roi_payback.py for the function signature
print(solar_roi(300000, 7500, subsidy=78000))
```

Or run the built-in demo:

```bash
python3 solar_roi_payback.py
```

## Example

`solar_roi(300000, 7500, subsidy=78000)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_solar_roi_payback -v
```
