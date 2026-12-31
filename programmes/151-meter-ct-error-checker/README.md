# 151 - Meter CT Error Checker

Metering error % from CT ratio error and phase angle, combined with meter class accuracy.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from meter_ct_error_checker import *  # see meter_ct_error_checker.py for the function signature
print(metering_error(0.3, 15))
```

Or run the built-in demo:

```bash
python3 meter_ct_error_checker.py
```

## Example

`metering_error(0.3, 15)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_meter_ct_error_checker -v
```
