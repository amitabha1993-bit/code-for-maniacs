# 156 - Prepaid Meter Recharge Estimator

Units received for a recharge after fixed charges/duty, and days of backup at daily usage.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from prepaid_meter_recharge_estimator import *  # see prepaid_meter_recharge_estimator.py for the function signature
print(prepaid(1000))
```

Or run the built-in demo:

```bash
python3 prepaid_meter_recharge_estimator.py
```

## Example

`prepaid(1000)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_prepaid_meter_recharge_estimator -v
```
