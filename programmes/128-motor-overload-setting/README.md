# 128 - Motor Overload Relay Setting

Overload setting range from FLC and service factor; checks dial setting.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from motor_overload_setting import *  # see motor_overload_setting.py for the function signature
print(overload_setting(28, dial_a=31))
```

Or run the built-in demo:

```bash
python3 motor_overload_setting.py
```

## Example

`overload_setting(28, dial_a=31)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_motor_overload_setting -v
```
