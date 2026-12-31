# 123 - Motor Efficiency Savings Calculator

Annual saving from replacing a motor with a higher-efficiency (IE3/IE4) motor.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from motor_efficiency_savings import *  # see motor_efficiency_savings.py for the function signature
print(motor_savings(30, 0.88, 0.93))
```

Or run the built-in demo:

```bash
python3 motor_efficiency_savings.py
```

## Example

`motor_savings(30, 0.88, 0.93)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_motor_efficiency_savings -v
```
