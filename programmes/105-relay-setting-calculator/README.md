# 105 - Overcurrent Relay Setting Calculator

IDMT relay pickup and operating time (IEC standard inverse curve).

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from relay_setting_calculator import *  # see relay_setting_calculator.py for the function signature
print(relay_time(200, 150, 1500))
```

Or run the built-in demo:

```bash
python3 relay_setting_calculator.py
```

## Example

`relay_time(200, 150, 1500)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_relay_setting_calculator -v
```
