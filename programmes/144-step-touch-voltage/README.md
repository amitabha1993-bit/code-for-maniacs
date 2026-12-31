# 144 - Step & Touch Voltage Checker

Tolerable step/touch voltage (IEEE 80 simplified) vs calculated values.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from step_touch_voltage import *  # see step_touch_voltage.py for the function signature
print(step_touch(actual_touch_v=400))
```

Or run the built-in demo:

```bash
python3 step_touch_voltage.py
```

## Example

`step_touch(actual_touch_v=400)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_step_touch_voltage -v
```
