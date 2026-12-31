# 125 - Motor Torque Calculator

Shaft torque from power and rpm, plus torque at a geared output speed.

Category: Electrical + Energy. Stdlib only, no dependencies.

## Usage

```python
from motor_torque_calculator import *  # see motor_torque_calculator.py for the function signature
print(torque(15, 1440, gear_ratio=5))
```

Or run the built-in demo:

```bash
python3 motor_torque_calculator.py
```

## Example

`torque(15, 1440, gear_ratio=5)` - run the demo above to see the live output dict with
all calculated values and pass/fail checks.

## Tests

```bash
python3 -m unittest test_motor_torque_calculator -v
```
