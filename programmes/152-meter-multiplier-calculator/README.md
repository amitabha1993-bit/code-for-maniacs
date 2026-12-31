# 152 - Meter Multiplier Calculator

Multiplying factor from CT/PT ratios and meter constant; converts dial reading to kWh.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from meter_multiplier_calculator import *  # see meter_multiplier_calculator.py for the function signature
print(meter_multiplier(200, 5, 11000, 110, reading_diff=125.4))
```

Or run the built-in demo:

```bash
python3 meter_multiplier_calculator.py
```

## Example

`meter_multiplier(200, 5, 11000, 110, reading_diff=125.4)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_meter_multiplier_calculator -v
```
